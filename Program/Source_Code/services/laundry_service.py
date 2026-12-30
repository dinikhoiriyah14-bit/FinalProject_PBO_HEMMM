from helpers.validator import LaundryError
from models.layanan import buat_layanan
from models.pelanggan import Pelanggan
from models.pesanan import Pesanan


class LaundryService:
    """Logika bisnis. Composition: service memiliki koleksi data."""

    def __init__(self, penyimpanan):
        self.penyimpanan = penyimpanan
        self.pelanggan, self.layanan, self.pesanan = {}, {}, {}
        self._muat()

    def _muat(self):
        data = self.penyimpanan.muat()
        try:
            for d in data.get("pelanggan", []):
                self.pelanggan[d["id"]] = Pelanggan(d["id"], d["nama"], d["telepon"], d["member"])
            for d in data.get("layanan", []):
                self.layanan[d["id"]] = buat_layanan(d["jenis"], d["id"], d["nama"], d["harga"])
            for d in data.get("pesanan", []):
                self.pesanan[d["id"]] = Pesanan(
                    d["id"], self.pelanggan[d["id_pelanggan"]], self.layanan[d["id_layanan"]],
                    d["jumlah"], d["tanggal"], d["status"], d["total"], d["estimasi"])
        except (KeyError, TypeError, ValueError, AttributeError):
            raise LaundryError("Isi file data rusak atau tidak lengkap.")

    def simpan(self):
        self.penyimpanan.simpan({
            nama: [obj.to_dict() for obj in getattr(self, nama).values()]
            for nama in ("pelanggan", "layanan", "pesanan")})

    @staticmethod
    def _id_baru(koleksi):
        return max(koleksi, default=0) + 1

    @staticmethod
    def ambil(koleksi, id_data):
        try:
            return koleksi[int(id_data)]
        except (KeyError, ValueError):
            raise LaundryError("ID tidak ditemukan.")

    def tambah_pelanggan(self, nama, telepon, member):
        p = Pelanggan(self._id_baru(self.pelanggan), nama, telepon, member)
        self.pelanggan[p.id] = p
        self.simpan()
        return p

    def ubah_pelanggan(self, id_data, nama, telepon, member):
        p = self.ambil(self.pelanggan, id_data)
        baru = Pelanggan(p.id, nama, telepon, member)  # validasi semua dulu
        p.nama, p.telepon, p.member = baru.nama, baru.telepon, baru.member
        self.simpan()

    def tambah_layanan(self, jenis, nama, harga):
        l = buat_layanan(jenis, self._id_baru(self.layanan), nama, harga)
        self.layanan[l.id] = l
        self.simpan()
        return l

    def ubah_layanan(self, id_data, nama, harga):
        l = self.ambil(self.layanan, id_data)
        baru = buat_layanan(l.jenis, l.id, nama, harga)
        l.nama, l.harga = baru.nama, baru.harga
        self.simpan()

    def tambah_pesanan(self, id_pelanggan, id_layanan, jumlah):
        p = Pesanan(self._id_baru(self.pesanan),
                    self.ambil(self.pelanggan, id_pelanggan),
                    self.ambil(self.layanan, id_layanan), jumlah)
        self.pesanan[p.id] = p
        self.simpan()
        return p

    def ubah_jumlah(self, id_data, jumlah):
        self.ambil(self.pesanan, id_data).ubah_jumlah(jumlah)
        self.simpan()

    def lanjutkan_status(self, id_data):
        p = self.ambil(self.pesanan, id_data)
        p.lanjutkan_status()
        self.simpan()
        return p.status

    def hapus(self, nama_koleksi, id_data):
        koleksi = getattr(self, nama_koleksi)
        obj = self.ambil(koleksi, id_data)
        if nama_koleksi != "pesanan" and any(
                getattr(p, nama_koleksi) is obj for p in self.pesanan.values()):
            raise LaundryError("Data masih dipakai pesanan, tidak bisa dihapus.")
        del koleksi[obj.id]
        self.simpan()

    def cari_pesanan(self, kata):
        kata = kata.strip().lower()
        return [p for p in self.pesanan.values()
                if kata in p.pelanggan.nama.lower() or kata in p.status.lower()]

    def laporan_pendapatan(self):
        """Pesanan berstatus Diambil dianggap sudah dibayar."""
        lunas = [p for p in self.pesanan.values() if p.status == "Diambil"]
        return len(lunas), sum(p.total for p in lunas)
