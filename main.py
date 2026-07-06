import os
import uvicorn
from fastapi import FastAPI
import joblib
import warnings
from pydantic import BaseModel
warnings.filterwarnings("ignore")

app = FastAPI()

# Memuat model
model_ai = joblib.load('model_penjualan_boga.joblib')

class MenuBaru(BaseModel):
    harga: float
    rating: float

# TAMBAHKAN INI — buat healthcheck Railway
@app.get("/")
def root():
    return {"status": "ok"}

@app.post("/prediksi")
def prediksi_terjual(menu: MenuBaru):
    data_input = [[menu.harga, menu.rating]]
    hasil_prediksi = model_ai.predict(data_input)
    prediksi_bersih = max(0, int(hasil_prediksi[0]))
    return {
        "pesan": "Sukses!",
        "estimasi_terjual_porsi": prediksi_bersih
    }

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)