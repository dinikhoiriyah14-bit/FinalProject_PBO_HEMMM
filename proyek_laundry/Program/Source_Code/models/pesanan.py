from datetime import date, timedelta

from helpers.validator import LaundryError


class Pesanan:
    """Agregasi: Pesanan memakai objek Pelanggan dan Layanan."""

    STATUS = ["Diterima", "Dicuci", "Disetrika", "Selesai", "Diambil"]
    DISKON_MEMBER = 0.10

    def __init__(self, id_pesanan, pelanggan, layanan, jumlah,
                 tanggal=None, status="Diterima", total=None, estimasi=None):
        if status not in self.STATUS:
            raise LaundryError("Status pesanan tidak dikenal.")
        self.id = id_pesanan
        self.pelanggan = pelanggan
        self.layanan = layanan
        self._status = status
        self.tanggal = tanggal or date.today().isoformat()
        self.jumlah = jumlah
        self.total = self._hitung_total() if total is None else total
        self.estimasi = estimasi or (
            date.fromisoformat(self.tanggal)
            + timedelta(days=layanan.estimasi_hari)).isoformat()

    @property
    def jumlah(self):
        return self._jumlah

    @jumlah.setter
    def jumlah(self, nilai):
        # hitung_biaya sekaligus memvalidasi jumlah (polymorphism)
        self.layanan.hitung_biaya(nilai)
        self._jumlah = float(str(nilai).replace(",", "."))

    @property
    def status(self):
        return self._status

    def _hitung_total(self):
        total = self.layanan.hitung_biaya(self.jumlah)
        if self.pelanggan.member:
            total *= 1 - self.DISKON_MEMBER
        return total

    def ubah_jumlah(self, jumlah):
        if self.status != "Diterima":
            raise LaundryError("Jumlah hanya bisa diubah saat status Diterima.")
        self.jumlah = jumlah
        self.total = self._hitung_total()

    def lanjutkan_status(self):
        posisi = self.STATUS.index(self.status)
        if posisi == len(self.STATUS) - 1:
            raise LaundryError("Pesanan sudah diambil.")
        self._status = self.STATUS[posisi + 1]

    def to_dict(self):
        return {"id": self.id, "id_pelanggan": self.pelanggan.id,
                "id_layanan": self.layanan.id, "jumlah": self.jumlah,
                "tanggal": self.tanggal, "status": self.status,
                "total": self.total, "estimasi": self.estimasi}
