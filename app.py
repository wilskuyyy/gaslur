import streamlit as st
import requests

# Konfigurasi Halaman Web
st.set_page_config(page_title="AI Prediksi Penjualan", page_icon="🍔", layout="centered")

st.title("🍔 AI Culinary Sales Predictor")
st.write("Masukkan harga dan rating menu restoran untuk memprediksi estimasi porsi yang terjual harian.")

# --- PENTING: Ganti URL di bawah dengan URL Railway kamu ---
API_URL = "https://culinary-sales-prediction-api-production.up.railway.app/docs/prediksi"

# Membuat Form Input UI
with st.form("form_prediksi"):
    harga_input = st.number_input("Harga Menu (Rp)", min_value=1000, value=25000, step=1000)
    rating_input = st.slider("Rating Menu (1.0 - 5.0)", min_value=1.0, max_value=5.0, value=4.5, step=0.1)
    
    # Tombol Submit
    submitted = st.form_submit_button("Prediksi Penjualan 🚀")

# Logika ketika tombol ditekan
if submitted:
    # Menyiapkan data JSON untuk dikirim ke API Railway
    payload = {
        "harga": float(harga_input),
        "rating": float(rating_input)
    }
    
    try:
        with st.spinner("AI sedang memproses data..."):
            # Menghubungi API Railway milikmu
            response = requests.post(API_URL, json=payload)
            
            # Jika sukses (Status 200 OK)
            if response.status_code == 200:
                hasil = response.json()
                estimasi = hasil.get("estimasi_terjual_porsi", 0)
                st.success(f"### 🎉 Estimasi Terjual: {estimasi} Porsi/Hari")
                st.balloons() # Efek balon meriah
            else:
                st.error(f"Error dari API. Status Code: {response.status_code}")
    except Exception as e:
        st.error(f"Gagal menghubungi API. Pastikan URL Railway benar. Detail: {e}")