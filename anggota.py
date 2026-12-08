from datetime import date

import mysql.connector

from database import ambil_semua, ambil_satu, jalankan
from util import judul, input_teks, input_angka, konfirmasi, tampil_tabel

KOLOM_ANGGOTA = [
    ("id_anggota", "ID"),
    ("nama", "Nama"),
    ("email", "Email"),
    ("no_telp","No. Telp"),
    ("tanggal_daftar", "Terdaftar"),
]

def email_valid(email):
    """Validasi sederhana: harus ada '@' dan titik setelahnya."""
    if "@" not in email:
        return False
    bagian_domain = email.split("@") [-1]
    if "." not in bagian_domain or email.startswith("@"):
        return False
    return True

def tampilkan_anggota():
    judul("DAFTAR ANGGOTA")
    data = ambil_semua(
        "SELECT id_anggota, nama, email, no_telp, tanggal_daftar FROM anggota ORDER BY id_anggota"
    )
    tampil_tabel(data, KOLOM_ANGGOTA)

def cari_anggota():
    judul("CARI ANGGOTA")
    kata = input_teks("Kata kunci (nama/email): ")
    pola = f"%{kata}%"
    data = ambil_semua(
        "SELECT id_anggota, nama, email. no_telp, tanggal_daftar FROM anggota"
        "WHERE nama LIKE %s OR email LIKE %s ORDER BY nama",
        (pola, pola),
    )
    tampil_tabel(data, KOLOM_ANGGOTA)

def tambah_anggota():
    judul("TAMBAH ANGGOTA")
    nama = input_teks("Nama: ")
    
    while True:
        email = input_teks("Email: ")
        if not email_valid(email):
            print(" ! Format email tidak valid.")
        elif ambil_satu("SELECT id_anggota FROM anggota WHERE email = %s", (email,)):
            print(" ! Email sudah terdaftar.")
        else:
            break

        no_telp = input_teks("No. telepon (opsional): ", wajib=False)
        jalankan(
            "INSERT INTO anggota (nama, email, no_telp, tanggal_daftar) VALUES (%s, %s, %s, %s)",
            (nama, email, no_telp, date.today()),
        )
        print(" Anggota berhasil ditambahkan.")

def ubah_anggota():
    judul("UBAH ANGGOTA")
    tampilkan_anggota()
    id_anggota = input_angka("ID anggota yang diubah: ", minimum=1)
    lama = ambil_satu("SELECT * FROM anggota WHERE id_anggota = %s", (id_anggota,))
    if lama is None:
        print(" ! Anggota tidak ditemukan.")
        return

    print(" (Tekan Enter untuk mempertahankan nilai lama)")
    nama_baru = input_teks(f"Nama [{lama['nama']}]: ", default=lama["nama"])

    while True:
        email_baru = input_teks(f"Email [{lama['email']}]: ", default=lama["email"])
        dipakai = ambil_satu(
            "SELECT id_anggota FROM anggota WHERE email = %s AND id_anggota <> %s",
            (email_baru, id_anggota),
        )
        if not email_valid(email_baru):
            print(" ! Format email tidak valid.")
        elif dipakai:
            print(" ! Email sudah dipakai anggota lain.")
        else:
            break
    
    telp_baru = input_teks(f"No. telepon [{lama['no_telp']}]: ", default=lama["no_telp"], wajib=False)
    jalankan(
        "UPDATE anggota SET nama = %s, email = %s, no_telp = %s WHERE id_anggota = %s",
        (nama_baru, email_baru, telp_baru, id_anggota),
    )
    print(" Anggota berhasil diubah.")

    def hapus_anggota():
        judul("HAPUS ANGGOTA")
        tampilkan_anggota()
        id_anggota = input_angka("ID anggota yang dihapus: ", minimum=1)
        anggota = ambil_satu("SELECT nama FROM anggota WHERE id_anggota = %s", (id_anggota,))
        if anggota is None:
            print(" ! Anggota tidak ditemukan.")
            return

        pernah = ambil_satu("SELECT COUNT(*) AS n FROM peminjaman WHERE id_anggota = %s", (id_anggota,))
        if pernah["n"] > 0:
            print(f" ! {anggota['nama']} punya {pernah['n']} riwayat peminjaman, tidak bisa dihapus.")
            return

        if konfirmasi(f"Yakin hapus anggota '{anggota['nama']}'?"):
            try:
                jalankan("DELETE FROM anggota WHERE id_anggota = %s", (id_anggota,))
                print(" Anggota berhasil dihapus.")
            except mysql.connector.Error as err:
                print(f" ! Gagal menghapus anggota: {err}")
            else:
                print(" Dibatalkan.")

def menu_anggota():
    pilihan = {
        "1": ("Lihat semua anggota", tampilkan_anggota),
        "2": ("Cari anggota", cari_anggota),
        "3": ("Tambah anggota", tambah_anggota),
        "4": ("Ubah anggota", ubah_anggota),
        "5": ("Hapus anggota", hapus_anggota),
    }
    while True:
        judul("KELOLA ANGGOTA")
        for kode, (nama, _) in pilihan.items():
            print(f" {kode}, {nama}")
        print(" 0. Kembali")
        pilih = input("Pilih menu: ").strip()
        if pilih == "0":
            break
        elif pilih in pilihan:
            try:
                pilihan[pilih][1]()
            except mysql.connector.Error as err:
                print(f"  ! Kesalahan database: {err}")
        else:
            print("  ! Pilihan tidak valid.")
        