from helpers.validator import LaundryError


def tanya_member():
    jawab = input("Member? (y/n): ").strip().lower()
    if jawab not in ("y", "n"):
        raise LaundryError("Jawab dengan y atau n.")
    return jawab == "y"


class Menu:
    def __init__(self, service):
        self.s = service

    def tampil_pelanggan(self):
        for p in self.s.pelanggan.values():
            print(f"{p.id}. {p.nama} | {p.telepon} | {'Member' if p.member else 'Umum'}")

    def tampil_layanan(self):
        for l in self.s.layanan.values():
            print(f"{l.id}. {l.nama} ({l.jenis}) Rp{l.harga:,.0f}/{l.satuan}")

    def tampil_pesanan(self, daftar=None):
        daftar = list(self.s.pesanan.values()) if daftar is None else daftar
        if not daftar:
            print("Tidak ada pesanan.")
        for p in daftar:
            print(f"{p.id}. {p.pelanggan.nama} | {p.layanan.nama} | "
                  f"{p.jumlah:g} {p.layanan.satuan} | Rp{p.total:,.0f} | {p.status}")

    def cetak_struk(self):
        self.tampil_pesanan()
        p = self.s.ambil(self.s.pesanan, input("ID pesanan: "))
        print("\n======= STRUK LAUNDRY =======")
        print(f"No        : {p.id}\nPelanggan : {p.pelanggan.nama}")
        print(f"Layanan   : {p.layanan.nama}\nJumlah    : {p.jumlah:g} {p.layanan.satuan}")
        print(f"Masuk     : {p.tanggal}\nEstimasi  : {p.estimasi}")
        print(f"Status    : {p.status}\nTOTAL     : Rp{p.total:,.0f}")
        print("=============================")

    def kelola_pelanggan(self):
        aksi = input("1.Lihat 2.Tambah 3.Ubah 4.Hapus : ")
        self.tampil_pelanggan()
        if aksi == "2":
            self.s.tambah_pelanggan(input("Nama: "), input("Telepon: "), tanya_member())
        elif aksi == "3":
            self.s.ubah_pelanggan(input("ID: "), input("Nama baru: "),
                                  input("Telepon baru: "), tanya_member())
        elif aksi == "4":
            self.s.hapus("pelanggan", input("ID: "))

    def kelola_layanan(self):
        aksi = input("1.Lihat 2.Tambah 3.Ubah 4.Hapus : ")
        self.tampil_layanan()
        if aksi == "2":
            self.s.tambah_layanan(input("Jenis (kiloan/satuan/express): ").strip().lower(),
                                  input("Nama: "), input("Harga: "))
        elif aksi == "3":
            self.s.ubah_layanan(input("ID: "), input("Nama baru: "), input("Harga baru: "))
        elif aksi == "4":
            self.s.hapus("layanan", input("ID: "))

    def kelola_pesanan(self):
        aksi = input("1.Lihat 2.Tambah 3.Ubah jumlah 4.Hapus 5.Lanjut status : ")
        self.tampil_pesanan()
        if aksi == "2":
            self.tampil_pelanggan()
            id_pelanggan = input("ID pelanggan (nomor urut): ")
            self.tampil_layanan()
            p = self.s.tambah_pesanan(id_pelanggan, input("ID layanan: "), input("Berat/jumlah: "))
            print(f"Pesanan {p.id} dibuat, total Rp{p.total:,.0f}")
        elif aksi == "3":
            self.s.ubah_jumlah(input("ID: "), input("Jumlah baru: "))
        elif aksi == "4":
            self.s.hapus("pesanan", input("ID: "))
        elif aksi == "5":
            print("Status sekarang:", self.s.lanjutkan_status(input("ID: ")))

    def jalankan(self):
        while True:
            print("\n=== MANAJEMEN LAUNDRY ===\n1.Pelanggan\n2.Layanan\n3.Pesanan\n"
                  "4.Cari pesanan\n5.Cetak struk\n6.Laporan pendapatan\n0.Keluar")
            pilihan = input("Pilih: ").strip()
            try:
                if pilihan == "0":
                    break
                elif pilihan == "1":
                    self.kelola_pelanggan()
                elif pilihan == "2":
                    self.kelola_layanan()
                elif pilihan == "3":
                    self.kelola_pesanan()
                elif pilihan == "4":
                    self.tampil_pesanan(self.s.cari_pesanan(input("Nama/status: ")))
                elif pilihan == "5":
                    self.cetak_struk()
                elif pilihan == "6":
                    jumlah, total = self.s.laporan_pendapatan()
                    print(f"Pesanan diambil: {jumlah} | Pendapatan: Rp{total:,.0f}")
                else:
                    print("Pilihan tidak tersedia.")
            except LaundryError as e:
                print("Error:", e)
