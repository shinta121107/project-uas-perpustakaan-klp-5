import mysql.connector

from database import ambil_semua, ambil_satu, jalankan
from util import judul, input_teks, input_angka, konfirmasi, tampil_tabel

KOLOM_BUKU = [
    ("id_buku", "ID"), ("judul", "Judul"), ("penulis", "Penulis"),
    ("tahun_terbit", "Tahun"), ("stok", "Stok"), ("nama_kategori", "Kategori"),
]


def tampilkan_buku():
    judul("DAFTAR BUKU")
    data = ambil_semua(
        "SELECT b.id_buku, b.judul, b.penulis, b.tahun_terbit, b.stok, k.nama_kategori "
        "FROM buku b JOIN kategori k ON b.id_kategori = k.id_kategori "
        "ORDER BY b.id_buku"
    )
    tampil_tabel(data, KOLOM_BUKU)


def cari_buku():
    judul("CARI BUKU")
    kata = input_teks("Kata kunci (judul/penulis): ")
    pola = f"%{kata}%"
    data = ambil_semua(
        "SELECT b.id_buku, b.judul, b.penulis, b.tahun_terbit, b.stok, k.nama_kategori "
        "FROM buku b JOIN kategori k ON b.id_kategori = k.id_kategori "
        "WHERE b.judul LIKE %s OR b.penulis LIKE %s ORDER BY b.judul",
        (pola, pola),
    )
    tampil_tabel(data, KOLOM_BUKU)


def tampilkan_kategori():
    judul("DAFTAR KATEGORI")
    data = ambil_semua("SELECT id_kategori, nama_kategori FROM kategori ORDER BY id_kategori")
    tampil_tabel(data, [("id_kategori", "ID"), ("nama_kategori", "Nama Kategori")])
    return data


def tambah_buku():
    judul("TAMBAH BUKU")
    tampilkan_kategori()
    id_kategori = input_angka("ID kategori: ", minimum=1)
    if ambil_satu("SELECT id_kategori FROM kategori WHERE id_kategori = %s", (id_kategori,)) is None:
        print("  ! Kategori tidak ditemukan.")
        return

    judul_buku = input_teks("Judul: ")
    penulis = input_teks("Penulis: ")
    tahun = input_angka("Tahun terbit (kosongkan jika tidak tahu): ",
                        minimum=1901, maksimum=2155, wajib=False)
    stok = input_angka("Stok awal: ", minimum=0)

    jalankan(
        "INSERT INTO buku (judul, penulis, tahun_terbit, stok, id_kategori) "
        "VALUES (%s, %s, %s, %s, %s)",
        (judul_buku, penulis, tahun, stok, id_kategori),
    )
    print("  Buku berhasil ditambahkan.")


def tambah_kategori():
    judul("TAMBAH KATEGORI")
    nama = input_teks("Nama kategori: ")
    if ambil_satu("SELECT id_kategori FROM kategori WHERE nama_kategori = %s", (nama,)):
        print("  ! Kategori sudah ada.")
        return
    jalankan("INSERT INTO kategori (nama_kategori) VALUES (%s)", (nama,))
    print("  Kategori berhasil ditambahkan.")


def ubah_buku():
    judul("UBAH BUKU")
    tampilkan_buku()
    id_buku = input_angka("ID buku yang diubah: ", minimum=1)
    lama = ambil_satu("SELECT * FROM buku WHERE id_buku = %s", (id_buku,))
    if lama is None:
        print("  ! Buku tidak ditemukan.")
        return

    print("  (Tekan Enter untuk mempertahankan nilai lama)")
    judul_baru = input_teks(f"Judul [{lama['judul']}]: ", default=lama["judul"])
    penulis_baru = input_teks(f"Penulis [{lama['penulis']}]: ", default=lama["penulis"])
    tahun_baru = input_angka(f"Tahun [{lama['tahun_terbit']}]: ", minimum=1901, maksimum=2155,
                             default=lama["tahun_terbit"], wajib=False)
    stok_baru = input_angka(f"Stok [{lama['stok']}]: ", minimum=0, default=lama["stok"])

    jalankan(
        "UPDATE buku SET judul = %s, penulis = %s, tahun_terbit = %s, stok = %s "
        "WHERE id_buku = %s",
        (judul_baru, penulis_baru, tahun_baru, stok_baru, id_buku),
    )
    print("  Buku berhasil diubah.")


def hapus_buku():
    judul("HAPUS BUKU")
    tampilkan_buku()
    id_buku = input_angka("ID buku yang dihapus: ", minimum=1)
    buku = ambil_satu("SELECT judul FROM buku WHERE id_buku = %s", (id_buku,))
    if buku is None:
        print("  ! Buku tidak ditemukan.")
        return

    pernah = ambil_satu("SELECT COUNT(*) AS n FROM peminjaman WHERE id_buku = %s", (id_buku,))
    if pernah["n"] > 0:
        print(f"  ! Buku '{buku['judul']}' punya {pernah['n']} riwayat peminjaman, tidak bisa dihapus.")
        return

    if konfirmasi(f"Yakin hapus '{buku['judul']}'?"):
        try:
            jalankan("DELETE FROM buku WHERE id_buku = %s", (id_buku,))
            print("  Buku berhasil dihapus.")
        except mysql.connector.Error as err:
            print(f"  ! Gagal menghapus: {err}")
    else:
        print("  Dibatalkan.")


def menu_buku():
    pilihan = {
        "1": ("Lihat semua buku", tampilkan_buku),
        "2": ("Cari buku", cari_buku),
        "3": ("Tambah buku", tambah_buku),
        "4": ("Ubah buku", ubah_buku),
        "5": ("Hapus buku", hapus_buku),
        "6": ("Lihat kategori", tampilkan_kategori),
        "7": ("Tambah kategori", tambah_kategori),
    }
    while True:
        judul("KELOLA BUKU")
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
