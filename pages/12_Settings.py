
import sys
import os
import streamlit as st

sys.path.append("/content/ShipGuard")

from utils.prediction import metadata


# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Settings | ShipGuard",
    page_icon="⚙️",
    layout="wide"
)

st.title("⚙️ Settings")
st.caption(
    "Informasi konfigurasi dan pengaturan aplikasi ShipGuard."
)

st.divider()


# ==========================================
# 2. INFORMASI APLIKASI
# ==========================================

st.subheader("Informasi Aplikasi")

col1, col2 = st.columns(2)

with col1:

    st.text_input(
        "Nama Aplikasi",
        value="ShipGuard",
        disabled=True
    )

    st.text_input(
        "Versi Aplikasi",
        value="1.0.0",
        disabled=True
    )

with col2:

    st.text_input(
        "Jenis Aplikasi",
        value="Prediksi Risiko Keterlambatan",
        disabled=True
    )

    st.text_input(
        "Framework",
        value="Streamlit",
        disabled=True
    )


st.divider()


# ==========================================
# 3. KONFIGURASI MODEL
# ==========================================

st.subheader("Konfigurasi Model")

nama_model = metadata.get(
    "nama_model",
    "CatBoost Optimized"
)

threshold = metadata.get(
    "threshold",
    0.31
)

pr_auc = metadata.get(
    "pr_auc_validation"
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Model",
    str(nama_model)
)

col2.metric(
    "Threshold",
    f"{threshold:.2f}"
)

col3.metric(
    "PR-AUC Validasi",
    f"{pr_auc:.6f}" if pr_auc is not None else "N/A"
)

st.caption(
    "Konfigurasi model ditampilkan sebagai informasi. "
    "Perubahan parameter model dilakukan melalui proses "
    "pelatihan dan evaluasi ulang di notebook."
)


st.divider()


# ==========================================
# 4. KATEGORI RISIKO
# ==========================================

st.subheader("Batas Kategori Risiko")

kategori = metadata.get("kategori_risiko", {})

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Risiko Rendah",
        "< 30%"
    )

with col2:
    st.metric(
        "Risiko Sedang",
        "30% - 59%"
    )

with col3:
    st.metric(
        "Risiko Tinggi",
        "≥ 60%"
    )

st.caption(
    "Kategori risiko merupakan pengelompokan probabilitas "
    "dan berbeda dari threshold klasifikasi model."
)


st.divider()


# ==========================================
# 5. INFORMASI DATABASE
# ==========================================

st.subheader("Informasi Database")

lokasi_database = (
    "/content/ShipGuard/database/shipguard.db"
)

database_tersedia = os.path.exists(
    lokasi_database
)

col1, col2 = st.columns(2)

col1.metric(
    "Status Database",
    "Tersedia" if database_tersedia else "Tidak Tersedia"
)

col2.text_input(
    "Nama Database",
    value="shipguard.db",
    disabled=True
)

st.text_input(
    "Lokasi Database",
    value=lokasi_database,
    disabled=True
)


st.divider()


# ==========================================
# 6. INFORMASI PENYIMPANAN MODEL
# ==========================================

st.subheader("Penyimpanan Model")

lokasi_model = (
    "/content/ShipGuard/model/shipguard_catboost.cbm"
)

lokasi_metadata = (
    "/content/ShipGuard/model/shipguard_metadata.json"
)

col1, col2 = st.columns(2)

with col1:

    st.write("**File Model CatBoost**")

    if os.path.exists(lokasi_model):
        st.success("File model tersedia")
    else:
        st.error("File model tidak ditemukan")

with col2:

    st.write("**File Metadata**")

    if os.path.exists(lokasi_metadata):
        st.success("File metadata tersedia")
    else:
        st.error("File metadata tidak ditemukan")


st.divider()


# ==========================================
# 7. PREFERENSI TAMPILAN
# ==========================================

st.subheader("Preferensi Tampilan")

tampilkan_detail = st.toggle(
    "Tampilkan informasi tambahan pada halaman",
    value=True
)

if tampilkan_detail:

    st.info(
        "Informasi tambahan pada halaman aplikasi "
        "akan ditampilkan jika tersedia."
    )


# ==========================================
# 8. INFORMASI PENGATURAN
# ==========================================

st.divider()

st.info(
    "Halaman Settings pada prototipe ini digunakan untuk "
    "menampilkan konfigurasi aplikasi, model, dan penyimpanan. "
    "Pengaturan ini belum menyediakan perubahan parameter "
    "model atau manajemen akun pengguna."
)

st.caption("ShipGuard | Settings")
