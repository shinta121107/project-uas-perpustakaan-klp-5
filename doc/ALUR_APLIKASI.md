# Alur Aplikasi Perpustakaan

Dokumen ini menjelaskan cara kerja aplikasi dari menu utama sampai penyimpanan data. Flowchart visualnya ada di [`FLOWCHART.md`](FLOWCHART.md).

## 1. Gambaran umum

Aplikasi manajemen perpustakaan berbasis terminal (TUI). Petugas mengelola buku dan anggota, mencatat peminjaman dan pengembalian, lalu melihat laporan.

**Lapisan aplikasi** (setiap lapisan hanya memanggil lapisan di bawahnya):

```
main.py            menu utama
  ↓
buku.py / anggota.py / peminjaman.py / laporan.py     menu dan logika fitur
  ↓
util.py            input, validasi, tampilan tabel
database.py        koneksi dan eksekusi query (parameterized)
  ↓
MySQL              database perpustakaan
```

Pengaturan koneksi dibaca dari `config.py` (tidak di-commit).

## 2. Menu utama

```
1. Kelola Buku
2. Kelola Anggota
3. Peminjaman & Pengembalian
4. Laporan
0. Keluar
```

Setiap submenu berulang (`while True`) dan memiliki opsi `0. Kembali`. Pilihan yang tidak valid menampilkan pesan error lalu menu ditampilkan lagi.

Saat dijalankan, `main.py` mengecek koneksi MySQL lebih dulu. Jika gagal, aplikasi menampilkan pesan dan berhenti.

## 3. Alur Kelola Buku

| Menu | Alur |
|---|---|
| Lihat semua | Tampilkan tabel buku (JOIN dengan kategori) |
| Cari | Input kata kunci, cari di judul atau penulis (`LIKE`) |
| Tambah | Pilih kategori (harus ada) → isi judul, penulis, tahun (opsional, 1901–2155), stok (≥ 0) → INSERT |
| Ubah | Pilih ID buku (harus ada) → isi nilai baru, Enter = pakai nilai lama → UPDATE |
| Hapus | Pilih ID buku → ditolak jika punya riwayat peminjaman → konfirmasi y/n → DELETE |
| Lihat / tambah kategori | Nama kategori tidak boleh kembar |

## 4. Alur Kelola Anggota

| Menu | Alur |
|---|---|
| Lihat semua / Cari | Tampilkan tabel, cari di nama atau email |
| Tambah | Isi nama → isi email (format valid dan belum terdaftar, jika tidak ulangi) → no. telp opsional → INSERT dengan `tanggal_daftar` = hari ini |
| Ubah | Pilih ID anggota → nilai baru → email tidak boleh dipakai anggota lain → UPDATE |
| Hapus | Pilih ID → ditolak jika punya riwayat peminjaman → konfirmasi y/n → DELETE |

## 5. Alur peminjaman

1. **Pilih anggota.** ID tidak ada → ditolak.
2. **Cek batas pinjam.** Anggota yang masih meminjam 3 buku atau lebih → ditolak.
3. **Pilih buku.** ID tidak ada → ditolak. Stok 0 → ditolak.
4. **Cek duplikat.** Anggota masih meminjam buku yang sama → ditolak.
5. **Simpan** (satu kesatuan, lihat bagian 7): catat peminjaman dan kurangi stok.

## 6. Alur pengembalian

1. Tampilkan daftar peminjaman aktif (kosong → selesai).
2. Pilih ID peminjaman. Tidak ada atau sudah dikembalikan → ditolak.
3. **Simpan** (satu kesatuan): ubah `status` menjadi `dikembalikan`, isi `tgl_kembali` = hari ini, tambah stok buku.

## 7. Penyimpanan transaksi

Pinjam dan kembali menjalankan **dua perintah SQL sekaligus** lewat `jalankan_transaksi()` di `database.py`:

| Proses | Perintah 1 | Perintah 2 |
|---|---|---|
| Pinjam | `INSERT INTO peminjaman ...` | `UPDATE buku SET stok = stok - 1` |
| Kembali | `UPDATE peminjaman SET status, tgl_kembali` | `UPDATE buku SET stok = stok + 1` |

Jika salah satu gagal, dilakukan `rollback` sehingga data peminjaman dan stok tidak pernah tidak sinkron.

## 8. Laporan

| Laporan | Teknik SQL |
|---|---|
| Peminjaman aktif | JOIN `peminjaman`, `anggota`, `buku` |
| Jumlah peminjaman per anggota | `LEFT JOIN` + `COUNT` + `GROUP BY` |
| Buku paling sering dipinjam | JOIN + `COUNT` + `GROUP BY` + `LIMIT` |
| Jumlah buku per kategori | `LEFT JOIN` + `COUNT`, `SUM` + `GROUP BY` |
| Dipinjam lebih dari 7 hari | JOIN + `DATEDIFF(CURDATE(), tgl_pinjam)` |

## 9. Aturan validasi

| Aturan | Lokasi |
|---|---|
| Angka harus bilangan bulat dan dalam rentang | `util.input_angka()` |
| Teks wajib tidak boleh kosong | `util.input_teks()` |
| Konfirmasi hanya menerima y atau n | `util.konfirmasi()` |
| Email harus berformat valid dan unik | `anggota.py` |
| Stok tidak boleh negatif | `util.py`, dan `CHECK (stok >= 0)` di database |
| Semua query memakai `%s` (parameterized) | seluruh modul lewat `database.py` |

## 10. Penanganan kondisi khusus

| Situasi | Perilaku |
|---|---|
| MySQL tidak bisa dihubungi saat start | Pesan error, aplikasi berhenti |
| Pilihan menu tidak valid | Pesan error, menu ditampilkan ulang |
| ID buku/anggota/peminjaman tidak ditemukan | Ditolak dengan pesan |
| Stok buku habis | Peminjaman ditolak |
| Anggota sudah meminjam 3 buku | Peminjaman ditolak |
| Anggota meminjam buku yang sama dua kali | Ditolak |
| Hapus buku/anggota yang punya riwayat | Ditolak |
| Email kembar atau format salah | Minta input ulang |
| Gagal menyimpan ke database | Rollback dan tampilkan pesan error |
