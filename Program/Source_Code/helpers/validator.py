class LaundryError(Exception):
    """Kesalahan yang pesannya boleh ditampilkan ke pengguna."""


def teks_wajib(nilai, nama_kolom):
    nilai = str(nilai).strip()
    if not nilai:
        raise LaundryError(f"{nama_kolom} tidak boleh kosong.")
    return nilai


def angka_positif(nilai, nama_kolom):
    try:
        angka = float(str(nilai).replace(",", "."))
    except ValueError:
        raise LaundryError(f"{nama_kolom} harus berupa angka.")
    if not 0 < angka < float("inf"):
        raise LaundryError(f"{nama_kolom} harus lebih dari 0.")
    return angka


def nomor_telepon(nilai):
    nilai = str(nilai).strip()
    if not (nilai.isdigit() and 8 <= len(nilai) <= 15):
        raise LaundryError("Telepon harus 8-15 digit angka.")
    return nilai


def harga_rupiah(nilai):
    if isinstance(nilai, str) and not nilai.strip().isdigit():
        raise LaundryError("Harga ditulis angka saja tanpa titik/koma, contoh: 30000.")
    return int(angka_positif(nilai, "Harga"))
