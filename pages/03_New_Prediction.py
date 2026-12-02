
import sys
import json
import streamlit as st

sys.path.append("/content/ShipGuard")

from utils.prediction import prediksi_shipguard
from utils.database import simpan_prediksi


# ==========================================
# 1. KONFIGURASI DAN MEMBACA METADATA
# ==========================================

st.set_page_config(
    page_title="New Prediction | ShipGuard",
    page_icon="🔍",
    layout="wide"
)

with open(
    "/content/ShipGuard/model/shipguard_metadata.json",
    "r"
) as file:
    metadata = json.load(file)

kategori = metadata["kategori"]
default_numerik = metadata["nilai_default_numerik"]


# ==========================================
# 2. JUDUL HALAMAN
# ==========================================

st.title("🔍 New Prediction")
st.caption(
    "Masukkan informasi pesanan untuk memperkirakan risiko keterlambatan pengiriman."
)

st.info(
    "Lengkapi identitas pesanan dan 13 fitur yang dibutuhkan "
    "oleh model CatBoost ShipGuard."
)


# ==========================================
# 3. FORM INPUT PESANAN
# ==========================================

with st.form("form_prediksi_pesanan"):

    st.subheader("A. Identitas Pesanan")

    col1, col2, col3 = st.columns(3)

    with col1:
        order_id = st.text_input(
            "Order ID",
            placeholder="Masukkan ID pesanan"
        )

    with col2:
        customer_id = st.text_input(
            "Customer ID",
            placeholder="Masukkan ID pelanggan"
        )

    with col3:
        seller_id = st.text_input(
            "Seller ID",
            placeholder="Masukkan ID penjual"
        )

    st.divider()

    st.subheader("B. Informasi Pengiriman")

    col1, col2 = st.columns(2)

    with col1:
        estimated_delivery_days = st.number_input(
            "Estimasi Waktu Pengiriman (hari)",
            min_value=0.0,
            value=float(default_numerik["estimated_delivery_days"]),
            step=1.0
        )

        customer_state = st.selectbox(
            "Negara Bagian Pelanggan",
            options=kategori["customer_state"]
        )

        seller_state = st.selectbox(
            "Negara Bagian Penjual",
            options=kategori["seller_state"]
        )

    with col2:
        avg_weight_g = st.number_input(
            "Rata-rata Berat Produk (gram)",
            min_value=0.0,
            value=float(default_numerik["avg_weight_g"]),
            step=100.0
        )

        n_items = st.number_input(
            "Jumlah Item Pesanan",
            min_value=1.0,
            value=float(default_numerik["n_items"]),
            step=1.0
        )

    st.divider()

    st.subheader("C. Informasi Produk dan Pembayaran")

    col1, col2 = st.columns(2)

    with col1:
        main_category = st.selectbox(
            "Kategori Produk",
            options=kategori["main_category"]
        )

        total_price = st.number_input(
            "Total Harga Produk",
            min_value=0.0,
            value=float(default_numerik["total_price"]),
            step=10.0
        )

        total_freight = st.number_input(
            "Total Biaya Pengiriman",
            min_value=0.0,
            value=float(default_numerik["total_freight"]),
            step=1.0
        )

    with col2:
        payment_type = st.selectbox(
            "Metode Pembayaran",
            options=kategori["payment_type"]
        )

        total_installments = st.number_input(
            "Total Cicilan",
            min_value=0.0,
            value=float(default_numerik["total_installments"]),
            step=1.0
        )

    st.divider()

    st.subheader("D. Waktu Pemesanan")

    col1, col2, col3 = st.columns(3)

    with col1:
        bulan_pesan = st.selectbox(
            "Bulan Pemesanan",
            options=kategori["bulan_pesan"]
        )

    with col2:
        hari_pesan = st.selectbox(
            "Hari Pemesanan",
            options=kategori["hari_pesan"]
        )

    with col3:
        jam_pesan = st.selectbox(
            "Jam Pemesanan",
            options=kategori["jam_pesan"]
        )

    st.divider()

    tombol_prediksi = st.form_submit_button(
        "🔍 Prediksi Risiko Pengiriman",
        use_container_width=True
    )


# ==========================================
# 4. PROSES PREDIKSI DAN PENYIMPANAN
# ==========================================

if tombol_prediksi:

    if not order_id.strip():
        st.error("Order ID wajib diisi.")

    elif not customer_id.strip():
        st.error("Customer ID wajib diisi.")

    elif not seller_id.strip():
        st.error("Seller ID wajib diisi.")

    else:

        # Menyusun 13 fitur sesuai urutan model
        data_pesanan = {
            "estimated_delivery_days": estimated_delivery_days,
            "customer_state": customer_state,
            "seller_state": seller_state,
            "main_category": main_category,
            "avg_weight_g": avg_weight_g,
            "total_price": total_price,
            "total_freight": total_freight,
            "n_items": n_items,
            "payment_type": payment_type,
            "total_installments": total_installments,
            "bulan_pesan": bulan_pesan,
            "hari_pesan": hari_pesan,
            "jam_pesan": jam_pesan
        }

        try:

            # Menjalankan model CatBoost
            hasil = prediksi_shipguard(data_pesanan)

            # Menyimpan hasil prediksi ke database
            status_simpan = simpan_prediksi(
                order_id,
                data_pesanan,
                hasil,
                customer_id,
                seller_id
            )

            if status_simpan:

                # Menyimpan data sementara untuk halaman hasil
                st.session_state["data_pesanan"] = data_pesanan
                st.session_state["hasil_prediksi"] = hasil
                st.session_state["order_id"] = order_id
                st.session_state["customer_id"] = customer_id
                st.session_state["seller_id"] = seller_id

                st.success("Prediksi berhasil dan data tersimpan.")

                st.switch_page(
                    "pages/04_Prediction_Result.py"
                )

            else:
                st.error(
                    "Order ID sudah pernah digunakan. "
                    "Gunakan Order ID yang berbeda."
                )

        except Exception as e:

            st.error(
                f"Terjadi kesalahan saat memproses prediksi: {e}"
            )


# ==========================================
# 5. FOOTER
# ==========================================

st.divider()
st.caption("ShipGuard | New Prediction")
