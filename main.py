import os
import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import warnings

warnings.filterwarnings("ignore")

app = FastAPI()

# Memuat model
model_ai = joblib.load('model_penjualan_boga.joblib')

class MenuBaru(BaseModel):
    harga: float
    rating: float

@app.post("/prediksi")
def prediksi_terjual(menu: MenuBaru):
    data_input = [[menu.harga, menu.rating]]
    hasil_prediksi = model_ai.predict(data_input)
    prediksi_bersih = max(0, int(hasil_prediksi[0]))
    
    return {
        "pesan": "Sukses! Prediksi dari Model AI Wildan.",
        "harga_input": menu.harga,
        "rating_input": menu.rating,
        "estimasi_terjual_porsi": prediksi_bersih
    }

if __name__ == "__main__":
    # Mengambil port dari environment Railway, default ke 8000 jika dijalankan lokal
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)