DROP DATABASE IF EXISTS perpustakaa;
CREATE DATABASES perpustakaan CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE perpustakaan;

CREATE TABLE kategori (
    id_kategori  INT AUTO_INCREMENT PRIMARY KEY,
    nama_kategori  VARCHAR(50) NOT NULL UNIQUE
) ENGINE=InnoDB;

CREATE TABLE buku (
    id_buku  INT AUTO_INCREMENT PRIMARY KEY,
    judul  VARCHAR(150) NOT NULL,
    penulis  VARCHAR(100) NOT NULL,
    tahun_terbit  YEAR,
    stok  INT NOT NULL DEFAULT 1,
    id_kategori  INT NOT NULL,
    CONSTRAINT chk_stok CHECK (stok >= 0),
    CONSTRAINT fk_buku_kategori
        FOREIGN KEY (id_kategori) REFERENCES kategori(id_kategori)
) ENGINE=InnoDB;

CREATE TABLE anggota (
    id_anggota  INT AUTO_INCREMENT PRIMARY KEY,
    nama  VARCHAR(100) NOT NULL,
    email  VARCHAR(100) NOT NULL UNIQUE,
    no_telp  VARCHAR(20),
    tanggal_daftar  DATE NOT NULL
) ENGINE=InnoDB;

CREATE TABLE peminjaman (
    id_pinjam INT AUTO_INCREMENT PRIMARY KEY,
    id_anggota INT NOT NULL,
    id_buku INT NOT NULL,
    tgl_pinjam DATE NOT NULL,
    tgl_kembali DATE,
    status ENUM('dipinjam','dikembalikan') NOT NULL DEFAULT 'dipinjam',
    CONSTRAINT fk_pinjam_anggota
        FOREIGN KEY (id_anggota) FREFERENCES anggota(id_anggota),
    CONSTRAINT fk_pinjam_buku
        FOREIGN KEY (id_buku) REFERENCES buku(id_buku)
) ENGINE=InnoDB;
