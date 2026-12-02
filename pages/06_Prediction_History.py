
import sys
import json
import streamlit as st
import pandas as pd

sys.path.append("/content/ShipGuard")

from utils.database import ambil_semua_prediksi


# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Prediction History | ShipGuard",
    page_icon="📜",
    layout="wide"
)

st.title("📜 Prediction History")
st.caption(
    "Riwayat seluruh prediksi risiko keterlambatan yang telah dilakukan."
)

st.divider()


# ==========================================
# 2. MENGAMBIL DATA DARI DATABASE
# ==========================================

data_riwayat = ambil_semua_prediksi()

if data_riwayat:
    df = pd.DataFrame(data_riwayat)
else:
    df = pd.DataFrame()


# ==========================================
# 3. MEMERIKSA KETERSEDIAAN DATA
# ==========================================

if df.empty:

    st.info(
        "Belum terdapat riwayat prediksi. "
        "Silakan lakukan prediksi melalui halaman New Prediction."
    )

    st.stop()


# ==========================================
# 4. RINGKASAN RIWAYAT PREDIKSI
# ==========================================

total_prediksi = len(df)

total_terlambat = int(
    (df["prediksi"] == 1).sum()
)

total_tidak_terlambat = int(
    (df["prediksi"] == 0).sum()
)

rata_probabilitas = (
    df["probabilitas"].mean() * 100
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Prediksi",
        total_prediksi
    )

with col2:
    st.metric(
        "Terdeteksi Berisiko",
        total_terlambat
    )

with col3:
    st.metric(
        "Tidak Terdeteksi Berisiko",
        total_tidak_terlambat
    )

with col4:
    st.metric(
        "Rata-rata Probabilitas",
        f"{rata_probabilitas:.2f}%"
    )


st.divider()


# ==========================================
# 5. PENCARIAN DAN FILTER RIWAYAT
# ==========================================

st.subheader("Daftar Riwayat Prediksi")

col1, col2, col3 = st.columns(3)

with col1:

    pencarian = st.text_input(
        "Cari Order ID",
        placeholder="Masukkan Order ID..."
    )

with col2:

    filter_status = st.selectbox(
        "Filter Status Prediksi",
        options=[
            "Semua",
            "Terdeteksi Berisiko Terlambat",
            "Tidak Terdeteksi Berisiko Terlambat"
        ]
    )

with col3:

    filter_risiko = st.selectbox(
        "Filter Kategori Risiko",
        options=[
            "Semua",
            "Rendah",
            "Sedang",
            "Tinggi"
        ]
    )


# ==========================================
# 6. MENERAPKAN FILTER
# ==========================================

df_filter = df.copy()

if pencarian:

    df_filter = df_filter[
        df_filter["order_id"].astype(str).str.contains(
            pencarian,
            case=False,
            na=False
        )
    ]

if filter_status != "Semua":

    df_filter = df_filter[
        df_filter["status"] == filter_status
    ]

if filter_risiko != "Semua":

    df_filter = df_filter[
        df_filter["kategori_risiko"] == filter_risiko
    ]


# ==========================================
# 7. MENGURUTKAN RIWAYAT
# ==========================================

df_filter = df_filter.sort_values(
    by="waktu_prediksi",
    ascending=False
)


# ==========================================
# 8. MENAMPILKAN TABEL RIWAYAT
# ==========================================

if not df_filter.empty:

    tabel_riwayat = df_filter[
        [
            "order_id",
            "probabilitas",
            "status",
            "kategori_risiko",
            "waktu_prediksi"
        ]
    ].copy()

    tabel_riwayat["probabilitas"] = (
        tabel_riwayat["probabilitas"] * 100
    ).round(2).astype(str) + "%"

    tabel_riwayat.columns = [
        "Order ID",
        "Probabilitas",
        "Status Prediksi",
        "Kategori Risiko",
        "Waktu Prediksi"
    ]

    st.dataframe(
        tabel_riwayat,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        f"Menampilkan {len(df_filter)} dari {len(df)} riwayat prediksi."
    )

else:

    st.warning(
        "Tidak ditemukan riwayat yang sesuai dengan filter."
    )


st.divider()


# ==========================================
# 9. DETAIL RIWAYAT PREDIKSI
# ==========================================

st.subheader("Detail Riwayat Prediksi")

if not df_filter.empty:

    daftar_order = (
        df_filter["order_id"].astype(str).tolist()
    )

    order_dipilih = st.selectbox(
        "Pilih Order ID",
        options=daftar_order,
        key="history_order"
    )

    detail = df_filter[
        df_filter["order_id"].astype(str) == order_dipilih
    ].iloc[0]

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("**Identitas Pesanan**")

        st.write(
            "Order ID:",
            detail["order_id"]
        )

        st.write(
            "Customer ID:",
            detail["customer_id"]
        )

        st.write(
            "Seller ID:",
            detail["seller_id"]
        )

        st.write(
            "Waktu Prediksi:",
            detail["waktu_prediksi"]
        )

    with col2:

        st.markdown("**Hasil Prediksi**")

        st.write(
            "Probabilitas:",
            f"{detail['probabilitas'] * 100:.2f}%"
        )

        st.write(
            "Status:",
            detail["status"]
        )

        st.write(
            "Kategori Risiko:",
            detail["kategori_risiko"]
        )

    st.markdown("**Rekomendasi Sistem**")
    st.write(detail["rekomendasi"])

    with st.expander("Lihat 13 Fitur yang Digunakan Model"):

        fitur_pesanan = json.loads(
            detail["data_pesanan"]
        )

        st.json(fitur_pesanan)


st.divider()


# ==========================================
# 10. INFORMASI RIWAYAT
# ==========================================

st.caption(
    "Seluruh riwayat pada halaman ini berasal dari database "
    "prediksi ShipGuard. Riwayat disimpan untuk mendukung "
    "penelusuran dan evaluasi aktivitas penggunaan sistem."
)

st.caption("ShipGuard | Prediction History")
