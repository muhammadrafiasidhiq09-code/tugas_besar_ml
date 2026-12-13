# Rekomendasi Paket Bundling – Toko Roti

Aplikasi web (VueJS 3) yang merekomendasikan produk pendamping untuk paket bundling dari isi keranjang pelanggan.
Model: association rule mining (FP-Growth / Apriori) pada dataset *The Bread Basket* (Kaggle), dilatih di Google Colab.

Mahasiswa: Muhammad Rafi Asidhiq · NIM 202343501448 · Kelas R7R

## Isi repository
| File | Fungsi |
|---|---|
| `index.html`, `style.css`, `app.js` | Antarmuka (Vue 3) |
| `recommender.js` | Mesin rekomendasi (logika sama dengan notebook Part 2) |
| `model_bundling.pth` | Model hasil Colab (format `.pth`) |
| `model_bundling.json`, `model.js` | Model yang sama dalam format yang dibaca browser |
| `sel_ekspor_model.py` | Sel Colab untuk mengekspor model |
| `json_ke_js.py` | Mengubah JSON model menjadi `model.js` |

## Menjalankan
Unduh semua file ke satu folder, lalu buka `index.html` di browser (butuh internet karena Vue dimuat dari CDN).

## Akurasi model (data uji, 1.893 transaksi)
Hit@3 0,4946 dibanding 0,4851 untuk baseline "produk terlaris". Keunggulannya tipis; nilai utama aplikasi ada pada pasangan produk yang stabil (mis. Toast → Coffee, Cake ↔ Tea).
