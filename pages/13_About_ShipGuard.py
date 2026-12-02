
import streamlit as st


# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="About ShipGuard",
    page_icon="ℹ️",
    layout="wide"
)

st.title("ℹ️ About ShipGuard")

st.caption(
    "Mengenal sistem prediksi risiko keterlambatan pengiriman."
)

st.divider()


# ==========================================
# 2. IDENTITAS APLIKASI
# ==========================================

st.markdown(
    """
    # 🚚 ShipGuard

    ### Sistem Prediksi Risiko Keterlambatan Pengiriman

    ShipGuard merupakan prototipe aplikasi yang dirancang
    untuk membantu mengidentifikasi pesanan e-commerce
    yang berpotensi mengalami keterlambatan pengiriman.

    Sistem menggunakan model machine learning untuk
    menghasilkan probabilitas risiko berdasarkan
    karakteristik pesanan yang dimasukkan oleh admin.
    """
)

st.divider()


# ==========================================
# 3. LATAR BELAKANG
# ==========================================

st.subheader("Latar Belakang")

st.write(
    """
    Ketepatan waktu pengiriman merupakan salah satu aspek
    penting dalam layanan e-commerce. Keterlambatan
    pengiriman dapat memengaruhi kepuasan pelanggan
    dan kualitas layanan.

    Oleh karena itu, diperlukan pendekatan berbasis data
    yang dapat membantu mengidentifikasi pesanan yang
    berpotensi terlambat sebelum proses pengiriman selesai.

    ShipGuard dikembangkan sebagai prototipe untuk
    mendukung proses identifikasi risiko tersebut melalui
    pemanfaatan machine learning.
    """
)


# ==========================================
# 4. TUJUAN APLIKASI
# ==========================================

st.subheader("Tujuan ShipGuard")

st.markdown(
    """
    - Mengidentifikasi pesanan yang berpotensi mengalami keterlambatan.
    - Menghasilkan probabilitas risiko untuk setiap pesanan.
    - Mengelompokkan pesanan berdasarkan tingkat risiko.
    - Memberikan rekomendasi tindak lanjut berdasarkan hasil prediksi.
    - Menyediakan riwayat dan ringkasan hasil prediksi.
    """
)


st.divider()


# ==========================================
# 5. SUMBER DATA
# ==========================================

st.subheader("Sumber Data")

st.write(
    """
    Pengembangan model ShipGuard menggunakan Brazilian
    E-Commerce Public Dataset yang disediakan oleh Olist.

    Dataset tersebut berisi informasi transaksi e-commerce,
    pelanggan, penjual, produk, pembayaran, dan pengiriman.
    Data diolah menjadi data tingkat pesanan untuk
    membangun model prediksi keterlambatan.
    """
)

st.markdown(
    "[Lihat Brazilian E-Commerce Public Dataset – Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)"
)


st.divider()


# ==========================================
# 6. METODE YANG DIGUNAKAN
# ==========================================

st.subheader("Metode Machine Learning")

st.write(
    """
    ShipGuard menggunakan CatBoost sebagai model utama
    untuk memprediksi risiko keterlambatan pengiriman.

    CatBoost merupakan algoritma berbasis Gradient Boosting
    yang dirancang untuk menangani data numerik dan
    kategorikal. Kemampuan tersebut sesuai dengan
    karakteristik data pesanan e-commerce yang digunakan.
    """
)

st.markdown(
    """
    **Masukan model:**
    - Estimasi waktu pengiriman
    - Lokasi pelanggan dan penjual
    - Kategori produk
    - Berat dan harga produk
    - Biaya pengiriman
    - Informasi pembayaran
    - Waktu pemesanan

    **Keluaran model:**
    - Probabilitas keterlambatan
    - Status prediksi
    - Kategori risiko
    - Rekomendasi tindak lanjut
    """
)


st.divider()


# ==========================================
# 7. ALUR KERJA SISTEM
# ==========================================

st.subheader("Alur Kerja ShipGuard")

st.markdown(
    """
    1. Admin memasukkan informasi pesanan.
    2. Sistem memproses 13 fitur masukan.
    3. Model CatBoost menghasilkan probabilitas keterlambatan.
    4. Sistem menentukan status dan kategori risiko.
    5. Sistem menampilkan hasil dan rekomendasi.
    6. Hasil prediksi disimpan dalam database.
    7. Admin dapat melihat riwayat dan analisis prediksi.
    """
)


st.divider()


# ==========================================
# 8. BATASAN PROTOTIPE
# ==========================================

st.subheader("Batasan Prototipe")

st.markdown(
    """
    - Prediksi dilakukan berdasarkan input manual satu pesanan.
    - Sistem belum terhubung dengan API marketplace atau kurir.
    - Sistem belum menyediakan pelacakan GPS secara langsung.
    - Hasil prediksi merupakan estimasi risiko, bukan kepastian keterlambatan.
    - Kualitas prediksi bergantung pada informasi yang dimasukkan dan performa model.
    """
)


st.divider()


# ==========================================
# 9. PENUTUP
# ==========================================

st.subheader("Pengembangan")

st.write(
    """
    ShipGuard merupakan prototipe yang dikembangkan
    untuk menunjukkan penerapan machine learning
    dalam mendukung identifikasi risiko keterlambatan
    pengiriman pada layanan e-commerce.

    Pengembangan selanjutnya dapat diarahkan pada
    integrasi data pesanan secara otomatis dan
    pemantauan status pengiriman secara aktual.
    """
)

st.caption(
    "ShipGuard | Prototype Sistem Prediksi Risiko Keterlambatan Pengiriman"
)
