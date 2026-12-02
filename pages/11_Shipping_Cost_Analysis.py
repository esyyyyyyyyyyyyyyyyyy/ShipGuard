
import sys
import json
import streamlit as st
import pandas as pd
import plotly.express as px

sys.path.append("/content/ShipGuard")

from utils.database import ambil_semua_prediksi


# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Shipping Cost Analysis | ShipGuard",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Shipping Cost Analysis")
st.caption(
    "Analisis biaya pengiriman berdasarkan hasil prediksi "
    "risiko keterlambatan pesanan."
)

st.divider()


# ==========================================
# 2. MENGAMBIL DATA
# ==========================================

data = ambil_semua_prediksi()

if not data:

    st.info(
        "Belum tersedia data prediksi untuk dianalisis."
    )

    st.stop()

df = pd.DataFrame(data)


# ==========================================
# 3. MENGAMBIL FITUR BIAYA PENGIRIMAN
# ==========================================

df["total_freight"] = df["data_pesanan"].apply(
    lambda x: json.loads(x).get("total_freight", 0)
)

df["total_freight"] = pd.to_numeric(
    df["total_freight"],
    errors="coerce"
)

df = df.dropna(
    subset=["total_freight"]
)


if df.empty:
    st.warning("Data biaya pengiriman tidak tersedia.")
    st.stop()


# ==========================================
# 4. RINGKASAN BIAYA PENGIRIMAN
# ==========================================

total_biaya = df["total_freight"].sum()

rata_biaya = df["total_freight"].mean()

biaya_tertinggi = df["total_freight"].max()

biaya_terendah = df["total_freight"].min()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Biaya Pengiriman",
    f"R$ {total_biaya:,.2f}"
)

col2.metric(
    "Rata-rata Biaya",
    f"R$ {rata_biaya:,.2f}"
)

col3.metric(
    "Biaya Tertinggi",
    f"R$ {biaya_tertinggi:,.2f}"
)

col4.metric(
    "Biaya Terendah",
    f"R$ {biaya_terendah:,.2f}"
)

st.divider()


# ==========================================
# 5. DISTRIBUSI BIAYA PENGIRIMAN
# ==========================================

st.subheader("Distribusi Biaya Pengiriman")

fig_hist = px.histogram(
    df,
    x="total_freight",
    nbins=15,
    title="Distribusi Total Biaya Pengiriman",
    labels={
        "total_freight": "Biaya Pengiriman (R$)",
        "count": "Jumlah Pesanan"
    }
)

st.plotly_chart(
    fig_hist,
    use_container_width=True
)


# ==========================================
# 6. RATA-RATA BIAYA BERDASARKAN RISIKO
# ==========================================

st.subheader("Biaya Pengiriman Berdasarkan Kategori Risiko")

urutan_risiko = ["Rendah", "Sedang", "Tinggi"]

ringkasan = (
    df.groupby("kategori_risiko")["total_freight"]
    .agg(["count", "mean", "median"])
    .reindex(urutan_risiko)
    .dropna(how="all")
    .reset_index()
)

ringkasan.columns = [
    "Kategori Risiko",
    "Jumlah Pesanan",
    "Rata-rata Biaya (R$)",
    "Median Biaya (R$)"
]

st.dataframe(
    ringkasan.round(2),
    use_container_width=True,
    hide_index=True
)

fig_risiko = px.bar(
    ringkasan,
    x="Kategori Risiko",
    y="Rata-rata Biaya (R$)",
    text_auto=".2f",
    title="Rata-rata Biaya Pengiriman per Kategori Risiko"
)

st.plotly_chart(
    fig_risiko,
    use_container_width=True
)


# ==========================================
# 7. PERBANDINGAN STATUS PREDIKSI
# ==========================================

st.subheader("Biaya Pengiriman Berdasarkan Status Prediksi")

df["status_ringkas"] = df["prediksi"].map({
    1: "Terdeteksi Berisiko Terlambat",
    0: "Tidak Terdeteksi Berisiko Terlambat"
})

fig_box = px.box(
    df,
    x="status_ringkas",
    y="total_freight",
    color="status_ringkas",
    title="Perbandingan Distribusi Biaya Pengiriman"
)

fig_box.update_layout(
    xaxis_title="Status Prediksi",
    yaxis_title="Biaya Pengiriman (R$)",
    showlegend=False
)

st.plotly_chart(
    fig_box,
    use_container_width=True
)


# ==========================================
# 8. TABEL RINCIAN BIAYA
# ==========================================

st.subheader("Rincian Biaya Pengiriman")

tabel = df[
    [
        "order_id",
        "total_freight",
        "probabilitas",
        "kategori_risiko",
        "status"
    ]
].copy()

tabel["probabilitas"] = (
    tabel["probabilitas"] * 100
).round(2)

tabel.columns = [
    "Order ID",
    "Biaya Pengiriman (R$)",
    "Probabilitas (%)",
    "Kategori Risiko",
    "Status Prediksi"
]

st.dataframe(
    tabel.round(2),
    use_container_width=True,
    hide_index=True
)


# ==========================================
# 9. CATATAN ANALISIS
# ==========================================

st.info(
    "Analisis biaya pengiriman ini menggunakan nilai total "
    "freight yang dimasukkan saat prediksi. Hasilnya bersifat "
    "deskriptif dan tidak menunjukkan hubungan sebab-akibat "
    "antara biaya pengiriman dan keterlambatan."
)

st.caption("ShipGuard | Shipping Cost Analysis")
