from flask import Flask, jsonify, request
from models import BukuKas

app = Flask(__name__)

# Inisialisasi objek pengelola kas dari modul OOP models.py
buku_kas = BukuKas()


# ==========================================
# ENDPOINT UTAMA (CEK STATUS LAYANAN)
# ==========================================
@app.route("/", methods=["GET"])
def index():
    return jsonify({
        "status": "success",
        "aplikasi": "KasKu API - Pencatatan Kas Mikro",
        "versi": "1.0.0",
        "daftar_endpoint": {
            "GET /api/transaksi": "Melihat seluruh daftar transaksi",
            "GET /api/transaksi/<id>": "Melihat detail satu transaksi berdasarkan ID",
            "POST /api/transaksi": "Menambah transaksi baru (pemasukan/pengeluaran)",
            "DELETE /api/transaksi/<id>": "Menghapus transaksi berdasarkan ID",
            "GET /api/ringkasan": "Melihat total pemasukan, pengeluaran, dan saldo akhir"
        }
    }), 200


# ==========================================
# 1. GET SEMUA TRANSAKSI
# ==========================================
@app.route("/api/transaksi", methods=["GET"])
def get_semua_transaksi():
    try:
        data = buku_kas.ambil_semua_transaksi()
        return jsonify({
            "status": "success",
            "jumlah_data": len(data),
            "data": data
        }), 200
    except Exception as e:
        return jsonify({
            "status": "error",
            "pesan": f"Terjadi kesalahan server: {str(e)}"
        }), 500


# ==========================================
# 2. GET DETAIL TRANSAKSI BERDASARKAN ID
# ==========================================
@app.route("/api/transaksi/<id_transaksi>", methods=["GET"])
def get_detail_transaksi(id_transaksi):
    try:
        # Validasi apakah parameter ID berupa angka bulat
        try:
            id_int = int(id_transaksi)
        except ValueError:
            return jsonify({
                "status": "error",
                "kode_error": 400,
                "pesan": "Format ID tidak valid. ID transaksi harus berupa angka."
            }), 400

        transaksi = buku_kas.cari_transaksi_by_id(id_int)
        if transaksi is None:
            return jsonify({
                "status": "error",
                "kode_error": 404,
                "pesan": f"Transaksi dengan ID {id_int} tidak ditemukan."
            }), 404

        return jsonify({
            "status": "success",
            "data": transaksi
        }), 200

    except Exception as e:
        return jsonify({
            "status": "error",
            "pesan": f"Terjadi kesalahan server: {str(e)}"
        }), 500


# ==========================================
# 3. POST TAMBAH TRANSAKSI BARU
# ==========================================
@app.route("/api/transaksi", methods=["POST"])
def tambah_transaksi():
    try:
        # Memastikan request membawa body JSON yang valid
        body = request.get_json(silent=True)
        if body is None:
            return jsonify({
                "status": "error",
                "kode_error": 400,
                "pesan": "Request body harus berformat JSON yang valid."
            }), 400

        # Validasi kelengkapan field wajib
        field_wajib = ["jenis", "keterangan", "nominal"]
        for field in field_wajib:
            if field not in body:
                return jsonify({
                    "status": "error",
                    "kode_error": 400,
                    "pesan": f"Field '{field}' wajib disertakan dalam JSON."
                }), 400

        # Validasi konversi nominal ke angka
        try:
            nominal_angka = float(body["nominal"])
        except (ValueError, TypeError):
            return jsonify({
                "status": "error",
                "kode_error": 400,
                "pesan": "Field 'nominal' harus berupa angka yang valid."
            }), 400

        # Memproses transaksi lewat class BukuKas (akan melempar ValueError jika logika gagal)
        transaksi_baru = buku_kas.tambah_transaksi(
            jenis=body["jenis"],
            keterangan=body["keterangan"],
            nominal=nominal_angka
        )

        return jsonify({
            "status": "success",
            "pesan": "Transaksi berhasil dicatat.",
            "data": transaksi_baru
        }), 201

    except ValueError as ve:
        # Menangkap error validasi bisnis dari models.py (misal nominal <= 0 atau jenis salah)
        return jsonify({
            "status": "error",
            "kode_error": 400,
            "pesan": str(ve)
        }), 400
    except Exception as e:
        return jsonify({
            "status": "error",
            "kode_error": 500,
            "pesan": f"Terjadi kesalahan internal server: {str(e)}"
        }), 500


# ==========================================
# 4. DELETE HAPUS TRANSAKSI
# ==========================================
@app.route("/api/transaksi/<id_transaksi>", methods=["DELETE"])
def hapus_transaksi(id_transaksi):
    try:
        try:
            id_int = int(id_transaksi)
        except ValueError:
            return jsonify({
                "status": "error",
                "kode_error": 400,
                "pesan": "Format ID tidak valid. ID transaksi harus berupa angka."
            }), 400

        berhasil = buku_kas.hapus_transaksi_by_id(id_int)
        if not berhasil:
            return jsonify({
                "status": "error",
                "kode_error": 404,
                "pesan": f"Gagal menghapus. Transaksi dengan ID {id_int} tidak ditemukan."
            }), 404

        return jsonify({
            "status": "success",
            "pesan": f"Transaksi dengan ID {id_int} berhasil dihapus."
        }), 200

    except Exception as e:
        return jsonify({
            "status": "error",
            "pesan": f"Terjadi kesalahan server: {str(e)}"
        }), 500


# ==========================================
# 5. GET RINGKASAN SALDO KAS
# ==========================================
@app.route("/api/ringkasan", methods=["GET"])
def get_ringkasan():
    try:
        ringkasan = buku_kas.hitung_ringkasan()
        return jsonify({
            "status": "success",
            "data": ringkasan
        }), 200
    except Exception as e:
        return jsonify({
            "status": "error",
            "pesan": f"Terjadi kesalahan server: {str(e)}"
        }), 500


# ==========================================
# GLOBAL ERROR HANDLER (JSON)
# ==========================================
@app.errorhandler(404)
def endpoint_tidak_ditemukan(error):
    return jsonify({
        "status": "error",
        "kode_error": 404,
        "pesan": "Endpoint URL tidak ditemukan. Periksa kembali alamat API Anda."
    }), 404


@app.errorhandler(405)
def metode_tidak_diizinkan(error):
    return jsonify({
        "status": "error",
        "kode_error": 405,
        "pesan": "Metode HTTP tidak diizinkan untuk endpoint ini."
    }), 405


if __name__ == "__main__":
    # host="0.0.0.0" wajib agar aplikasi dapat diakses dari luar container Docker nantinya
    app.run(host="0.0.0.0", port=5000, debug=False)