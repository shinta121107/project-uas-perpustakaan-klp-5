# Flowchart Perpustakaan

Diagram di bawah memakai Mermaid sehingga tampil otomatis di GitHub.

## 1. Alur utama

```mermaid
flowchart TD
    A(["Mulai: python main.py"]) --> B{"Koneksi MySQL berhasil?"}
    B -->|"Tidak"| C["Tampilkan pesan error"]
    C --> Z(["Selesai"])
    B -->|"Ya"| D["Menu Utama"]
    D -->|"1"| E["Kelola Buku"]
    D -->|"2"| F["Kelola Anggota"]
    D -->|"3"| G["Peminjaman dan Pengembalian"]
    D -->|"4"| H["Laporan"]
    D -->|"Tidak valid"| I["Pesan error"]
    E --> D
    F --> D
    G --> D
    H --> D
    I --> D
    D -->|"0"| Z
```

## 2. Pinjam buku

```mermaid
flowchart TD
    A(["Pilih menu Pinjam"]) --> B["Input ID anggota"]
    B --> C{"Anggota ada?"}
    C -->|"Tidak"| X["Tolak: anggota tidak ditemukan"]
    C -->|"Ya"| D{"Pinjaman aktif sudah 3 atau lebih?"}
    D -->|"Ya"| X2["Tolak: batas pinjam"]
    D -->|"Tidak"| E["Input ID buku"]
    E --> F{"Buku ada?"}
    F -->|"Tidak"| X3["Tolak: buku tidak ditemukan"]
    F -->|"Ya"| G{"Stok lebih dari 0?"}
    G -->|"Tidak"| X4["Tolak: stok habis"]
    G -->|"Ya"| H{"Masih meminjam buku yang sama?"}
    H -->|"Ya"| X5["Tolak: duplikat"]
    H -->|"Tidak"| I["Transaksi: INSERT peminjaman dan stok dikurangi 1"]
    I --> J(["Berhasil, kembali ke menu"])
    X --> K(["Kembali ke menu"])
    X2 --> K
    X3 --> K
    X4 --> K
    X5 --> K
```

## 3. Kembalikan buku

```mermaid
flowchart TD
    A(["Pilih menu Kembalikan"]) --> B["Tampilkan peminjaman aktif"]
    B --> C{"Ada data?"}
    C -->|"Tidak"| K(["Kembali ke menu"])
    C -->|"Ya"| D["Input ID peminjaman"]
    D --> E{"ID ada?"}
    E -->|"Tidak"| X["Tolak: data tidak ditemukan"]
    E -->|"Ya"| F{"Sudah dikembalikan?"}
    F -->|"Ya"| X2["Tolak: sudah dikembalikan"]
    F -->|"Tidak"| G["Transaksi: status dikembalikan, tgl_kembali hari ini, stok ditambah 1"]
    G --> H(["Berhasil, kembali ke menu"])
    X --> K
    X2 --> K
```

## 4. Hapus buku (contoh alur CRUD dengan validasi)

```mermaid
flowchart TD
    A(["Pilih Hapus Buku"]) --> B["Input ID buku"]
    B --> C{"Buku ada?"}
    C -->|"Tidak"| X["Tolak: tidak ditemukan"]
    C -->|"Ya"| D{"Punya riwayat peminjaman?"}
    D -->|"Ya"| X2["Tolak: tidak bisa dihapus"]
    D -->|"Tidak"| E{"Konfirmasi y/n"}
    E -->|"n"| X3["Dibatalkan"]
    E -->|"y"| F["DELETE FROM buku WHERE id_buku = %s"]
    F --> G(["Berhasil"])
```
