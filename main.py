import mysql.connector

from anggota import menu_anggota
from buku import menu_buku
from database import buat_koneksi
from laporan import menu_laporan
from peminjaman import menu_peminjaman
from util import judul

MENU_UTAMA = [
    "1" : ("Kelola Buku", menu_buku),
    "2" : ("Kelola Anggota", menu_anggota),
    "3" : ("Peminjaman & Pengembalian", menu_peminjaman),
    "4" : ("Laporan", menu_laporan)
]

def cek_koneksi():
    """Mengembalikan True jika MYSQL bisa dihubungi."""
    try:
        buat_koneksi().close()
        return True
    except mysql.connector.Error as err:
        print(f"Gagal terhubung ke database: {err}")
        print("Periksa config.py dan pastikan MYSQL sudah berjalan serta schema.sql sudah diimport.")
        return False

def main():
    if not cek_koneksi():
        return

    while True:
        judul("SISTEM PERPUSTAKAAN")
        for kode, (nama, _) in MENU_UTAMA.items():
            print(f"{kode}. {nama}")
        print("0. Keluar")
        pilih = input("Pilih menu: ").strip()

        if pilih == "0":
            print("Terima kasih. Sampai jumpa!")
            break
        elif pilih in MENU_UTAMA:
            MENU_UTAMA[pilih][1]()  # Memanggil fungsi menu yang sesuai
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")

if __name__ == "__main__":
    main()