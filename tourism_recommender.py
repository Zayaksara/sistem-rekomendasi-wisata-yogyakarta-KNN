
import pandas as pd
import numpy as np
import joblib
import json

class TourismRecommendationSystem:
    """Sistem Rekomendasi Wisata menggunakan KNN"""

    def __init__(self, model_path='model/knn_model.pkl', 
                 scaler_path='model/scaler.pkl',
                 encoder_path='model/type_encoder.pkl',
                 data_path='model/processed_data.csv',
                 features_path='model/feature_columns.json'):
        """Load semua komponen yang diperlukan"""
        self.knn_model = joblib.load(model_path)
        self.scaler = joblib.load(scaler_path)
        self.type_encoder = joblib.load(encoder_path)
        self.df = pd.read_csv(data_path)

        with open(features_path, 'r') as f:
            self.feature_cols = json.load(f)

    def get_recommendations(self, tourism_name, n_recommendations=5):
        """
        Mendapatkan rekomendasi wisata

        Parameters:
        - tourism_name: nama wisata yang ingin dicari rekomendasinya
        - n_recommendations: jumlah rekomendasi yang diinginkan

        Returns:
        - Dictionary berisi informasi wisata dan rekomendasi
        """
        if tourism_name not in self.df['nama'].values:
            return {
                'error': f"Wisata '{tourism_name}' tidak ditemukan!",
                'available_tourisms': self.df['nama'].tolist()[:10]  # Contoh 10 wisata
            }

        # Ambil data wisata
        tourism_data = self.df[self.df['nama'] == tourism_name].iloc[0]

        # Prepare features
        features = []
        for col in self.feature_cols:
            features.append(tourism_data[col])

        features_array = np.array(features).reshape(1, -1)
        features_scaled = self.scaler.transform(features_array)

        # Get recommendations
        distances, indices = self.knn_model.kneighbors(
            features_scaled, 
            n_neighbors=n_recommendations+1
        )

        # Skip yang pertama (wisata itu sendiri)
        recommended_indices = indices[0][1:]
        recommended_distances = distances[0][1:]

        # Prepare results
        recommendations = []
        for idx, dist in zip(recommended_indices, recommended_distances):
            rec_data = self.df.iloc[idx]
            recommendations.append({
                'nama': rec_data['nama'],
                'type': rec_data['type'],
                'rating': float(rec_data['vote_average']),
                'vote_count': int(rec_data['vote_count']),
                'harga_weekday': int(rec_data['htm_weekday']),
                'harga_weekend': int(rec_data['htm_weekend']),
                'similarity_score': float(1 - dist)  # Convert distance to similarity
            })

        return {
            'tourism': {
                'nama': tourism_data['nama'],
                'type': tourism_data['type'],
                'rating': float(tourism_data['vote_average']),
                'vote_count': int(tourism_data['vote_count']),
                'harga_weekday': int(tourism_data['htm_weekday']),
                'harga_weekend': int(tourism_data['htm_weekend'])
            },
            'recommendations': recommendations
        }

    def list_all_tourisms(self):
        """Mengembalikan daftar semua wisata"""
        return self.df[['nama', 'type', 'vote_average']].to_dict('records')

