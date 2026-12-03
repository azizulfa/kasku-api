# KasKu API — Layanan Pencatatan Kas & Transaksi Mikro

Proyek ini merupakan implementasi RESTful API sederhana berbasis **Python (Flask)** dan **Docker** untuk mengelola pencatatan kas masuk dan kas keluar dengan penerapan fundamental pemrograman, struktur data, paradigma Object-Oriented Programming (OOP), serta penanganan error terstandar.

## Identitas Mahasiswa

- **Nama:** Azizul Fikri
- **NPM:** _(2371020060)_
- **Kelas:** _(VIIE)_
- **Repositori GitHub:** https://github.com/azizulfa/kasku-api
- **Video Tutorial (Google Drive):** _https://drive.google.com/file/d/1fiEX0MNsokkXVq6qSWTdiYmMxe6MjLAt/view?usp=sharing()_

---

## Arsitektur & Penerapan Konsep Teknis

1. **Fundamental & Struktur Data (`models.py`):** Menggunakan tipe data tervalidasi, operator aritmatika/perbandingan/logika, percabangan `if-else`, perulangan `for`, serta struktur data `List` dan `Dictionary`.
2. **3 Pilar OOP (`models.py`):**
   - **Encapsulation:** Atribut privat (`__id`, `__keterangan`, `__nominal`, `__waktu`) pada class `Transaksi` yang diakses melalui method _getter_.
   - **Inheritance:** Class `Pemasukan` dan `Pengeluaran` mewarisi atribut serta method dari parent class `Transaksi`.
   - **Polymorphism:** Method `hitung_dampak_saldo()` menghasilkan nilai positif (`+nominal`) pada `Pemasukan` dan nilai negatif (`-nominal`) pada `Pengeluaran`.
3. **REST API & Error Handling (`app.py`):** Pertukaran data berformat JSON dengan blok `try-except` dan validasi input yang mengembalikan HTTP Status Code akurat (`200`, `201`, `400`, `404`, `405`, `500`).
4. **Containerization (`Dockerfile`):** Membungkus aplikasi ke dalam _image_ ringan `python:3.12-slim` pada port `5000`.

---

## Daftar Endpoint API

| Method   | Endpoint              | Deskripsi                                             | Status Sukses |
| :------- | :-------------------- | :---------------------------------------------------- | :-----------: |
| `GET`    | `/`                   | Cek status layanan dan daftar endpoint                |   `200 OK`    |
| `GET`    | `/api/transaksi`      | Mengambil seluruh daftar transaksi kas                |   `200 OK`    |
| `GET`    | `/api/transaksi/<id>` | Mengambil detail transaksi berdasarkan ID             |   `200 OK`    |
| `POST`   | `/api/transaksi`      | Menambah transaksi baru (`pemasukan`/`pengeluaran`)   | `201 Created` |
| `DELETE` | `/api/transaksi/<id>` | Menghapus transaksi berdasarkan ID                    |   `200 OK`    |
| `GET`    | `/api/ringkasan`      | Melihat total pemasukan, pengeluaran, dan saldo akhir |   `200 OK`    |

---

## Cara Menjalankan dengan Docker

1. **Build Docker Image:**
   ```bash
   docker build -t kasku-api .
   ```
