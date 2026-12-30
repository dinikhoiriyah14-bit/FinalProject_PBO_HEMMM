# Aplikasi Manajemen Laundry
Aplikasi berbasis terminal untuk mengelola pelanggan, layanan, dan pesanan laundry dengan konsep PBO.

## Identitas Kelompok
Nama kelompok: [HEMMM]

| Nama | NPM | GitHub | Pembagian Tugas |
|---|---|---|---|
| [Dini Khoiriyah] | [25312021] | [Dinikhoiriyah14-bit] | Class dan model, integrasi |
| [Azzahra Nur Isnaini] | [25312013] | [azzahranurisnaini4-bot] | Service, penyimpanan data, pengujian |
| [Aura Syafiya Thifaal] | [25312012] | [aurasyafiya] | Antarmuka, laporan, video |

## Fitur
- Tambah, lihat, ubah, hapus pelanggan, layanan, dan pesanan
- Pencarian pesanan berdasarkan nama atau status
- Status pesanan bertahap dan cetak struk
- Diskon member 10% dan laporan pendapatan

## Konsep PBO
| Konsep | Class / method |
|---|---|
| Class dan object | `Pelanggan`, `Pesanan` |
| Encapsulation | property `nama`, `telepon`, `harga` |
| Inheritance | `LayananKiloan`, `LayananSatuan`, `LayananExpress` |
| Polymorphism | `hitung_biaya()` |
| Abstraction | class abstrak `Layanan` |
| Aggregation | `Pesanan` memakai `Pelanggan` dan `Layanan` |
| Exception handling | `LaundryError` |
| Penyimpanan data | `PenyimpananJSON` (`data.json`) |

## Instalasi dan Cara Menjalankan
Butuh Python 3. Tidak ada library tambahan.

```
cd Program/Source_Code
python main.py
```

## Screenshot
![Menu utama](screenshot/menu.png)

## Tautan
- [Laporan PDF](Laporan/Laporan_Final_Project_PBO.pdf)
- Video demo: [tempel tautan GitHub Releases]

## Penggunaan AI
Claude membantu melengkapi dan memperbaiki kode, membuat data contoh, dan menyusun draf README. [Tambahkan alat lain dan hasil pemeriksaan tim]
