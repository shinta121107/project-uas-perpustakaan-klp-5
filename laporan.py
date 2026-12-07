import mysql.connector

from database import ambil_semua
from util import judul, input_angka, tampil_tabel

BATAS_HARI_TERLAMBAT = 7


def laporan_peminjaman_aktif(tampilkan_judul=True):
    if tampilkan_judul:
        judul("LAPORAN: PEMINJAMAN AKTIF")
    data = ambil_semua(
        "SELECT p.id_pinjam, a.nama AS peminjam, b.judul, p.tgl_pinjam "
        "FROM peminjaman p "
        "JOIN anggota a ON p.id_anggota = a.id_anggota "
        "JOIN buku b ON p.id_buku = b.id_buku "
        "WHERE p.status = %s ORDER BY p.tgl_pinjam",
        ("dipinjam",),
    )
    tampil_tabel(data, [("id_pinjam", "ID"), ("peminjam", "Peminjam"),
                        ("judul", "Judul Buku"), ("tgl_pinjam", "Tgl Pinjam")])
    return data


def laporan_per_anggota():
    judul("LAPORAN: JUMLAH PEMINJAMAN PER ANGGOTA")
    data = ambil_semua(
        "SELECT a.nama, COUNT(p.id_pinjam) AS total_pinjam "
        "FROM anggota a LEFT JOIN peminjaman p ON a.id_anggota = p.id_anggota "
        "GROUP BY a.id_anggota, a.nama "
        "ORDER BY total_pinjam DESC, a.nama"
    )
    tampil_tabel(data, [("nama", "Nama Anggota"), ("total_pinjam", "Total Pinjam")])


def laporan_buku_populer():
    judul("LAPORAN: BUKU PALING SERING DIPINJAM")
    jumlah = input_angka("Tampilkan berapa buku teratas? (1-20): ", minimum=1, maksimum=20)
    data = ambil_semua(
        "SELECT b.judul, COUNT(p.id_pinjam) AS jumlah_dipinjam "
        "FROM buku b JOIN peminjaman p ON b.id_buku = p.id_buku "
        "GROUP BY b.id_buku, b.judul "
        "ORDER BY jumlah_dipinjam DESC, b.judul LIMIT %s",
        (jumlah,),
    )
    tampil_tabel(data, [("judul", "Judul Buku"), ("jumlah_dipinjam", "Dipinjam (x)")])


def laporan_per_kategori():
    judul("LAPORAN: BUKU PER KATEGORI")
    data = ambil_semua(
        "SELECT k.nama_kategori, COUNT(b.id_buku) AS jumlah_judul, "
        "COALESCE(SUM(b.stok), 0) AS total_stok "
        "FROM kategori k LEFT JOIN buku b ON k.id_kategori = b.id_kategori "
        "GROUP BY k.id_kategori, k.nama_kategori "
        "ORDER BY jumlah_judul DESC, k.nama_kategori"
    )
    tampil_tabel(data, [("nama_kategori", "Kategori"), ("jumlah_judul", "Jumlah Judul"),
                        ("total_stok", "Total Stok")])


def laporan_terlambat():
    judul(f"LAPORAN: DIPINJAM > {BATAS_HARI_TERLAMBAT} HARI")
    data = ambil_semua(
        "SELECT a.nama, b.judul, p.tgl_pinjam, "
        "DATEDIFF(CURDATE(), p.tgl_pinjam) AS lama_hari "
        "FROM peminjaman p "
        "JOIN anggota a ON p.id_anggota = a.id_anggota "
        "JOIN buku b ON p.id_buku = b.id_buku "
        "WHERE p.status = %s AND DATEDIFF(CURDATE(), p.tgl_pinjam) > %s "
        "ORDER BY lama_hari DESC",
        ("dipinjam", BATAS_HARI_TERLAMBAT),
    )
    tampil_tabel(data, [("nama", "Peminjam"), ("judul", "Judul Buku"),
                        ("tgl_pinjam", "Tgl Pinjam"), ("lama_hari", "Lama (hari)")])


def menu_laporan():
    pilihan = {
        "1": ("Peminjaman aktif", laporan_peminjaman_aktif),
        "2": ("Jumlah peminjaman per anggota", laporan_per_anggota),
        "3": ("Buku paling sering dipinjam", laporan_buku_populer),
        "4": ("Jumlah buku per kategori", laporan_per_kategori),
        "5": ("Peminjaman melewati batas hari", laporan_terlambat),
    }
    while True:
        judul("LAPORAN")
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
                print(f"  ! Kesalahan database: {err}")
        else:
            print("  ! Pilihan tidak valid.")
