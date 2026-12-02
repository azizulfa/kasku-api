from datetime import datetime


# ==========================================
# 1. PARENT CLASS (Pilar OOP: Encapsulation)
# ==========================================
class Transaksi:
    def __init__(self, id_transaksi: int, keterangan: str, nominal: float):
        # Validasi tipe data, operator perbandingan, dan logika
        if not keterangan or not isinstance(keterangan, str) or keterangan.strip() == "":
            raise ValueError("Keterangan transaksi tidak boleh kosong.")
        if not isinstance(nominal, (int, float)) or nominal <= 0:
            raise ValueError("Nominal transaksi harus berupa angka lebih dari 0.")

        # Atribut privat (Encapsulation) menggunakan awalan double underscore (__)
        self.__id = id_transaksi
        self.__keterangan = keterangan.strip()
        self.__nominal = float(nominal)
        self.__waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Method Getter untuk mengakses atribut privat secara aman
    def get_id(self) -> int:
        return self.__id

    def get_keterangan(self) -> str:
        return self.__keterangan

    def get_nominal(self) -> float:
        return self.__nominal

    def get_waktu(self) -> str:
        return self.__waktu

    def get_jenis(self) -> str:
        return "UMUM"

    # Method dasar yang akan di-override oleh class anak (Polymorphism)
    def hitung_dampak_saldo(self) -> float:
        return 0.0

    # Mengubah objek menjadi struktur data Dictionary agar siap dikirim sebagai JSON
    def to_dict(self) -> dict:
        return {
            "id": self.__id,
            "jenis": self.get_jenis(),
            "keterangan": self.__keterangan,
            "nominal": self.__nominal,
            "waktu": self.__waktu,
        }


# ======================================================
# 2. CHILD CLASS (Pilar OOP: Inheritance & Polymorphism)
# ======================================================
class Pemasukan(Transaksi):
    def __init__(self, id_transaksi: int, keterangan: str, nominal: float):
        # Mewarisi konstruktor dari class induk Transaksi
        super().__init__(id_transaksi, keterangan, nominal)

    def get_jenis(self) -> str:
        return "pemasukan"

    # Polymorphism: Pemasukan menambah saldo (+)
    def hitung_dampak_saldo(self) -> float:
        return self.get_nominal()


class Pengeluaran(Transaksi):
    def __init__(self, id_transaksi: int, keterangan: str, nominal: float):
        # Mewarisi konstruktor dari class induk Transaksi
        super().__init__(id_transaksi, keterangan, nominal)

    def get_jenis(self) -> str:
        return "pengeluaran"

    # Polymorphism: Pengeluaran mengurangi saldo (-)
    def hitung_dampak_saldo(self) -> float:
        return -self.get_nominal()


# ==================================================
# 3. PENGELOLA DATA (Struktur Data List, Loop, Logic)
# ==================================================
class BukuKas:
    def __init__(self):
        # Struktur data List untuk menyimpan daftar objek transaksi sementara di memori
        self.__daftar_transaksi = []
        self.__counter_id = 1

        # Data awal contoh agar API langsung memiliki isi saat pertama kali dijalankan
        self.tambah_transaksi("pemasukan", "Saldo Awal Kas", 500000)
        self.tambah_transaksi("pengeluaran", "Beli Alat Tulis Kantor", 75000)

    def tambah_transaksi(self, jenis: str, keterangan: str, nominal: float) -> dict:
        if not jenis or not isinstance(jenis, str):
            raise ValueError("Jenis transaksi wajib diisi ('pemasukan' atau 'pengeluaran').")

        jenis_bersih = jenis.strip().lower()

        # Percabangan (if-else) untuk menentukan objek class anak yang dibuat
        if jenis_bersih == "pemasukan":
            transaksi_baru = Pemasukan(self.__counter_id, keterangan, nominal)
        elif jenis_bersih == "pengeluaran":
            transaksi_baru = Pengeluaran(self.__counter_id, keterangan, nominal)
        else:
            raise ValueError("Jenis transaksi tidak valid. Gunakan 'pemasukan' atau 'pengeluaran'.")

        self.__daftar_transaksi.append(transaksi_baru)
        self.__counter_id += 1  # Operator aritmatika penjumlahan
        return transaksi_baru.to_dict()

    def ambil_semua_transaksi(self) -> list:
        hasil = []
        # Perulangan (for) untuk mengonversi setiap objek menjadi Dictionary
        for trx in self.__daftar_transaksi:
            hasil.append(trx.to_dict())
        return hasil

    def cari_transaksi_by_id(self, id_transaksi: int):
        for trx in self.__daftar_transaksi:
            # Operator perbandingan (==)
            if trx.get_id() == id_transaksi:
                return trx.to_dict()
        return None

    def hapus_transaksi_by_id(self, id_transaksi: int) -> bool:
        for indeks, trx in enumerate(self.__daftar_transaksi):
            if trx.get_id() == id_transaksi:
                self.__daftar_transaksi.pop(indeks)
                return True
        return False

    def hitung_ringkasan(self) -> dict:
        total_pemasukan = 0.0
        total_pengeluaran = 0.0
        saldo_akhir = 0.0

        # Perulangan & Polymorphism: memanggil hitung_dampak_saldo() secara seragam
        for trx in self.__daftar_transaksi:
            saldo_akhir += trx.hitung_dampak_saldo()
            if trx.get_jenis() == "pemasukan":
                total_pemasukan += trx.get_nominal()
            elif trx.get_jenis() == "pengeluaran":
                total_pengeluaran += trx.get_nominal()

        return {
            "jumlah_transaksi": len(self.__daftar_transaksi),
            "total_pemasukan": total_pemasukan,
            "total_pengeluaran": total_pengeluaran,
            "saldo_akhir": saldo_akhir,
        }


# Pengujian singkat saat file ini dijalankan langsung
if __name__ == "__main__":
    kas = BukuKas()
    print("Daftar Transaksi:", kas.ambil_semua_transaksi())
    print("Ringkasan Kas:", kas.hitung_ringkasan())
