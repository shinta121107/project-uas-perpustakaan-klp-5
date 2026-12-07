USE perpustakaan;

SELECT p.id_pinjam, a.nama AS peminjam, b.judul, p.tgl_pinjam
FROM peminjaman p
JOIN anggota a ON p.id_anggota = a.id_anggota
JOIN buku b    ON p.id_buku    = b.id_buku
WHERE p.status = 'dipinjam'
ORDER BY p.tgl_pinjam;

SELECT b.id_buku, b.judul, b.penulis, k.nama_kategori, b.stok
FROM buku b
JOIN kategori k ON b.id_kategori = k.id_kategori
ORDER BY k.nama_kategori, b.judul;

SELECT a.nama, COUNT(p.id_pinjam) AS total_pinjam
FROM anggota a
LEFT JOIN peminjaman p ON a.id_anggota = p.id_anggota
GROUP BY a.id_anggota, a.nama
ORDER BY total_pinjam DESC, a.nama;

SELECT b.judul, COUNT(p.id_pinjam) AS jumlah_dipinjam
FROM buku b
JOIN peminjaman p ON b.id_buku = p.id_buku
GROUP BY b.id_buku, b.judul
ORDER BY jumlah_dipinjam DESC, b.judul
LIMIT 5;

SELECT k.nama_kategori,
       COUNT(b.id_buku)       AS jumlah_judul,
       COALESCE(SUM(b.stok),0) AS total_stok
FROM kategori k
LEFT JOIN buku b ON k.id_kategori = b.id_kategori
GROUP BY k.id_kategori, k.nama_kategori
ORDER BY jumlah_judul DESC;

SELECT a.nama, b.judul, p.tgl_pinjam,
       DATEDIFF(CURDATE(), p.tgl_pinjam) AS lama_hari
FROM peminjaman p
JOIN anggota a ON p.id_anggota = a.id_anggota
JOIN buku b    ON p.id_buku    = b.id_buku
WHERE p.status = 'dipinjam'
  AND DATEDIFF(CURDATE(), p.tgl_pinjam) > 7
ORDER BY lama_hari DESC;
