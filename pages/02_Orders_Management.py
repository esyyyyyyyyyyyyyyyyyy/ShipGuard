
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
    page_title="Orders Management | ShipGuard",
    page_icon="📦",
    layout="wide"
)

st.title("📦 Orders Management")
st.caption(
    "Mengelola dan melihat informasi pesanan beserta hasil prediksinya."
)

st.divider()


# ==========================================
# 2. MENGAMBIL DATA PESANAN
# ==========================================

data_riwayat = ambil_semua_prediksi()

if data_riwayat:
    df = pd.DataFrame(data_riwayat)
else:
    df = pd.DataFrame()


# ==========================================
# 3. RINGKASAN PESANAN
# ==========================================

if not df.empty:

    total_pesanan = len(df)
    total_berisiko = int((df["prediksi"] == 1).sum())
    total_tidak_berisiko = int((df["prediksi"] == 0).sum())

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Pesanan", total_pesanan)

    with col2:
        st.metric("Terdeteksi Berisiko", total_berisiko)

    with col3:
        st.metric("Tidak Terdeteksi Berisiko", total_tidak_berisiko)

else:

    st.info("Belum ada data pesanan yang tersimpan.")

st.divider()


# ==========================================
# 4. PENCARIAN DAN FILTER
# ==========================================

st.subheader("Daftar Pesanan")

col1, col2 = st.columns(2)

with col1:
    pencarian = st.text_input(
        "Cari berdasarkan Order ID",
        placeholder="Masukkan Order ID..."
    )

with col2:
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
# 5. MENAMPILKAN TABEL PESANAN
# ==========================================

if not df.empty:

    df_tampil = df.copy()

    if pencarian:
        df_tampil = df_tampil[
            df_tampil["order_id"].astype(str).str.contains(
                pencarian,
                case=False,
                na=False
            )
        ]

    if filter_risiko != "Semua":
        df_tampil = df_tampil[
            df_tampil["kategori_risiko"] == filter_risiko
        ]

    kolom_tabel = [
        "order_id",
        "customer_id",
        "seller_id",
        "probabilitas",
        "status",
        "kategori_risiko",
        "waktu_prediksi"
    ]

    tabel = df_tampil[kolom_tabel].copy()

    tabel["probabilitas"] = (
        tabel["probabilitas"] * 100
    ).round(2).astype(str) + "%"

    tabel.columns = [
        "Order ID",
        "Customer ID",
        "Seller ID",
        "Probabilitas",
        "Status Prediksi",
        "Kategori Risiko",
        "Waktu Prediksi"
    ]

    st.dataframe(
        tabel,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        f"Menampilkan {len(df_tampil)} dari {len(df)} pesanan."
    )

    # ======================================
    # 6. DETAIL PESANAN
    # ======================================

    st.divider()
    st.subheader("Detail Pesanan")

    daftar_order = df_tampil["order_id"].astype(str).tolist()

    if daftar_order:

        order_dipilih = st.selectbox(
            "Pilih Order ID untuk melihat detail",
            options=daftar_order
        )

        data_detail = df[
            df["order_id"].astype(str) == order_dipilih
        ].iloc[0]

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**Informasi Pesanan**")
            st.write("Order ID:", data_detail["order_id"])
            st.write("Customer ID:", data_detail["customer_id"])
            st.write("Seller ID:", data_detail["seller_id"])
            st.write("Waktu Prediksi:", data_detail["waktu_prediksi"])

        with col2:
            st.markdown("**Hasil Prediksi**")
            st.write(
                "Probabilitas Keterlambatan:",
                f"{data_detail['probabilitas'] * 100:.2f}%"
            )
            st.write("Status:", data_detail["status"])
            st.write("Kategori Risiko:", data_detail["kategori_risiko"])

        with st.expander("Lihat Informasi Fitur Pesanan"):

            fitur_pesanan = json.loads(
                data_detail["data_pesanan"]
            )

            st.json(fitur_pesanan)

        with st.expander("Lihat Rekomendasi"):

            st.write(data_detail["rekomendasi"])

    else:

        st.warning(
            "Tidak ditemukan pesanan yang sesuai dengan pencarian atau filter."
        )

else:

    st.info(
        "Daftar pesanan akan muncul setelah admin melakukan prediksi."
    )


# ==========================================
# 7. FOOTER
# ==========================================

st.divider()

st.caption("ShipGuard | Orders Management")
