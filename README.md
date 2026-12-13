# Rekomendasi Paket Bundling – Streamlit

Aplikasi rekomendasi paket bundling toko roti dengan model association rule mining (FP-Growth/Apriori) dari Google Colab.
Mahasiswa: Muhammad Rafi Asidhiq · NIM 202343501448 · Kelas R7R

## File
- `app.py` – aplikasi Streamlit (antarmuka + mesin rekomendasi)
- `model_bundling.pth` – model hasil Colab (dimuat dengan `torch.load`)
- `model_bundling.json` – salinan model yang sama (cadangan bila torch tidak terpasang)
- `requirements.txt` – daftar library

## Menjalankan
```
pip install -r requirements.txt
streamlit run app.py
```
