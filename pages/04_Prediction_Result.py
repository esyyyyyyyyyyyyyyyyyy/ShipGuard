
import sys
import streamlit as st

sys.path.append("/content/ShipGuard")


# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Prediction Result | ShipGuard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Prediction Result")
st.caption(
    "Hasil analisis risiko keterlambatan pengiriman berdasarkan model CatBoost."
)

st.divider()


# ==========================================
# 2. MEMERIKSA HASIL PREDIKSI
# ==========================================

if "hasil_prediksi" not in st.session_state:

    st.warning(
        "Belum ada hasil prediksi. Silakan lakukan prediksi "
        "terlebih dahulu melalui halaman New Prediction."
    )

    if st.button("Kembali ke New Prediction"):
        st.switch_page("pages/03_New_Prediction.py")

    st.stop()


# ==========================================
# 3. MENGAMBIL DATA HASIL PREDIKSI
# ==========================================

hasil = st.session_state["hasil_prediksi"]
data_pesanan = st.session_state["data_pesanan"]

order_id = st.session_state["order_id"]
customer_id = st.session_state["customer_id"]
seller_id = st.session_state["seller_id"]

probabilitas = hasil["probabilitas"]
prediksi = hasil["prediksi"]
status = hasil["status"]
kategori_risiko = hasil["kategori_risiko"]
rekomendasi = hasil["rekomendasi"]


# ==========================================
# 4. STATUS HASIL PREDIKSI
# ==========================================

st.subheader("Hasil Prediksi Pesanan")

if prediksi == 1:
    st.error("⚠️ Pesanan Terdeteksi Berisiko Terlambat")
else:
    st.success("✅ Pesanan Tidak Terdeteksi Berisiko Terlambat")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Probabilitas Keterlambatan",
        f"{probabilitas * 100:.2f}%"
    )

with col2:
    st.metric(
        "Kategori Risiko",
        kategori_risiko
    )

with col3:
    st.metric(
        "Ambang Keputusan Model",
        "31%"
    )


st.divider()


# ==========================================
# 5. VISUALISASI PROBABILITAS
# ==========================================

st.subheader("Analisis Probabilitas")

col1, col2 = st.columns([2, 1])

with col1:

    st.write("Probabilitas keterlambatan pesanan")

    st.progress(
        min(max(float(probabilitas), 0.0), 1.0)
    )

    st.caption(
        f"Nilai probabilitas: {probabilitas * 100:.2f}%"
    )

with col2:

    st.write("Kategori Risiko")

    if kategori_risiko == "Rendah":
        st.success("Risiko Rendah")

    elif kategori_risiko == "Sedang":
        st.warning("Risiko Sedang")

    else:
        st.error("Risiko Tinggi")


st.divider()


# ==========================================
# 6. INTERPRETASI HASIL
# ==========================================

st.subheader("Interpretasi Hasil")

if prediksi == 1:

    st.write(
        f"Model memperkirakan probabilitas keterlambatan sebesar "
        f"**{probabilitas * 100:.2f}%**. Nilai ini mencapai atau "
        f"melampaui ambang keputusan 31%, sehingga pesanan "
        f"terdeteksi berisiko terlambat."
    )

else:

    st.write(
        f"Model memperkirakan probabilitas keterlambatan sebesar "
        f"**{probabilitas * 100:.2f}%**. Nilai ini berada di bawah "
        f"ambang keputusan 31%, sehingga pesanan tidak terdeteksi "
        f"berisiko terlambat oleh model."
    )


st.divider()


# ==========================================
# 7. REKOMENDASI TINDAKAN
# ==========================================

st.subheader("Rekomendasi Tindakan")

if kategori_risiko == "Rendah":
    st.success(rekomendasi)

elif kategori_risiko == "Sedang":
    st.warning(rekomendasi)

else:
    st.error(rekomendasi)


st.divider()


# ==========================================
# 8. INFORMASI PESANAN
# ==========================================

st.subheader("Informasi Pesanan")

col1, col2 = st.columns(2)

with col1:
    st.write("**Order ID:**", order_id)
    st.write("**Customer ID:**", customer_id)
    st.write("**Seller ID:**", seller_id)

with col2:
    st.write(
        "**Estimasi Pengiriman:**",
        f"{data_pesanan['estimated_delivery_days']} hari"
    )
    st.write(
        "**Negara Bagian Pelanggan:**",
        data_pesanan["customer_state"]
    )
    st.write(
        "**Negara Bagian Penjual:**",
        data_pesanan["seller_state"]
    )


with st.expander("Lihat Seluruh Fitur yang Digunakan Model"):

    st.json(data_pesanan)


st.divider()


# ==========================================
# 9. NAVIGASI
# ==========================================

col1, col2 = st.columns(2)

with col1:
    if st.button(
        "➕ Buat Prediksi Baru",
        use_container_width=True
    ):
        st.switch_page("pages/03_New_Prediction.py")

with col2:
    if st.button(
        "📦 Lihat Orders Management",
        use_container_width=True
    ):
        st.switch_page("pages/02_Orders_Management.py")


st.divider()
st.caption("ShipGuard | Prediction Result")
