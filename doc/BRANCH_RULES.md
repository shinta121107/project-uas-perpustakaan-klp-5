# Aturan Branch dan Kolaborasi

Aturan ini berlaku untuk seluruh anggota kelompok agar riwayat commit rapi dan tiap kontribusi terlihat jelas.

## 1. Struktur branch

| Branch | Fungsi |
|---|---|
| `main` | Tempat menggabungkan pekerjaan & Hasil akhir yang stabil dan siap dinilai. |
| `feature/database` | Anggota 1 |
| `feature/buku` | Anggota 2 |
| `feature/anggota-peminjaman` | Anggota 3 |

Satu anggota, satu branch. Jika butuh branch tambahan, gunakan pola `feature/<topik-singkat>` atau `fix/<topik-singkat>`.

## 2. Pembagian file

| Anggota | File yang dikerjakan |
|---|---|
| Anggota 1 | `sql/schema.sql`, `sql/data.sql`, `sql/queries.sql`, `database.py`, `util.py`, `laporan.py`, `README.md`, `docs/` |
| Anggota 2 | `buku.py`, `main.py` |
| Anggota 3 | `anggota.py`, `peminjaman.py`, |

Jika perlu mengubah file milik anggota lain, kabari dulu atau buat Pull Request terpisah agar tidak terjadi konflik.

## 3. Alur kerja

```
git checkout feature/<branch-kamu>
git pull origin main                 # ambil perubahan terbaru
# ... kerja, lalu:
git add .
git commit -m "feat: deskripsi singkat"
git push origin feature/<branch-kamu>
# buka Pull Request ke main di GitHub
```

## 4. Pull Request

1. Buat Pull Request dari branch kamu ke `main`.
2. Judul PR mengikuti format commit, misalnya `feat: CRUD buku dan kategori`.
3. Minta minimal **satu anggota lain** untuk meninjau.
4. Setelah disetujui dan tidak ada konflik, gabungkan (merge).
5. Jangan menghapus riwayat commit (hindari `git push --force` ke `main`).