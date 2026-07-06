# 🚀 Culinary Sales Prediction API (FastAPI & Docker)

[![Deploy on Railway](https://railway.app/button.svg)](https://culinary-sales-prediction-api-production.up.railway.app/docs)

API berbasis Machine Learning yang dirancang untuk memprediksi estimasi jumlah porsi penjualan menu kuliner (Boga) berdasarkan variabel harga dan rating menu. Proyek ini dibangun menggunakan **FastAPI**, dibungkus dengan **Docker**, dan dideploy secara *live* di **Railway**.

## 📌 Business Use Case & Latar Belakang
Di industri kuliner, *food waste* dan ketidakpastian stok bahan baku sering kali menjadi masalah utama yang menguras profitabilitas. API ini hadir sebagai solusi berbasis data cerdas untuk membantu manajer restoran atau tim operasional dalam:
1. **Mengoptimalkan Inventori**: Mengetahui perkiraan porsi yang akan terjual sehingga stok bahan baku lebih presisi.
2. **Strategi Pricing & Menu**: Menganalisis bagaimana kombinasi harga dan rating mempengaruhi volume penjualan.
3. **Efisiensi Operasional**: Membantu memproyeksikan beban kerja dapur harian berdasarkan estimasi penjualan.

---

## 🛠️ Tech Stack & Library
* **Backend Framework:** FastAPI (Python 3.11)
* **ASGI Server:** Uvicorn
* **Machine Learning Library:** Scikit-Learn & Joblib
* **Containerization:** Docker
* **Deployment Platform:** Railway Cloud

---

## 📂 Struktur Proyek
```text
├── model_penjualan_boga.joblib  # File model AI terlatih
├── main.py                     # Kode utama aplikasi FastAPI
├── Dockerfile                  # Konfigurasi container Docker
├── requirements.txt            # Daftar library / dependency Python
└── README.md                   # Dokumentasi proyek
