from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import warnings

# Mengabaikan warning versi scikit-learn jika ada
warnings.filterwarnings("ignore")

app = FastAPI()

# 1. MEMUAT OTAK AI
# Saat server menyala, FastAPI langsung memuat model yang sudah pintar
model_ai = joblib.load('model_penjualan_boga.joblib')

class MenuBaru(BaseModel):
    harga: float
    rating: float

@app.post("/prediksi")
def prediksi_terjual(menu: MenuBaru):
    # 2. FORMAT DATA UNTUK SCIKIT-LEARN
    # Scikit-Learn selalu meminta input dalam bentuk array 2D (List di dalam List)
    # Urutannya wajib sama saat training: [Harga, Rating]
    data_input = [[menu.harga, menu.rating]]
    
    # 3. PREDIKSI MENGGUNAKAN MODEL ASLI
    hasil_prediksi = model_ai.predict(data_input)
    
    # Hasil prediksi bentuknya array, misal: [125.4]. Kita ambil angka pertamanya [0].
    prediksi_bersih = max(0, int(hasil_prediksi[0]))
    
    return {
        "pesan": "Sukses! Ini prediksi murni dari Model AI buatanmu.",
        "harga_input": menu.harga,
        "rating_input": menu.rating,
        "estimasi_terjual_porsi": prediksi_bersih
    }