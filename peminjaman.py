from datetime import date

import mysql.connector

from database import ambil_satu, jalankan_transaksi
from laporan import laporan_peminjaman_aktif
from util import judul, input_angka

MAKS_PINJAM_AKTIF = 3

def pinjam_buku():
    judul("PINJAM BUKU")
    id_anggota = input_angka("ID anggota: ", minimum=1)
    anggota = ambil_satu("SELECT id_anggota, nama FROM anggota WHERE id_anggota = %s", (id_anggota,))
    if anggota is None:
        print(" ! Anggota tidak ditemukan.")
        return

    aktif = ambil_satu(
        "SELECT COUNT(*) AS n FROM peminjaman WHERE id_anggota = %s AND status = %s",
        (id_anggota, "dipinjam"),
    )
    if aktif["n"] >= MAKS_PINJAM_AKTIF:
        print(f" ! {anggota['nama']} sudah meminjam {aktif['n']} buku (batas {MAKS_PINJAM_AKTIF}).")
        return

    id_buku = input_angka("ID buku: ", minimum=1)
    buku = ambil_satu("SELECT id_buku, judul, stok FROM buku WHERE id_buku = %s", (id_buku,))
    if buku is None:
        print(" ! Buku tidak ditemukan.")
        return
    if buku["stok"] <= 0:
        print(f" ! Stok buku '{buku['judul']}' habis.")
        return

    sudah = ambil_satu(
        "SELECT id_pinjam FROM peminjaman WHERE id_anggota = %s AND id_buku = %s AND status = %s",
        (id_anggota, id_buku, "dipinjam"),
    )
    if sudah:
        print(" ! Anggota ini masih meminjam buku yang sama.")
        return

    jalankan_transaksi([
        ("INSERT INTO peminjaman (id_anggota, id_buku, tgl_pinjam, status) VALUES (%s, %s, %s, %s)",
            (id_anggota, id_buku, date.today(), "dipinjam")),
        ("UPDATE buku SET stok = stok - 1 WHERE id_buku = %s", (id_buku,)),
    ])
    print(f" {anggota['nama']} berhasil meminjam '{buku['judul']}'.")

def kembalikan_buku():
    judul("KEMBALIKAN BUKU")
    data = laporan_peminjaman_aktif(tampilkan_judul=False)
    if not data:
        return
    
    id_pinjam = input_angka("ID peminjaman yang dikembalikan: ", minimum=1)
    pinjam = ambil_satu(
        "SELECT id_pinjam, id_anggota, id_buku FROM peminjaman WHERE id_pinjam = %s", (id_pinjam,)
    )
    if pinjam is None:
        print(" ! Data peminjaman tidak ditemukan.")
        return
    if pinjam["status"] == "dikembalikan":
        print(" ! Buku ini sudah dikembalikan sebelumnya.")
        return

    jalankan_transaksi([
        ("UPDATE peminjaman SET status = %s, tgl_kembali = %s WHERE id_pinjam = %s",
            ("dikembalikan", date.today(), id_pinjam)),
        ("UPDATE buku SET stok = stok + 1 WHERE id_buku = %s", (pinjam["id_buku"],)),
    ])
    print(" Buku berhasil dikembalikan.")

def menu_peminjaman():
    pilihan = {
        "1": ("Pinjam buku", pinjam_buku),
        "2": ("Kembalikan buku", kembalikan_buku),
    }
    while True:
        judul("PEMINJAMAN & PENGEMBALIAN")
        for kode, (nama, _) in pilihan.items():
            print(f" {kode}. {nama}")
        print(" 0. Kembali")
        pilih = input("Pilih menu: ").strip()
        if pilih == "0":
            break
        elif pilih in pilihan:
            try:
                pilihan[pilih][1]()
            except mysql.connector.Error as err:
                print(f" ! Kesalahan database: {err}")
            else:
                print(" ! Pilihan tidak valid.")