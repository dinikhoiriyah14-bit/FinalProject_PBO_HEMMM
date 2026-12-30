from helpers.validator import nomor_telepon, teks_wajib


class Pelanggan:
    def __init__(self, id_pelanggan, nama, telepon, member=False):
        self.id = id_pelanggan
        self.nama = nama
        self.telepon = telepon
        self.member = bool(member)

    @property
    def nama(self):
        return self._nama

    @nama.setter
    def nama(self, nilai):
        self._nama = teks_wajib(nilai, "Nama")

    @property
    def telepon(self):
        return self._telepon

    @telepon.setter
    def telepon(self, nilai):
        self._telepon = nomor_telepon(nilai)

    def to_dict(self):
        return {"id": self.id, "nama": self.nama,
                "telepon": self.telepon, "member": self.member}
