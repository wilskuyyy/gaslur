# 1. Base image (Baris ini HARUS ada di paling atas)
FROM python:3.11-slim

# 2. Tentukan direktori kerja di dalam kontainer
WORKDIR /app

# 3. Update OS Linux dan install alat perkakas C/C++ (GCC)
RUN apt-get update && apt-get install -y \
    build-essential \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# 4. Upgrade pip, setuptools, dan wheel agar bisa membaca metadata modern
RUN pip install --no-cache-dir --upgrade pip setuptools wheel

# 5. Copy file requirements dan lakukan instalasi
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 6. Copy semua sisa file (main.py, model) ke dalam kontainer
COPY . .

# 7. Perintah wajib untuk menjalankan server FastAPI
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]