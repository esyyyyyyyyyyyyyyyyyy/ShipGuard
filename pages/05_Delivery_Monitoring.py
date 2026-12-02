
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
    page_title="Delivery Monitoring | ShipGuard",
    page_icon="🚚",
    layout="wide"
)

st.title("🚚 Delivery Monitoring")
st.caption(
    "Pemantauan pesanan berdasarkan hasil prediksi risiko keterlambatan."
)

st.info(
    "Halaman ini memantau prioritas tindak lanjut berdasarkan prediksi "
    "model, bukan lokasi kurir atau status pengiriman secara langsung."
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
# 3. KONDISI JIKA BELUM ADA DATA
# ==========================================

if df.empty:

    st.warning(
        "Belum ada pesanan yang dapat dipantau. "
        "Silakan lakukan prediksi melalui halaman New Prediction."
    )

    st.stop()


# ==========================================
# 4. RINGKASAN PEMANTAUAN
# ==========================================

total_pesanan = len(df)

risiko_rendah = int(
    (df["kategori_risiko"] == "Rendah").sum()
)

risiko_sedang = int(
    (df["kategori_risiko"] == "Sedang").sum()
)

risiko_tinggi = int(
    (df["kategori_risiko"] == "Tinggi").sum()
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Pesanan", total_pesanan)

with col2:
    st.metric("Risiko Rendah", risiko_rendah)

with col3:
    st.metric("Risiko Sedang", risiko_sedang)

with col4:
    st.metric("Risiko Tinggi", risiko_tinggi)


st.divider()


# ==========================================
# 5. FILTER PEMANTAUAN
# ==========================================

st.subheader("Daftar Pesanan yang Dipantau")

col1, col2 = st.columns(2)

with col1:
    filter_risiko = st.selectbox(
        "Kategori Risiko",
        options=[
            "Semua",
            "Rendah",
            "Sedang",
            "Tinggi"
        ]
    )

with col2:
    pencarian = st.text_input(
        "Cari Order ID",
        placeholder="Masukkan Order ID..."
    )


df_monitor = df.copy()

if filter_risiko != "Semua":

    df_monitor = df_monitor[
        df_monitor["kategori_risiko"] == filter_risiko
    ]

if pencarian:

    df_monitor = df_monitor[
        df_monitor["order_id"].astype(str).str.contains(
            pencarian,
            case=False,
            na=False
        )
    ]


# ==========================================
# 6. URUTKAN BERDASARKAN PROBABILITAS
# ==========================================

df_monitor = df_monitor.sort_values(
    by="probabilitas",
    ascending=False
)


# ==========================================
# 7. TABEL PEMANTAUAN
# ==========================================

if not df_monitor.empty:

    tabel_monitor = df_monitor[
        [
            "order_id",
            "probabilitas",
            "status",
            "kategori_risiko",
            "waktu_prediksi"
        ]
    ].copy()

    tabel_monitor["probabilitas"] = (
        tabel_monitor["probabilitas"] * 100
    ).round(2).astype(str) + "%"

    tabel_monitor.columns = [
        "Order ID",
        "Probabilitas Keterlambatan",
        "Status Prediksi",
        "Kategori Risiko",
        "Waktu Prediksi"
    ]

    st.dataframe(
        tabel_monitor,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        f"Menampilkan {len(df_monitor)} pesanan."
    )

else:

    st.warning(
        "Tidak ada pesanan yang sesuai dengan filter."
    )


st.divider()


# ==========================================
# 8. DETAIL DAN REKOMENDASI
# ==========================================

st.subheader("Detail Pemantauan Pesanan")

if not df_monitor.empty:

    daftar_order = (
        df_monitor["order_id"].astype(str).tolist()
    )

    order_dipilih = st.selectbox(
        "Pilih pesanan",
        options=daftar_order,
        key="monitor_order"
    )

    detail = df_monitor[
        df_monitor["order_id"].astype(str) == order_dipilih
    ].iloc[0]

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("**Informasi Prediksi**")

        st.write("Order ID:", detail["order_id"])

        st.write(
            "Probabilitas Keterlambatan:",
            f"{detail['probabilitas'] * 100:.2f}%"
        )

        st.write(
            "Kategori Risiko:",
            detail["kategori_risiko"]
        )

        st.write(
            "Waktu Prediksi:",
            detail["waktu_prediksi"]
        )

    with col2:

        st.markdown("**Prioritas Pemantauan**")

        if detail["kategori_risiko"] == "Tinggi":

            st.error(
                "Prioritas tinggi: pesanan perlu mendapatkan "
                "perhatian dan pemeriksaan lebih lanjut."
            )

        elif detail["kategori_risiko"] == "Sedang":

            st.warning(
                "Prioritas sedang: pesanan perlu dipantau "
                "secara berkala."
            )

        else:

            st.success(
                "Prioritas rendah: pemantauan rutin dapat dilanjutkan."
            )

    # Mengambil rekomendasi dari database
    rekomendasi = detail["rekomendasi"]

    st.markdown("**Rekomendasi Sistem**")
    st.write(rekomendasi)

    with st.expander("Lihat Informasi Fitur Pesanan"):

        fitur_pesanan = json.loads(
            detail["data_pesanan"]
        )

        st.json(fitur_pesanan)


st.divider()


# ==========================================
# 9. CATATAN PEMANTAUAN
# ==========================================

st.subheader("Catatan Pemantauan")

st.write(
    "Informasi pada halaman ini berasal dari hasil prediksi "
    "yang tersimpan di database ShipGuard. Kategori risiko "
    "menunjukkan tingkat prioritas pemantauan berdasarkan "
    "probabilitas yang dihasilkan model."
)

st.caption(
    "ShipGuard | Delivery Monitoring"
)
