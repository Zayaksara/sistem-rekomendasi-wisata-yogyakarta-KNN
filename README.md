# Sistem Rekomendasi Wisata Yogyakarta dengan KNN

Sistem rekomendasi wisata untuk destinasi wisata di Yogyakarta dan sekitarnya menggunakan algoritma K-Nearest Neighbors (KNN) dengan pendekatan Content-Based Filtering.

## 📋 Deskripsi

Sistem ini membantu wisatawan menemukan destinasi wisata yang sesuai dengan preferensi mereka berdasarkan kemiripan karakteristik wisata, seperti:
- Tipe wisata (Budaya, Alam, Pantai, dll)
- Rating wisata
- Harga tiket
- Lokasi geografis

## 🚀 Fitur

- ✅ Rekomendasi wisata berdasarkan similarity
- ✅ Multiple features: tipe, rating, harga, lokasi
- ✅ UI untuk testing dan demonstrasi
- ✅ Deployment-ready dengan class-based implementation
- ✅ Evaluasi model dengan Type Accuracy, Similarity Score, dan Rating Similarity

## 📊 Dataset

- **Jumlah Wisata**: 476 destinasi wisata
- **Kategori**: 13 tipe wisata berbeda
- **Fitur**: nama, tipe, rating, vote_count, harga tiket, koordinat geografis

## 🛠️ Teknologi

- **Python 3.x**
- **Scikit-learn**: KNN, StandardScaler, LabelEncoder
- **Pandas & NumPy**: Data processing
- **Tkinter**: GUI untuk testing
- **Joblib**: Model persistence

## 📦 Instalasi

1. Clone repository ini:
```bash
git clone https://github.com/username/Sistem-Rekomendasi-Wisata-Yogyakarta-KNN.git
cd Sistem-Rekomendasi-Wisata-Yogyakarta-KNN
```

2. Install dependencies:
```bash
pip install pandas numpy scikit-learn joblib
```

3. Pastikan folder `model/` berisi semua file model yang diperlukan:
   - `knn_model.pkl`
   - `scaler.pkl`
   - `type_encoder.pkl`
   - `processed_data.csv`
   - `feature_columns.json`

## 💻 Penggunaan

### Menggunakan Class (Production)

```python
from tourism_recommender import TourismRecommendationSystem

# Inisialisasi sistem
recommender = TourismRecommendationSystem()

# Dapatkan rekomendasi
result = recommender.get_recommendations('Candi Borobudur', n_recommendations=5)

# Tampilkan hasil
print(result)
```

### Menggunakan UI (Testing)

```bash
python test_deployment.py
```

UI akan terbuka dengan fitur:
- Dropdown untuk memilih wisata
- Input jumlah rekomendasi
- Tampilan hasil rekomendasi

## 📈 Hasil Evaluasi

- **Type Accuracy**: 57.60%
- **Rata-rata Similarity Score**: 0.9572 (95.72%)
- **Rata-rata Perbedaan Rating**: 0.1160

## 📁 Struktur Project

```
.
├── model/                      # Folder model dan data
│   ├── knn_model.pkl          # Model KNN
│   ├── scaler.pkl              # StandardScaler
│   ├── type_encoder.pkl        # LabelEncoder
│   ├── processed_data.csv     # Data yang sudah di-preprocess
│   └── feature_columns.json   # Daftar fitur yang digunakan
├── tourism_recommender.py      # Class utama untuk production
├── test_deployment.py          # UI untuk testing
├── training_data.ipynb         # Notebook untuk training dan EDA
├── dataset-wisata-jogja-sekitar.csv  # Dataset original
└── README.md                   # Dokumentasi
```

## 🔧 Algoritma

- **Algoritma**: K-Nearest Neighbors (KNN)
- **Metrik**: Cosine Similarity
- **Pendekatan**: Content-Based Filtering
- **Features**: type_encoded, vote_average, avg_price, latitude, longitude, weighted_score

## 📝 Lisensi

Project ini dibuat untuk keperluan akademik dan pembelajaran.

## 👤 Author

Dibuat sebagai bagian dari tugas Machine Learning.

## 🙏 Acknowledgments

- Dataset wisata Yogyakarta
- Scikit-learn untuk algoritma machine learning
- Komunitas Python untuk dukungan dan resources

