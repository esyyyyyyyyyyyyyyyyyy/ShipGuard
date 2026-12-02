
import sys
import streamlit as st
import pandas as pd
import plotly.express as px

sys.path.append("/content/ShipGuard")

from utils.database import ambil_semua_prediksi


# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Risk Analytics | ShipGuard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Risk Analytics")
st.caption(
    "Analisis distribusi risiko keterlambatan berdasarkan "
    "hasil prediksi yang tersimpan."
)

st.divider()


# ==========================================
# 2. MENGAMBIL DATA
# ==========================================

data = ambil_semua_prediksi()

if not data:
    st.info(
        "Belum tersedia data prediksi untuk dianalisis. "
        "Silakan lakukan prediksi terlebih dahulu."
    )
    st.stop()

df = pd.DataFrame(data)

df["probabilitas_persen"] = (
    df["probabilitas"] * 100
)


# ==========================================
# 3. RINGKASAN ANALISIS
# ==========================================

total = len(df)

risiko_terdeteksi = int(
    (df["prediksi"] == 1).sum()
)

tidak_terdeteksi = int(
    (df["prediksi"] == 0).sum()
)

rata_probabilitas = (
    df["probabilitas_persen"].mean()
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Pesanan", total)
col2.metric("Terdeteksi Berisiko", risiko_terdeteksi)
col3.metric("Tidak Terdeteksi Berisiko", tidak_terdeteksi)
col4.metric(
    "Rata-rata Probabilitas",
    f"{rata_probabilitas:.2f}%"
)

st.divider()


# ==========================================
# 4. DISTRIBUSI KATEGORI RISIKO
# ==========================================

st.subheader("Distribusi Kategori Risiko")

urutan_risiko = ["Rendah", "Sedang", "Tinggi"]

distribusi = (
    df["kategori_risiko"]
    .value_counts()
    .reindex(urutan_risiko, fill_value=0)
    .rename_axis("Kategori Risiko")
    .reset_index(name="Jumlah Pesanan")
)

fig_risiko = px.bar(
    distribusi,
    x="Kategori Risiko",
    y="Jumlah Pesanan",
    text="Jumlah Pesanan",
    title="Jumlah Pesanan Berdasarkan Kategori Risiko"
)

fig_risiko.update_layout(
    xaxis_title="Kategori Risiko",
    yaxis_title="Jumlah Pesanan",
    showlegend=False
)

st.plotly_chart(
    fig_risiko,
    use_container_width=True
)


# ==========================================
# 5. PERBANDINGAN STATUS PREDIKSI
# ==========================================

st.subheader("Perbandingan Status Prediksi")

status_data = pd.DataFrame({
    "Status": [
        "Terdeteksi Berisiko Terlambat",
        "Tidak Terdeteksi Berisiko Terlambat"
    ],
    "Jumlah": [
        risiko_terdeteksi,
        tidak_terdeteksi
    ]
})

fig_status = px.pie(
    status_data,
    names="Status",
    values="Jumlah",
    title="Proporsi Status Hasil Prediksi",
    hole=0.4
)

st.plotly_chart(
    fig_status,
    use_container_width=True
)


# ==========================================
# 6. DISTRIBUSI PROBABILITAS
# ==========================================

st.subheader("Distribusi Probabilitas Keterlambatan")

fig_prob = px.histogram(
    df,
    x="probabilitas_persen",
    nbins=15,
    title="Distribusi Probabilitas Prediksi",
    labels={
        "probabilitas_persen": "Probabilitas (%)",
        "count": "Jumlah Pesanan"
    }
)

fig_prob.add_vline(
    x=31,
    line_dash="dash",
    annotation_text="Threshold 31%"
)

st.plotly_chart(
    fig_prob,
    use_container_width=True
)


# ==========================================
# 7. RATA-RATA PROBABILITAS PER RISIKO
# ==========================================

st.subheader("Rata-rata Probabilitas per Kategori Risiko")

rata_risiko = (
    df.groupby("kategori_risiko")["probabilitas_persen"]
    .mean()
    .reindex(urutan_risiko)
    .dropna()
    .reset_index()
)

rata_risiko.columns = [
    "Kategori Risiko",
    "Rata-rata Probabilitas (%)"
]

fig_rata = px.bar(
    rata_risiko,
    x="Kategori Risiko",
    y="Rata-rata Probabilitas (%)",
    text_auto=".2f",
    title="Rata-rata Probabilitas Berdasarkan Kategori Risiko"
)

st.plotly_chart(
    fig_rata,
    use_container_width=True
)


# ==========================================
# 8. TABEL DATA ANALISIS
# ==========================================

st.subheader("Ringkasan Data Analisis")

tabel = (
    df.groupby("kategori_risiko")
    .agg(
        jumlah_pesanan=("order_id", "count"),
        rata_probabilitas=("probabilitas_persen", "mean")
    )
    .reindex(urutan_risiko)
    .fillna(0)
    .reset_index()
)

tabel.columns = [
    "Kategori Risiko",
    "Jumlah Pesanan",
    "Rata-rata Probabilitas (%)"
]

tabel["Rata-rata Probabilitas (%)"] = (
    tabel["Rata-rata Probabilitas (%)"].round(2)
)

st.dataframe(
    tabel,
    use_container_width=True,
    hide_index=True
)


# ==========================================
# 9. CATATAN ANALISIS
# ==========================================

st.info(
    "Catatan: Analisis ini menggambarkan hasil prediksi "
    "yang telah dilakukan dan tersimpan dalam database. "
    "Kategori risiko Rendah, Sedang, dan Tinggi merupakan "
    "pengelompokan probabilitas, sedangkan keputusan "
    "terdeteksi berisiko menggunakan threshold klasifikasi "
    "model sebesar 31%."
)

st.caption("ShipGuard | Risk Analytics")
