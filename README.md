# Rekomendasi Paket Bundling – Toko Roti

Aplikasi web (VueJS 3) yang merekomendasikan produk pendamping untuk paket bundling dari isi keranjang pelanggan.
Model: association rule mining (FP-Growth / Apriori) pada dataset *The Bread Basket* (Kaggle), dilatih di Google Colab.

Mahasiswa: Muhammad Rafi Asidhiq · NIM 202343501448 · Kelas R7R

## Isi proyek
| Path | Fungsi |
|---|---|
| `index.html`, `css/style.css`, `js/app.js` | Antarmuka (Vue 3) |
| `js/recommender.js` | Mesin rekomendasi (logika sama dengan notebook Part 2) |
| `model/model_bundling.pth` | Model hasil Colab (format `.pth`) |
| `model/model_bundling.json`, `model/model.js` | Model yang sama dalam format yang dibaca browser |
| `colab/sel_ekspor_model.py` | Sel Colab untuk mengekspor model |
| `tools/json_ke_js.py` | Mengubah JSON model menjadi `model.js` |

## Menjalankan
Buka `index.html` di browser (butuh internet karena Vue dimuat dari CDN). Tidak perlu instalasi.

## Memperbarui model dari Colab
1. Jalankan semua sel notebook Part 2, lalu tambahkan isi `colab/sel_ekspor_model.py` sebagai sel terakhir dan jalankan.
2. Dua file terunduh: `model_bundling.pth` dan `model_bundling.json`. Taruh keduanya di folder `model/`.
3. Jalankan `python tools/json_ke_js.py`.

## Akurasi model (data uji, 1.893 transaksi)
Hit@3 0,4946 dibanding 0,4851 untuk baseline "produk terlaris". Keunggulannya tipis; nilai utama aplikasi ada pada pasangan produk yang stabil (mis. Toast → Coffee, Cake ↔ Tea).
