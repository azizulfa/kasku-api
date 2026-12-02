# Menggunakan base image Python resmi yang ringan
FROM python:3.12-slim

# Menentukan folder kerja di dalam container
WORKDIR /app

# Menyalin file requirements.txt dan menginstal library Flask
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Menyalin seluruh file kode aplikasi ke dalam container
COPY . .

# Membuka port 5000 agar API bisa diakses dari luar container
EXPOSE 5000

# Menjalankan server aplikasi saat container dinyalakan
CMD ["python", "app.py"]