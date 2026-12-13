# ===== Part 3: ekspor model untuk aplikasi =====
# Jalankan SETELAH semua sel Part 2 (butuh variabel: rules, trainval, pop_tv, b_ms, b_mc, b_sc, res_test, lo, hi)
import json, torch

aturan = []
for A, C, sup, conf, lift in zip(rules['antecedents'], rules['consequents'],
                                 rules['support'], rules['confidence'], rules['lift']):
    if len(C) == 1:                      # hanya aturan "beberapa produk -> satu produk"
        aturan.append({'jika': sorted(A), 'maka': next(iter(C)),
                       'support': round(float(sup), 6),
                       'confidence': round(float(conf), 6),
                       'lift': round(float(lift), 6)})

model = {
    'meta': {
        'nama': 'Rekomendasi Paket Bundling (Association Rule Mining)',
        'algoritma': 'FP-Growth (hasil identik dengan Apriori)',
        'min_support': b_ms, 'min_confidence': b_mc, 'skor': b_sc,
        'jumlah_transaksi_latih': int(len(trainval)),
        'jumlah_aturan': len(aturan),
        'hit_at_1_uji': round(float(res_test['Hit@1 rules+populer']), 4),
        'hit_at_3_uji': round(float(res_test['Hit@3 rules+populer']), 4),
        'hit_at_3_baseline_populer': round(float(res_test['Hit@3 baseline populer']), 4),
        'coverage_uji': round(float(res_test['coverage']), 4),
        'ci95_keunggulan_hit3': [round(float(lo), 4), round(float(hi), 4)],
    },
    'produk': sorted(trainval.columns),
    'populer': pop_tv,                                                   # urutan produk terlaris
    'jumlah_beli': {p: int(v) for p, v in trainval.sum().items()},       # frekuensi tiap produk
    'aturan': aturan,
}

torch.save(model, 'model_bundling.pth')              # format .pth sesuai ketentuan tugas
with open('model_bundling.json', 'w', encoding='utf-8') as f:   # versi yang dibaca aplikasi web
    json.dump(model, f, ensure_ascii=False, separators=(',', ':'))
print('Tersimpan: model_bundling.pth dan model_bundling.json |', len(aturan), 'aturan,', len(model['produk']), 'produk')

try:
    from google.colab import files
    files.download('model_bundling.pth'); files.download('model_bundling.json')
except ImportError:
    pass
