
import json
from pathlib import Path

import pandas as pd
from catboost import CatBoostClassifier


# ==========================================
# 1. MENENTUKAN LOKASI MODEL DAN METADATA
# ==========================================

FOLDER_PROYEK = Path(__file__).resolve().parents[1]
FOLDER_MODEL = FOLDER_PROYEK / "model"

PATH_MODEL = FOLDER_MODEL / "shipguard_catboost.cbm"
PATH_METADATA = FOLDER_MODEL / "shipguard_metadata.json"


# ==========================================
# 2. MEMUAT MODEL DAN METADATA
# ==========================================

model_shipguard = CatBoostClassifier()
model_shipguard.load_model(str(PATH_MODEL))

with open(PATH_METADATA, "r") as file:
    metadata_shipguard = json.load(file)

fitur_shipguard = metadata_shipguard["fitur"]
fitur_kat_shipguard = metadata_shipguard["fitur_kategorikal"]
threshold_shipguard = float(metadata_shipguard["threshold"])


# ==========================================
# 3. MENENTUKAN KATEGORI RISIKO
# ==========================================

def kategori_risiko(probabilitas):

    if probabilitas < 0.30:
        return "Rendah"

    elif probabilitas < 0.60:
        return "Sedang"

    else:
        return "Tinggi"


# ==========================================
# 4. MENENTUKAN REKOMENDASI
# ==========================================

def rekomendasi_risiko(kategori):

    if kategori == "Rendah":
        return (
            "Pesanan memiliki risiko keterlambatan rendah. "
            "Lanjutkan proses pengiriman dan lakukan pemantauan rutin."
        )

    elif kategori == "Sedang":
        return (
            "Pesanan perlu diperhatikan. "
            "Lakukan pemantauan lebih lanjut terhadap proses pengiriman."
        )

    else:
        return (
            "Pesanan memiliki risiko keterlambatan tinggi. "
            "Prioritaskan pemeriksaan dan koordinasi dengan pihak terkait."
        )


# ==========================================
# 5. FUNGSI UTAMA PREDIKSI SHIPGUARD
# ==========================================

def prediksi_shipguard(data_pesanan):

    # Memeriksa kelengkapan fitur
    fitur_hilang = [
        kolom for kolom in fitur_shipguard
        if kolom not in data_pesanan
    ]

    if fitur_hilang:
        raise ValueError(
            f"Fitur berikut belum tersedia: {fitur_hilang}"
        )

    # Membentuk DataFrame sesuai urutan fitur model
    data_input = pd.DataFrame(
        [[data_pesanan[kolom] for kolom in fitur_shipguard]],
        columns=fitur_shipguard
    )

    # Mengubah tipe data kategorikal menjadi string
    for kolom in fitur_kat_shipguard:
        if pd.isna(data_input.loc[0, kolom]):
            raise ValueError(
                f"Fitur kategorikal '{kolom}' tidak boleh kosong."
            )

        data_input[kolom] = data_input[kolom].astype(str)

    # Memastikan fitur numerik berupa angka
    fitur_num = [
        kolom for kolom in fitur_shipguard
        if kolom not in fitur_kat_shipguard
    ]

    for kolom in fitur_num:
        data_input[kolom] = pd.to_numeric(
            data_input[kolom],
            errors="raise"
        )

    if data_input[fitur_num].isna().any().any():
        raise ValueError(
            "Fitur numerik tidak boleh berisi nilai kosong."
        )

    # Menghitung probabilitas keterlambatan
    probabilitas = float(
        model_shipguard.predict_proba(data_input)[0, 1]
    )

    # Menentukan kelas berdasarkan threshold
    prediksi = int(
        probabilitas >= threshold_shipguard
    )

    # Menentukan status prediksi
    if prediksi == 1:
        status = "Terdeteksi Berisiko Terlambat"
    else:
        status = "Tidak Terdeteksi Berisiko Terlambat"

    # Menentukan kategori dan rekomendasi
    kategori = kategori_risiko(probabilitas)
    rekomendasi = rekomendasi_risiko(kategori)

    # Mengembalikan hasil prediksi
    hasil = {
        "probabilitas": probabilitas,
        "prediksi": prediksi,
        "status": status,
        "kategori_risiko": kategori,
        "rekomendasi": rekomendasi
    }

    return hasil
