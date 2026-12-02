
import pandas as pd
import plotly.express as px


# ==========================================
# 1. MENYIAPKAN DATA RIWAYAT
# ==========================================

def siapkan_data_visualisasi(data):

    if not data:
        return pd.DataFrame()

    df = pd.DataFrame(data)

    # Mengubah data pesanan JSON menjadi kolom
    if "data_pesanan" in df.columns:

        data_fitur = pd.json_normalize(
            df["data_pesanan"].apply(
                lambda x: __import__("json").loads(x)
                if isinstance(x, str) else x
            )
        )

        df = pd.concat(
            [
                df.drop(columns=["data_pesanan"]),
                data_fitur
            ],
            axis=1
        )

    return df


# ==========================================
# 2. GRAFIK DISTRIBUSI KATEGORI RISIKO
# ==========================================

def grafik_distribusi_risiko(df):

    if df.empty:
        return None

    urutan = ["Rendah", "Sedang", "Tinggi"]

    distribusi = (
        df["kategori_risiko"]
        .value_counts()
        .reindex(urutan, fill_value=0)
        .reset_index()
    )

    distribusi.columns = [
        "Kategori Risiko",
        "Jumlah Pesanan"
    ]

    fig = px.pie(
        distribusi,
        names="Kategori Risiko",
        values="Jumlah Pesanan",
        title="Distribusi Kategori Risiko",
        hole=0.45
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    return fig


# ==========================================
# 3. GRAFIK STATUS PREDIKSI
# ==========================================

def grafik_status_prediksi(df):

    if df.empty:
        return None

    distribusi = (
        df["prediksi"]
        .map({
            0: "Tidak Terdeteksi Berisiko Terlambat",
            1: "Terdeteksi Berisiko Terlambat"
        })
        .value_counts()
        .reset_index()
    )

    distribusi.columns = [
        "Status Prediksi",
        "Jumlah Pesanan"
    ]

    fig = px.bar(
        distribusi,
        x="Status Prediksi",
        y="Jumlah Pesanan",
        title="Perbandingan Status Prediksi",
        text="Jumlah Pesanan"
    )

    fig.update_layout(
        xaxis_title="Status Prediksi",
        yaxis_title="Jumlah Pesanan"
    )

    return fig


# ==========================================
# 4. GRAFIK PROBABILITAS KETERLAMBATAN
# ==========================================

def grafik_probabilitas(df):

    if df.empty:
        return None

    fig = px.histogram(
        df,
        x="probabilitas",
        nbins=10,
        title="Distribusi Probabilitas Keterlambatan",
        labels={
            "probabilitas": "Probabilitas Keterlambatan"
        }
    )

    fig.update_layout(
        xaxis=dict(
            tickformat=".0%"
        ),
        yaxis_title="Jumlah Pesanan"
    )

    fig.add_vline(
        x=0.31,
        line_dash="dash",
        annotation_text="Threshold 0,31"
    )

    return fig


# ==========================================
# 5. GRAFIK BIAYA PENGIRIMAN BERDASARKAN RISIKO
# ==========================================

def grafik_biaya_pengiriman(df):

    if df.empty or "total_freight" not in df.columns:
        return None

    fig = px.box(
        df,
        x="kategori_risiko",
        y="total_freight",
        category_orders={
            "kategori_risiko": [
                "Rendah", "Sedang", "Tinggi"
            ]
        },
        title="Biaya Pengiriman Berdasarkan Kategori Risiko",
        labels={
            "kategori_risiko": "Kategori Risiko",
            "total_freight": "Biaya Pengiriman"
        }
    )

    return fig
