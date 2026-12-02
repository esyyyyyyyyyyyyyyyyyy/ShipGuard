
import sys
import streamlit as st
import pandas as pd

sys.path.append("/content/ShipGuard")

from utils.database import ambil_semua_prediksi


# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Reports | ShipGuard",
    page_icon="📑",
    layout="wide"
)

st.title("📑 Reports")
st.caption(
    "Laporan hasil prediksi risiko keterlambatan pengiriman."
)

st.divider()


# ==========================================
# 2. MENGAMBIL DATA
# ==========================================

data = ambil_semua_prediksi()

if not data:

    st.info(
        "Belum tersedia data laporan. "
        "Lakukan prediksi terlebih dahulu."
    )

    st.stop()

df = pd.DataFrame(data)


# ==========================================
# 3. RINGKASAN LAPORAN
# ==========================================

total = len(df)

terlambat = int(
    (df["prediksi"] == 1).sum()
)

tidak_terlambat = int(
    (df["prediksi"] == 0).sum()
)

col1, col2, col3 = st.columns(3)

col1.metric("Total Pesanan", total)
col2.metric("Terdeteksi Berisiko", terlambat)
col3.metric("Tidak Terdeteksi Berisiko", tidak_terlambat)

st.divider()


# ==========================================
# 4. FILTER LAPORAN
# ==========================================

st.subheader("Filter Laporan")

kategori = st.selectbox(
    "Kategori Risiko",
    [
        "Semua",
        "Rendah",
        "Sedang",
        "Tinggi"
    ]
)

df_laporan = df.copy()

if kategori != "Semua":

    df_laporan = df_laporan[
        df_laporan["kategori_risiko"] == kategori
    ]


# ==========================================
# 5. MENYIAPKAN TABEL LAPORAN
# ==========================================

kolom_laporan = [
    "order_id",
    "customer_id",
    "seller_id",
    "probabilitas",
    "prediksi",
    "status",
    "kategori_risiko",
    "rekomendasi",
    "waktu_prediksi"
]

tabel = df_laporan[kolom_laporan].copy()

tabel["probabilitas"] = (
    tabel["probabilitas"] * 100
).round(2)

tabel.columns = [
    "Order ID",
    "Customer ID",
    "Seller ID",
    "Probabilitas (%)",
    "Kode Prediksi",
    "Status Prediksi",
    "Kategori Risiko",
    "Rekomendasi",
    "Waktu Prediksi"
]


# ==========================================
# 6. MENAMPILKAN LAPORAN
# ==========================================

st.subheader("Data Laporan Prediksi")

st.dataframe(
    tabel,
    use_container_width=True,
    hide_index=True
)

st.caption(
    f"Jumlah data laporan: {len(tabel)} pesanan."
)

st.divider()


# ==========================================
# 7. MENGUNDUH LAPORAN CSV
# ==========================================

st.subheader("Unduh Laporan")

csv_data = tabel.to_csv(
    index=False
).encode("utf-8-sig")

st.download_button(
    label="📥 Download Laporan CSV",
    data=csv_data,
    file_name="ShipGuard_Laporan_Prediksi.csv",
    mime="text/csv",
    use_container_width=True
)


# ==========================================
# 8. INFORMASI LAPORAN
# ==========================================

st.info(
    "Laporan ini berisi hasil klasifikasi dan probabilitas "
    "risiko dari prediksi yang telah dilakukan melalui "
    "aplikasi ShipGuard. Kode prediksi 1 berarti terdeteksi "
    "berisiko terlambat, sedangkan kode 0 berarti tidak "
    "terdeteksi berisiko terlambat."
)

st.caption("ShipGuard | Reports")
