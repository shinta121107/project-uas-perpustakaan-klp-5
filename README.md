# Perpustakaan (TUI)

Aplikasi manajemen perpustakaan berbasis terminal (TUI), dibuat dengan **python** dan **MySQL**. Proyek UAS kelompok mata kuliah Dasar-Dasar Pemrograman dan Konsep Basis Data.

## Deskripsi dan studi kasus

Perpustakaan kecil masih mencatat buku, anggota, dan peminjaman secara manual. Akibatnya stok buku sering tidak cocok, riwayat peminjaman sulit dilacak, dan petugas tidak tahu siapa yang terlambat mengembalikan buku.

Aplikasi ini membantu petugas perpustakaan untuk:
- mengelola data buku, kategori, dan anggota,
- mencatat peminjaman dan pengambilan (stok berubah otomatis).
- melihat laporan: peminjaman aktif, buku terpopuler, keterlambatan, dan rekap per kategori.

## Fitur
- Menu utama berulang dengan opsi keluar
- **Kelola Buku**: lihat, cari, tambah, ubah, hapus, serta kelola kategori
- **Kelola Anggota**: lihat, cari, tambah, ubah, hapus (validasi email format dan unik)
- **Peminjaman & Pengembalian**: stok otomatis berkurang/bertambah, batas 3 buku aktif per anggota
- **Laporan** (JOIN dan GROUP BY): peminjaman aktif, jumlah peminjaman per anggota, buku paling sering dipinjam, buku per kategori, peminjaman lebih dari 7 hari
- Validasi input di semua fitur dan seluruh query memakai **parameterized query** (`%s`)

### Tangkapan layar
| Menu utama | Kelola buku |
|---|---|
| ![Menu utama](docs/screenshots/menu-utama.png) | ![Kelola buku](docs/screenshots/kelola-buku.png) |

| Pinjam buku | Laporan |
|---|---|
| ![Pinjam buku](docs/screenshots/pinjam-buku.png) | ![Laporan](docs/screenshots/laporan.png) |

## Struktur basis data

Database `perpustakaan` terdiri dari 4 tabel:
| Tabel | Fungsi | Kolom utama |
|---|---|---|
| `kategori` | Kategori buku | `id_kategori` (PK), `nama_kategori` (UNIQUE) |
| `buku` | Data buku | `id_buku` (PK), `judul`, `penulis`, `tahun_terbit`, `stok`, `id_kategori` (FK) |
| `anggota` | Data anggota | `id_anggota` (PK), `nama`, `email` (UNIQUE), `no_telp`, `tanggal_daftar` |
| `peminjaman` | Transaksi pinjam/kembali | `id_pinjam` (PK), `id_anggota` (FK), `id_buku` (FK), `tgl_pinjam`, `tgl_kembali`, `status` |

**Relasi**
- `kategori` 1 — N `buku`
- `anggota` 1 — N `peminjaman`
- `buku` 1 — N `peminjaman`

(`anggota` dan `buku` berelasi many-to-many, dihubungkan oleh tabel `peminjaman`.)

```mermaid
erDiagram
    kategori ||--o{ buku : "memiliki"
    anggota ||--o{ peminjaman : "melakukan"
    buku ||--o{ peminjaman : "dipinjam dalam"

    kategori {
        int id_kategori PK
        varchar nama_kategori UK
    }
    buku {
        int id_buku PK
        varchar judul
        varchar penulis
        year tahun_terbit
        int stok
        int id_kategori FK
    }
    anggota {
        int id_anggota PK
        varchar nama
        varchar email UK
        varchar no_telp
        date tanggal_daftar
    }
    peminjaman {
        int id_pinjam PK
        int id_anggota FK
        int id_buku FK
        date tgl_pinjam
        date tgl_kembali
        enum status
    }
```

Script lengkap ada di folder `sql/`: `schema.sql` (DDL), `data.sql` (data sampel), `queries.sql` (query bermakna).

## Tim

| Nama | Peran | Branch |
|---|---|---|
| (Shinta) | Database, laporan, koneksi | `feature/database` |
| (Riana) | CRUD buku dan kategori, menu utama | `feature/buku` |
| (DIvi) | CRUD anggota, peminjaman, dokumentasi | `feature/anggota-peminjaman` |

## Teknologi

Python 3.10+ · MySQL 8.0.16+ · [mysql-connector-python](https://pypi.org/project/mysql-connector-python/)

## Cara menjalankan

1. **Clone repo**

   ```
   git clone https://github.com/<username>/<nama-repo>.git
   cd <nama-repo>
   ```

2. **Buat dan aktifkan virtual environment**

   ```
   python -m venv venv
   venv\Scripts\activate          # Windows
   source venv/bin/activate       # Linux / Mac
   ```

3. **Install dependensi**

   ```
   pip install -r requirements.txt
   ```

4. **Siapkan database** (pastikan MySQL sudah berjalan)

   ```
   mysql -u root -p < sql/schema.sql
   mysql -u root -p < sql/data.sql
   ```

5. **Siapkan konfigurasi**: salin `config.example.py` menjadi `config.py`, lalu isi password MySQL kamu

   ```
   copy config.example.py config.py     # Windows
   cp config.example.py config.py       # Linux / Mac
   ```

   ```python
   DB_CONFIG = {
       "host": "localhost",
       "user": "root",
       "password": "<password-mysql-kamu>",
       "database": "perpustakaan",
   }
   ```

6. **Jalankan**

   ```
   python main.py
   ```

Untuk mencoba query laporan secara langsung: `mysql -u root -p perpustakaan < sql/queries.sql`

Untuk mencoba query laporan secara langsung: `mysql -u root -p perpustakaan < sql/queries.sql`

## Struktur proyek

```
perpustakaan-tui/
├── main.py               entry point dan menu utama
├── database.py           koneksi MySQL dan fungsi query (parameterized, transaksi)
├── util.py               helper input, validasi, dan tampilan tabel
├── buku.py               CRUD buku dan kategori
├── anggota.py            CRUD anggota
├── peminjaman.py         pinjam dan kembalikan buku
├── laporan.py            laporan JOIN dan GROUP BY
├── config.example.py     contoh konfigurasi (salin jadi config.py)
├── requirements.txt      daftar library
├── sql/                  schema.sql, data.sql, queries.sql
└── docs/                 alur aplikasi, flowchart, aturan branch, screenshots/
```

**Arsitektur:** `main.py → menu modul (buku/anggota/peminjaman/laporan) → database.py → MySQL`. Modul fitur tidak membuka koneksi sendiri, semua akses data lewat `database.py`.

## Berkontribusi

Setiap anggota bekerja di branch masing-masing dan menggabungkan lewat **Pull Request**. Dilarang push langsung ke `main`. Aturan lengkap (penamaan branch, pembagian file, format commit) ada di [`docs/BRANCH_RULES.md`](docs/BRANCH_RULES.md).

Ringkasnya:

```
git checkout feature/<branch-kamu>
git pull origin main                 # ambil perubahan terbaru
# ... kerja, lalu:
git add .
git commit -m "feat: deskripsi singkat"
git push origin feature/<branch-kamu>
# buka Pull Request di GitHub
```

Jangan pernah meng-commit file `config.py`.

## Dokumentasi

- [Alur aplikasi](docs/ALUR_APLIKASI.md)
- [Flowchart](docs/FLOWCHART.md)
- [Aturan branch](docs/BRANCH_RULES.md)
- Skema database: `sql/schema.sql`
