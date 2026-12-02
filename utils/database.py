
import sqlite3
import json
from pathlib import Path
from datetime import datetime


# ==========================================
# 1. MENENTUKAN LOKASI DATABASE
# ==========================================

FOLDER_PROYEK = Path(__file__).resolve().parents[1]
FOLDER_DATABASE = FOLDER_PROYEK / "database"

FOLDER_DATABASE.mkdir(parents=True, exist_ok=True)

PATH_DATABASE = FOLDER_DATABASE / "shipguard.db"


# ==========================================
# 2. MEMBUAT KONEKSI DATABASE
# ==========================================

def koneksi_database():

    koneksi = sqlite3.connect(PATH_DATABASE)

    koneksi.row_factory = sqlite3.Row

    return koneksi


# ==========================================
# 3. MEMBUAT TABEL PREDIKSI
# ==========================================

def inisialisasi_database():

    koneksi = koneksi_database()

    cursor = koneksi.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS prediction_history (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            order_id TEXT NOT NULL UNIQUE,

            customer_id TEXT,
            seller_id TEXT,

            data_pesanan TEXT NOT NULL,

            probabilitas REAL NOT NULL,
            prediksi INTEGER NOT NULL,

            status TEXT NOT NULL,
            kategori_risiko TEXT NOT NULL,
            rekomendasi TEXT NOT NULL,

            waktu_prediksi TEXT NOT NULL
        )
    """)

    koneksi.commit()
    koneksi.close()


# ==========================================
# 4. MENYIMPAN HASIL PREDIKSI
# ==========================================

def simpan_prediksi(
    order_id,
    data_pesanan,
    hasil,
    customer_id=None,
    seller_id=None
):

    if not str(order_id).strip():
        raise ValueError("Order ID tidak boleh kosong.")

    koneksi = koneksi_database()

    cursor = koneksi.cursor()

    waktu_sekarang = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    data_json = json.dumps(
        data_pesanan,
        ensure_ascii=False,
        default=str
    )

    try:

        cursor.execute("""
            INSERT INTO prediction_history (

                order_id,
                customer_id,
                seller_id,
                data_pesanan,
                probabilitas,
                prediksi,
                status,
                kategori_risiko,
                rekomendasi,
                waktu_prediksi

            )

            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (

            str(order_id).strip(),
            customer_id,
            seller_id,
            data_json,
            float(hasil["probabilitas"]),
            int(hasil["prediksi"]),
            hasil["status"],
            hasil["kategori_risiko"],
            hasil["rekomendasi"],
            waktu_sekarang

        ))

        koneksi.commit()

        return True

    except sqlite3.IntegrityError:

        raise ValueError(
            f"Order ID {order_id} sudah pernah disimpan."
        )

    finally:

        koneksi.close()


# ==========================================
# 5. MENGAMBIL SELURUH RIWAYAT PREDIKSI
# ==========================================

def ambil_semua_prediksi():

    koneksi = koneksi_database()

    cursor = koneksi.cursor()

    cursor.execute("""
        SELECT *
        FROM prediction_history
        ORDER BY waktu_prediksi DESC
    """)

    hasil = cursor.fetchall()

    koneksi.close()

    return [dict(baris) for baris in hasil]


# ==========================================
# 6. MENGAMBIL PREDIKSI BERDASARKAN ORDER ID
# ==========================================

def ambil_prediksi_order(order_id):

    koneksi = koneksi_database()

    cursor = koneksi.cursor()

    cursor.execute("""
        SELECT *
        FROM prediction_history
        WHERE order_id = ?
    """, (str(order_id).strip(),))

    hasil = cursor.fetchone()

    koneksi.close()

    if hasil is None:
        return None

    return dict(hasil)


# ==========================================
# 7. MENGHITUNG RINGKASAN PREDIKSI
# ==========================================

def ringkasan_prediksi():

    koneksi = koneksi_database()

    cursor = koneksi.cursor()

    cursor.execute("""
        SELECT
            COUNT(*) AS total_pesanan,

            SUM(
                CASE WHEN prediksi = 1
                THEN 1 ELSE 0 END
            ) AS total_berisiko,

            SUM(
                CASE WHEN prediksi = 0
                THEN 1 ELSE 0 END
            ) AS total_tidak_berisiko,

            SUM(
                CASE WHEN kategori_risiko = 'Rendah'
                THEN 1 ELSE 0 END
            ) AS risiko_rendah,

            SUM(
                CASE WHEN kategori_risiko = 'Sedang'
                THEN 1 ELSE 0 END
            ) AS risiko_sedang,

            SUM(
                CASE WHEN kategori_risiko = 'Tinggi'
                THEN 1 ELSE 0 END
            ) AS risiko_tinggi

        FROM prediction_history
    """)

    hasil = cursor.fetchone()

    koneksi.close()

    return dict(hasil)
