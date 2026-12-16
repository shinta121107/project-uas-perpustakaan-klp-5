def garis(panjang=60):
    print("=" * panjang)


def judul(teks):
    print()
    garis()
    print(f" {teks}")
    garis()


def input_teks(pesan, default=None, wajib=True):
    while True:
        nilai = input(pesan).strip()
        if nilai != "":
            return nilai
        if default is not None:
            return default
        if not wajib:
            return None
        print("  ! Input tidak boleh kosong.")


def input_angka(pesan, minimum=0, maksimum=None, default=None, wajib=True):
    while True:
        nilai = input(pesan).strip()
        if nilai == "":
            if default is not None:
                return default
            if not wajib:
                return None
            print("  ! Input tidak boleh kosong.")
            continue
        if not nilai.isdigit():
            print("  ! Masukkan angka bulat (tanpa huruf atau tanda minus).")
            continue
        angka = int(nilai)
        if angka < minimum:
            print(f"  ! Nilai minimal {minimum}.")
        elif maksimum is not None and angka > maksimum:
            print(f"  ! Nilai maksimal {maksimum}.")
        else:
            return angka


def konfirmasi(pesan):
    while True:
        jawab = input(f"{pesan} (y/n): ").strip().lower()
        if jawab == "y":
            return True
        if jawab == "n":
            return False
        print("  ! Jawab dengan y atau n.")


def _teks(nilai):
    return "-" if nilai is None else str(nilai)


def tampil_tabel(data, kolom):
    if not data:
        print("  (Tidak ada data)")
        return

    lebar = {}
    for kunci, header in kolom:
        terpanjang = max(len(_teks(baris[kunci])) for baris in data)
        lebar[kunci] = max(len(header), terpanjang)

    header_baris = " | ".join(header.ljust(lebar[kunci]) for kunci, header in kolom)
    pemisah = "-+-".join("-" * lebar[kunci] for kunci, _ in kolom)
    print(header_baris)
    print(pemisah)
    for baris in data:
        print(" | ".join(_teks(baris[kunci]).ljust(lebar[kunci]) for kunci, _ in kolom))
    print(f"({len(data)} baris)")
