
import sys
import streamlit as st
import pandas as pd

sys.path.append("/content/ShipGuard")

from utils.database import ambil_semua_prediksi


# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Customers & Sellers | ShipGuard",
    page_icon="👥",
    layout="wide"
)

st.title("👥 Customers & Sellers")
st.caption(
    "Informasi pelanggan dan penjual berdasarkan "
    "riwayat pesanan yang telah diprediksi."
)

st.divider()


# ==========================================
# 2. MENGAMBIL DATA
# ==========================================

data = ambil_semua_prediksi()

if not data:
    st.info(
        "Belum terdapat data pelanggan dan penjual. "
        "Silakan lakukan prediksi pesanan terlebih dahulu."
    )
    st.stop()

df = pd.DataFrame(data)


# ==========================================
# 3. MEMBERSIHKAN IDENTITAS
# ==========================================

df["customer_id"] = (
    df["customer_id"]
    .fillna("Tidak diisi")
    .astype(str)
)

df["seller_id"] = (
    df["seller_id"]
    .fillna("Tidak diisi")
    .astype(str)
)


# ==========================================
# 4. RINGKASAN
# ==========================================

total_customer = df.loc[
    df["customer_id"] != "Tidak diisi",
    "customer_id"
].nunique()

total_seller = df.loc[
    df["seller_id"] != "Tidak diisi",
    "seller_id"
].nunique()

total_pesanan = len(df)

col1, col2, col3 = st.columns(3)

col1.metric("Jumlah Pelanggan", total_customer)
col2.metric("Jumlah Penjual", total_seller)
col3.metric("Total Pesanan Tercatat", total_pesanan)

st.divider()


# ==========================================
# 5. PILIH JENIS INFORMASI
# ==========================================

tab_customer, tab_seller = st.tabs([
    "👤 Customers",
    "🏪 Sellers"
])


# ==========================================
# 6. INFORMASI PELANGGAN
# ==========================================

with tab_customer:

    st.subheader("Daftar Pelanggan")

    df_customer = df[
        df["customer_id"] != "Tidak diisi"
    ].copy()

    if df_customer.empty:

        st.info("Belum ada identitas pelanggan yang tercatat.")

    else:

        ringkasan_customer = (
            df_customer.groupby("customer_id")
            .agg(
                jumlah_pesanan=("order_id", "count"),
                pesanan_berisiko=("prediksi", "sum"),
                rata_probabilitas=("probabilitas", "mean")
            )
            .reset_index()
        )

        ringkasan_customer["rata_probabilitas"] = (
            ringkasan_customer["rata_probabilitas"] * 100
        ).round(2)

        ringkasan_customer.columns = [
            "Customer ID",
            "Jumlah Pesanan",
            "Pesanan Terdeteksi Berisiko",
            "Rata-rata Probabilitas (%)"
        ]

        st.dataframe(
            ringkasan_customer,
            use_container_width=True,
            hide_index=True
        )

        customer_dipilih = st.selectbox(
            "Pilih Customer ID",
            options=ringkasan_customer["Customer ID"].tolist(),
            key="pilih_customer"
        )

        detail_customer = df_customer[
            df_customer["customer_id"] == customer_dipilih
        ]

        st.markdown("**Riwayat Pesanan Pelanggan**")

        st.dataframe(
            detail_customer[
                [
                    "order_id",
                    "probabilitas",
                    "status",
                    "kategori_risiko",
                    "waktu_prediksi"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )


# ==========================================
# 7. INFORMASI PENJUAL
# ==========================================

with tab_seller:

    st.subheader("Daftar Penjual")

    df_seller = df[
        df["seller_id"] != "Tidak diisi"
    ].copy()

    if df_seller.empty:

        st.info("Belum ada identitas penjual yang tercatat.")

    else:

        ringkasan_seller = (
            df_seller.groupby("seller_id")
            .agg(
                jumlah_pesanan=("order_id", "count"),
                pesanan_berisiko=("prediksi", "sum"),
                rata_probabilitas=("probabilitas", "mean")
            )
            .reset_index()
        )

        ringkasan_seller["rata_probabilitas"] = (
            ringkasan_seller["rata_probabilitas"] * 100
        ).round(2)

        ringkasan_seller.columns = [
            "Seller ID",
            "Jumlah Pesanan",
            "Pesanan Terdeteksi Berisiko",
            "Rata-rata Probabilitas (%)"
        ]

        st.dataframe(
            ringkasan_seller,
            use_container_width=True,
            hide_index=True
        )

        seller_dipilih = st.selectbox(
            "Pilih Seller ID",
            options=ringkasan_seller["Seller ID"].tolist(),
            key="pilih_seller"
        )

        detail_seller = df_seller[
            df_seller["seller_id"] == seller_dipilih
        ]

        st.markdown("**Riwayat Pesanan Penjual**")

        st.dataframe(
            detail_seller[
                [
                    "order_id",
                    "probabilitas",
                    "status",
                    "kategori_risiko",
                    "waktu_prediksi"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )


# ==========================================
# 8. CATATAN
# ==========================================

st.divider()

st.info(
    "Informasi pelanggan dan penjual pada halaman ini "
    "berasal dari identitas yang dimasukkan admin saat "
    "melakukan prediksi. Halaman ini tidak menampilkan "
    "seluruh data pelanggan dan penjual dari dataset Olist."
)

st.caption("ShipGuard | Customers & Sellers")
