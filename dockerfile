FROM python:3.11-slim

WORKDIR /app

# Install build tools agar library Data Science bisa terinstall
RUN apt-get update && apt-get install -y build-essential gcc && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Menjalankan main.py, sehingga logika port dinamis di main.py terbaca
CMD ["python", "main.py"]