(function () {
  var model = window.MODEL;

  Vue.createApp({
    data: function () {
      return {
        model: model,
        tab: 'rekomendasi',
        tabs: [
          { id: 'rekomendasi', label: 'Rekomendasi' },
          { id: 'paket', label: 'Paket unggulan' },
          { id: 'model', label: 'Tentang model' }
        ],
        keranjang: [],
        cari: '',
        contoh: [['Toast'], ['Cake'], ['Medialuna', 'Pastry']],
        fSupport: 0.01,
        fLift: 1.1
      };
    },
    computed: {
      rekomendasi: function () { return Recommender.recommend(this.model, this.keranjang, 3); },
      produkTersaring: function () {
        var q = this.cari.toLowerCase();
        return this.model.populer.filter(function (p) { return !q || p.toLowerCase().indexOf(q) !== -1; });
      },
      teksCI: function () {
        return this.model.meta.ci95_keunggulan_hit3.map(function (x) { return (x * 100).toFixed(1).replace('.', ',') + ' poin'; }).join(' sampai ');
      },
      paket: function () { return Recommender.paketUnggulan(this.model, this.fSupport, this.fLift); }
    },
    methods: {
      dipilih: function (p) { return this.keranjang.indexOf(p) !== -1; },
      toggle: function (p) {
        var i = this.keranjang.indexOf(p);
        if (i === -1) this.keranjang.push(p); else this.keranjang.splice(i, 1);
      },
      coba: function (r) { this.keranjang = r.jika.slice(); this.tab = 'rekomendasi'; window.scrollTo({ top: 0, behavior: 'smooth' }); },
      persen: function (x) { return (x * 100).toLocaleString('id-ID', { maximumFractionDigits: 1, minimumFractionDigits: 1 }) + '%'; },
      angka: function (x) { return x.toLocaleString('id-ID', { maximumFractionDigits: 2, minimumFractionDigits: 2 }); }
    }
  }).mount('#app');
})();
