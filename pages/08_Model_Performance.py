
import sys
import json
import streamlit as st
import pandas as pd
import plotly.express as px

sys.path.append("/content/ShipGuard")

from utils.prediction import metadata


# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Model Performance | ShipGuard",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 Model Performance")
st.caption(
    "Evaluasi performa model machine learning "
    "yang digunakan dalam sistem ShipGuard."
)

st.divider()


# ==========================================
# 2. INFORMASI MODEL
# ==========================================

nama_model = metadata.get(
    "nama_model",
    "CatBoost Optimized"
)

threshold = metadata.get(
    "threshold",
    0.31
)

pr_auc = metadata.get(
    "pr_auc_validation",
    None
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Model Utama",
    nama_model
)

col2.metric(
    "PR-AUC Validasi",
    f"{pr_auc:.6f}" if pr_auc is not None else "Belum tersedia"
)

col3.metric(
    "Threshold Klasifikasi",
    f"{threshold:.2f}"
)

st.divider()


# ==========================================
# 3. PERBANDINGAN MODEL
# ==========================================

st.subheader("Perbandingan Performa Model")

data_model = pd.DataFrame({
    "Model": [
        "CatBoost Native Optimized",
        "Gradient Boosting",
        "CatBoost Baseline",
        "Random Forest"
    ],
    "PR-AUC": [
        0.111887,
        0.100288,
        0.092524,
        0.079999
    ]
})

data_model = data_model.sort_values(
    by="PR-AUC",
    ascending=False
)

fig_model = px.bar(
    data_model,
    x="Model",
    y="PR-AUC",
    text_auto=".6f",
    title="Perbandingan PR-AUC pada Data Validasi"
)

fig_model.update_layout(
    xaxis_title="Model",
    yaxis_title="PR-AUC",
    yaxis_range=[0, 0.13]
)

st.plotly_chart(
    fig_model,
    use_container_width=True
)


# ==========================================
# 4. INFORMASI THRESHOLD
# ==========================================

st.subheader("Threshold Klasifikasi")

st.write(
    f"Threshold yang digunakan dalam sistem adalah "
    f"**{threshold:.2f} ({threshold * 100:.0f}%)**."
)

st.write(
    "Jika probabilitas prediksi mencapai atau melebihi "
    "threshold tersebut, pesanan diklasifikasikan sebagai "
    "terdeteksi berisiko terlambat. Jika berada di bawah "
    "threshold, pesanan diklasifikasikan sebagai tidak "
    "terdeteksi berisiko terlambat."
)


# ==========================================
# 5. PENJELASAN EVALUASI
# ==========================================

st.subheader("Interpretasi Evaluasi Model")

st.markdown("""
**Mengapa menggunakan PR-AUC?**

Dataset ShipGuard memiliki distribusi kelas yang tidak seimbang.
Jumlah pesanan yang terlambat jauh lebih sedikit dibandingkan
pesanan yang tidak terlambat.

Oleh karena itu, PR-AUC digunakan untuk menilai kemampuan model
dalam mengidentifikasi kelas keterlambatan dengan memperhatikan
precision dan recall.

**Hasil perbandingan:**

CatBoost Native Optimized memperoleh PR-AUC validasi sebesar
0,111887 dan menjadi model dengan nilai tertinggi di antara
model yang dibandingkan pada eksperimen ini.
""")

st.info(
    "Nilai PR-AUC yang ditampilkan merupakan hasil evaluasi "
    "eksperimen pada data validasi, bukan akurasi prediksi "
    "dari pesanan yang dimasukkan melalui aplikasi."
)


# ==========================================
# 6. FITUR MODEL
# ==========================================

st.subheader("Informasi Fitur Model")

fitur = metadata.get("fitur", [])

fitur_kategorikal = metadata.get(
    "fitur_kategorikal",
    []
)

fitur_numerik = metadata.get(
    "fitur_numerik",
    []
)

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Fitur Numerik**")
    st.write(fitur_numerik)

with col2:
    st.markdown("**Fitur Kategorikal**")
    st.write(fitur_kategorikal)

st.write(
    f"Total fitur yang digunakan: **{len(fitur)} fitur**"
)

with st.expander("Lihat seluruh fitur model"):
    st.write(fitur)


# ==========================================
# 7. INFORMASI MODEL
# ==========================================

st.subheader("Ringkasan Model")

st.write(
    "ShipGuard menggunakan CatBoost sebagai model utama "
    "untuk memprediksi risiko keterlambatan pengiriman "
    "berdasarkan karakteristik pesanan."
)

st.write(
    "Model menerima 13 fitur masukan yang terdiri atas "
    "informasi estimasi pengiriman, lokasi pelanggan dan "
    "penjual, kategori produk, berat, harga, ongkos kirim, "
    "pembayaran, serta waktu pemesanan."
)

st.caption("ShipGuard | Model Performance")
