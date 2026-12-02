
import sys
import streamlit as st
import pandas as pd

# Menghubungkan folder proyek
sys.path.append("/content/ShipGuard")

from utils.database import (
    ambil_semua_prediksi,
    ringkasan_prediksi
)

from utils.visualization import (
    siapkan_data_visualisasi,
    grafik_distribusi_risiko,
    grafik_status_prediksi
)


# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Dashboard | ShipGuard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Dashboard ShipGuard")
st.caption(
    "Ringkasan aktivitas prediksi risiko keterlambatan pengiriman."
)

st.divider()


# ==========================================
# 2. MENGAMBIL DATA DATABASE
# ==========================================

data_riwayat = ambil_semua_prediksi()
ringkasan = ringkasan_prediksi()

df = siapkan_data_visualisasi(data_riwayat)


# ==========================================
# 3. MENAMPILKAN METRIK UTAMA
# ==========================================

total = ringkasan["total_pesanan"] or 0
berisiko = ringkasan["total_berisiko"] or 0
tidak_berisiko = ringkasan["total_tidak_berisiko"] or 0

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Total Pesanan Diprediksi",
        value=f"{total:,}"
    )

with col2:
    st.metric(
        label="Terdeteksi Berisiko Terlambat",
        value=f"{berisiko:,}"
    )

with col3:
    st.metric(
        label="Tidak Terdeteksi Berisiko",
        value=f"{tidak_berisiko:,}"
    )

st.divider()


# ==========================================
# 4. DISTRIBUSI KATEGORI RISIKO
# ==========================================

st.subheader("Distribusi Kategori Risiko")

col1, col2 = st.columns(2)

with col1:

    fig_risiko = grafik_distribusi_risiko(df)

    if fig_risiko is not None:
        st.plotly_chart(
            fig_risiko,
            use_container_width=True
        )
    else:
        st.info("Belum ada data prediksi.")

with col2:

    fig_status = grafik_status_prediksi(df)

    if fig_status is not None:
        st.plotly_chart(
            fig_status,
            use_container_width=True
        )
    else:
        st.info("Belum ada data prediksi.")


# ==========================================
# 5. RINGKASAN KATEGORI RISIKO
# ==========================================

st.subheader("Ringkasan Kategori Risiko")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Risiko Rendah",
        ringkasan["risiko_rendah"] or 0
    )

with col2:
    st.metric(
        "Risiko Sedang",
        ringkasan["risiko_sedang"] or 0
    )

with col3:
    st.metric(
        "Risiko Tinggi",
        ringkasan["risiko_tinggi"] or 0
    )


st.divider()


# ==========================================
# 6. RIWAYAT PREDIKSI TERBARU
# ==========================================

st.subheader("Riwayat Prediksi Terbaru")

if not df.empty:

    kolom_tampil = [
        "order_id",
        "probabilitas",
        "status",
        "kategori_risiko",
        "waktu_prediksi"
    ]

    tabel = df[kolom_tampil].head(10).copy()

    tabel["probabilitas"] = (
        tabel["probabilitas"] * 100
    ).round(2).astype(str) + "%"

    tabel.columns = [
        "Order ID",
        "Probabilitas Keterlambatan",
        "Status Prediksi",
        "Kategori Risiko",
        "Waktu Prediksi"
    ]

    st.dataframe(
        tabel,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info(
        "Belum terdapat riwayat prediksi. "
        "Silakan masukkan pesanan melalui menu New Prediction."
    )


# ==========================================
# 7. FOOTER
# ==========================================

st.divider()

st.caption(
    "ShipGuard | Dashboard Prediksi Risiko "
    "Keterlambatan Pengiriman E-Commerce"
)
