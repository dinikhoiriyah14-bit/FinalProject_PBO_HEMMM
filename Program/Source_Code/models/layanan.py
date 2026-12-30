from abc import ABC, abstractmethod

from helpers.validator import LaundryError, angka_positif, harga_rupiah, teks_wajib


class Layanan(ABC):
    """Abstraksi: kontrak untuk semua jenis layanan."""

    jenis = ""
    satuan = ""
    estimasi_hari = 0

    def __init__(self, id_layanan, nama, harga):
        self.id = id_layanan
        self.nama = nama
        self.harga = harga

    @property
    def nama(self):
        return self._nama

    @nama.setter
    def nama(self, nilai):
        self._nama = teks_wajib(nilai, "Nama layanan")

    @property
    def harga(self):
        return self._harga

    @harga.setter
    def harga(self, nilai):
        self._harga = harga_rupiah(nilai)

    @abstractmethod
    def hitung_biaya(self, jumlah):
        """Menghitung biaya sesuai jenis layanan."""

    def to_dict(self):
        return {"id": self.id, "jenis": self.jenis,
                "nama": self.nama, "harga": self.harga}


class LayananKiloan(Layanan):
    jenis, satuan, estimasi_hari = "kiloan", "kg", 3

    def hitung_biaya(self, jumlah):
        # Minimal penagihan 2 kg
        return max(angka_positif(jumlah, "Berat"), 2) * self.harga


class LayananSatuan(Layanan):
    jenis, satuan, estimasi_hari = "satuan", "pcs", 2

    def hitung_biaya(self, jumlah):
        jumlah = angka_positif(jumlah, "Jumlah")
        if not jumlah.is_integer():
            raise LaundryError("Jumlah pcs harus bilangan bulat.")
        return jumlah * self.harga


class LayananExpress(Layanan):
    jenis, satuan, estimasi_hari = "express", "kg", 1
    BIAYA_PRIORITAS = 5000

    def hitung_biaya(self, jumlah):
        return angka_positif(jumlah, "Berat") * self.harga + self.BIAYA_PRIORITAS


JENIS_LAYANAN = {k.jenis: k for k in (LayananKiloan, LayananSatuan, LayananExpress)}


def buat_layanan(jenis, id_layanan, nama, harga):
    if jenis not in JENIS_LAYANAN:
        raise LaundryError("Jenis layanan harus kiloan, satuan, atau express.")
    return JENIS_LAYANAN[jenis](id_layanan, nama, harga)
