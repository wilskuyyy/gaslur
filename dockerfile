# 1. Gunakan OS Linux ringan yang sudah ter-install Python 3.9
FROM python:3.9-slim

# 2. Tentukan folder kerja di dalam kontainer
WORKDIR /app

# 3. Copy file requirements.txt (yang berisi daftar library) ke dalam kontainer
COPY requirements.txt .

# 4. Install semua library (Pandas, Scikit-learn, FastAPI, dll) di dalam kontainer
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy semua sisa file (main.py, model .joblib) ke dalam kontainer
COPY . .

# 6. Buka port 8000 agar bisa diakses dari luar
EXPOSE 8000

# 7. Perintah wajib untuk menyalakan server saat kontainer dijalankan
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]