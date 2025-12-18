"""
Script untuk testing deployment sistem rekomendasi wisata dengan UI
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
from tourism_recommender import TourismRecommendationSystem

class TourismRecommendationUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Rekomendasi Wisata Yogyakarta")
        self.root.geometry("900x700")
        
        # Inisialisasi sistem rekomendasi
        try:
            self.recommender = TourismRecommendationSystem()
            self.tourisms = self.recommender.list_all_tourisms()
            self.tourism_names = [t['nama'] for t in self.tourisms]
        except Exception as e:
            messagebox.showerror("Error", f"Gagal memuat model: {e}")
            self.root.destroy()
            return
        
        self.setup_ui()
    
    def setup_ui(self):
        # Header
        header_frame = tk.Frame(self.root, bg="#2c3e50", pady=10)
        header_frame.pack(fill=tk.X)
        
        title_label = tk.Label(
            header_frame, 
            text="SISTEM REKOMENDASI WISATA YOGYAKARTA",
            font=("Arial", 16, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            header_frame,
            text="Pilih wisata untuk mendapatkan rekomendasi wisata serupa",
            font=("Arial", 10),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        subtitle_label.pack()
        
        # Main content frame
        main_frame = tk.Frame(self.root, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Input frame
        input_frame = tk.LabelFrame(main_frame, text="Pilih Wisata", font=("Arial", 11, "bold"), padx=10, pady=10)
        input_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Dropdown untuk memilih wisata
        tk.Label(input_frame, text="Nama Wisata:", font=("Arial", 10)).grid(row=0, column=0, sticky=tk.W, pady=5)
        
        self.tourism_var = tk.StringVar()
        self.tourism_combo = ttk.Combobox(
            input_frame,
            textvariable=self.tourism_var,
            values=self.tourism_names,
            width=60,
            font=("Arial", 10)
        )
        self.tourism_combo.grid(row=0, column=1, padx=10, pady=5, sticky=tk.EW)
        self.tourism_combo.bind('<KeyRelease>', self.filter_tourisms)
        
        # Jumlah rekomendasi
        tk.Label(input_frame, text="Jumlah Rekomendasi:", font=("Arial", 10)).grid(row=1, column=0, sticky=tk.W, pady=5)
        
        self.n_recommendations_var = tk.IntVar(value=5)
        n_recommendations_spinbox = tk.Spinbox(
            input_frame,
            from_=1,
            to=10,
            textvariable=self.n_recommendations_var,
            width=10,
            font=("Arial", 10)
        )
        n_recommendations_spinbox.grid(row=1, column=1, padx=10, pady=5, sticky=tk.W)
        
        # Button frame
        button_frame = tk.Frame(input_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=10)
        
        search_btn = tk.Button(
            button_frame,
            text="Cari Rekomendasi",
            command=self.get_recommendations,
            bg="#3498db",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=5,
            cursor="hand2"
        )
        search_btn.pack(side=tk.LEFT, padx=5)
        
        clear_btn = tk.Button(
            button_frame,
            text="Clear",
            command=self.clear_results,
            bg="#95a5a6",
            fg="white",
            font=("Arial", 11),
            padx=20,
            pady=5,
            cursor="hand2"
        )
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        # Results frame
        results_frame = tk.LabelFrame(main_frame, text="Hasil Rekomendasi", font=("Arial", 11, "bold"), padx=10, pady=10)
        results_frame.pack(fill=tk.BOTH, expand=True)
        
        # Scrolled text untuk hasil
        self.results_text = scrolledtext.ScrolledText(
            results_frame,
            wrap=tk.WORD,
            font=("Consolas", 10),
            bg="#ecf0f1",
            padx=10,
            pady=10
        )
        self.results_text.pack(fill=tk.BOTH, expand=True)
        
        # Status bar
        status_frame = tk.Frame(self.root, bg="#34495e", height=30)
        status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        self.status_label = tk.Label(
            status_frame,
            text=f"Total {len(self.tourism_names)} wisata tersedia",
            bg="#34495e",
            fg="white",
            font=("Arial", 9)
        )
        self.status_label.pack(side=tk.LEFT, padx=10)
    
    def filter_tourisms(self, event=None):
        """Filter dropdown berdasarkan input"""
        value = self.tourism_var.get().lower()
        if value == '':
            self.tourism_combo['values'] = self.tourism_names
        else:
            filtered = [name for name in self.tourism_names if value in name.lower()]
            self.tourism_combo['values'] = filtered
    
    def get_recommendations(self):
        """Mendapatkan rekomendasi berdasarkan wisata yang dipilih"""
        tourism_name = self.tourism_var.get()
        n_recommendations = self.n_recommendations_var.get()
        
        if not tourism_name:
            messagebox.showwarning("Peringatan", "Silakan pilih wisata terlebih dahulu!")
            return
        
        # Clear previous results
        self.results_text.delete(1.0, tk.END)
        
        # Get recommendations
        result = self.recommender.get_recommendations(tourism_name, n_recommendations)
        
        if 'error' in result:
            self.results_text.insert(tk.END, f"[ERROR] {result['error']}\n\n")
            self.results_text.insert(tk.END, "Contoh wisata yang tersedia:\n")
            for i, wisata in enumerate(result['available_tourisms'][:10], 1):
                self.results_text.insert(tk.END, f"  {i}. {wisata}\n")
            return
        
        # Display tourism info
        tourism = result['tourism']
        self.results_text.insert(tk.END, "="*70 + "\n")
        self.results_text.insert(tk.END, "WISATA YANG DIPILIH\n")
        self.results_text.insert(tk.END, "="*70 + "\n")
        self.results_text.insert(tk.END, f"Nama      : {tourism['nama']}\n")
        self.results_text.insert(tk.END, f"Tipe      : {tourism['type']}\n")
        self.results_text.insert(tk.END, f"Rating    : {tourism['rating']}\n")
        self.results_text.insert(tk.END, f"Vote Count: {tourism['vote_count']:,}\n")
        self.results_text.insert(tk.END, f"Harga WD  : Rp {tourism['harga_weekday']:,}\n")
        self.results_text.insert(tk.END, f"Harga WE  : Rp {tourism['harga_weekend']:,}\n")
        
        # Display recommendations
        self.results_text.insert(tk.END, "\n" + "="*70 + "\n")
        self.results_text.insert(tk.END, "REKOMENDASI WISATA SERUPA\n")
        self.results_text.insert(tk.END, "="*70 + "\n\n")
        
        for i, rec in enumerate(result['recommendations'], 1):
            self.results_text.insert(tk.END, f"{i}. {rec['nama']}\n")
            self.results_text.insert(tk.END, f"   Tipe            : {rec['type']}\n")
            self.results_text.insert(tk.END, f"   Rating          : {rec['rating']}\n")
            self.results_text.insert(tk.END, f"   Vote Count      : {rec['vote_count']:,}\n")
            self.results_text.insert(tk.END, f"   Harga Weekday   : Rp {rec['harga_weekday']:,}\n")
            self.results_text.insert(tk.END, f"   Harga Weekend   : Rp {rec['harga_weekend']:,}\n")
            similarity_percent = rec['similarity_score'] * 100
            self.results_text.insert(tk.END, f"   Similarity Score: {rec['similarity_score']:.4f} ({similarity_percent:.2f}%)\n")
            self.results_text.insert(tk.END, "\n")
        
        self.results_text.insert(tk.END, "="*70 + "\n")
        
        # Update status
        self.status_label.config(text=f"Rekomendasi untuk: {tourism_name} ({len(result['recommendations'])} hasil)")
    
    def clear_results(self):
        """Clear hasil rekomendasi"""
        self.results_text.delete(1.0, tk.END)
        self.tourism_var.set("")
        self.status_label.config(text=f"Total {len(self.tourism_names)} wisata tersedia")

if __name__ == "__main__":
    root = tk.Tk()
    app = TourismRecommendationUI(root)
    root.mainloop()
