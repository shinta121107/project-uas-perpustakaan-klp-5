import mysql.connector

from config import DB_CONFIG


def buat_koneksi():
    return mysql.connector.connect(**DB_CONFIG)


def ambil_semua(sql, params=()):
    conn = buat_koneksi()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(sql, params)   
        return cursor.fetchall()
    finally:
        conn.close()


def ambil_satu(sql, params=()):
    hasil = ambil_semua(sql, params)
    if hasil:
        return hasil[0]
    return None


def jalankan(sql, params=()):
    return jalankan_transaksi([(sql, params)])


def jalankan_transaksi(daftar_perintah):
    conn = buat_koneksi()
    try:
        cursor = conn.cursor()
        for sql, params in daftar_perintah:
            cursor.execute(sql, params)
        conn.commit()
        return cursor.rowcount
    except mysql.connector.Error:
        conn.rollback()
        raise
    finally:
        conn.close()
