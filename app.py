
import streamlit as st
from utils.database import inisialisasi_database

# ==========================================
# KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="ShipGuard",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# INISIALISASI DATABASE
# ==========================================

inisialisasi_database()

# ==========================================
# STYLE APLIKASI
# ==========================================

st.markdown("""
<style>
    .main {
        background-color: #f7f9fc;
    }

    .hero {
        background: linear-gradient(120deg, #12345a, #2471a3);
        padding: 45px 35px;
        border-radius: 16px;
        color: white;
        margin-bottom: 25px;
    }

    .hero h1 {
        color: white;
        font-size: 42px;
        margin-bottom: 10px;
    }

    .hero p {
        color: #eaf2f8;
        font-size: 17px;
    }

    .info-card {
        background-color: white;
        padding: 22px;
        border-radius: 12px;
        border: 1px solid #e5eaf0;
        min-height: 160px;
    }

    .info-card h3 {
        color: #12345a;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:
    st.title("📦 ShipGuard")
    st.caption("Delivery Risk Prediction System")
    st.divider()

    st.markdown("### Sistem Prediksi")
    st.write(
        "ShipGuard membantu mengidentifikasi "
        "pesanan yang berpotensi mengalami keterlambatan."
    )

    st.divider()
    st.caption("Prototype Project")
    st.caption("CatBoost Native Optimized")

# ==========================================
# WELCOME PAGE
# ==========================================

st.markdown("""
<div class="hero">
    <h1>Welcome to ShipGuard</h1>
    <p>
        Sistem Prediksi Risiko Keterlambatan Pengiriman
        pada E-Commerce
    </p>
    <p>
        Membantu mengidentifikasi pesanan berisiko terlambat
        melalui analisis data dan model Machine Learning.
    </p>
</div>
""", unsafe_allow_html=True)

st.subheader("Mengenal ShipGuard")

st.write("""
ShipGuard merupakan prototipe sistem prediksi yang dirancang
untuk membantu admin mengidentifikasi potensi keterlambatan
pengiriman pesanan e-commerce.

Sistem menggunakan model **CatBoost Native Optimized**
yang telah melalui proses pelatihan dan evaluasi. Berdasarkan
informasi pesanan yang dimasukkan, sistem menghasilkan
probabilitas keterlambatan, status prediksi, kategori risiko,
serta rekomendasi tindakan.
""")

st.divider()

# ==========================================
# FITUR UTAMA
# ==========================================

st.subheader("Fitur Utama")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="info-card">
        <h3>📋 Manajemen Pesanan</h3>
        <p>
            Mengelola dan melihat informasi pesanan
            beserta hasil prediksinya.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card">
        <h3>🔍 Prediksi Risiko</h3>
        <p>
            Menganalisis informasi pesanan untuk
            memperkirakan risiko keterlambatan.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="info-card">
        <h3>📊 Analisis dan Monitoring</h3>
        <p>
            Menampilkan riwayat prediksi, distribusi
            risiko, dan informasi performa model.
        </p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ==========================================
# ALUR PENGGUNAAN
# ==========================================

st.subheader("Bagaimana ShipGuard Bekerja?")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("### 01")
    st.write("**Input Pesanan**")
    st.caption("Admin memasukkan informasi pesanan.")

with col2:
    st.markdown("### 02")
    st.write("**Analisis Model**")
    st.caption("Model CatBoost memproses data pesanan.")

with col3:
    st.markdown("### 03")
    st.write("**Hasil Prediksi**")
    st.caption("Sistem menampilkan probabilitas dan kategori risiko.")

with col4:
    st.markdown("### 04")
    st.write("**Tindakan**")
    st.caption("Admin memperoleh rekomendasi penanganan.")

st.divider()

st.caption(
    "ShipGuard | Prototype Sistem Prediksi Risiko "
    "Keterlambatan Pengiriman E-Commerce"
)
