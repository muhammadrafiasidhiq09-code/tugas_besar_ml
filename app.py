"""Aplikasi Rekomendasi Paket Bundling (Streamlit).

Model: association rule mining (FP-Growth/Apriori) yang dilatih di Google Colab
dan disimpan sebagai model_bundling.pth.
Jalankan:  streamlit run app.py
"""
import json
from pathlib import Path

import pandas as pd
import streamlit as st

try:
    import torch
except ImportError:          # torch tidak terpasang -> pakai salinan JSON dari model yang sama
    torch = None

FOLDER = Path(__file__).parent

st.set_page_config(page_title="Rekomendasi Paket Bundling", page_icon="🥐", layout="wide")


# ---------------------------------------------------------------- model
@st.cache_resource
def muat_model():
    """Muat model dari file .pth (hasil Colab). Bila torch tidak ada, pakai JSON."""
    pth = FOLDER / "model_bundling.pth"
    if torch is not None and pth.exists():
        model = torch.load(pth, map_location="cpu", weights_only=False)
        return model, "model_bundling.pth"
    with open(FOLDER / "model_bundling.json", encoding="utf-8") as f:
        return json.load(f), "model_bundling.json"


def rekomendasi(model, keranjang, k=3):
    """Aturan sama dengan fungsi recommend() di notebook Part 2 (aturan + produk terlaris)."""
    di_keranjang = set(keranjang)
    skor = model["meta"].get("skor", "confidence")
    terbaik = {}
    for r in model["aturan"]:
        if r["maka"] in di_keranjang or not set(r["jika"]) <= di_keranjang:
            continue
        if r["maka"] not in terbaik or r[skor] > terbaik[r["maka"]][skor]:
            terbaik[r["maka"]] = r
    urut = sorted(terbaik.values(), key=lambda r: (-r[skor], r["maka"]))[:k]
    hasil = [{"produk": r["maka"], "sumber": "aturan", "aturan": r} for r in urut]
    sudah = {h["produk"] for h in hasil}
    for p in model["populer"]:
        if len(hasil) >= k:
            break
        if p not in di_keranjang and p not in sudah:
            hasil.append({"produk": p, "sumber": "populer", "aturan": None})
    return hasil


def paket_unggulan(model, min_support, min_lift):
    baris = [
        {"Jika beli": r["jika"][0], "Maka juga beli": r["maka"],
         "Support (%)": round(r["support"] * 100, 2),
         "Confidence (%)": round(r["confidence"] * 100, 1),
         "Lift": round(r["lift"], 2)}
        for r in model["aturan"]
        if len(r["jika"]) == 1 and r["support"] >= min_support and r["lift"] >= min_lift
    ]
    return pd.DataFrame(baris).sort_values("Confidence (%)", ascending=False, ignore_index=True) if baris else pd.DataFrame()


def persen(x, digit=1):
    return f"{x * 100:.{digit}f}".replace(".", ",") + "%"


# ---------------------------------------------------------------- tampilan
model, sumber_model = muat_model()
meta = model["meta"]

st.title("🥐 Rekomendasi Paket Bundling")
st.caption("Tugas Besar Machine Learning · Part 3 · Muhammad Rafi Asidhiq · 202343501448 · R7R")

tab1, tab2, tab3 = st.tabs(["Rekomendasi", "Paket unggulan", "Tentang model"])

with tab1:
    kiri, kanan = st.columns(2)
    with kiri:
        st.subheader("1. Keranjang pelanggan")
        keranjang = st.multiselect(
            "Pilih produk yang dibeli (diurutkan dari yang paling laris)",
            options=model["populer"],
            placeholder="mis. Toast, Cake, Medialuna",
        )
        st.caption(f"{len(model['produk'])} produk tersedia. Kosongkan untuk melihat produk terlaris.")

    with kanan:
        st.subheader("2. Rekomendasi produk")
        hasil = rekomendasi(model, keranjang, 3)
        if not keranjang:
            st.info("Keranjang kosong, jadi yang tampil adalah produk terlaris.")
        for i, h in enumerate(hasil, 1):
            r = h["aturan"]
            with st.container(border=True):
                st.markdown(f"**{i}. {h['produk']}** &nbsp; "
                            + ("`dari aturan asosiasi`" if r else "`produk terlaris`"))
                if r:
                    st.progress(min(r["confidence"], 1.0), text=f"Confidence {persen(r['confidence'])}")
                    st.write(f"{persen(r['confidence'])} pelanggan yang membeli **{' + '.join(r['jika'])}** "
                             f"juga membeli **{h['produk']}**. Lift {r['lift']:.2f}, support {persen(r['support'])}.")
                    if r["lift"] < 1:
                        st.warning("Lift di bawah 1: pasangan ini justru lebih jarang dibeli bersamaan daripada kebetulan.")
                else:
                    st.caption("Tidak ada aturan yang cocok, jadi ditampilkan produk yang paling banyak dibeli.")
        if keranjang and hasil:
            st.success(f"Usulan paket bundling: **{' + '.join(keranjang)} + {hasil[0]['produk']}**")

with tab2:
    st.subheader("Paket bundling unggulan")
    st.write("Pasangan satu produk ke satu produk yang sering terjadi dan berhubungan positif (lift di atas 1).")
    c1, c2 = st.columns(2)
    min_support = c1.select_slider("Minimal support", options=[0.005, 0.01, 0.02, 0.03], value=0.01,
                                   format_func=lambda x: persen(x))
    min_lift = c2.select_slider("Minimal lift", options=[1.0, 1.1, 1.3, 1.5], value=1.1)
    tabel = paket_unggulan(model, min_support, min_lift)
    st.caption(f"{len(tabel)} pasangan, urut dari confidence tertinggi.")
    st.dataframe(tabel, width="stretch", hide_index=True)

with tab3:
    st.subheader("Tentang model")
    st.write("Model dibuat di Google Colab dengan **association rule mining** (Apriori dan FP-Growth, hasilnya identik) "
             "pada data transaksi toko roti *The Bread Basket* (Edinburgh, 30 Okt 2016 – 9 Apr 2017).")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Aturan", meta["jumlah_aturan"])
    m2.metric("Hit@3 data uji", persen(meta["hit_at_3_uji"]))
    m3.metric("Hit@3 baseline populer", persen(meta["hit_at_3_baseline_populer"]))
    m4.metric("Coverage data uji", persen(meta["coverage_uji"]))
    st.markdown(
        f"- Hyperparameter terpilih: min_support = {meta['min_support']}, min_confidence = {meta['min_confidence']}, "
        f"skor = {meta['skor']}\n"
        f"- Dilatih pada {meta['jumlah_transaksi_latih']:,} transaksi (train + validasi), diuji pada transaksi terbaru.\n"
        f"- Model dimuat dari: `{sumber_model}`"
    )
    lo, hi = meta["ci95_keunggulan_hit3"]
    st.info("Catatan jujur: keunggulan model atas baseline \"selalu rekomendasikan produk terlaris\" hanya sekitar "
            f"1 poin Hit@3 (selang kepercayaan 95%: {lo * 100:.1f} sampai {hi * 100:.1f} poin). "
            "Nilai utama aplikasi ada pada pasangan produk yang spesifik dan stabil di tab Paket unggulan.")
