/*
 * Mesin rekomendasi bundling.
 * Aturan yang sama dengan fungsi recommend() di notebook Part 2:
 *  - aturan "jika {A} maka B" berlaku bila semua produk A ada di keranjang dan B belum ada;
 *  - jika B muncul dari beberapa aturan, dipakai skor terbesar;
 *  - urut menurut skor (confidence) turun, seri diurut abjad;
 *  - sisa slot diisi produk terlaris (hybrid "aturan + populer").
 */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.Recommender = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  function recommend(model, basket, k) {
    k = k || 3;
    var inBasket = new Set(basket);
    var skor = model.meta.skor || 'confidence';
    var best = new Map();                       // produk -> aturan terbaik
    model.aturan.forEach(function (r) {
      if (inBasket.has(r.maka)) return;
      for (var i = 0; i < r.jika.length; i++) if (!inBasket.has(r.jika[i])) return;
      var s = r[skor];
      var cur = best.get(r.maka);
      if (!cur || s > cur[skor]) best.set(r.maka, r);
    });
    var rec = Array.from(best.values()).sort(function (a, b) {
      if (b[skor] !== a[skor]) return b[skor] - a[skor];
      return a.maka < b.maka ? -1 : a.maka > b.maka ? 1 : 0;
    }).slice(0, k).map(function (r) { return { produk: r.maka, sumber: 'aturan', aturan: r }; });

    var seen = new Set(rec.map(function (x) { return x.produk; }));
    for (var j = 0; j < model.populer.length && rec.length < k; j++) {
      var p = model.populer[j];
      if (!inBasket.has(p) && !seen.has(p)) rec.push({ produk: p, sumber: 'populer', aturan: null });
    }
    return rec;
  }

  // Paket bundling unggulan: satu produk -> satu produk, sering terjadi dan berhubungan positif.
  function paketUnggulan(model, minSupport, minLift) {
    minSupport = minSupport == null ? 0.01 : minSupport;
    minLift = minLift == null ? 1.1 : minLift;
    return model.aturan.filter(function (r) {
      return r.jika.length === 1 && r.support >= minSupport && r.lift >= minLift;
    }).sort(function (a, b) { return b.confidence - a.confidence; });
  }

  return { recommend: recommend, paketUnggulan: paketUnggulan };
});
