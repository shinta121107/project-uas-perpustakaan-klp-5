USE perpustakaan;

INSERT INTO kategori (nama_kategori) VALUES
('Novel'),
('Sejarah'),
('Pengembangan Diri'),
('Sains'),
('Teknologi'),
('Biografi'),
('Filsafat'),
('Pendidikan'),
('Agama'),
('Komik');

INSERT INTO buku (judul, penulis, tahun_terbit, stok, id_kategori) VALUES
('Laskar Pelangi',             'Andrea Hirata',          2005, 5, 1),
('Bumi Manusia',               'Pramoedya Ananta Toer',  1980, 4, 1),
('Negeri 5 Menara',            'A. Fuadi',               2009, 3, 1),
('Laut Bercerita',             'Leila S. Chudori',       2017, 4, 1),
('Sejarah Indonesia Modern',   'M.C. Ricklefs',          1981, 2, 2),
('Atomic Habits',              'James Clear',            2018, 6, 3),
('Filosofi Teras',             'Henry Manampiring',      2018, 5, 7),
('Sapiens',                    'Yuval Noah Harari',      2011, 3, 4),
('Clean Code',                 'Robert C. Martin',       2008, 2, 5),
('Python Crash Course',        'Eric Matthes',           2015, 4, 5),
('Habibie & Ainun',            'B.J. Habibie',           2010, 3, 6),
('Totto-chan',                 'Tetsuko Kuroyanagi',     1981, 4, 8);

INSERT INTO anggota (nama, email, no_telp, tanggal_daftar) VALUES
('Putu Ayu Lestari',    'putu.ayu@email.com',     '081234560001', '2026-01-10'),
('Made Dwi Putra',      'made.dwi@email.com',     '081234560002', '2026-01-15'),
('Kadek Rina Sari',     'kadek.rina@email.com',   '081234560003', '2026-02-03'),
('Komang Yoga Pratama', 'komang.yoga@email.com',  '081234560004', '2026-02-20'),
('Ni Luh Sinta',        'luh.sinta@email.com',    '081234560005', '2026-03-05'),
('I Wayan Bagus',       'wayan.bagus@email.com',  '081234560006', '2026-03-18'),
('Gede Arya Wiguna',    'gede.arya@email.com',    '081234560007', '2026-04-02'),
('Ayu Mega Dewi',       'ayu.mega@email.com',     '081234560008', '2026-04-25'),
('Nyoman Aditya',       'nyoman.aditya@email.com','081234560009', '2026-05-11'),
('Dewi Kartika',        'dewi.kartika@email.com', '081234560010', '2026-06-01');

INSERT INTO peminjaman (id_anggota, id_buku, tgl_pinjam, tgl_kembali, status) VALUES
(1, 1,  '2026-11-03', '2026-11-10', 'dikembalikan'),
(2, 6,  '2026-11-05', '2026-11-12', 'dikembalikan'),
(1, 9,  '2026-11-10', '2026-11-17', 'dikembalikan'),
(3, 2,  '2026-11-12', '2026-11-20', 'dikembalikan'),
(4, 7,  '2026-11-15', '2026-11-22', 'dikembalikan'),
(2, 10, '2026-11-18', '2026-11-25', 'dikembalikan'),
(5, 3,  '2026-11-20', NULL,         'dipinjam'),
(1, 8,  '2026-11-24', NULL,         'dipinjam'),
(6, 4,  '2026-11-26', NULL,         'dipinjam'),
(3, 6,  '2026-11-28', NULL,         'dipinjam'),
(7, 11, '2026-12-01', NULL,         'dipinjam'),
(2, 12, '2026-12-02', NULL,         'dipinjam');