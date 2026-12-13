"""Ubah model/model_bundling.json menjadi model/model.js (dipakai index.html agar bisa dibuka tanpa server).
Jalankan dari folder utama proyek:  python tools/json_ke_js.py
"""
import pathlib
akar = pathlib.Path(__file__).resolve().parent.parent
isi = (akar / 'model' / 'model_bundling.json').read_text(encoding='utf-8')
(akar / 'model' / 'model.js').write_text(
    '// Dibuat dari model_bundling.json (hasil Google Colab). Jangan diedit manual.\nwindow.MODEL = ' + isi + ';\n',
    encoding='utf-8')
print('model/model.js diperbarui')
