# Laporan Pengujian Aplikasi Manajemen Laundry

- Penguji: Azzahra (kelompok HEMMM)
- Tanggal: 31 Desember 2026
- Lingkungan: Google Colab (`%run main.py`)
- Data: data contoh, bukan data pelanggan asli

| No | Skenario | Hasil diharapkan | Hasil aktual | Status |
|---|---|---|---|---|
| 1 | Menjalankan `main.py` | Menu utama tampil | Tampil pilihan 0 sampai 6 | Sesuai |
| 2 | Pilih menu Pelanggan | Submenu tampil | Tampil Lihat, Tambah, Ubah, Hapus | Sesuai |
| 3 | Lihat pelanggan | Daftar tampil | Tampil 10 pelanggan | Sesuai |
| 4 | Tambah pelanggan (nama `2`, telepon `080000000011`, member) | Data masuk daftar | Masuk sebagai nomor 11, tanpa pesan berhasil | Sesuai |
| 5 | Tambah pelanggan dengan nama berupa angka `2` | Nama angka ditolak | Nama `2` diterima | Tidak sesuai |
| 6 | Lihat pesanan | Daftar tampil | Tampil 4 pesanan | Sesuai |
| 7 | Ubah pelanggan 11 (nama, telepon, member) | Data berubah | Nama menjadi Azzahra, telepon berubah, tetap Member | Sesuai |
| 8 | Hapus pelanggan 11 | Data terhapus | Daftar kembali 10 pelanggan | Sesuai |
| 9 | Lihat layanan | Daftar tampil | Tampil 3 layanan beserta harga | Sesuai |
| 10 | Tambah pesanan (pelanggan 1, layanan 1, 2 kg) | Total Rp12,600 | Pesanan 5 dibuat, total Rp12,600 | Sesuai |
| 11 | Cetak struk pesanan 5 | Struk tampil | Tampil jumlah 2 kg, estimasi 2027-01-03, total Rp12,600 | Sesuai |
| 12 | Laporan pendapatan | Menghitung pesanan yang diambil | 1 pesanan diambil, Rp29,000 | Sesuai |
| 13 | Tambah pesanan dengan pelanggan 11 (sudah dihapus) | Muncul error, program tetap jalan | `Error: ID tidak ditemukan.` | Sesuai |
| 14 | Keluar, jalankan ulang, lihat pesanan (sesi Colab yang sama) | Pesanan 5 masih ada | Pesanan 5 masih ada | Sesuai |
| 15 | Cari pesanan `Budi` | Tampil pesanan Budi | Tampil pesanan 1 dan 5 | Sesuai |
| 16 | Lanjut status pesanan 5 | Status naik | Diterima menjadi Dicuci | Sesuai |
| 17 | Ubah jumlah pesanan 5 (status Dicuci) | Ditolak karena bukan status Diterima | `Error: Jumlah hanya bisa diubah saat status Diterima.` | Sesuai |
| 18 | Ubah jumlah pesanan 4 (status Diterima) menjadi 3 kg | Jumlah dan total berubah | 3 kg, total Rp36,900 | Sesuai |
| 19 | Hapus pesanan 5 | Pesanan terhapus | Pesanan 5 hilang dari daftar | Sesuai |

## Ringkasan

- 19 skenario diuji: 18 sesuai, 1 tidak sesuai.
- Temuan: nama pelanggan berupa angka masih diterima.
- Saran: tambahkan validasi nama dan pesan berhasil setelah menambah data.
- Belum diuji: tambah, ubah, dan hapus layanan.
