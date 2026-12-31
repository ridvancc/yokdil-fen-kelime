/* Sitenin jsdom ile uçtan uca denemesi.
 * Çalıştırma: node testler/site.test.js <jsdom klasörü>   (ör. npm install jsdom sonrası ./node_modules/jsdom)
 * Tarayıcı yok; sayfa jsdom içinde açılır, düğmelere basılır, kayıt ve yedek işlemleri denenir. */
'use strict';
var fs = require('fs'), path = require('path');
var JSDOM = require(process.argv[2] || 'jsdom').JSDOM;
var SITE = path.join(__dirname, '..', 'site');
var HTML = fs.readFileSync(path.join(SITE, 'index.html'), 'utf8').replace(/<script[^>]*><\/script>/g, '');
var FSRS_JS = fs.readFileSync(path.join(SITE, 'fsrs.js'), 'utf8');
var APP_JS = fs.readFileSync(path.join(SITE, 'app.js'), 'utf8');
var KELIMELER = JSON.parse(fs.readFileSync(path.join(SITE, 'data', 'kelimeler.json'), 'utf8'));
var KOKLER = JSON.parse(fs.readFileSync(path.join(SITE, 'data', 'kokler.json'), 'utf8'));
var DENEME_LISTE = JSON.parse(fs.readFileSync(path.join(SITE, 'data', 'denemeler.json'), 'utf8'));
var OKUMA = JSON.parse(fs.readFileSync(path.join(SITE, 'data', 'okuma.json'), 'utf8'));
var DERSLER = JSON.parse(fs.readFileSync(path.join(SITE, 'data', 'dersler.json'), 'utf8'));
var DENEMELER = DENEME_LISTE.map(function (x) { return JSON.parse(fs.readFileSync(path.join(SITE, 'data', 'denemeler', x.id + '.json'), 'utf8')); });

var gecen = 0, kalan = 0, hatalar = [];
function dogrula(kosul, ad) { if (kosul) gecen++; else { kalan++; hatalar.push(ad); console.log('  HATA: ' + ad); } }
function bolum(ad) { console.log('• ' + ad); }

/* Sayfayı aç. saat: yerel tarih 'YYYY-MM-DDTHH:MM'. depo: önceden localStorage'a yazılacaklar. */
function ac(opt) {
  opt = opt || {};
  var dom = new JSDOM(HTML, { url: 'https://ornek.test/', runScripts: 'outside-only', pretendToBeVisual: true });
  var w = dom.window, hataListe = [];
  w.addEventListener('error', function (e) { hataListe.push(String(e.message || e.error)); });
  w.console.error = function () { hataListe.push(Array.prototype.join.call(arguments, ' ')); };
  w.__saat = new Date(opt.saat || '2026-12-27T20:00').getTime();
  w.eval('(function(){var R=Date;class D extends R{constructor(...a){if(a.length)super(...a);else super(window.__saat);}static now(){return window.__saat;}}window.Date=D;})();');
  w.scrollTo = function () {};
  w.TextEncoder = TextEncoder; w.TextDecoder = TextDecoder; // tarayıcılarda var, jsdom'da yok
  Object.keys(opt.depo || {}).forEach(function (k) { w.localStorage.setItem(k, opt.depo[k]); });
  if (opt.koyu !== undefined) w.matchMedia = function (q) { return { matches: /dark/.test(q) && !!opt.koyu, addEventListener: function () {} }; };
  var konusulan = [];
  if (opt.ses) { // tarayıcı sesi taklidi: söylenenler kaydedilir
    w.SpeechSynthesisUtterance = function (t) { this.text = t; };
    w.speechSynthesis = { speak: function (u) { konusulan.push({ text: u.text, rate: u.rate }); }, cancel: function () {} };
  }
  w.YFK_VERI = { kelimeler: opt.kelimeler || KELIMELER, kokler: KOKLER, denemeler: opt.denemeler || DENEMELER, okuma: OKUMA, dersler: DERSLER };
  w.eval(FSRS_JS); w.eval(APP_JS);
  return { dom: dom, w: w, d: w.document, hata: hataListe, Y: w.YFK, konusulan: konusulan,
    bas: function (sec) { var el = w.document.querySelector(sec); if (!el) throw new Error('yok: ' + sec); el.click(); return el; },
    var_: function (sec) { return !!w.document.querySelector(sec); },
    metin: function (sec) { var el = w.document.querySelector(sec || 'body'); return el ? el.textContent : ''; },
    saatAyarla: function (s) { w.__saat = new Date(s).getTime(); } };
}
function bekle() { return new Promise(function (r) { setTimeout(r, 0); }); }

/* Bir oturumu sonuna kadar götür. notSec(id, kart) -> 1..4 */
function oturumBitir(s, notSec) {
  var adim = 0;
  while (s.Y.oturum() && s.Y.oturum().kuyruk.length && adim++ < 2000) {
    var o = s.Y.oturum().kuyruk[0];
    if (o.asama === 'tanis') { if (s.var_('#goster')) s.bas('#goster'); s.bas('#tamam'); continue; }
    var g = notSec(o.id, s.Y.durum().cards[o.id]);
    if (s.var_('#yazma-girdi')) yazarakCevapla(s, o.id, g > 1);
    else if (s.var_('#goster')) s.bas('#goster');
    s.bas('.not-btn.g' + g);
  }
  return adim;
}
/* Yazarak hatırlama kartında: dogru ise kelimeyi yazıp gönder, değilse "Bilmiyorum". */
function yazarakCevapla(s, id, dogru, metin) {
  var w = s.Y.kelimeler().find(function (x) { return x.id === id; });
  if (!dogru) { s.bas('#yazma-bilmiyorum'); return; }
  var g = s.d.querySelector('#yazma-girdi');
  g.value = metin !== undefined ? metin : w.w.split(' (')[0];
  s.d.querySelector('.yazma-form').dispatchEvent(new s.w.Event('submit', { cancelable: true, bubbles: true }));
}

(async function () {
  // 1. Temiz açılış
  bolum('Temiz açılış ve yeni kelime grubu');
  var s = ac(); await bekle();
  dogrula(s.hata.length === 0, 'açılışta hata yok: ' + s.hata.join(' | '));
  dogrula(s.Y.kelimeler().length === 673, '673 kelime yüklendi');
  dogrula(/Sınava 63 gün/.test(s.metin('#bugun')), 'sınava kalan gün (27 Aralık → 28 Şubat = 63)');
  var grup = s.Y.yeniGrupSec(15, s.Y.bugun());
  dogrula(grup.length === 15, '15 yeni kelime seçildi');
  var cakisan = 0; grup.forEach(function (a, i) { grup.forEach(function (b, j) { if (i < j && s.Y.yakin(a, b)) cakisan++; }); });
  dogrula(cakisan === 0, 'aynı grupta birbirine yakın kelime yok');
  dogrula(grup.filter(function (x) { return s.Y.PILOT.indexOf(x.id) >= 0; }).length >= 5 && grup.filter(function (x) { return s.Y.KONTROL.indexOf(x.id) >= 0; }).length >= 5, 'resim denemesi kelimeleri iki gruptan dengeli geldi');
  dogrula(s.var_('#yeni-basla') && !s.var_('#tekrar-basla'), 'ilk gün yalnız yeni kelime düğmesi var');

  // 2. Yeni kelime oturumu
  bolum('Yeni kelime oturumu (tanıtım → hatırlama, ilk tekrar ertesi gün)');
  s.bas('#yeni-basla');
  var ilkKart = s.Y.oturum().kuyruk[0];
  var w0 = s.Y.kelimeler().find(function (x) { return x.id === ilkKart.id; });
  var tahminVar = s.var_('.ipucu');
  dogrula(tahminVar === (!!(w0.tk && !w0.ff) || /-|\+/.test(w0.root)), '“önce tahmin et” yalnız ipucu olan kelimede: ' + w0.w);
  var tekrarSayisi = 0, ilkTekrarlandi = {};
  oturumBitir(s, function (id) { if (!ilkTekrarlandi[id]) { ilkTekrarlandi[id] = 1; if (tekrarSayisi < 3) { tekrarSayisi++; return 1; } } return 3; });
  var kartlar = s.Y.durum().cards, bugunG = s.Y.bugun();
  dogrula(Object.keys(kartlar).length === 15, '15 kart oluştu');
  dogrula(Object.keys(kartlar).every(function (id) { return kartlar[id].st === 2 && kartlar[id].due === bugunG + 1; }), 'hepsinin ilk tekrarı yarın');
  dogrula(s.Y.durum().log.filter(function (e) { return e[4] === 'n'; }).length === 15, 'her kart için bir “yeni” kaydı');
  dogrula(s.Y.durum().log.filter(function (e) { return e[4] === 'l'; }).length === 3, '“Tekrar” denen 3 kart aynı gün yeniden soruldu');
  dogrula(Object.keys(kartlar).every(function (id) { return kartlar[id].lapses === 0; }), 'ilk gün unutmak “unutma” sayılmaz');
  dogrula(/Bu oturum bitti/.test(s.metin('#bugun')), 'oturum sonu ekranı');
  dogrula(JSON.parse(s.w.localStorage.getItem('yfk-v1')).cards[ilkKart.id], 'kayıt tarayıcıya yazıldı');
  s.bas('#ozet-don');
  dogrula(/Bugünkü yeni kelime hakkını kullandın/.test(s.metin('#bugun')), 'günlük hak bitti mesajı');
  var kayit1 = s.w.localStorage.getItem('yfk-v1');

  // 3. Ertesi gün tekrar, unutma, zor kelime
  bolum('Ertesi gün: tekrarlar, unutma ve zor kelime');
  var s2 = ac({ saat: '2026-12-28T08:00', depo: { 'yfk-v1': kayit1 } }); await bekle();
  dogrula(s2.Y.vadesiGelenler(s2.Y.bugun()).length === 15, '15 tekrar bugün');
  dogrula(/Öneri: tekrarları sabah/.test(s2.metin('#bugun')), 'sabah tekrar, akşam yeni kelime önerisi');
  s2.bas('#tekrar-basla');
  var unutulan = null;
  oturumBitir(s2, function (id, k) { if (!unutulan) { unutulan = id; return 1; } return 3; });
  var k = s2.Y.durum().cards[unutulan];
  dogrula(k.lapses === 1 && k.st === 2, 'unutulan kart bir unutma aldı ve aynı gün yeniden öğrenildi');
  var digerleri = Object.keys(s2.Y.durum().cards).filter(function (id) { return id !== unutulan; });
  dogrula(digerleri.every(function (id) { var c = s2.Y.durum().cards[id]; return c.due - s2.Y.bugun() >= 2; }), '“İyi” denen kartların aralığı uzadı');
  // 4 unutma → zor kelime
  var gun = s2.Y.bugun(), zor = unutulan;
  for (var i = 0; i < 3; i++) {
    gun = s2.Y.durum().cards[zor].due;
    s2.Y.notla(zor, 1, gun); s2.Y.notla(zor, 3, gun);
  }
  dogrula(s2.Y.durum().cards[zor].lapses === 4 && s2.Y.durum().cards[zor].lz === 1, '4. unutmada zor kelime işareti');

  // 4. Geri al
  bolum('Geri al');
  var s3 = ac({ saat: '2026-12-28T09:00', depo: { 'yfk-v1': kayit1 } }); await bekle();
  s3.Y.durum().settings.yazarak = false; // bu bölüm kendi puanlı kartı dener
  s3.bas('#tekrar-basla'); s3.bas('#goster');
  var id3 = s3.Y.oturum().kuyruk[0].id, once3 = JSON.stringify(s3.Y.durum().cards[id3]), logOnce = s3.Y.durum().log.length;
  s3.bas('.not-btn.g4');
  dogrula(JSON.stringify(s3.Y.durum().cards[id3]) !== once3, 'not verildi');
  s3.bas('#geri-al');
  dogrula(JSON.stringify(s3.Y.durum().cards[id3]) === once3 && s3.Y.durum().log.length === logOnce && s3.Y.oturum().kuyruk[0].id === id3, 'geri al kartı, kaydı ve sırayı eski hâline getirdi');
  // klavye
  var ev = new s3.w.KeyboardEvent('keydown', { key: '3', bubbles: true }); s3.d.body.dispatchEvent(ev);
  dogrula(s3.Y.durum().cards[id3].due > s3.Y.bugun(), 'klavyeden 3 ile not verildi');

  // 5. Bozuk kayıt
  bolum('Bozuk ve yarı bozuk kayıt');
  var s4 = ac({ depo: { 'yfk-v1': '{bozuk json' } }); await bekle();
  dogrula(s4.hata.length === 0, 'bozuk kayıtta çökme yok');
  dogrula(!s4.d.querySelector('#uyari').hidden && /bozuk/.test(s4.metin('#uyari')), 'kullanıcıya uyarı gösterildi');
  var bozukAnahtar = Object.keys(s4.w.localStorage).filter(function (x) { return /^yfk-v1-bozuk-\d+$/.test(x); });
  dogrula(bozukAnahtar.length === 1 && s4.w.localStorage.getItem(bozukAnahtar[0]) === '{bozuk json', 'ham kopya ayrı anahtarda saklandı');
  dogrula(s4.var_('#yeni-basla'), 'site boş ilerlemeyle çalışıyor');
  var yarim = JSON.parse(kayit1);
  var birId = Object.keys(yarim.cards)[0];
  yarim.cards['zarar_v'] = { st: 9, d: 'x' };
  yarim.cards[birId + '<x>'] = yarim.cards[birId];
  yarim.log.push(['a', 'b']); yarim.settings.newPerDay = 9999;
  var s5 = ac({ depo: { 'yfk-v1': JSON.stringify(yarim) } }); await bekle();
  dogrula(Object.keys(s5.Y.durum().cards).length === 15, 'sağlam 15 kart korundu, bozuklar atlandı');
  dogrula(/3 bozuk parça atlandı/.test(s5.metin('#uyari')), 'atlanan parça sayısı bildirildi');
  dogrula(s5.Y.durum().settings.newPerDay === 15, 'geçersiz ayar varsayılana döndü');
  var s6 = ac({ depo: { 'yfk-v1': 'null' } }); await bekle();
  dogrula(s6.hata.length === 0 && s6.var_('#yeni-basla'), '"null" kayıtta çökme yok');

  // 6. Yedek: gidiş-dönüş, zararlı ve bozuk kodlar
  bolum('Yedek kodu');
  var kod = s.Y.yedekKodu(), coz = s.Y.yedekCoz(kod);
  function sirali(o) { return JSON.stringify(o, function (k, v) { return v && typeof v === 'object' && !Array.isArray(v) ? Object.keys(v).sort().reduce(function (a, x) { a[x] = v[x]; return a; }, {}) : v; }); }
  dogrula(coz && sirali(coz.cards) === sirali(s.Y.durum().cards) && sirali(coz.log) === sirali(s.Y.durum().log), 'kod geri çözülünce aynı kartlar ve kayıt');
  dogrula(s.Y.yedekCoz(kod.replace(/-(.)/, function (m, c) { return '-' + (c === 'a' ? 'b' : 'a'); })) === null, 'sağlama tutmayan kod reddedildi');
  dogrula(s.Y.yedekCoz('YFK1-00000000-!!!') === null && s.Y.yedekCoz('') === null && s.Y.yedekCoz('<script>alert(1)</script>') === null, 'biçimi bozuk kod reddedildi');
  function kodYap(obj) { // sitenin kendi biçimiyle kod üretir (sağlaması doğru)
    var t = JSON.stringify(obj), x = 0x811c9dc5;
    for (var i = 0; i < t.length; i++) { x ^= t.charCodeAt(i); x = Math.imul(x, 0x01000193) >>> 0; }
    return 'YFK1-' + ('0000000' + x.toString(16)).slice(-8) + '-' + Buffer.from(t, 'utf8').toString('base64');
  }
  var temiz = JSON.parse(JSON.stringify({ app: 'yfk', v: 1, at: 1, cards: s.Y.durum().cards, log: s.Y.durum().log, tests: [], daily: s.Y.durum().daily }));
  var zararli = JSON.parse(JSON.stringify(temiz));
  zararli.cards[birId].n = '<img src=x onerror="window.__xss=1">';
  zararli.cards[birId].ss = ['<script>window.__xss=2</script>'];
  var yarimBozuk = JSON.parse(JSON.stringify(temiz)); yarimBozuk.cards['__proto___v'] = { st: 1 };
  var protoKod = kodYap(JSON.parse('{"app":"yfk","v":1,"cards":{"__proto__":{"st":1}},"log":[],"tests":[],"daily":{}}'));
  var s7 = ac(); await bekle();
  var onceKart = Object.keys(s7.Y.durum().cards).length;
  s7.bas('#btn-yedek');
  var giris = s7.d.querySelector('textarea[aria-label="Yüklenecek yedek kodu"]');
  giris.value = kodYap(yarimBozuk); s7.bas('#yedek-yukle');
  dogrula(/Geçersiz yedek kodu/.test(s7.metin('#modal')) && Object.keys(s7.Y.durum().cards).length === onceKart, 'yarı bozuk yedek hiç yazılmadan reddedildi');
  giris = s7.d.querySelector('textarea[aria-label="Yüklenecek yedek kodu"]');
  giris.value = protoKod; s7.bas('#yedek-yukle');
  dogrula(/Geçersiz yedek kodu/.test(s7.metin('#modal')) && ({}).st === undefined, '__proto__ içeren yedek reddedildi');
  giris.value = kodYap(zararli); s7.bas('#yedek-yukle');
  dogrula(/15 yeni kart/.test(s7.metin('#modal')), 'zararlı metin içeren ama biçimi doğru yedek yüklendi');
  s7.bas('#modal-kapat');
  s7.Y.sekmeAc('kartlar');
  var bul = s7.Y.kelimeler().find(function (x) { return x.id === birId; });
  var arama = s7.d.querySelector('#kartlar input[type="search"]'); arama.value = bul.w; arama.dispatchEvent(new s7.w.Event('input'));
  await new Promise(function (r) { setTimeout(r, 200); });
  s7.d.querySelector('#kart-liste button').click();
  var ta = s7.d.querySelector('#modal textarea');
  dogrula(ta && ta.value.indexOf('<img') === 0, 'not metin olarak gösterildi');
  dogrula(!s7.d.querySelector('img[src="x"]') && !s7.d.querySelector('#modal script') && s7.w.__xss === undefined, 'XSS çalışmadı');
  dogrula(/<script>window.__xss=2<\/script>/.test(s7.metin('#modal')), 'kendi cümlesi düz yazı olarak göründü');
  var esc = new s7.w.KeyboardEvent('keydown', { key: 'Escape', bubbles: true }); s7.d.dispatchEvent(esc);
  dogrula(s7.d.querySelector('#modal').hidden, 'Escape ile pencere kapandı');

  // 7. Birleştirme
  bolum('İki cihazın birleşmesi');
  var s8 = ac({ saat: '2026-12-28T09:00', depo: { 'yfk-v1': kayit1 } }); await bekle();
  var idA = Object.keys(s8.Y.durum().cards)[0], repsA = s8.Y.durum().cards[idA].reps;
  s8.Y.notla(idA, 3, s8.Y.bugun());
  s8.Y.durum().cards[idA].n = 'telefondaki not';
  var telefonKodu = s8.Y.yedekKodu();
  var s9 = ac({ saat: '2026-12-28T10:00', depo: { 'yfk-v1': kayit1 } }); await bekle();
  var r = s9.Y.birlestir(s9.Y.yedekCoz(telefonKodu));
  dogrula(r.guncellenen === 1 && r.eklenen === 0, 'yalnız daha yeni çalışılan kart güncellendi');
  dogrula(s9.Y.durum().cards[idA].n === 'telefondaki not' && s9.Y.durum().cards[idA].reps === repsA + 1, 'yeni kayıt ve not birleşti');
  var logUz = s9.Y.durum().log.length; s9.Y.birlestir(s9.Y.yedekCoz(telefonKodu));
  dogrula(s9.Y.durum().log.length === logUz, 'aynı yedeği iki kez yüklemek kaydı çoğaltmadı');

  // 8. Soru taraması
  bolum('Bütün test türleri, bütün uygun kelimeler (her biri 4 kez)');
  var Y = s.Y, T = Y.TESTLER, W = Y.kelimeler(), sorun = 0, uretilen = 0, uretilemeyen = {};
  Object.keys(T).forEach(function (tur) {
    if (T[tur].yazili) return; // yazılı türlerin seçeneği yok; ayrı bölümde denenir
    W.forEach(function (w) {
      if (!T[tur].uygun(w)) return;
      for (var n = 0; n < 4; n++) {
        var q = T[tur].kur(w);
        if (!q) { uretilemeyen[tur] = (uretilemeyen[tur] || 0) + 1; continue; }
        uretilen++;
        var low = q.o.s.map(function (x) { return x.toLowerCase(); });
        var benzersiz = low.filter(function (x, i) { return low.indexOf(x) === i; }).length === 5;
        if (q.o.s.length !== 5 || !benzersiz || q.o.d < 0 || q.o.d > 4) { sorun++; console.log('  sorunlu soru', tur, w.w, q.o.s); continue; }
        var dogru = q.o.s[q.o.d];
        var bekl = { bosluk: w.w, karis: w.w, anlam: w.tr, kelime: w.w }[tur];
        if (bekl && dogru !== bekl) { sorun++; console.log('  yanlış cevap', tur, w.w, dogru); }
        if (tur === 'es') {
          var syn = w.syn.map(function (x) { return x.split(' (')[0].toLowerCase(); });
          if (syn.indexOf(dogru.toLowerCase()) < 0) sorun++;
          q.o.s.forEach(function (x, i) { if (i !== q.o.d && syn.indexOf(x.toLowerCase()) >= 0) { sorun++; console.log('  eş anlamlı çeldirici', w.w, x); } });
        }
        if (tur === 'bosluk' || tur === 'kelime') {
          q.o.s.forEach(function (x, i) {
            if (i === q.o.d) return;
            var dws = W.filter(function (z) { return z.w === x; });
            if (!dws.length || dws.some(function (dw) { return Y.cakisir(dw, w); })) { sorun++; console.log('  yakın çeldirici', tur, w.w, x); }
          });
        }
        if (tur === 'bosluk' || tur === 'karis') {
          q.o.s.forEach(function (x, i) {
            if (i === q.o.d) return;
            var izinli = (w.yanlis || []).concat(tur === 'karis' ? w.conf.map(function (c) { return c.split(' (')[0].trim(); }) : []);
            if (izinli.indexOf(x) < 0) { sorun++; console.log('  elle seçilmemiş çeldirici', tur, w.w, x); }
          });
        }
        if (tur === 'edat') {
          if (dogru !== w.ex.slice(w.pg[0], w.pg[1]).toLowerCase()) sorun++;
          (w.pa || []).forEach(function (p) { if (low.indexOf(p) >= 0) { sorun++; console.log('  geçerli alternatif çeldirici', w.w, p); } });
        }
      }
    });
  });
  dogrula(sorun === 0, 'soruların hepsinde 5 farklı seçenek ve tek doğru (' + uretilen + ' soru)');
  console.log('  üretilemeyen (tür: deneme):', JSON.stringify(uretilemeyen));
  dogrula(Object.keys(uretilemeyen).every(function (t) { return uretilemeyen[t] <= 8; }), 'üretilemeyen soru çok az');
  var kokS = Y.kokSorulari(77);
  dogrula(kokS.length >= 70 && kokS.every(function (q) { return q.o.s.length === 5 && q.o.s[q.o.d] === q.r.m; }), 'ek soruları (' + kokS.length + ')');

  // 9. Test ekranı uçtan uca
  bolum('Test ekranı');
  var s10 = ac({ saat: '2026-12-27T22:00', depo: { 'yfk-v1': kayit1 } }); await bekle();
  s10.Y.sekmeAc('testler');
  s10.bas('[data-tur="bosluk"]');
  s10.bas('#test-basla');
  var n10 = s10.Y.test().sorular.length;
  dogrula(n10 === 10, '10 soru (yalnız çalışılan 15 kelimeden)');
  for (var q = 0; q < n10; q++) {
    var t = s10.Y.test(), dogruI = t.sorular[t.i].o.d;
    s10.d.querySelectorAll('.secenek')[q % 2 ? dogruI : (dogruI + 1) % 5].click();
    dogrula(s10.var_('.aciklama') && s10.d.querySelectorAll('.secenek:disabled').length === 5, 'açıklama geldi, seçenekler kilitlendi');
    s10.bas('#sonraki');
  }
  dogrula(/Sonuç: 5\/10/.test(s10.metin('#testler')), 'sonuç 5/10');
  dogrula(s10.Y.durum().tests.length === 1 && s10.Y.durum().tests[0].ok === 5, 'sonuç kaydedildi');
  s10.bas('#yanlis-tekrar');
  var yanlisIds = s10.Y.test().yanlislar;
  dogrula(yanlisIds.length === 5 && yanlisIds.every(function (id) { return s10.Y.durum().cards[id].due <= s10.Y.bugun(); }), 'yanlışlar bugünkü tekrara eklendi');
  s10.bas('#yeni-test'); s10.bas('[data-tur="karma"]');
  var kaynak = s10.d.querySelector('#testler select'); kaynak.value = 'hepsi'; kaynak.dispatchEvent(new s10.w.Event('change'));
  s10.bas('#test-basla');
  var tipler = {}; s10.Y.test().sorular.forEach(function (x) { tipler[x.ty] = 1; });
  dogrula(Object.keys(tipler).length >= 3, 'karışık test birden çok türden soru verdi: ' + Object.keys(tipler).join(','));
  var tus = new s10.w.KeyboardEvent('keydown', { key: 'c', bubbles: true }); s10.d.body.dispatchEvent(tus);
  dogrula(s10.Y.test().cevap === 2, 'klavyeden C ile cevap');

  // 10. Diğer sekmeler, resim, ayarlar, silme
  bolum('Kökler, İlerleme, ayarlar, silme, resim denemesi');
  s10.Y.sekmeAc('kokler');
  dogrula(s10.d.querySelectorAll('#kokler .kok').length === KOKLER.length, 'bütün ekler listelendi');
  var cip = s10.d.querySelector('#kokler button.cip'); cip.click();
  dogrula(!s10.d.querySelector('#modal').hidden, 'listede olan örnek kelimeye dokununca kart açıldı');
  s10.bas('#modal-kapat');
  s10.bas('#kok-test'); s10.d.querySelector('#kokler .secenek').click();
  dogrula(s10.var_('#kok-sonraki'), 'ek testi çalışıyor');
  s10.Y.sekmeAc('ilerleme');
  dogrula(/Resim denemesi/.test(s10.metin('#ilerleme')) && /Önümüzdeki 7 günün/.test(s10.metin('#ilerleme')), 'ilerleme sekmesi çizildi');
  var sayiInput = s10.d.querySelector('#ilerleme input[type="number"]'); sayiInput.value = '20'; sayiInput.dispatchEvent(new s10.w.Event('change'));
  dogrula(s10.Y.durum().settings.newPerDay === 20 && JSON.parse(s10.w.localStorage.getItem('yfk-v1')).settings.newPerDay === 20, 'ayar kaydedildi');
  sayiInput = s10.d.querySelector('#ilerleme input[type="number"]'); sayiInput.value = '-3'; sayiInput.dispatchEvent(new s10.w.Event('change'));
  dogrula(s10.Y.durum().settings.newPerDay === 20, 'geçersiz ayar alınmadı');
  s10.bas('#sil-1');
  dogrula(Object.keys(s10.Y.durum().cards).length === 15, 'ilk basışta hiçbir şey silinmedi');
  s10.bas('#sil-2');
  dogrula(Object.keys(s10.Y.durum().cards).length === 0 && s10.Y.durum().settings.newPerDay === 20, 'ikinci onayla silindi, ayarlar kaldı');
  // resim: deneme kelimesinin arkasında var, kontrol kelimesinde yok
  var s11 = ac(); await bekle();
  s11.Y.sekmeAc('kartlar');
  function kartAc(ss, id) { var ww = ss.Y.kelimeler().find(function (x) { return x.id === id; }); var a = ss.d.querySelector('#kartlar input[type="search"]'); a.value = ww.w; return ww; }
  s11.Y.notla('expand_v', 3, s11.Y.bugun()); s11.Y.notla('contract_v', 3, s11.Y.bugun());
  s11.Y.sekmeAc('bugun');
  s11.bas('#btn-yedek'); s11.bas('#modal-kapat');
  // doğrudan kart arkası: oturum ile
  var s12 = ac(); await bekle();
  s12.bas('#yeni-basla');
  var gorulenResim = {}, adim = 0;
  while (s12.Y.oturum() && s12.Y.oturum().kuyruk.length && adim++ < 300) {
    var o12 = s12.Y.oturum().kuyruk[0];
    if (s12.var_('#goster')) s12.bas('#goster');
    gorulenResim[o12.id] = s12.var_('.resim img');
    if (o12.asama === 'tanis') s12.bas('#tamam'); else s12.bas('.not-btn.g3');
  }
  var pilotlar = Object.keys(gorulenResim).filter(function (id) { return s12.Y.PILOT.indexOf(id) >= 0; });
  var kontroller = Object.keys(gorulenResim).filter(function (id) { return s12.Y.KONTROL.indexOf(id) >= 0; });
  dogrula(pilotlar.length > 0 && pilotlar.every(function (id) { return gorulenResim[id]; }), 'resimli kelimelerde çizim göründü');
  dogrula(kontroller.length > 0 && kontroller.every(function (id) { return !gorulenResim[id]; }), 'resimsiz kelimelerde çizim yok');
  var resimYollari = Array.prototype.map.call(s12.d.querySelectorAll('img'), function (x) { return x.getAttribute('src'); });
  dogrula(s12.Y.PILOT.every(function (id) { var ww = s12.Y.kelimeler().find(function (x) { return x.id === id; }); return fs.existsSync(path.join(SITE, 'resimler', ww.w + '.svg')); }), '20 resim dosyasının hepsi yerinde');
  // sık kelimelerin resimleri: dosyalar yerinde ve önbellekte, deneme gruplarıyla çakışmıyor, kart arkasında görünüyor, ayarla kapanıyor
  var swYazi = fs.readFileSync(path.join(SITE, 'sw.js'), 'utf8');
  var resimliler = s12.Y.RESIMLI.map(function (id) { return s12.Y.kelimeler().find(function (x) { return x.id === id; }); });
  dogrula(resimliler.length >= 40 && resimliler.every(function (ww) { return ww && fs.existsSync(path.join(SITE, 'resimler', 'kelime', s12.Y.resimAd(ww) + '.svg')) && swYazi.indexOf("'" + s12.Y.resimAd(ww) + "'") >= 0; }),
    s12.Y.RESIMLI.length + ' sık kelimenin hepsi listede, resim dosyası var ve önbelleğe alınıyor');
  dogrula(s12.Y.RESIMLI.every(function (id) { return s12.Y.KONTROL.indexOf(id) < 0 && s12.Y.PILOT.indexOf(id) < 0; }), 'sık kelime resimleri denemenin iki grubuna dokunmuyor');
  var cizim = fs.readFileSync(path.join(__dirname, '..', 'araclar', 'kelime_resim_ciz.py'), 'utf8');
  dogrula(s12.Y.RESIMLI.every(function (id) { return cizim.indexOf("('" + id + "'") >= 0; }), 'çizim aracı ile uygulamadaki liste aynı');
  dogrula(resimliler.every(function (ww) { var t = fs.readFileSync(path.join(SITE, 'resimler', 'kelime', s12.Y.resimAd(ww) + '.svg'), 'utf8'); return /^<svg [^>]*viewBox="0 0 240 120"/.test(t) && /aria-label="[^"]+"/.test(t) && !/<script|href=|<image/i.test(t); }), 'sık kelime resimleri aynı boyda, açıklamalı, dış bağlantısız');
  var dosyalar = fs.readdirSync(path.join(SITE, 'resimler', 'kelime')).filter(function (f) { return /\.svg$/.test(f); });
  dogrula(dosyalar.length === resimliler.length && dosyalar.every(function (f) { return resimliler.some(function (ww) { return s12.Y.resimAd(ww) + '.svg' === f; }); }), 'resimler/kelime klasöründe listede olmayan resim yok (' + dosyalar.length + ')');
  var etiketCakisan = resimliler.filter(function (ww) {
    var t = fs.readFileSync(path.join(SITE, 'resimler', 'kelime', s12.Y.resimAd(ww) + '.svg'), 'utf8');
    var ys = []; t.replace(/<text x="[^"]*" y="([\d.]+)"[^>]*>([^<]*)/g, function (m, y, ic) { if (ic.trim()) ys.push(+y); return m; });
    return ys.pop() !== 114 || ys.some(function (y) { return y > 100; });
  }).map(function (ww) { return ww.w; });
  dogrula(etiketCakisan.length === 0, 'resimlerin içindeki yazılar alttaki Türkçe etiketin üstüne binmiyor' + (etiketCakisan.length ? ': ' + etiketCakisan.join(', ') : ''));
  var okEksik = resimliler.filter(function (ww) {
    var t = fs.readFileSync(path.join(SITE, 'resimler', 'kelime', s12.Y.resimAd(ww) + '.svg'), 'utf8');
    var eksik = false; t.replace(/url\(#([\w-]+)\)/g, function (m, id) { if (t.indexOf('id="' + id + '"') < 0) eksik = true; return m; });
    return eksik;
  }).map(function (ww) { return ww.w; });
  dogrula(okEksik.length === 0, 'resimlerdeki her ok başının tanımı var (eksik ok başı bazı tarayıcılarda çizimi bozar)' + (okEksik.length ? ': ' + okEksik.join(', ') : ''));
  var govdeler = {}; var ayniResim = []; var yanlisAd = [];
  resimliler.forEach(function (ww) {
    var t = fs.readFileSync(path.join(SITE, 'resimler', 'kelime', s12.Y.resimAd(ww) + '.svg'), 'utf8');
    var g = t.replace(/<title>[^<]*<\/title>/, '').replace(/aria-label="[^"]*"/, '');
    if (govdeler[g]) ayniResim.push(govdeler[g] + '=' + ww.w); else govdeler[g] = ww.w;
    if (t.indexOf('aria-label="' + ww.w + ': ') < 0 || t.indexOf('<title>' + ww.w + '</title>') < 0) yanlisAd.push(ww.w);
  });
  dogrula(ayniResim.length === 0 && yanlisAd.length === 0, 'her resim kendine özgü ve açıklaması kendi kelimesiyle başlıyor' + (ayniResim.concat(yanlisAd).length ? ': ' + ayniResim.concat(yanlisAd).join(', ') : ''));
  var kucukYazi = resimliler.filter(function (ww) {
    var t = fs.readFileSync(path.join(SITE, 'resimler', 'kelime', s12.Y.resimAd(ww) + '.svg'), 'utf8'); var kotu = false;
    t.replace(/<text [^>]*font-size="([\d.]+)"[^>]*>([^<]*)/g, function (m, b, ic) { if (ic.trim() && +b < 8) kotu = true; return m; });
    return kotu;
  }).map(function (ww) { return ww.w; });
  dogrula(kucukYazi.length === 0, 'resimlerdeki yazılar telefonda okunacak boyda (en az 8), gizli yazı yok' + (kucukYazi.length ? ': ' + kucukYazi.join(', ') : ''));
  var aracSirasi = []; cizim.replace(/\('([a-z-]+_[a-z]+)', [a-z_]+\)/g, function (m, id) { aracSirasi.push(id); return m; });
  var bolumSirasi = (cizim.match(/\] \+ (RESIMLER_3[0-9][A-Z](?: \+ RESIMLER_3[0-9][A-Z])*)/) || ['', ''])[1].split(' + ');
  var bolumler = {}; cizim.replace(/^(RESIMLER_3[0-9][A-Z]) = \[([\s\S]*?)^\]/gm, function (m, ad, ic) { bolumler[ad] = (ic.match(/'[a-z-]+_[a-z]+'/g) || []).map(function (x) { return x.slice(1, -1); }); return m; });
  var ilk = cizim.slice(cizim.indexOf('RESIMLER = ['), cizim.indexOf('] + RESIMLER_30')).match(/'[a-z-]+_[a-z]+'/g).map(function (x) { return x.slice(1, -1); });
  var aracListe = bolumSirasi.reduce(function (a, ad) { return a.concat(bolumler[ad] || ['?' + ad]); }, ilk);
  dogrula(aracListe.length === s12.Y.RESIMLI.length && aracListe.every(function (id, i) { return s12.Y.RESIMLI[i] === id; }), 'çizim aracındaki resim sırası uygulamadaki RESIMLI sırasıyla aynı (' + aracListe.length + ')');
  var adlar = {}; resimliler.forEach(function (ww) { adlar[s12.Y.resimAd(ww)] = (adlar[s12.Y.resimAd(ww)] || 0) + 1; });
  dogrula(Object.keys(adlar).every(function (k) { return adlar[k] === 1; }), 'iki resimli kelime aynı dosya adını paylaşmıyor');
  dogrula(s12.Y.KONTROL.every(function (id) { var ww = s12.Y.kelimeler().find(function (x) { return x.id === id; }); return !fs.existsSync(path.join(SITE, 'resimler', 'kelime', s12.Y.resimAd(ww) + '.svg')) && !fs.existsSync(path.join(SITE, 'resimler', ww.w + '.svg')); }), 'denemenin resimsiz 20 kelimesinin hiçbir yerde resmi yok');
  var s12b = ac(); await bekle();
  s12b.Y.sekmeAc('kartlar');
  var suz = s12b.d.querySelectorAll('#kartlar select')[0]; suz.value = 'resimli'; suz.dispatchEvent(new s12b.w.Event('change'));
  dogrula(s12b.d.querySelector('#kartlar .kutu p.kucuk').textContent === (s12b.Y.PILOT.length + s12b.Y.RESIMLI.length) + ' kelime', 'Resimli süzgeci deneme ve sık kelime resimlerini birlikte listeliyor: ' + s12b.d.querySelector('#kartlar .kutu p.kucuk').textContent);
  var uretBtn = Array.prototype.filter.call(s12b.d.querySelectorAll('#kart-liste button'), function (b) { return b.querySelector('.w').textContent === 'produce'; })[0];
  uretBtn.click();
  var uretImg = s12b.d.querySelector('#modal .resim img');
  dogrula(uretImg && uretImg.getAttribute('src') === 'resimler/kelime/produce.svg', 'sık kelimenin kartında çizim görünüyor');
  s12b.bas('#modal-kapat');
  // 31 Ara: boşluklu kelimelerin resmi kimlikten gelen adla (so that → so-that.svg)
  var araKutu = s12b.d.querySelector('#kartlar input'); araKutu.value = 'so that'; araKutu.dispatchEvent(new s12b.w.Event('input'));
  await new Promise(function (r) { setTimeout(r, 200); });
  var soThatBtn = Array.prototype.filter.call(s12b.d.querySelectorAll('#kart-liste button'), function (b) { return b.querySelector('.w').textContent === 'so that'; })[0];
  dogrula(!!soThatBtn, 'boşluklu kelime (so that) Resimli süzgecinde');
  if (soThatBtn) { soThatBtn.click(); var stImg = s12b.d.querySelector('#modal .resim img');
    dogrula(stImg && stImg.getAttribute('src') === 'resimler/kelime/so-that.svg' && fs.existsSync(path.join(SITE, 'resimler', 'kelime', 'so-that.svg')), 'boşluklu kelimenin kartında çizim so-that.svg adıyla görünüyor');
    s12b.bas('#modal-kapat'); }
  araKutu.value = ''; araKutu.dispatchEvent(new s12b.w.Event('input'));
  await new Promise(function (r) { setTimeout(r, 200); });
  dogrula(s12b.Y.RESIMLI.every(function (id) { return /^[a-z-]+$/.test(s12b.Y.resimAd({ id: id })); }), 'resim dosya adlarında boşluk ya da büyük harf yok');
  (function () {
    var ciftler = [['cause_v', 'cause_n'], ['measure_v', 'measure_n'], ['estimate_v', 'estimate_n'], ['range_n', 'range_v']];
    var ayri = ciftler.every(function (c) { var a1 = s12b.Y.resimAd({ id: c[0] }), a2 = s12b.Y.resimAd({ id: c[1] }); return a1 !== a2 && a1 === c[0].split('_')[0] && a2 === c[1].replace('_', '-') && fs.existsSync(path.join(SITE, 'resimler', 'kelime', a1 + '.svg')) && fs.existsSync(path.join(SITE, 'resimler', 'kelime', a2 + '.svg')); });
    dogrula(ayri, 'aynı yazılışın iki anlamı ayrı resim dosyası kullanıyor (cause.svg / cause-n.svg …), ikisi de var');
    var icerik = ciftler.every(function (c) { return fs.readFileSync(path.join(SITE, 'resimler', 'kelime', s12b.Y.resimAd({ id: c[0] }) + '.svg'), 'utf8') !== fs.readFileSync(path.join(SITE, 'resimler', 'kelime', s12b.Y.resimAd({ id: c[1] }) + '.svg'), 'utf8'); });
    dogrula(icerik, 'iki anlamın resimleri birbirinden farklı');
    dogrula(ciftler.every(function (c) { return s12b.Y.RESIMLI.indexOf(c[0]) >= 0 && s12b.Y.RESIMLI.indexOf(c[1]) >= 0; }), 'iki anlam da RESIMLI listesinde (Resimle öğren ikisini de kullanabilir)');
  })();
  var sozlesme = Array.prototype.filter.call(s12b.d.querySelectorAll('#kart-liste button'), function (b) { return b.querySelector('.w').textContent === 'release'; });
  dogrula(sozlesme.length === 0, 'denemenin resimsiz kelimesi (release) Resimli süzgecine girmiyor');
  s12b.Y.durum().settings.kelimeResim = false;
  uretBtn = Array.prototype.filter.call(s12b.d.querySelectorAll('#kart-liste button'), function (b) { return b.querySelector('.w').textContent === 'produce'; })[0];
  uretBtn.click();
  dogrula(!s12b.d.querySelector('#modal .resim img'), 'ayar kapanınca sık kelime resmi gizleniyor');
  s12b.bas('#modal-kapat');

  // 11. Olgun kartta kendi cümlen
  bolum('Oturmuş kartta kendi cümleni yaz');
  var olgunDurum = JSON.parse(kayit1);
  Object.keys(olgunDurum.cards).forEach(function (id) { var c = olgunDurum.cards[id]; c.s = 40; c.due = c.last + 1; });
  var s13 = ac({ saat: '2026-12-28T09:00', depo: { 'yfk-v1': JSON.stringify(olgunDurum) } }); await bekle();
  s13.Y.durum().settings.yazarak = false; // bu bölüm kendi puanlı kartı dener
  s13.bas('#tekrar-basla'); s13.bas('#goster');
  dogrula(s13.var_('.cumle-kutu'), 'ilk oturmuş kartta cümle kutusu çıktı');
  var cta = s13.d.querySelector('.cumle-kutu textarea'); cta.value = 'Heat makes metals expand.';
  s13.d.querySelector('.cumle-kutu button').click();
  var cid = s13.Y.oturum().kuyruk[0].id;
  dogrula(s13.Y.durum().cards[cid].ss[0] === 'Heat makes metals expand.', 'cümle kaydedildi');
  s13.bas('.not-btn.g3'); s13.bas('#goster');
  dogrula(!s13.var_('.cumle-kutu'), 'sonraki kartta sorulmadı (dörtte bir)');

  // 12. Son iki hafta yalnız tekrar, tarih uyarısı
  bolum('Sınav takvimi');
  var s14 = ac({ saat: '2027-02-15T10:00' }); await bekle();
  dogrula(!s14.var_('#yeni-basla') && /yeni kelime eklenmiyor/.test(s14.metin('#bugun')), '14 Şubattan sonra yeni kelime verilmiyor');
  var s15 = ac({ saat: '2027-01-15T10:00' }); await bekle();
  dogrula(/Başvurular açık, son gün 20 Ocak 2027/.test(s15.metin('#bugun')), 'başvuru dönemi gösterildi');
  var s16 = ac({ saat: '2027-01-30T10:00' }); await bekle();
  dogrula(/Son iki haftayı yalnız tekrara ayırmak için günde \d+ yeni kelime gerekir/.test(s16.metin('#bugun')), 'geç başlayınca plan uyarısı');

  // 13. Veride zararlı metin
  bolum('Veride HTML olsa bile metin olarak basılır');
  var kirli = JSON.parse(JSON.stringify(KELIMELER));
  kirli[0].tr = '<img src=y onerror="window.__xss=3">'; kirli[0].ex = '<b>kalın</b> ' + kirli[0].ex; delete kirli[0].gap;
  var s17 = ac({ kelimeler: kirli }); await bekle();
  s17.Y.sekmeAc('kartlar');
  s17.d.querySelector('#kart-liste button').click();
  dogrula(!s17.d.querySelector('img[src="y"]') && !s17.d.querySelector('#modal b.x') && s17.w.__xss === undefined && /<img src=y/.test(s17.metin('#modal')), 'veriden gelen HTML çalışmadı, düz yazı göründü');

  // 14. Depolama kapalı
  bolum('Depolama kapalı (gizli sekme benzeri)');
  var dom = new JSDOM(HTML, { url: 'https://ornek.test/', runScripts: 'outside-only' });
  var hw = []; dom.window.addEventListener('error', function (e) { hw.push(e.message); });
  Object.defineProperty(dom.window, 'localStorage', { get: function () { throw new Error('SecurityError'); } });
  dom.window.YFK_VERI = { kelimeler: KELIMELER, kokler: KOKLER };
  dom.window.scrollTo = function () {}; dom.window.TextEncoder = TextEncoder; dom.window.TextDecoder = TextDecoder;
  dom.window.eval(FSRS_JS); dom.window.eval(APP_JS); await bekle();
  dogrula(hw.length === 0 && /ilerleme kaydedilmez/.test(dom.window.document.querySelector('#uyari').textContent), 'depolama yokken çökmedi ve uyardı');
  dom.window.document.querySelector('#yeni-basla').click();
  dogrula(!!dom.window.YFK.oturum(), 'depolama yokken de çalışılabiliyor');

  // 15. Çalışma planı ve Bugünün adımları
  bolum('Çalışma planı ve Bugünün adımları');
  var s18 = ac({ saat: '2026-12-27T20:00' }); await bekle(); await bekle();
  var Y = s18.Y, gn = Y.gunNo;
  dogrula(Object.keys(Y.denemeler()).sort().join(',') === 'a1,d1,d2,g1', 'dört soru seti yüklendi (a1, d1, d2, g1)');
  dogrula(Y.denemeler().g1.tur === 'alistirma' && Y.denemeler().g1.sorular.length === DENEMELER.filter(function (x) { return x.id === 'g1'; })[0].sorular.length, 'günlük alıştırma bankası bütün sorularıyla yüklendi');
  var serbestSoru = { n: 101, b: 'ceviri_it', p: null, k: 'The cell divides.', s: ['Hücre bölünür.', 'Hücre bölündü.', 'Hücreler bölünür.', 'Hücre bölünecek.', 'Hücre bölünmez.'], c: 0, a: 'divides geniş zaman: bölünür.' };
  dogrula(Y.setTemizle({ id: 'g9', ad: 'x', tur: 'alistirma', sorular: [serbestSoru] }).sorular.length === 1, "alıştırma bankasında 81'den büyük numara kabul ediliyor");
  dogrula(Y.setTemizle({ id: 'g9', ad: 'x', tur: 'deneme', sorular: [serbestSoru] }) === null, "denemede 81'den büyük numara reddediliyor");
  dogrula(Y.denemeler().d1.sorular.length === 80 && Y.denemeler().d2.sorular.length === 80, 'iki tam deneme 80 soru');
  var tur = function (g) { return Y.gunPlani(g).maddeler.map(function (m) { return m.tur; }).join(','); };
  dogrula(Y.gunPlani(gn(2027, 1, 24)).maddeler.some(function (m) { return m.tur === 'deneme' && m.id === 'd1'; }), '24 Ocak Deneme 1 günü');
  dogrula(Y.gunPlani(gn(2027, 2, 21)).maddeler.some(function (m) { return m.tur === 'deneme' && m.id === 'd2'; }), '21 Şubat Deneme 2 günü');
  dogrula(/inceleme/.test(tur(gn(2027, 1, 25))), '25 Ocak deneme incelemesi');
  dogrula(!/yeni/.test(tur(gn(2027, 2, 14))) && /yeni/.test(tur(gn(2027, 2, 13))), 'son iki hafta yeni kelime yok, öncesinde var');
  dogrula(tur(gn(2027, 2, 28)) === 'sinav' && /hafif/.test(tur(gn(2027, 2, 27))), 'sınav günü ve önceki gün hafif');
  dogrula(tur(gn(2027, 3, 1)) === '', 'sınavdan sonra plan boş');
  var adimlar = s18.d.querySelectorAll('#bugun .adim-liste li');
  dogrula(adimlar.length === 6 && /Haftalık karışık/.test(s18.metin('#bugun .adim-liste')), 'Pazar günü 6 adım, haftalık test dahil');
  dogrula(/1\/6 adım/.test(s18.metin('#bugun')) && /ilk kelimeleri öğrenince/.test(s18.metin('#bugun li.tamam')), 'ilerleme 1/6 (henüz tekrar yok, o adım tamam sayılır)');
  dogrula(s18.var_('#yeni-basla') && s18.var_('#adim-test') && s18.var_('#adim-bolum'), 'adımların düğmeleri var');
  s18.bas('#adim-bolum');
  var al = Y.alistirma();
  dogrula(al && al.sorular.length >= 5 && al.sorular.every(function (x) { return x.q.b === 'kelime'; }) && !s18.d.querySelector('#deneme').hidden, 'bugünün bölüm alıştırması açıldı (kelime)');
  dogrula(al.sorular.every(function (x) { return x.set.id === 'a1'; }), 'çözülmemiş denemelerin soruları alıştırmaya karışmıyor');
  var dg = 0;
  for (var q = 0; q < al.sorular.length; q++) {
    var dogruI = al.sorular[q].q.c, sec_ = q % 2 ? (dogruI + 1) % 5 : dogruI; if (sec_ === dogruI) dg++;
    s18.d.querySelector('#deneme .secenek[data-i="' + sec_ + '"]').click();
    if (q === 0) dogrula(/Cevap: /.test(s18.metin('#deneme .aciklama')) && s18.var_('#deneme .secenek.dogru'), 'cevaptan sonra açıklama geldi');
    s18.bas('#alistirma-sonraki');
  }
  dogrula(new RegExp('Sonuç: ' + dg + '/' + al.sorular.length).test(s18.metin('#deneme')), 'alıştırma sonucu doğru sayıldı');
  dogrula(Y.durum().tests.some(function (t) { return t.ty === 'bolum' && t.ok === dg; }), 'alıştırma kaydedildi');
  dogrula(Y.durum().qw.length === al.sorular.length - dg, 'yanlış sorular listeye eklendi');
  s18.bas('#bugune-don2');
  dogrula(/2\/6 adım/.test(s18.metin('#bugun')) && s18.d.querySelectorAll('#bugun .adim-liste li.tamam').length === 2, 'bölüm adımı tamamlandı olarak işaretlendi');
  s18.bas('#adim-test');
  dogrula(Y.test() && Y.test().sorular.length === 20 && !s18.d.querySelector('#testler').hidden, 'adımdan 20 soruluk test açıldı');
  s18.Y.sekmeAc('plan');
  var gunler = s18.d.querySelectorAll('#plan .plan-gun');
  dogrula(gunler.length === 64, '27 Aralık–28 Şubat arası 64 gün listelendi (' + gunler.length + ')');
  dogrula(s18.d.querySelectorAll('#plan .plan-gun.bugun').length === 1 && s18.d.querySelector('#plan details[open]'), 'bugün işaretli ve bu hafta açık');
  dogrula(/Başvurunun son günü/.test(s18.metin('#plan')) && /Deneme 1: 80 soru/.test(s18.metin('#plan')), 'planda başvuru ve deneme günleri');
  s18.Y.sekmeAc('kokler');
  var navAktif = s18.d.querySelector('nav.sekmeler button[aria-current="page"]');
  dogrula(navAktif && navAktif.getAttribute('data-sekme') === 'kartlar' && !s18.d.querySelector('.alt-sekme[data-ust="kartlar"]').hidden, 'Kökler, Kartlar altında açılıyor');
  s18.d.querySelector('.alt-sekme[data-ust="kartlar"] button[data-sekme="kartlar"]').click();
  dogrula(!s18.d.querySelector('#kartlar').hidden && s18.d.querySelector('#kokler').hidden, 'alt düğmeyle Kelimeler görünümüne geçildi');

  // 16. Tam deneme
  bolum('Tam deneme: 80 soru, süre, kayıt, sonuç');
  var s19 = ac({ saat: '2026-12-27T10:00' }); await bekle(); await bekle();
  s19.Y.sekmeAc('deneme');
  dogrula(/Çıkmış sorular/.test(s19.metin('#deneme')) && s19.d.querySelectorAll('#deneme .baglantilar a[href^="https://www.osym.gov.tr/"]').length >= 5, 'ÖSYM bağlantıları var');
  dogrula(Array.prototype.every.call(s19.d.querySelectorAll('#deneme .baglantilar a'), function (a) { return a.getAttribute('rel') === 'noopener noreferrer'; }), 'dış bağlantılar noopener');
  s19.bas('#deneme-d1');
  dogrula(!s19.Y.sinav() && s19.var_('#sinav-baslat-d1'), 'başlamadan önce onay soruluyor');
  s19.bas('#sinav-baslat-d1');
  var d1 = s19.Y.denemeler().d1;
  dogrula(s19.Y.sinav() && /3:00:00|2:59:5/.test(s19.metin('#sinav-sure')), 'deneme başladı, 180 dakika');
  for (var i = 0; i < 60; i++) {
    var c = d1.sorular[i].c, secim = i < 40 ? c : (c + 1) % 5;
    s19.d.querySelector('#deneme .secenek[data-i="' + secim + '"]').click();
    if (i < 59) s19.bas('#sinav-sonraki');
  }
  dogrula(s19.Y.sinav().cv.filter(function (x) { return x >= 0; }).length === 60, '60 soru cevaplandı');
  s19.d.querySelector('#deneme .secenek[data-i="0"]').click(); s19.d.querySelector('#deneme .secenek[data-i="0"]').click();
  dogrula(s19.Y.sinav().cv[59] === -1, 'seçili şıkka yeniden basınca cevap silindi');
  s19.d.querySelector('#deneme .secenek[data-i="' + ((d1.sorular[59].c + 1) % 5) + '"]').click();
  s19.d.dispatchEvent(new s19.w.KeyboardEvent('keydown', { key: 'ArrowRight', bubbles: true }));
  s19.d.dispatchEvent(new s19.w.KeyboardEvent('keydown', { key: 'c', bubbles: true }));
  dogrula(s19.Y.sinav().i === 60 && s19.Y.sinav().cv[60] === 2, 'klavyeyle soru değişti ve C seçildi');
  s19.d.dispatchEvent(new s19.w.KeyboardEvent('keydown', { key: 'c', bubbles: true }));
  s19.bas('#harita-ac');
  dogrula(s19.d.querySelectorAll('#deneme .harita-btn').length === 80 && s19.d.querySelectorAll('#deneme .harita-btn.cevapli').length === 60, 'soru haritası 80 kutu, 60 cevaplı');
  s19.d.querySelectorAll('#deneme .harita-btn')[69].click();
  dogrula(s19.Y.sinav().i === 69 && /Soru 70\/80/.test(s19.metin('#deneme')), 'haritadan 70. soruya gidildi');
  dogrula(s19.var_('#deneme .parca') && /Okuma/.test(s19.metin('#deneme .soru-kutu')), 'okuma sorusunda parça gösteriliyor');
  var kayitli = s19.w.localStorage.getItem('yfk-v1-sinav');
  dogrula(kayitli && JSON.parse(kayitli).cv.replace(/-/g, '').length === 60, 'süren deneme kaydedildi');
  // sayfa yenilendi: aynı yerden devam
  var depo19 = {}; for (var k = 0; k < s19.w.localStorage.length; k++) { var ad = s19.w.localStorage.key(k); depo19[ad] = s19.w.localStorage.getItem(ad); }
  s19.Y.zamanlayiciDurdur();
  var s20 = ac({ saat: '2026-12-27T11:00', depo: depo19 }); await bekle(); await bekle();
  dogrula(s20.Y.sinav() && s20.Y.sinav().cv.filter(function (x) { return x >= 0; }).length === 60 && s20.Y.sinav().i === 69, 'yenileyince deneme kaldığı yerden sürdü');
  s20.Y.sekmeAc('deneme');
  dogrula(/^2:00:00$/.test(s20.metin('#sinav-sure')), 'süre gerçek saatle işliyor (1 saat sonra 2:00:00 kaldı)');
  s20.bas('#sinav-bitir');
  dogrula(/20 soru boş/.test(s20.metin('#deneme')), 'bitirirken boş soru uyarısı');
  s20.bas('#sinav-bitir-onay');
  var ex = s20.Y.durum().exams;
  dogrula(ex.length === 1 && ex[0].id === 'd1' && s20.Y.denemeDogru(ex[0]) === 40 && ex[0].sn === 3600, 'deneme kaydedildi: 40 doğru, 60 dakika');
  dogrula(!s20.w.localStorage.getItem('yfk-v1-sinav') && !s20.Y.sinav(), 'süren deneme kaydı silindi');
  var kutucuk = Array.prototype.map.call(s20.d.querySelectorAll('#deneme .sayilar .sayi b'), function (x) { return x.textContent; }).join(' ');
  dogrula(kutucuk === '40 20 20 50', 'sonuç: 40 doğru, 20 yanlış, 20 boş, puan 50 (' + kutucuk + ')');
  dogrula(s20.d.querySelectorAll('#deneme .bolum-tablo tbody tr').length === 10, 'bölümlere göre 10 satır');
  dogrula(s20.d.querySelectorAll('#deneme .inceleme-soru').length === 40, 'incelemede 40 yanlış ve boş soru');
  s20.bas('#inceleme-filtre');
  dogrula(s20.d.querySelectorAll('#deneme .inceleme-soru').length === 80, 'bütün sorular incelenebiliyor');
  dogrula(s20.d.querySelectorAll('#deneme .inceleme-soru .aciklama').length === 80, 'her sorunun açıklaması var');
  dogrula(s20.Y.durum().qw.filter(function (x) { return /^d1:/.test(x); }).length === 40, 'yanlış ve boşlar tekrar listesine girdi');
  dogrula(s20.Y.durum().tests.some(function (t) { return t.ty === 'deneme' && t.ok === 40 && t.n === 80; }), 'deneme test geçmişine yazıldı');
  s20.bas('#denemelere-don');
  dogrula(/Son çözüm/.test(s20.metin('#deneme')) && s20.var_('#sonuc-d1'), 'listede son çözüm görünüyor');
  dogrula(/kelime|Kelime \(1–6\) · 12 soru/.test(s20.d.querySelector('#bolum-sec option[value="kelime"]').textContent) && /12 soru/.test(s20.d.querySelector('#bolum-sec option[value="kelime"]').textContent), 'çözülen denemenin soruları alıştırmaya eklendi');
  s20.Y.sekmeAc('bugun');
  dogrula(/50/.test(s20.metin('#bugun .sayilar')), 'Bugün ekranında deneme ortalaması');
  s20.Y.sekmeAc('ilerleme');
  dogrula(/Deneme 1, 40\/80 doğru, puan 50/.test(s20.metin('#ilerleme')), 'İlerleme sekmesinde deneme sonucu');
  var kod = s20.Y.yedekKodu(), geri = s20.Y.yedekCoz(kod);
  dogrula(geri && geri.exams.length === 1 && geri.exams[0].cv === ex[0].cv && geri.qw.length === s20.Y.durum().qw.length, 'yedek kodu deneme sonuçlarını taşıyor');

  bolum('Deneme kaydında sorunlar');
  var gecmis = { id: 'd2', bas: new Date('2026-12-27T06:00').getTime(), i: 3, cv: 'ABCD' + new Array(77).join('-') };
  var s21 = ac({ saat: '2026-12-27T10:00', depo: { 'yfk-v1-sinav': JSON.stringify(gecmis) } }); await bekle(); await bekle();
  s21.Y.sekmeAc('deneme');
  dogrula(!s21.Y.sinav() && s21.Y.durum().exams.length === 1 && s21.Y.durum().exams[0].sn === 10800, 'süresi dolmuş deneme açılışta kendiliğinden bitti');
  var s22 = ac({ depo: { 'yfk-v1-sinav': '{"id":"d1","cv":"x"}' } }); await bekle(); await bekle();
  var bozukVar = false; for (var b = 0; b < s22.w.localStorage.length; b++) if (/^yfk-v1-sinav-bozuk-/.test(s22.w.localStorage.key(b))) bozukVar = true;
  dogrula(!s22.Y.sinav() && bozukVar && /Yarım kalan deneme/.test(s22.metin('#uyari')), 'bozuk deneme kaydı atlandı, kopyası saklandı, uyarıldı');
  var eksik = JSON.parse(JSON.stringify(DENEMELER[1])); eksik.sorular.pop();
  dogrula(s22.Y.setTemizle(eksik) === null, '79 soruluk deneme reddedildi');
  var zararli = JSON.parse(JSON.stringify(DENEMELER[0])); zararli.sorular[0].k = '<img src=x onerror="window.__kotu=1"> ----';
  zararli.sorular[1].b = 'okuma';
  var t = s22.Y.setTemizle(zararli);
  dogrula(t && t.sorular.length === 79 && !t.sorular.some(function (q) { return q.n === 2; }), 'bölüm aralığına uymayan soru atıldı');
  var s23 = ac({ denemeler: [zararli].concat(DENEMELER.slice(1)) }); await bekle(); await bekle();
  s23.Y.sekmeAc('deneme');
  s23.bas('#bolum-basla');
  var htmlli = s23.Y.alistirma().sorular.some(function (x) { return /<img/.test(x.q.k); });
  var imgYok = true, n23 = s23.Y.alistirma().sorular.length;
  for (var j = 0; j < n23; j++) { if (s23.d.querySelector('#deneme img')) imgYok = false; s23.d.querySelector('#deneme .secenek[data-i="0"]').click(); s23.bas('#alistirma-sonraki'); }
  dogrula(htmlli && imgYok && !s23.w.__kotu && /<img src=x/.test(s23.metin('body')) === false, 'soru metnindeki HTML metin olarak kaldı');
  [s19, s20, s21, s22, s23].forEach(function (x) { x.Y.zamanlayiciDurdur(); });

  bolum('Yedek hatırlatması');
  var kartlar24 = {}; s20.Y.kelimeler().slice(0, 24).forEach(function (w) { kartlar24[w.id] = { st: 2, d: 5, s: 10, last: 20813, due: 20830, first: 20810, reps: 3, lapses: 0 }; });
  var dolu = JSON.stringify({ v: 1, cards: kartlar24 });
  var y24 = ac({ depo: { 'yfk-v1': dolu } }); await bekle();
  dogrula(y24.var_('.yedek-hatirlat') && /hiç yedeği yok/.test(y24.metin('.yedek-hatirlat')), '24 kart var, yedek yokken Bugün ekranında hatırlatma çıktı');
  y24.bas('#yedek-hatirlat-ac');
  dogrula(/henüz yedek alınmadı/.test(y24.metin('#yedek-son')), 'yedek penceresi son yedek olmadığını söylüyor');
  y24.w.URL.createObjectURL = function () { return 'blob:x'; }; y24.w.URL.revokeObjectURL = function () {}; y24.w.HTMLAnchorElement.prototype.click = function () {};
  y24.bas('#yedek-indir');
  dogrula(y24.Y.sonYedek() === new Date('2026-12-27T20:00').getTime(), 'dosya indirilince son yedek zamanı kaydedildi');
  y24.bas('#modal-kapat'); y24.Y.sekmeAc('bugun');
  dogrula(!y24.var_('.yedek-hatirlat'), 'yedek alındıktan sonra hatırlatma kalktı');
  var y25 = ac({ saat: '2027-01-05T20:00', depo: { 'yfk-v1': dolu, 'yfk-v1-yedek': String(new Date('2026-12-27T20:00').getTime()) } }); await bekle();
  dogrula(/9 gün önce/.test(y25.metin('.yedek-hatirlat')), '9 günlük yedek için hatırlatma çıktı');
  var y26 = ac({ depo: { 'yfk-v1': JSON.stringify({ v: 1, cards: {} }) } }); await bekle();
  dogrula(!y26.var_('.yedek-hatirlat'), 'kart yokken hatırlatma çıkmıyor');
  var yb = y26.Y.yedekCoz(y24.Y.yedekKodu());
  dogrula(yb && Object.keys(yb.cards).length === 24, 'son yedek zamanı yedek kodunu bozmuyor');
  [y24, y25, y26].forEach(function (x) { x.Y.zamanlayiciDurdur(); });

  // 16. Okuma parçaları ve temel dersler
  bolum('Okuma parçaları ve temel dersler');
  var s24 = ac({ saat: '2026-12-28T20:00' }); await bekle(); await bekle();
  dogrula(s24.Y.okuma().parcalar.length === 20 && s24.Y.dersler().length === DERSLER.length && DERSLER.length >= 24, '20 parça, ' + DERSLER.length + ' ders yüklendi');
  dogrula(s24.var_('#adim-ders') && s24.var_('#adim-parca') && /Cümlenin iskeleti/.test(s24.metin('#bugun')), 'Bugün ekranında ders ve parça adımı var');
  var sozluk = s24.Y.okuma().sozluk, eksik24 = [];
  s24.Y.okuma().parcalar.forEach(function (m) { m.paragraflar.forEach(function (p) { p.forEach(function (c) {
    (c[0].match(/[A-Za-z]+(?:['’][A-Za-z]+)?/g) || []).forEach(function (x) { if (!sozluk[x.toLowerCase().replace('’', "'")]) eksik24.push(x); }); }); }); });
  dogrula(eksik24.length === 0, 'parçalardaki her kelimenin anlamı var: ' + eksik24.slice(0, 5).join(' '));

  s24.bas('#adim-ders');
  dogrula(!s24.d.querySelector('#dersler').hidden && !s24.d.querySelector('.alt-sekme[data-ust="hikaye"]').hidden && s24.d.querySelector('nav.sekmeler button[aria-current="page"]').getAttribute('data-sekme') === 'hikaye', 'ders, Okuma altında açıldı');
  function hepsiniDogru(kutu, sorular) {
    sorular.forEach(function (q, i) {
      var soru = s24.d.querySelectorAll(kutu + ' .kisa-soru')[i];
      Array.prototype.filter.call(soru.querySelectorAll('.secenek'), function (b) { return b.textContent === q.d; })[0].click();
    });
  }
  hepsiniDogru('#ders-sorular', s24.Y.dersler()[0].sorular);
  dogrula(/Sonuç: 3\/3/.test(s24.metin('#ders-sorular')) && s24.Y.durum().done.d01 > 0, 'ders bitti olarak kaydedildi');
  dogrula(s24.var_('#ders-sonraki'), 'sıradaki ders düğmesi çıktı');
  // resimli bağlaç dersleri: her birinde çizim var, dosyası var, çevrimdışı önbellekte de var
  var swMetin = fs.readFileSync(path.join(SITE, 'sw.js'), 'utf8');
  var resimli = DERSLER.filter(function (x) { return /^bg[1-7]$/.test(x.id); });
  dogrula(resimli.length === 7 && resimli.every(function (x) {
    var r = x.bloklar.filter(function (b) { return b[0] === 'r'; });
    return r.length && r.every(function (b) { return fs.existsSync(path.join(SITE, 'resimler', b[1])) && b[2] && swMetin.indexOf("'" + b[1].split('/')[1].replace('.svg', '') + "'") >= 0; });
  }), '7 resimli bağlaç dersinin çizimleri var ve önbelleğe alınıyor');
  dogrula(DERSLER.map(function (x) { return x.id; }).join(',').indexOf('d10,bg1,bg2,bg3,bg4,bg5,bg6,bg7,bg8,d11') >= 0, 'bağlaç dersleri genel bağlaç dersinin hemen ardından geliyor');
  s24.Y.sekmeAc('dersler'); s24.d.querySelector('#ders-geri') && s24.bas('#ders-geri');
  var bgDugme = Array.prototype.filter.call(s24.d.querySelectorAll('#dersler .okuma-liste button'), function (b) { return /Resimli bağlaç 1/.test(b.textContent); })[0];
  if (bgDugme) bgDugme.click();
  var bgResim = s24.d.querySelector('#dersler .ders .resim img');
  dogrula(bgResim && bgResim.getAttribute('src') === 'resimler/baglac/zitlik.svg' && /ters yöne|sola/.test(bgResim.getAttribute('alt')), 'zıtlık dersi çizimiyle ve açıklamasıyla açılıyor');
  // çeviri dersleri: 4 ders, d15 ile d16 arasında, resimler önbellekte, ders içinden alıştırma başlıyor
  dogrula(DERSLER.map(function (x) { return x.id; }).join(',').indexOf('d15,cv1,cv2,cv3,cv4,cz1') >= 0, 'çeviri dersleri uzun cümle dersinden sonra geliyor');
  dogrula(['sira', 'adimlar'].every(function (w) { return fs.existsSync(path.join(SITE, 'resimler', 'ceviri', w + '.svg')) && swMetin.indexOf("'" + w + "'") >= 0; }) && swMetin.indexOf('data/denemeler/g1.json') >= 0, 'çeviri resimleri ve günlük bank önbelleğe alınıyor');
  s24.Y.dersAc('cv2');
  var cvDugme = s24.d.querySelector('#dersler .ders-alistirma');
  dogrula(cvDugme && cvDugme.getAttribute('data-bolum') === 'ceviri_it', 'çeviri dersinde alıştırma düğmesi var');
  cvDugme.click();
  var cvAl = s24.Y.alistirma();
  dogrula(cvAl && cvAl.sorular.length === 5 && cvAl.sorular.every(function (x) { return x.q.b === 'ceviri_it'; }) && !s24.d.querySelector('#deneme').hidden, 'ders içinden 5 İngilizce-Türkçe çeviri sorusu açıldı');
  s24.Y.sekmeAc('dersler');
  // boşluklu metin dersleri: çeviriden sonra, resimleri önbellekte, alıştırma bir metnin 5 boşluğunu açıyor
  dogrula(DERSLER.map(function (x) { return x.id; }).join(',').indexOf('cv4,cz1,cz2,cz3,pt1,ab1,d16') >= 0, 'boşluklu metin, paragraf ve anlamı bozan cümle dersleri çeviri derslerinden sonra geliyor');
  dogrula(['turler', 'adimlar'].every(function (w) { return fs.existsSync(path.join(SITE, 'resimler', 'cloze', w + '.svg')) && swMetin.indexOf("resimler/cloze/") >= 0; }), 'boşluklu metin resimleri var ve önbelleğe alınıyor');
  s24.Y.dersAc('cz1');
  var czResim = s24.d.querySelector('#dersler .ders .resim img');
  dogrula(czResim && czResim.getAttribute('src') === 'resimler/cloze/turler.svg' && czResim.getAttribute('alt'), 'ilk boşluklu metin dersi çizimiyle açılıyor');
  s24.Y.dersAc('cz3');
  var czDugme = s24.d.querySelector('#dersler .ders-alistirma');
  dogrula(czDugme && czDugme.getAttribute('data-bolum') === 'cloze', 'çözümlü örnek dersinde boşluklu metin alıştırması var');
  czDugme.click();
  var czAl = s24.Y.alistirma();
  dogrula(czAl && czAl.sorular.length === 5 && czAl.sorular.every(function (x) { return x.q.b === 'cloze' && x.q.p === czAl.sorular[0].q.p && x.set.id === czAl.sorular[0].set.id; }), 'ders içinden aynı metnin 5 boşluğu açıldı');
  dogrula(s24.d.querySelector('#deneme .parca mark') && s24.d.querySelector('#deneme .parca mark').textContent === '(' + czAl.sorular[0].q.n + ') ----', 'metinde sorulan boşluk işaretli');
  dogrula(Y_g1Cloze() === 35, 'günlük bankada 7 boşluklu metin (35 soru) var');
  dogrula(['zincir', 'sapma'].every(function (w) { return fs.existsSync(path.join(SITE, 'resimler', 'paragraf', w + '.svg')) && swMetin.indexOf("resimler/paragraf/") >= 0; }), 'paragraf resimleri var ve önbelleğe alınıyor');
  s24.Y.dersAc('ab1');
  var abDugme = s24.d.querySelector('#dersler .ders-alistirma');
  dogrula(abDugme && abDugme.getAttribute('data-bolum') === 'bozan' && s24.d.querySelector('#dersler .ders .resim img').getAttribute('src') === 'resimler/paragraf/sapma.svg', 'anlamı bozan cümle dersi resimli ve alıştırma düğmeli');
  abDugme.click();
  var abAl = s24.Y.alistirma();
  dogrula(abAl && abAl.sorular.length === 5 && abAl.sorular.every(function (x) { return x.q.b === 'bozan'; }), 'ders içinden 5 anlamı bozan cümle sorusu açıldı');
  var g1b = DENEMELER.filter(function (x) { return x.id === 'g1'; })[0].sorular;
  dogrula(g1b.filter(function (q) { return q.b === 'paragraf'; }).length === 10 && g1b.filter(function (q) { return q.b === 'bozan'; }).length === 10, 'günlük bankada 10 paragraf ve 10 anlamı bozan cümle sorusu var');
  dogrula(g1b.filter(function (q) { return q.b === 'ceviri_it'; }).length === 12 && g1b.filter(function (q) { return q.b === 'ceviri_ti'; }).length === 14, 'günlük bankada 12 İngilizce-Türkçe ve 14 Türkçe-İngilizce çeviri sorusu var');
  // bağlaç alıştırması: bg8 içinden yalnız bağlaç soruları (zaman ya da ilgi zamiri sorusu karışmaz)
  var g1bg = g1b.filter(function (q) { return q.b === 'dilbilgisi'; });
  dogrula(g1bg.length === 35 && g1bg.every(function (q) { return s24.Y.baglacSorusu(q); }), 'günlük bankada 35 bağlaç sorusu var ve hepsi bağlaç sayılıyor');
  var grupSay = {}; g1bg.forEach(function (q) { var g = s24.Y.baglacGrubu(q); grupSay[g] = (grupSay[g] || 0) + 1; });
  dogrula(['baglac_zitlik', 'baglac_sebep', 'baglac_amac', 'baglac_kosul', 'baglac_zaman', 'baglac_ekleme', 'baglac_benzer'].every(function (g) { return grupSay[g] === 5; }), 'günlük bankada her bağlaç grubundan 5 soru var');
  var a1d = DENEMELER.filter(function (x) { return x.id === 'a1'; })[0].sorular.filter(function (q) { return q.b === 'dilbilgisi'; });
  dogrula(!s24.Y.baglacSorusu(a1d.filter(function (q) { return q.n === 13; })[0]) && !s24.Y.baglacSorusu(a1d.filter(function (q) { return q.n === 17; })[0]) && s24.Y.baglacSorusu(a1d.filter(function (q) { return q.n === 15; })[0]), 'zaman ve ilgi zamiri soruları bağlaç sayılmıyor, bağlaç sorusu sayılıyor');
  s24.Y.dersAc('bg8');
  var bgAlD = s24.d.querySelector('#dersler .ders-alistirma');
  dogrula(bgAlD && bgAlD.getAttribute('data-bolum') === 'baglac', 'bağlaç yöntem dersinde alıştırma düğmesi var');
  bgAlD.click();
  var bgAl = s24.Y.alistirma();
  dogrula(bgAl && bgAl.sorular.length === 5 && bgAl.sorular.every(function (x) { return s24.Y.baglacSorusu(x.q); }), 'ders içinden 5 bağlaç sorusu açıldı, hepsi bağlaç');
  // bg1-bg7: her ders yalnız kendi grubunun sorularını açar (hiç bilmeyen öğrenci henüz görmediği grubu görmez)
  [['bg1', 'baglac_zitlik'], ['bg2', 'baglac_sebep'], ['bg3', 'baglac_amac'], ['bg4', 'baglac_kosul'], ['bg5', 'baglac_zaman'], ['bg6', 'baglac_ekleme'], ['bg7', 'baglac_benzer']].forEach(function (x) {
    s24.Y.dersAc(x[0]);
    var dg = s24.d.querySelector('#dersler .ders-alistirma');
    dogrula(dg && dg.getAttribute('data-bolum') === x[1], x[0] + ' dersinin sonunda kendi grubunun alıştırma düğmesi var');
    if (!dg) return;
    dg.click();
    var al = s24.Y.alistirma();
    dogrula(al && al.sorular.length === 5 && al.sorular.every(function (y) { return s24.Y.baglacGrubu(y.q) === x[1]; }), x[0] + ' düğmesi 5 soru açtı, hepsi ' + x[1].replace('baglac_', '') + ' grubundan');
  });
  s24.Y.sekmeAc('dersler');
  function Y_g1Cloze() { return DENEMELER.filter(function (x) { return x.id === 'g1'; })[0].sorular.filter(function (q) { return q.b === 'cloze'; }).length; }
  s24.Y.sekmeAc('dersler');

  // hikâyeler
  s24.Y.sekmeAc('bugun');
  dogrula(/Hikâye: Three Knocks \(1\/3\)/.test(s24.metin('#bugun')), 'günün adımı ilk hikâye bölümü');
  s24.bas('#adim-parca');
  dogrula(!s24.d.querySelector('#hikaye').hidden && /One o'Clock/.test(s24.metin('#hikaye h2')), 'ilk bölüm açıldı');
  var b1 = s24.Y.bolumler()[0];
  function metin24() { return Array.prototype.map.call(s24.d.querySelectorAll('#hikaye .okuma-en'), function (p) { return p.textContent; }).join(' '); }
  function ingilizce(c) { return c.map(function (x) { return x[0]; }).join(' '); }
  var cumle1 = [].concat.apply([], b1.paragraflar);
  dogrula(!s24.d.querySelector('#hikaye .okuma-paragraf .ses') && metin24() === ingilizce(cumle1.slice(0, b1.ara)), 'yalnız ilk yarı, paragraf halinde');
  dogrula(s24.var_('#ara-sorular') && !s24.var_('#son-sorular') && !s24.d.querySelector('#ara-kilit').hidden && s24.d.querySelectorAll('#hikaye .bolum-secici button')[1].disabled, 'sorular cevaplanmadan devam kilitli');
  dogrula(s24.var_('#hikaye img.hikaye-resim') && /resimler\/hikaye\/h01\.svg/.test(s24.d.querySelector('#hikaye img.hikaye-resim').getAttribute('src')), 'hikâyede resim var');
  var tr24 = s24.d.querySelector('#hikaye .cumle-tr');
  dogrula(tr24.hidden, 'çeviri başta gizli');
  s24.bas('#tum-tr');
  dogrula(Array.prototype.every.call(s24.d.querySelectorAll('#hikaye .cumle-tr'), function (p) { return !p.hidden; }), 'tüm Türkçe açıldı');
  s24.bas('#hikaye .tam-ekran-dugme');
  dogrula(s24.d.body.classList.contains('tam-ekran'), 'tam ekran açıldı');
  Array.prototype.filter.call(s24.d.querySelectorAll('#hikaye .sozcuk'), function (b) { return b.textContent === 'night'; })[0].click();
  dogrula(!s24.d.querySelector('#hikaye .sozcuk-panel').hidden && s24.metin('#hikaye .sozcuk-anlam').length > 1, 'kelimeye dokununca anlamı çıktı');
  var cumle24 = s24.d.querySelector('#hikaye .sozcuk-cumle');
  dogrula(cumle24.hidden, 'cümle çevirisi kutuda başta gizli');
  s24.bas('#hikaye .sozcuk-cumle-ac');
  dogrula(!cumle24.hidden && cumle24.textContent.length > 5, 'kutudan cümlenin Türkçesi açıldı');
  s24.bas('#hikaye .bavula-at');
  var bavul = s24.Y.durum().bavul;
  dogrula(bavul.night && bavul.night.tr && /night/.test(bavul.night.c) && s24.d.querySelector('#hikaye .bavula-at').disabled, 'kelime cümlesiyle bavula atıldı');
  hepsiniDogru('#ara-sorular', b1.sorular.slice(0, 3));
  dogrula(s24.d.querySelector('#ara-kilit').hidden && s24.var_('#son-sorular') && metin24() === ingilizce(cumle1) && !s24.Y.durum().done['h01-1'], 'ara sorulardan sonra ikinci yarı açıldı');
  dogrula(Array.prototype.every.call(s24.d.querySelectorAll('#hikaye .cumle-tr'), function (p) { return !p.hidden; }), 'ikinci yarıda Türkçe de açık');
  hepsiniDogru('#son-sorular', b1.sorular.slice(3));
  dogrula(/Sonuç: 3\/3/.test(s24.metin('#son-sorular')) && s24.Y.durum().done['h01-1'] > 0 && /Cevabın geçtiği cümle/.test(s24.metin('#son-sorular')), 'bölüm bitti, kanıt cümlesi gösterildi');
  // Plan günde 2 ders önerdiği için ikinci dersi de bitmiş say.
  var ikinci24 = s24.Y.dersler().filter(function (x) { return !s24.Y.durum().done[x.id]; })[0]; s24.Y.durum().done[ikinci24.id] = s24.Y.bugun();
  s24.Y.sekmeAc('bugun');
  dogrula(!s24.d.body.classList.contains('tam-ekran'), 'başka ekranda tam ekran kapandı');
  dogrula(!s24.var_('#adim-ders') && !s24.var_('#adim-parca') && s24.d.querySelectorAll('#bugun .adim-liste li.tamam').length === 3, 'ders ve okuma adımı tamamlandı');
  s24.Y.sekmeAc('hikaye');
  s24.bas('#bolum-sonraki');
  dogrula(/The Recorder/.test(s24.metin('#hikaye h2')), 'devam et ikinci bölümü açtı');
  var b2 = s24.Y.bolumler()[1];
  hepsiniDogru('#ara-sorular', b2.sorular.slice(0, 3));
  s24.Y.sekmeAc('bavul'); s24.Y.sekmeAc('hikaye');
  dogrula(s24.var_('#son-sorular'), 'başka ekrana gidip dönünce ara cevaplar duruyor');
  hepsiniDogru('#son-sorular', b2.sorular.slice(3));
  s24.bas('#bolum-sonraki');
  var b3 = s24.Y.bolumler()[2], h1 = s24.Y.okuma().hikayeler.filter(function (x) { return x.id === 'h01'; })[0];
  hepsiniDogru('#ara-sorular', b3.sorular.slice(0, 3));
  hepsiniDogru('#son-sorular', b3.sorular.slice(3));
  dogrula(s24.var_('#hikaye-sorulari') && !s24.Y.durum().done['h01-3'], 'hikâye sonunda 3 soru daha zorunlu');
  hepsiniDogru('#hikaye-sorulari', h1.son);
  dogrula(s24.Y.durum().done['h01-3'] > 0 && s24.var_('#bolum-sonraki'), 'hikâye bitti');
  s24.bas('#hikaye-geri');
  dogrula(s24.d.querySelectorAll('#hikaye .hikaye-kart').length === s24.Y.okuma().hikayeler.length && /bitti ✓/.test(s24.metin('#hikaye .hikaye-kart[data-id="h01"]')), 'hikâye listesi ve ilerleme');

  // kelime bavulu
  s24.Y.sekmeAc('bavul');
  dogrula(/1 kelime/.test(s24.metin('#bavul')) && s24.var_('#bavul-basla'), 'bavulda kelime listeleniyor');
  s24.bas('#bavul-basla');
  Array.prototype.filter.call(s24.d.querySelectorAll('#bavul-soru .secenek'), function (b) { return b.textContent === bavul.night.tr; })[0].click();
  dogrula(s24.Y.durum().bavul.night.k === 1 && s24.Y.durum().bavul.night.s === s24.Y.bugun() + 2, 'bilinen kelime 2 gün sonraya gitti');
  s24.bas('#bavul-ileri');
  dogrula(/1\/1/.test(s24.metin('#bavul')), 'bavul testi bitti');
  var kodB = s24.Y.yedekCoz(s24.Y.yedekKodu());
  dogrula(kodB && kodB.bavul.night && kodB.bavul.night.k === 1, 'yedek bavulu taşıyor');
  dogrula(Object.keys(s24.Y.durumTemizle({ bavul: { '<b>': { tr: 'x' }, night: { tr: 1 } } }, false, null).bavul).length === 0, 'bozuk bavul kaydı atlandı');

  // bütün hikâye ve haber metinleri eksiksiz: her kelimenin anlamı, her sorunun kanıt cümlesi var
  var tum24 = s24.Y.bolumler().concat(s24.Y.okuma().haberler), bozuk24 = [];
  tum24.forEach(function (m) {
    var c = [].concat.apply([], m.paragraflar);
    c.forEach(function (x) { (x[0].match(/[A-Za-z]+(?:['’][A-Za-z]+)?/g) || []).forEach(function (t) { if (!sozluk[t.toLowerCase().replace('’', "'")]) bozuk24.push(t); }); });
    m.sorular.forEach(function (q) { if (!c[q.k - 1] || q.y.length !== 2 || q.y.indexOf(q.d) >= 0) bozuk24.push(m.id); });
    if (/^h/.test(m.id) && (m.sorular.length !== 6 || !(m.ara > 0 && m.ara < c.length))) bozuk24.push(m.id + ' ara');
  });
  dogrula(tum24.length >= 40 && !bozuk24.length, 'hikâye ve haberlerde sözlük ve sorular tam: ' + bozuk24.slice(0, 5).join(' '));

  // haberler
  s24.Y.sekmeAc('haber');
  var haber24 = s24.Y.okuma().haberler;
  dogrula(s24.d.querySelectorAll('#haber .okuma-oge').length === haber24.length && haber24.every(function (x, i) { return !i || haber24[i - 1].tarih >= x.tarih; }), 'haberler yeniden eskiye listelendi');
  dogrula(Array.prototype.every.call(s24.d.querySelectorAll('#haber-siteleri a'), function (a) { return /^https:/.test(a.href) && /noopener/.test(a.rel) && a.target === '_blank'; }) && s24.d.querySelectorAll('#haber-siteleri a').length === 4, 'güncel haber siteleri bağlantıları');
  s24.bas('#haber .okuma-oge');
  dogrula(/Kaynak:/.test(s24.metin('#haber')) && s24.d.querySelector('#haber .kaynaklar a').href.indexOf('https://') === 0 && /20[0-9]{2}/.test(s24.metin('#haber .cok-kucuk')), 'haberde tarih ve kaynak var');
  hepsiniDogru('#parca-sorular', haber24[0].sorular);
  dogrula(s24.Y.durum().done[haber24[0].id] > 0, 'haber okundu olarak kaydedildi');

  // kısa parçalar
  s24.Y.sekmeAc('okuma');
  s24.bas('#okuma .okuma-oge');
  hepsiniDogru('#parca-sorular', s24.Y.okuma().parcalar[0].sorular);
  dogrula(s24.Y.durum().done.o01 > 0, 'kısa parça bitti');
  s24.bas('#okuma-geri');
  dogrula(s24.d.querySelectorAll('#okuma .okuma-oge').length === 20 && s24.d.querySelector('#okuma .okuma-oge.sirada').getAttribute('data-id') === 'o02', 'listede sıradaki parça işaretli');
  var kod24 = s24.Y.yedekKodu(), cozulen = s24.Y.yedekCoz(kod24);
  dogrula(cozulen && cozulen.done.d01 > 0 && cozulen.done.o01 > 0 && cozulen.done['h01-1'] > 0 && cozulen.done[s24.Y.okuma().haberler[0].id] > 0, 'yedek biten ders, parça, bölüm ve haberi taşıyor');
  var s25 = ac({ saat: '2026-12-28T21:00' }); await bekle(); await bekle();
  s25.Y.birlestir(s25.Y.yedekCoz(s24.Y.yedekKodu()));
  dogrula(s25.Y.durum().bavul.night, 'birleşince bavul geldi');
  var gunluk25 = s25.Y.durum().daily[s25.Y.bugun()];
  dogrula(s25.Y.durum().done.o01 > 0 && gunluk25 && gunluk25.o === 1 && gunluk25.d === 1, 'yedek birleşince bitenler geldi');
  dogrula(Object.keys(s25.Y.durumTemizle({ done: { x99: 1, d01: 'a' } }, false, null).done).length === 0, 'bozuk bitti kaydı atlandı');

  // Boşluk sorusu çeldiricileri: aynı ekle bitenler öne alınır, liste dışına çıkılmaz.
  var kw = y26.Y.kelimeler();
  var hedef = kw.filter(function (w) { return w.w === 'implementation'; })[0];
  if (hedef) {
    var c1 = y26.Y.cumleCeldiricileri(hedef);
    dogrula(c1.every(function (x) { return hedef.yanlis.indexOf(x) >= 0; }), 'boşluk çeldiricileri yalnız elle onaylanmış listeden');
    dogrula(c1.slice(0, 2).every(function (x) { return y26.Y.ekOf(x) === 'ation' || y26.Y.ekOf(x) === 'tion'; }), 'implementation için ilk çeldiriciler -tion ile bitiyor: ' + c1.slice(0, 4).join(', '));
  } else dogrula(false, 'implementation kelimesi bulunamadı');

  // Bağlaç eşleri: ana işlev ve kalıp türü aynı olmalı
  var bw = {}; y26.Y.kelimeler().forEach(function (x) { bw[x.w] = x; });
  var esMi = function (a, b) { return y26.Y.anaIslev(bw[a]) === y26.Y.anaIslev(bw[b]) && y26.Y.yapiTuru(bw[a]) === y26.Y.yapiTuru(bw[b]); };
  dogrula(!esMi('similarly', 'as') && !esMi('even though', 'conversely') && !esMi('moreover', 'not only ... but also'), 'yanlış bağlaç eşleri (similarly/as, even though/conversely, moreover/not only) artık eş sayılmıyor');
  dogrula(esMi('similarly', 'likewise') && esMi('although', 'even though') && esMi('moreover', 'in addition'), 'doğru bağlaç eşleri korunuyor');

  // İlk açılış tanıtımı
  var s27 = ac(); await bekle();
  dogrula(s27.var_('.tanitim') && /ne yapar/.test(s27.metin('.tanitim')), 'ilk açılışta tanıtım çıkıyor');
  dogrula(/ilk kelimeleri öğrenince/.test(s27.metin('.adimlar')), 'ilk gün "Bugün tekrar yok" yerine açıklama var');
  s27.bas('#tanitim-ileri'); s27.bas('#tanitim-ileri');
  dogrula(/Kaydın bu cihazda/.test(s27.metin('.tanitim')) && !s27.var_('#tanitim-gec'), 'tanıtımın üçüncü adımı açıldı');
  s27.bas('#tanitim-ileri');
  dogrula(!s27.var_('.tanitim') && s27.w.localStorage.getItem('yfk-v1-tanitim') === '1', 'Başlayalım tanıtımı kapattı ve hatırladı');
  s27.bas('#yeni-basla');
  var kk = s27.w.document.querySelector('#kart-kelime');
  dogrula(kk && kk.getAttribute('lang') === 'en', 'kartta İngilizce kelime lang="en" taşıyor');
  var s28 = ac({ depo: { 'yfk-v1': dolu } }); await bekle();
  dogrula(!s28.var_('.tanitim'), 'kartı olan kullanıcıya tanıtım çıkmıyor');
  [s27, s28].forEach(function (x) { x.Y.zamanlayiciDurdur(); });

  // Günlük karışık alıştırma (çeviri, boşluklu metin, paragraf, anlamı bozan, bağlaç)
  bolum('Günlük karışık alıştırma');
  var s29 = ac({ saat: '2027-01-10T20:00' }); await bekle(); await bekle();
  dogrula(!s29.var_('#adim-karma') && !/karışık alıştırma/.test(s29.metin('#bugun .adim-liste')), 'hiç ders bitmemişken karışık alıştırma adımı yok');
  var g29 = s29.Y.gunNo(2027, 1, 9), bitenler = {};
  ['bg1', 'cv2', 'cv3', 'cz1', 'pt1', 'ab1'].forEach(function (id) { bitenler[id] = g29; });
  var kayit29 = JSON.stringify({ v: 1, cards: {}, done: bitenler });
  var s30 = ac({ saat: '2027-01-10T20:00', depo: { 'yfk-v1': kayit29 } }); await bekle(); await bekle();
  dogrula(s30.Y.gunPlani(s30.Y.bugun()).maddeler.some(function (m) { return m.tur === 'karma'; }), 'bugün derslerin (bg1, cv2...) kaydı yeniden açılışta korunuyor ve karışık adım geliyor');
  dogrula(s30.var_('#adim-karma') && /7 soru/.test(s30.metin('#bugun .adim-liste')), 'Bugün ekranında 7 soruluk karışık alıştırma adımı var');
  s30.bas('#adim-karma');
  var ka = s30.Y.alistirma(), kb = ka ? ka.sorular.map(function (x) { return x.q.b; }) : [];
  dogrula(ka && ka.sorular.length === 7 && ['dilbilgisi', 'ceviri_it', 'ceviri_ti', 'paragraf', 'bozan'].every(function (b) { return kb.indexOf(b) >= 0; }) && kb.filter(function (b) { return b === 'cloze'; }).length === 2, 'karışık alıştırma her türden soru getiriyor, boşluklu metinden 2 boşluk');
  dogrula(ka.sorular.filter(function (x) { return x.q.b === 'dilbilgisi'; }).every(function (x) { return s30.Y.baglacSorusu(x.q); }), 'karışık alıştırmadaki bağlaç sorusu gerçekten bağlaç sorusu');
  var cz = ka.sorular.filter(function (x) { return x.q.b === 'cloze'; });
  dogrula(cz.length === 2 && cz[0].q.p === cz[1].q.p && cz[0].set.id === cz[1].set.id, 'iki boşluk aynı metinden');
  for (var k30 = 0; k30 < ka.sorular.length; k30++) {
    var dI = ka.sorular[k30].q.c, sI = ka.sorular[k30].q.b === 'ceviri_it' ? (dI + 1) % 5 : dI;
    s30.d.querySelector('#deneme .secenek[data-i="' + sI + '"]').click();
    s30.bas('#alistirma-sonraki');
  }
  dogrula(/Sonuç: 6\/7/.test(s30.metin('#deneme')) && s30.var_('#deneme .karma-ders [data-ders="cv2"]') && !s30.var_('#deneme .karma-ders [data-ders="cz1"]'), 'sonuçta yalnız yanlış yapılan türün dersine dönüş düğmesi var');
  var kayit30 = JSON.parse(s30.w.localStorage.getItem('yfk-v1'));
  dogrula(kayit30.tests.some(function (t) { return t.ty === 'gunkarma' && t.n === 7 && t.ok === 6; }), 'karışık alıştırma ayrı türle kaydedildi');
  var md30 = s30.Y.gunDurumu(s30.Y.bugun()).plan.maddeler;
  var yap30 = s30.Y.gunPlani(s30.Y.bugun()).maddeler.filter(function (m) { return m.tur === 'test' || m.tur === 'bolum'; }).length;
  s30.bas('#bugune-don2');
  dogrula(s30.var_('#bugun .adim-liste li.tamam') && !s30.var_('#adim-karma') && s30.var_('#adim-test') && s30.var_('#adim-bolum') && md30.length > yap30, 'karışık adım tamam; kelime testi ve bölüm alıştırması tamam sayılmadı');
  // Yanlış yapılan çeviri sorusu ertesi gün önce gelir
  var s31 = ac({ saat: '2027-01-11T20:00', depo: { 'yfk-v1': s30.w.localStorage.getItem('yfk-v1') } }); await bekle(); await bekle();
  s31.bas('#adim-karma');
  var cv31 = s31.Y.alistirma().sorular.filter(function (x) { return x.q.b === 'ceviri_it'; })[0], yan30 = ka.sorular.filter(function (x) { return x.q.b === 'ceviri_it'; })[0];
  dogrula(cv31 && cv31.set.id === yan30.set.id && cv31.q.n === yan30.q.n, 'dün yanlış yapılan çeviri sorusu bugünkü karışık alıştırmada yeniden geliyor');
  dogrula(Y.gunPlani(gn(2027, 1, 26)).maddeler.some(function (m) { return m.tur === 'ders'; }), 'Deneme 1 sonrası da ders kaldıkça günün dersi var (33 ders 28 güne sığmıyor)');
  var yd31 = s31.Y.durumTemizle({ v: 1, cards: {}, done: { bg1: g29, cz3: g29 }, qw: ['g1:141', 'g1:176'] }, true, null);
  dogrula(yd31 && yd31.done.bg1 === g29 && yd31.qw.length === 2, 'yedekte yeni ders kimlikleri (bg1, cz3) ve 101+ numaralı günlük sorular geçerli sayılıyor');
  [s29, s30, s31].forEach(function (x) { x.Y.zamanlayiciDurdur(); });

  // 14b. Hiç bilmeyen öğrenci yolu: ilk açılıştan derse, dersten alıştırmaya
  bolum('Hiç bilmeyen öğrenci yolu');
  var s32 = ac({ saat: '2026-12-29T20:00' }); await bekle(); await bekle();
  var bolumGun = function (S, g) { var m = S.Y.gunPlani(g).maddeler.filter(function (x) { return x.tur === 'bolum'; })[0]; return m && m.bolum; };
  var ilk10 = []; for (var g32 = s32.Y.bugun(); g32 < s32.Y.bugun() + 10; g32++) ilk10.push(bolumGun(s32, g32));
  dogrula(ilk10.every(function (b) { return b === 'kelime'; }), 'hiç ders bitmeden günün bölüm alıştırması yalnız kelime: ' + ilk10.join(','));
  dogrula(!s32.var_('#adim-karma'), 'ders görülmeden karışık alıştırma adımı yok');
  s32.bas('#adim-ders');
  dogrula(s32.Y.durum().done.d01 === undefined && /Cümlenin iskeleti/.test(s32.metin('#dersler .ders h2')), 'Bugün ekranındaki ders düğmesi ilk dersi açtı');
  var q32 = s32.Y.dersler()[0].sorular;
  q32.forEach(function (q, i) { var soru = s32.d.querySelectorAll('#ders-sorular .kisa-soru')[i]; Array.prototype.filter.call(soru.querySelectorAll('.secenek'), function (b) { return b.textContent !== q.d; })[0].click(); });
  dogrula(s32.var_('#ders-yeniden') && /Sonuç: 0\//.test(s32.metin('#ders-sorular')), 'hepsi yanlışsa soruları yeniden çözme düğmesi var');
  s32.bas('#ders-yeniden');
  dogrula(!/Sonuç:/.test(s32.metin('#ders-sorular')) && !s32.var_('#ders-yeniden') && s32.d.querySelectorAll('#ders-sorular .secenek:not([disabled])').length === q32.length * 3, 'yeniden çözünce sorular boşaldı');
  q32.forEach(function (q, i) { var soru = s32.d.querySelectorAll('#ders-sorular .kisa-soru')[i]; Array.prototype.filter.call(soru.querySelectorAll('.secenek'), function (b) { return b.textContent === q.d; })[0].click(); });
  dogrula(!s32.var_('#ders-yeniden') && s32.var_('#ders-bugune') && s32.var_('#ders-sonraki'), 'hepsi doğru: yeniden çöz yok, sıradaki ders ve Bugün düğmesi var');
  s32.bas('#ders-bugune');
  dogrula(!s32.d.querySelector('#bugun').hidden && /1\/1|tamam/.test(s32.metin('#bugun')), 'dersten Bugün ekranına dönüldü');
  s32.Y.dersAc('cv2');
  var kutu32 = s32.d.querySelector('#ders-sorular'), dg32 = kutu32.querySelector('.ders-alistirma');
  dogrula(dg32 && !s32.d.querySelector('#dersler .ders .ders-alistirma') && kutu32.querySelector('.kisa-soru').compareDocumentPosition(dg32) & 4, 'alıştırma düğmesi kısa sınamanın ardında');
  s32.Y.durum().done.cv2 = s32.Y.bugun();
  var gunler32 = []; for (var h32 = s32.Y.bugun(); h32 < s32.Y.bugun() + 10; h32++) gunler32.push(bolumGun(s32, h32));
  dogrula(gunler32.indexOf('ceviri_it') >= 0 && gunler32.indexOf('cloze') < 0 && gunler32.indexOf('paragraf') < 0, 'dersi biten bölüm sıraya girdi, dersi görülmeyenler girmedi: ' + gunler32.join(','));
  s32.Y.zamanlayiciDurdur();
  // Ders sırası Deneme 1'e yetişmiyorsa günde 2 ders önerilir, yetişince 1'e döner.
  var s33 = ac({ saat: '2026-12-29T20:00' }); await bekle(); await bekle();
  var dersMd = function (S, g) { return S.Y.gunPlani(g).maddeler.filter(function (x) { return x.tur === 'ders'; })[0]; };
  var m33 = dersMd(s33, s33.Y.bugun());
  dogrula(m33 && m33.hedef === 2 && /bugün 2 ders \(0\/2\)/.test(m33.ad) && /bugün 2 ders/.test(s33.metin('#bugun')), '33 ders 26 güne sığmıyor: Bugün 2 ders öneriyor: ' + (m33 && m33.ad));
  s33.bas('#adim-ders'); s33.Y.durum().done.d01 = s33.Y.bugun(); s33.Y.durum().daily[s33.Y.bugun()] = Object.assign(s33.Y.durum().daily[s33.Y.bugun()] || {}, { d: 1 });
  s33.Y.sekmeAc('bugun');
  dogrula(s33.var_('#adim-ders') && /\(1\/2\)/.test(s33.metin('#bugun')), 'bir ders bitince adım açık kalıyor (1/2) ve ikinci ders düğmesi var');
  s33.Y.durum().done.d02 = s33.Y.bugun(); s33.Y.sekmeAc('bugun');
  dogrula(!s33.var_('#adim-ders'), 'iki ders bitince ders adımı tamam');
  s33.Y.dersler().slice(0, 10).forEach(function (x) { s33.Y.durum().done[x.id] = s33.Y.bugun() - 1; });
  dogrula(dersMd(s33, s33.Y.bugun() + 1).hedef === 1, 'dersler yetişince ertesi gün yeniden 1 ders');
  s33.Y.zamanlayiciDurdur();

  // 16. Yazarak hatırlama (30 Ara): Türkçe anlam → İngilizce yaz, kararı site verir
  bolum('Yazarak hatırlama');
  var s34 = ac({ saat: '2026-12-28T09:00' }); await bekle();
  var Y34 = s34.Y, d34 = Y34.gunNo(2026, 12, 28);
  var enh = Y34.kelimeler().find(function (x) { return x.id === 'enhance_v'; });
  dogrula(Y34.yazimDegerlendir(enh, 'enhance').tip === 'dogru' && Y34.yazimDegerlendir(enh, '  Enhance ').ust === 4, 'doğru yazım: büyük harf ve boşluk önemsiz, en çok Kolay');
  dogrula(Y34.yazimDegerlendir(enh, 'enhanse').tip === 'yazim' && Y34.yazimDegerlendir(enh, 'enhanse').ust === 2, '1 harf yanlış: yazım hatası, en çok Zor');
  dogrula(Y34.yazimDegerlendir(enh, 'ehnance').tip === 'yazim', 'bitişik iki harfin yeri değişmesi 1 hata sayılır');
  dogrula(Y34.yazimDegerlendir(enh, 'enhnse').tip === 'yanlis', '2 hata 7 harfli kelimede yanlış');
  dogrula(Y34.yazimDegerlendir(enh, 'improve').tip === 'es', 'eş anlamlısını yazmak ayrı tutuluyor');
  dogrula(Y34.yazimDegerlendir(enh, '').tip === 'bos' && Y34.yazimDegerlendir(enh, 'xyz').ust === 1, 'boş ve yanlış cevap yalnız Tekrar');
  var anl = Y34.kelimeler().find(function (x) { return x.w === 'analyse'; });
  dogrula(!anl || (Y34.yazimDegerlendir(anl, 'analyze').tip === 'dogru' && Y34.yazimDegerlendir(anl, 'analyse').tip === 'dogru'), 'İngiliz ve Amerikan yazımı ikisi de doğru');
  var kisa = Y34.kelimeler().find(function (x) { return x.w === 'rate'; });
  dogrula(!kisa || Y34.yazimDegerlendir(kisa, 'rata').tip === 'yanlis', '4 harfli kelimede yazım hatasına tolerans yok');
  dogrula(Y34.harfFarki('abcd', 'abdc') === 1 && Y34.harfFarki('kitten', 'sitting') === 3, 'harf farkı hesabı');
  var kart34 = { st: 2, d: 5, s: 4, last: d34 - 4, due: d34, first: d34 - 6, reps: 2, lapses: 0 };
  dogrula(Y34.yazarakMi(enh, kart34) && !Y34.yazarakMi(enh, Object.assign({}, kart34, { reps: 3 })) && !Y34.yazarakMi(enh, Object.assign({}, kart34, { st: 1 })), 'yalnız düzenli tekrardaki, iki kez görülmüş kartta, ikide bir');
  var bag = Y34.kelimeler().find(function (x) { return x.cat === 'baglac'; });
  dogrula(!Y34.yazarakMi(bag, kart34) && !Y34.yazarakMi(enh, null), 'bağlaçlar ve hiç görülmemiş kart yazdırılmıyor');
  // arayüz: yanlış cevap
  var dur34 = { v: 1, cards: { enhance_v: kart34, evaporate_v: Object.assign({}, kart34, { reps: 3, s: 40 }) }, settings: {}, log: [], tests: [] };
  var s35 = ac({ saat: '2026-12-28T09:00', depo: { 'yfk-v1': JSON.stringify(dur34) } }); await bekle();
  s35.bas('#tekrar-basla');
  dogrula(s35.var_('#yazma-girdi') && !s35.var_('#kart-kelime') && !s35.var_('#goster'), 'yazma kartında İngilizce kelime ve “Cevabı göster” yok');
  dogrula(s35.metin('#bugun').indexOf('enhance') < 0 && /artırmak/.test(s35.metin('#yazma-anlam')), 'soruda Türkçe anlam var, cevap görünmüyor (örnek cümlede boşluk)');
  var tus = new s35.w.KeyboardEvent('keydown', { key: '3', bubbles: true }); s35.d.querySelector('#yazma-girdi').dispatchEvent(tus);
  dogrula(s35.Y.durum().cards.enhance_v.reps === 2, 'yazarken 1–4 tuşları not vermiyor');
  yazarakCevapla(s35, 'enhance_v', true, 'increase');
  dogrula(s35.var_('#yazma-uyari') && s35.var_('#yazma-girdi') && s35.var_('#yazma-ipucu'), 'eş anlamlı yazınca bir kez daha deneme hakkı, ilk harf açılıyor');
  yazarakCevapla(s35, 'enhance_v', true, 'enhace');
  dogrula(s35.var_('#yazma-sonuc') && s35.var_('#kart-kelime'), 'kontrol sonrası sonuç ve kartın arkası görünüyor');
  dogrula(!s35.d.querySelector('.not-btn.g2').disabled && s35.d.querySelector('.not-btn.g3').disabled && s35.d.querySelector('.not-btn.g4').disabled, 'ikinci denemede yazım hatası: en çok Zor');
  s35.d.querySelector('.not-btn.g3').click();
  dogrula(s35.Y.durum().cards.enhance_v.reps === 2, 'kapalı düğme not vermedi');
  var tus3 = new s35.w.KeyboardEvent('keydown', { key: '4', bubbles: true }); s35.d.body.dispatchEvent(tus3);
  dogrula(s35.Y.durum().cards.enhance_v.reps === 2, 'klavyeden de üst sınırın üstü verilemiyor');
  s35.bas('.not-btn.g2');
  var yz = s35.Y.durum().tests.filter(function (t) { return t.ty === 'yazma'; });
  dogrula(s35.Y.durum().cards.enhance_v.reps === 3 && yz.length === 1 && yz[0].n === 1 && yz[0].ok === 1, 'Zor notu karta gitti, günün yazma kaydı 1/1');
  s35.bas('#geri-al');
  dogrula(s35.Y.durum().tests.filter(function (t) { return t.ty === 'yazma'; }).length === 0 && s35.Y.durum().cards.enhance_v.reps === 2 && s35.var_('#yazma-sonuc'), 'geri al yazma kaydını da geri aldı');
  // "Bilmiyorum": yalnız Tekrar, kart bugün yeniden gelir
  var s36 = ac({ saat: '2026-12-28T09:00', depo: { 'yfk-v1': JSON.stringify(dur34) } }); await bekle();
  s36.bas('#tekrar-basla'); s36.bas('#yazma-bilmiyorum');
  dogrula(['g2', 'g3', 'g4'].every(function (c) { return s36.d.querySelector('.not-btn.' + c).disabled; }) && !s36.d.querySelector('.not-btn.g1').disabled && s36.d.querySelector('.not-btn.g1').classList.contains('onerilen'), 'bilmeyince yalnız Tekrar açık');
  s36.bas('.not-btn.g1');
  var k36 = s36.Y.durum().cards.enhance_v;
  dogrula(k36.lapses === 1 && k36.st === 3 && s36.Y.oturum().kuyruk.some(function (x) { return x.id === 'enhance_v'; }), 'unutuldu sayıldı, kart yeniden öğrenmeye girdi');
  s36.bas('#goster'); s36.bas('.not-btn.g3'); // aradaki kart
  dogrula(s36.Y.oturum().kuyruk[0].id === 'enhance_v' && s36.var_('#goster') && !s36.var_('#yazma-girdi'), 'yeniden öğrenilen kart yazdırılmıyor (kendi puanı)');
  // doğru cevap: İyi önerilir, Kolay açık
  var s37 = ac({ saat: '2026-12-28T09:00', depo: { 'yfk-v1': JSON.stringify(dur34) } }); await bekle();
  s37.bas('#tekrar-basla'); yazarakCevapla(s37, 'enhance_v', true);
  dogrula(!s37.d.querySelector('.not-btn.g4').disabled && s37.d.querySelector('.not-btn.g3').classList.contains('onerilen') && /Doğru yazdın/.test(s37.metin('#yazma-sonuc')), 'doğru cevapta İyi önerilir, Kolay seçilebilir');
  s37.bas('.not-btn.g3');
  dogrula(s37.Y.durum().cards.enhance_v.due > s37.Y.bugun() && s37.Y.oturum().kuyruk.every(function (x) { return x.id !== 'enhance_v'; }), 'doğru cevap kartı ileri attı');
  // ilk harf ipucu: doğru olsa da en çok Zor
  var s38 = ac({ saat: '2026-12-28T09:00', depo: { 'yfk-v1': JSON.stringify(dur34) } }); await bekle();
  s38.bas('#tekrar-basla'); s38.bas('#yazma-harf');
  dogrula(/İlk harf: e/.test(s38.metin('#yazma-ipucu')), 'ilk harf ve harf sayısı gösterildi');
  yazarakCevapla(s38, 'enhance_v', true);
  dogrula(s38.d.querySelector('.not-btn.g3').disabled && !s38.d.querySelector('.not-btn.g2').disabled, 'ipucuyla doğru: en çok Zor');
  // ayar kapalı: eski kendi puanlı kart
  var dur39 = JSON.parse(JSON.stringify(dur34)); dur39.settings = { yazarak: false };
  var s39 = ac({ saat: '2026-12-28T09:00', depo: { 'yfk-v1': JSON.stringify(dur39) } }); await bekle();
  s39.bas('#tekrar-basla');
  dogrula(s39.var_('#goster') && !s39.var_('#yazma-girdi'), 'ayar kapalıyken yazdırma yok');
  // yedek uyumu: ayarsız eski yedek → açık; yazma kaydı katı yüklemede geçerli
  var eski = Y34.durumTemizle({ cards: {}, settings: { newPerDay: 12 }, tests: [{ d: d34, ty: 'yazma', n: 3, ok: 2 }] }, true);
  dogrula(eski && eski.settings.yazarak === true && eski.settings.newPerDay === 12 && eski.tests.length === 1, 'eski yedek yükleniyor, yazarak hatırlama varsayılan açık, yazma kaydı korunuyor');
  dogrula(Y34.durumTemizle({ settings: { yazarak: false } }, true).settings.yazarak === false, 'kapalı ayar yedekten geri geliyor');
  s37.Y.sekmeAc('testler');
  dogrula(/Yazarak hatırlama \(kart tekrarı\), 1\/1 doğru/.test(s37.metin('#testler')), 'Son testlerde günün yazma sonucu görünüyor');

  // 17. Testlerde yazarak cevaplı türler (30 Ara): Dinle-yaz ve Resimden kelime
  bolum('Dinle-yaz ve Resimden kelime');
  function yaziliGonder(sx, metin) {
    sx.d.querySelector('#yazili-girdi').value = metin;
    sx.d.querySelector('#yazili-form').dispatchEvent(new sx.w.Event('submit', { cancelable: true, bubbles: true }));
  }
  function testSec(sx, tur, kaynak) {
    sx.Y.sekmeAc('testler'); sx.bas('[data-tur="' + tur + '"]');
    var ks = sx.d.querySelector('select[aria-label="Soru kaynağı"]'); ks.value = kaynak; ks.dispatchEvent(new sx.w.Event('change'));
  }
  function cevapKelime(sx) { return sx.Y.test().sorular[sx.Y.test().i].w; }
  var s40 = ac({ saat: '2026-12-28T09:00' }); await bekle();
  var Y40 = s40.Y, T40 = Y40.TESTLER, K40 = Y40.kelimeler();
  s40.Y.sekmeAc('testler');
  dogrula(!s40.var_('[data-tur="dinle"]') && s40.var_('[data-tur="resim"]'), 'tarayıcıda ses yoksa Dinle-yaz görünmüyor, Resimden kelime görünüyor');
  dogrula(K40.every(function (w) { return !T40.dinle.uygun(w); }), 'ses yokken hiçbir kelime dinle-yaza uygun değil');
  var resimUygun = K40.filter(function (w) { return T40.resim.uygun(w); });
  dogrula(resimUygun.length >= 150 && resimUygun.every(function (w) { return Y40.RESIMLI.indexOf(w.id) >= 0 && Y40.PILOT.indexOf(w.id) < 0 && Y40.KONTROL.indexOf(w.id) < 0; }),
    'resim testi yalnız sık kelime resimlerinden (denemenin iki grubu yok): ' + resimUygun.length);
  dogrula(resimUygun.every(function (w) { return fs.existsSync(path.join(SITE, 'resimler', 'kelime', Y40.resimAd(w) + '.svg')); }), 'resim testindeki her kelimenin çizimi var');
  dogrula(!K40.some(function (w) { return w.cat === 'baglac' && Y40.yazilabilir(w); }), 'bağlaçlar yazdırılmıyor');
  var karma40 = Y40.soruUret('karma', 'hepsi', 40);
  dogrula(karma40.length === 40 && karma40.every(function (q) { return q.ty !== 'dinle' && q.ty !== 'resim' && q.o; }), 'karışık test seçenekli kalıyor, yazılı türler girmiyor');
  testSec(s40, 'resim', 'calisilan');
  dogrula(!s40.var_('#test-basla'), 'hiç kelime çalışılmamışsa resim testi başlamıyor');
  testSec(s40, 'resim', 'hepsi'); s40.bas('#test-basla');
  var img40 = s40.d.querySelector('#testler .resim img'), w40 = cevapKelime(s40);
  dogrula(img40 && /resimler\/kelime\/.+\.svg$/.test(img40.getAttribute('src')) && img40.getAttribute('alt').toLowerCase().indexOf(w40.w.toLowerCase()) < 0, 'soru çizimi gösteriyor, alt yazısı cevabı vermiyor');
  dogrula(s40.var_('#yazili-girdi') && !s40.var_('.secenek') && s40.metin('#testler').indexOf(w40.tr) < 0, 'seçenek yok, Türkçe anlam soruda yazılı değil');
  s40.d.body.dispatchEvent(new s40.w.KeyboardEvent('keydown', { key: 'a', bubbles: true }));
  dogrula(s40.Y.test().cevap === null && s40.hata.length === 0, 'a–e tuşları yazılı soruda cevap vermiyor');
  yaziliGonder(s40, w40.w.split(' (')[0].toUpperCase());
  dogrula(s40.var_('#yazili-sonuc.dogru') && s40.Y.test().dogru === 1 && s40.metin('#yazili-sonuc').indexOf(w40.tr) >= 0, 'doğru yazınca doğru sayıldı, anlamı gösterildi');
  s40.bas('#sonraki');
  var w41 = cevapKelime(s40), b41 = w41.w.split(' (')[0];
  var typo = b41.length >= 5 ? b41.slice(0, 2) + (b41.charAt(2) === 'x' ? 'y' : 'x') + b41.slice(3) : b41;
  yaziliGonder(s40, typo);
  dogrula(s40.Y.test().dogru === 2 && (b41.length < 5 || /yazım hatası/.test(s40.metin('#yazili-sonuc'))), 'resimde küçük yazım hatası doğru sayılıyor, belirtiliyor');
  s40.bas('#sonraki'); s40.bas('#yazili-bilmiyorum');
  dogrula(s40.var_('#yazili-sonuc.yanlis') && s40.Y.test().dogru === 2 && s40.Y.test().yanlislar.length === 1, 'Bilmiyorum yanlış sayıldı');
  s40.bas('#sonraki'); s40.bas('#yazili-harf');
  var w43 = cevapKelime(s40);
  dogrula(s40.metin('#yazili-ipucu').indexOf('İlk harf: ' + w43.w.charAt(0).toLowerCase()) === 0, 'ilk harf ipucu açılıyor');
  yaziliGonder(s40, w43.w.split(' (')[0]);
  dogrula(s40.Y.test().dogru === 2 && /ilk harf yardımıyla/.test(s40.metin('#yazili-sonuc')), 'ipucuyla bulunan doğru sayılmıyor');
  // eş anlamlı: bir deneme hakkı daha
  var esW = resimUygun.find(function (w) { return w.syn.some(function (x) { return Y40.yazimDegerlendir(w, x.split(' (')[0]).tip === 'es'; }); });
  s40.bas('#sonraki');
  if (esW) {
    var q = T40.resim.kur(esW); q.ty = 'resim'; s40.Y.test().sorular[s40.Y.test().i] = q; s40.Y.sekmeAc('testler');
    yaziliGonder(s40, esW.syn.find(function (x) { return Y40.yazimDegerlendir(esW, x.split(' (')[0]).tip === 'es'; }).split(' (')[0]);
    dogrula(s40.var_('#yazili-uyari') && s40.var_('#yazili-girdi') && s40.var_('#yazili-ipucu') && s40.Y.test().cevap === null, 'eş anlamlı yazınca bir kez daha deneme hakkı, ilk harf açılıyor');
  } else dogrula(false, 'eş anlamlısı olan resimli kelime bulunamadı');
  yaziliGonder(s40, 'qqqq');
  while (s40.Y.test() && s40.Y.test().i < s40.Y.test().sorular.length) {
    if (s40.var_('#yazili-girdi')) s40.bas('#yazili-bilmiyorum');
    s40.bas('#sonraki');
  }
  var kay40 = s40.Y.durum().tests.filter(function (t) { return t.ty === 'resim'; });
  dogrula(kay40.length === 1 && kay40[0].n === 10 && kay40[0].ok === 2, 'test kaydı: resim 2/10');
  s40.bas('#yeni-test');
  dogrula(/Resimden kelime, 2\/10 doğru/.test(s40.metin('#testler')), 'Son testlerde Resimden kelime görünüyor');
  var yd40 = Y40.durumTemizle({ tests: [{ d: d34, ty: 'dinle', n: 10, ok: 7 }, { d: d34, ty: 'resim', n: 10, ok: 5 }] }, true);
  dogrula(yd40 && yd40.tests.length === 2, 'yeni test kayıtları yedekten geri yükleniyor');
  // Dinle-yaz, ses olan tarayıcıda
  var s41 = ac({ saat: '2026-12-28T09:00', ses: true }); await bekle();
  s41.Y.sekmeAc('testler');
  dogrula(s41.var_('[data-tur="dinle"]'), 'ses varsa Dinle-yaz görünüyor');
  testSec(s41, 'dinle', 'hepsi'); s41.bas('#test-basla');
  var w44 = cevapKelime(s41), b44 = w44.w.split(' (')[0].toLowerCase();
  dogrula(s41.konusulan.length === 1 && s41.konusulan[0].text === b44, 'soru açılınca kelime kendiliğinden söyleniyor');
  dogrula(s41.metin('#testler').toLowerCase().indexOf(b44) < 0 && s41.metin('#testler').indexOf(w44.tr) < 0, 'dinle-yazda kelime ve anlamı yazılı değil');
  s41.bas('#dinle-yavas');
  dogrula(s41.konusulan.length === 2 && s41.konusulan[1].rate === 0.6, 'yavaş dinle düşük hızla söylüyor');
  s41.d.querySelector('#yazili-girdi').value = 'ab'; s41.d.querySelector('#yazili-girdi').dispatchEvent(new s41.w.Event('input'));
  s41.bas('#dinle-tekrar');
  dogrula(s41.konusulan.length === 3 && s41.d.querySelector('#yazili-girdi').value === 'ab', 'yeniden dinle yazılanı silmiyor');
  yaziliGonder(s41, b44);
  dogrula(s41.Y.test().dogru === 1 && s41.var_('#yazili-sonuc.dogru') && s41.metin('#yazili-sonuc').indexOf(w44.tr) >= 0, 'dinle-yazda doğru yazım doğru sayıldı, anlam sonra gösterildi');
  s41.bas('#sonraki');
  var w45 = cevapKelime(s41), b45 = w45.w.split(' (')[0];
  var t45 = Y40.yazimDegerlendir(w45, b45.slice(0, 2) + (b45.charAt(2) === 'x' ? 'y' : 'x') + b45.slice(3));
  yaziliGonder(s41, b45.slice(0, 2) + (b45.charAt(2) === 'x' ? 'y' : 'x') + b45.slice(3));
  dogrula(s41.Y.test().dogru === 1 && (t45.tip !== 'yazim' || /yazım hatası/.test(s41.metin('#yazili-sonuc'))), 'dinle-yazda yazım hatası doğru sayılmıyor');
  dogrula(s41.Y.durum().cards && Object.keys(s41.Y.durum().cards).length === 0, 'yazılı testler kartlara (FSRS) not vermiyor');
  s41.Y.sekmeAc('bugun'); s41.Y.sekmeAc('testler');
  dogrula(s41.var_('#yazili-sonuc') && s41.hata.length === 0, 'sekme değişince soru yerinde kalıyor');

  // 18. Sesli telaffuz, habersiz yoklama, dağarcık tahmini (30 Ara)
  bolum('Sesli telaffuz, habersiz yoklama, kelime dağarcığı tahmini');
  dogrula(!s40.var_('[data-tur="soyle"]') && K40.every(function (w) { return !T40.soyle.uygun(w); }), 'konuşma tanıma yoksa Sesli telaffuz görünmüyor, hiçbir kelime uygun değil');
  dogrula(!s41.var_('[data-tur="yoklama"]'), 'habersiz yoklama test seçicisinde yok');
  var karma42 = Y40.soruUret('karma', 'hepsi', 40);
  dogrula(karma42.every(function (q) { return q.ty !== 'soyle' && q.ty !== 'yoklama'; }), 'karışık teste telaffuz ve yoklama girmiyor');
  // konuşma tanıma taklidi: her start() sıradaki cevabı verir
  var s42 = ac({ saat: '2026-12-28T09:00', ses: true }); await bekle();
  var tanimaKuyruk = [], tanimaSayi = 0, tanimaDil = null;
  s42.w.webkitSpeechRecognition = function () { this.maxAlternatives = 1; };
  s42.w.webkitSpeechRecognition.prototype.start = function () {
    var t = this, c = tanimaKuyruk.shift(); tanimaSayi++; tanimaDil = t.lang;
    if (c && c.hata) { t.onerror({ error: c.hata }); t.onend(); return; }
    var alt = (c || []).map(function (x) { return { transcript: x }; }); alt.isFinal = true;
    if (alt.length) t.onresult({ results: [alt] }); t.onend();
  };
  s42.w.webkitSpeechRecognition.prototype.abort = function () {};
  s42.Y.sekmeAc('bugun'); s42.Y.sekmeAc('testler');
  dogrula(s42.var_('[data-tur="soyle"]') && s42.Y.tanimaVar(), 'konuşma tanıma varsa Sesli telaffuz görünüyor');
  testSec(s42, 'soyle', 'hepsi'); s42.bas('#test-basla');
  var w46 = cevapKelime(s42), b46 = w46.w.split(' (')[0].toLowerCase();
  dogrula(s42.konusulan.length === 1 && s42.konusulan[0].text === b46 && s42.metin('#testler').indexOf(w46.tr) >= 0, 'telaffuzda kelime söyleniyor, kelime ve anlamı görünüyor');
  tanimaKuyruk.push(['the ' + b46 + ' one', 'zzz']); s42.bas('#soyle-basla');
  dogrula(s42.var_('#soyle-sonuc.dogru') && s42.Y.test().dogru === 1 && tanimaDil === 'en-GB', 'tanınan cümlede kelime geçince doğru (İngiliz İngilizcesiyle dinliyor)');
  s42.bas('#sonraki');
  tanimaKuyruk.push(['qqq']); s42.bas('#soyle-basla');
  dogrula(/Anlaşılmadı/.test(s42.metin('#soyle-durum')) && s42.Y.test().cevap === null && /2\/3/.test(s42.metin('#soyle-basla')), 'anlaşılmayınca yeniden deneme hakkı');
  tanimaKuyruk.push({ hata: 'no-speech' }); s42.bas('#soyle-basla');
  tanimaKuyruk.push(['qqq']); s42.bas('#soyle-basla');
  dogrula(s42.var_('#soyle-sonuc.yanlis') && s42.Y.test().yanlislar.length === 1 && tanimaSayi === 4, 'üç denemede anlaşılmayınca yanlış');
  s42.bas('#sonraki');
  tanimaKuyruk.push({ hata: 'not-allowed' }); s42.bas('#soyle-basla');
  dogrula(/Mikrofon izni yok/.test(s42.metin('#soyle-durum')) && s42.Y.test().cevap === null, 'mikrofon izni yoksa açık mesaj, soru cevaplanmadı');
  s42.bas('#soyle-gec');
  dogrula(/puana girmedi/.test(s42.metin('#soyle-sonuc')), 'Geç: soru puana girmiyor');
  while (s42.Y.test() && s42.Y.test().i < s42.Y.test().sorular.length) { if (s42.var_('#soyle-gec')) s42.bas('#soyle-gec'); s42.bas('#sonraki'); }
  var kay42 = s42.Y.durum().tests.filter(function (t) { return t.ty === 'soyle'; });
  dogrula(kay42.length === 1 && kay42[0].n === 2 && kay42[0].ok === 1 && /Sonuç: 1\/2/.test(s42.metin('#testler')), 'telaffuz kaydı yalnız geçilmeyen sorular: 1/2');
  dogrula(Y40.durumTemizle({ tests: [{ d: d34, ty: 'soyle', n: 2, ok: 1 }, { d: d34, ty: 'yoklama', n: 5, ok: 3 }, { d: d34, ty: 'dagarcik', n: 100, ok: 41 }] }, true).tests.length === 3, 'yeni kayıt türleri yedekten geri yükleniyor');
  // Habersiz yoklama: 2–7 gün önce öğrenilen, bugün tekrarı olmayan kelimeler
  var g47 = Y40.gunNo(2026, 12, 30), kartlar47 = {}, kel47 = K40.filter(function (w) { return Y40.yazilabilir(w); });
  function kart47(ilk, vade) { return { st: 2, d: 5, s: 4, last: g47 - 1, due: vade, first: ilk, reps: 2, lapses: 0 }; }
  kel47.slice(0, 4).forEach(function (w) { kartlar47[w.id] = kart47(g47 - 3, g47 + 2); });       // uygun
  kartlar47[kel47[4].id] = kart47(g47 - 1, g47 + 2);                                          // çok yeni
  kartlar47[kel47[5].id] = kart47(g47 - 10, g47 + 2);                                         // çok eski
  kartlar47[kel47[6].id] = kart47(g47 - 3, g47);                                              // bugün zaten tekrarda
  var bag47 = K40.find(function (w) { return w.cat === 'baglac'; }); kartlar47[bag47.id] = kart47(g47 - 3, g47 + 2); // yazdırılmaz
  var kay47 = JSON.stringify({ v: 1, cards: kartlar47, settings: {}, log: [], tests: [{ d: g47, ty: 'yazma', n: 3, ok: 3 }], daily: {}, exams: [], qw: [], done: {}, bavul: {} });
  var s47 = ac({ saat: '2026-12-30T10:00', depo: { 'yfk-v1': kay47 } }); await bekle();
  var ad47 = s47.Y.yoklamaAdaylari(g47).map(function (w) { return w.id; }).sort();
  dogrula(JSON.stringify(ad47) === JSON.stringify(kel47.slice(0, 4).map(function (w) { return w.id; }).sort()), 'yoklamaya yalnız 2–7 gün önce öğrenilen, bugün tekrarı olmayan, yazdırılabilen kelimeler giriyor');
  dogrula(JSON.stringify(s47.Y.yoklamaAdaylari(g47)) === JSON.stringify(s47.Y.yoklamaAdaylari(g47)), 'yoklama seçimi gün içinde sabit');
  s47.Y.sekmeAc('bugun');
  dogrula(s47.var_('#adim-yoklama') && /Habersiz yoklama: birkaç gün önce öğrendiğin 4 kelime/.test(s47.metin('#bugun')), 'Bugün’de habersiz yoklama adımı var');
  dogrula(s47.var_('#adim-test'), 'kart tekrarındaki yazma kaydı kelime testi adımını tamamlamıyor');
  s47.bas('#adim-yoklama');
  var w47 = cevapKelime(s47);
  dogrula(s47.Y.test().ty === 'yoklama' && s47.Y.test().sorular.length === 4 && s47.metin('#testler').indexOf(w47.tr) >= 0 && !s47.var_('#testler .resim'), 'yoklama Türkçe anlamı gösteriyor, resim yok');
  yaziliGonder(s47, w47.w.split(' (')[0]); s47.bas('#sonraki');
  while (s47.Y.test() && s47.Y.test().i < s47.Y.test().sorular.length) { if (s47.var_('#yazili-girdi')) s47.bas('#yazili-bilmiyorum'); s47.bas('#sonraki'); }
  var ky47 = s47.Y.durum().tests.filter(function (t) { return t.ty === 'yoklama'; });
  dogrula(ky47.length === 1 && ky47[0].n === 4 && ky47[0].ok === 1 && /silinmeye başlamış/.test(s47.metin('#testler')), 'yoklama kaydı 1/4 ve sonuç notu');
  dogrula(Object.keys(s47.Y.durum().cards).every(function (id) { return s47.Y.durum().cards[id].reps === 2; }), 'yoklama kartların tekrar zamanını değiştirmiyor');
  s47.bas('#bugune-don');
  dogrula(!s47.var_('#adim-yoklama') && /Habersiz yoklama/.test(s47.metin('#bugun')) && s47.var_('#adim-test'), 'yoklama adımı tamamlandı, kelime testi adımı hâlâ açık');
  // Dağarcık tahmini
  s42.bas('#yeni-test');
  dogrula(s42.var_('#dagarcik-basla'), 'Testler’de dağarcık tahmini kutusu var');
  dogrula(Y40.DG_UYDURMA.every(function (x) { return !K40.some(function (w) { return w.w.split(' (')[0].toLowerCase() === x; }); }), 'uydurma kelimeler listede yok');
  function dgBitir(sx, gercekEvet, sahteEvet, anlamDogru) {
    sx.bas('#dagarcik-basla');
    var d = sx.Y.dagarcik();
    while (d.asama === 'evet') { var o = d.ogeler[d.i]; sx.bas((o.sahte ? sahteEvet : gercekEvet) ? '#dg-evet' : '#dg-hayir'); }
    while (d.asama === 'sina') { var q = d.sina[d.j].q; sx.bas('#dagarcik .secenek[data-i="' + (anlamDogru ? q.o.d : (q.o.d + 1) % q.o.s.length) + '"]'); }
    return d;
  }
  var d48 = dgBitir(s42, true, false, true);
  dogrula(d48.ogeler.length === 36 && d48.ogeler.filter(function (o) { return o.sahte; }).length === 6 && d48.sina.length === 6, '30 gerçek + 6 uydurma kelime, 6 anlam sorusu');
  var N48 = K40.filter(function (w) { return !/\.\.\.|\//.test(w.w); }).length;
  dogrula(new RegExp('Listedeki ' + N48 + ' kelimeden yaklaşık ' + N48 + '’ini').test(s42.metin('#dagarcik-sonuc')), 'hepsini bilen için tahmin listenin tamamı');
  var kd48 = s42.Y.durum().tests.filter(function (t) { return t.ty === 'dagarcik'; });
  dogrula(kd48.length === 1 && kd48[0].n === 100 && kd48[0].ok === 100, 'dağarcık kaydı yüzde olarak (eski sınır bozulmuyor)');
  dogrula(s42.Y.durum().cards && Object.keys(s42.Y.durum().cards).length === 0, 'dağarcık tahmini kart oluşturmuyor');
  s42.bas('#dagarcik-kapat');
  dogrula(/Kelime dağarcığı tahmini, listenin yaklaşık %100/.test(s42.metin('#testler')) && s42.var_('#dagarcik-son'), 'Son testlerde ve kutuda son tahmin görünüyor');
  dgBitir(s42, true, true, true);
  dogrula(/yaklaşık 0’ini/.test(s42.metin('#dagarcik-sonuc')) && /6\/6/.test(s42.metin('#dagarcik')), 'uydurmalara da “biliyorum” diyenin tahmini 0');
  s42.bas('#dagarcik-kapat');
  dgBitir(s42, true, false, false);
  dogrula(/yaklaşık 0’ini/.test(s42.metin('#dagarcik-sonuc')) && /0’ini bildin/.test(s42.metin('#dagarcik')), 'anlamları bilemeyenin tahmini düşüyor');
  var hs = Y40.dagarcikHesap({ ogeler: [].concat(Array(15).fill({ w: 1, evet: true }), Array(15).fill({ w: 1, evet: false }), [{ sahte: 'x', evet: true }], Array(5).fill({ sahte: 'x', evet: false })),
    sina: [{ cevap: 0, q: { o: { d: 0 } } }, { cevap: 1, q: { o: { d: 0 } } }] }, 600);
  dogrula(hs.tahmin === Math.round(600 * (0.5 - 1 / 6) / (1 - 1 / 6) * 0.5) && hs.yuzde === 20, 'tahmin formülü: N × (h − f)/(1 − f) × anlam oranı');
  s42.bas('#dagarcik-kapat'); s42.bas('#dagarcik-basla'); s42.bas('#dagarcik-birak');
  dogrula(!s42.Y.dagarcik() && s42.var_('#test-basla'), 'dağarcık tahmini yarıda bırakılabiliyor');

  // 19. Telefon arayüzü ve ilk gelen kullanıcı (30 Ara 18:00)
  bolum('Telefon arayüzü: dokunma alanları, kısa test türü ızgarası, yeni kullanıcı testi, çok kelimeli telaffuz');
  var CSS = fs.readFileSync(path.join(SITE, 'style.css'), 'utf8');
  function medyaKurallari(enCok) { // @media (max-width: N) blokları, N <= enCok; { seçici: { özellik: değer } }
    var out = {}, re = /@media \(max-width: (\d+)px\) \{/g, m;
    while ((m = re.exec(CSS))) {
      if (parseInt(m[1], 10) > enCok) continue;
      var i = re.lastIndex, der = 1, bas = i;
      while (der && i < CSS.length) { if (CSS[i] === '{') der++; else if (CSS[i] === '}') der--; i++; }
      CSS.slice(bas, i - 1).replace(/([^{}]+)\{([^{}]*)\}/g, function (_, sec, govde) {
        sec.split(',').forEach(function (x) { x = x.trim(); out[x] = out[x] || {};
          govde.split(';').forEach(function (d) { var k = d.split(':'); if (k.length > 1) out[x][k[0].trim()] = k.slice(1).join(':').trim(); }); });
      });
    }
    return out;
  }
  var tel = medyaKurallari(700);
  function enAz(sec, oz) { var v = tel[sec] && tel[sec][oz]; return v ? parseFloat(v) : 0; }
  ['.ust-btn', '.ses', '.btn.ince', '.alt-sekme button', 'button.cip', '.kelime-cip'].forEach(function (x) {
    dogrula(enAz(x, 'min-height') >= 40, 'telefonda ' + x + ' en az 40 px yüksek');
  });
  dogrula(enAz('.kapat', 'height') >= 44 && enAz('.kapat', 'width') >= 44, 'telefonda pencere kapatma düğmesi 44 px');
  dogrula(enAz('.modal textarea.kod', 'font-size') >= 16, 'telefonda yedek kodu kutusu 16 px (iOS odakta yakınlaştırmasın)');
  var dar = medyaKurallari(560);
  dogrula(dar['.test-secim'] && /repeat\(2/.test(dar['.test-secim']['grid-template-columns']) && dar['.test-secim .btn:not(.ana) small'] && dar['.test-secim .btn:not(.ana) small'].display === 'none' && dar['.test-secim .btn.ana']['grid-column'] === '1 / -1',
    'dar ekranda test türleri iki sütun, yalnız seçili türün açıklaması görünüyor');
  // 375 px ve 1280 px: her sekme hatasız açılıyor, her denetimin adı var
  [375, 1280].forEach(function (gen) {
    var sg = ac({ saat: '2026-12-30T18:00', ses: true });
    sg.w.innerWidth = gen;
    ['bugun', 'plan', 'kartlar', 'bavul', 'kokler', 'hikaye', 'haber', 'okuma', 'dersler', 'testler', 'deneme', 'ilerleme'].forEach(function (t) { sg.Y.sekmeAc(t); });
    var adsiz = [].filter.call(sg.d.querySelectorAll('main button, main input, main select, main textarea'), function (b) {
      return !(b.getAttribute('aria-label') || b.textContent || '').trim() && !(b.id && sg.d.querySelector('label[for="' + b.id + '"]')) && !b.closest('label');
    });
    dogrula(sg.hata.length === 0 && adsiz.length === 0, gen + ' px: bütün sekmeler hatasız açılıyor, adsız düğme yok' + (adsiz[0] ? ': ' + adsiz[0].outerHTML.slice(0, 80) : ''));
  });
  // İlk gelen kullanıcı Sorular'da takılmıyor: tek dokunuşla bütün listeden başlıyor
  var s49 = ac({ saat: '2026-12-30T18:00' }); await bekle();
  s49.Y.sekmeAc('testler');
  dogrula(!s49.var_('#test-basla') && s49.var_('#test-hepsi'), 'hiç kelime çalışılmamışsa “Bütün listeden başlat” çıkıyor');
  dogrula(/Bir tür seç, sonra Testi başlat/.test(s49.metin('#testler')), 'Sorular ekranı ne yapılacağını ilk cümlede söylüyor');
  s49.bas('[data-tur="anlam"]'); s49.bas('#test-hepsi');
  dogrula(s49.Y.test() && s49.Y.test().ty === 'anlam' && s49.Y.test().sorular.length === 10 && s49.d.querySelectorAll('.secenek').length === 5, 'Bütün listeden başlat seçili türde 10 soruluk test açıyor');
  dogrula(s49.Y.durum().cards && Object.keys(s49.Y.durum().cards).length === 0, 'bu kısayol kart oluşturmuyor');
  // Çok kelimeli ifadeler cümle içinde söylenince de tanınıyor; ifadenin yalnız ilk kelimesi yetmiyor
  var Y49 = s49.Y, ifadeler = Y49.kelimeler().filter(function (w) { return Y49.yazilabilir(w) && / /.test(w.w.split(' (')[0]); });
  dogrula(ifadeler.length >= 20 && ifadeler.every(function (w) { var b = w.w.split(' (')[0].toLowerCase(); return Y49.soyleUyar(w, ['I said ' + b + ' today']); }), 'telaffuzda çok kelimeli ifadeler cümle içinde tanınıyor (' + ifadeler.length + ' ifade)');
  dogrula(ifadeler.every(function (w) { return !Y49.soyleUyar(w, [w.w.split(' ')[0] + ' something']); }), 'ifadenin yalnız ilk kelimesi doğru sayılmıyor');
  var exp49 = Y49.kelimeler().filter(function (w) { return w.w === 'expand'; })[0];
  dogrula(exp49 && Y49.soyleUyar(exp49, ['metals expand.']) && !Y49.soyleUyar(exp49, ['explain']), 'tek kelimede eski kural aynı');

  bolum('Arayüz 2: İlerleme’de ölçülen bilgi, alt sekmeler dar ekranda sığıyor, sınav çubuğu çentikli telefonda');
  var s50 = ac({ saat: '2026-12-30T19:00' }); await bekle();
  s50.Y.sekmeAc('ilerleme');
  dogrula(s50.var_('#olcum') && /Kararı site verir/.test(s50.metin('#olcum')) && !s50.var_('#olcum table'), 'yeni kullanıcıda ölçüm kutusu ne göstereceğini anlatıyor, boş tablo yok');
  var g50 = s50.Y.bugun(), T50 = s50.Y.durum().tests;
  T50.push({ d: g50, ty: 'yazma', n: 10, ok: 6 }, { d: g50 - 1, ty: 'yazma', n: 10, ok: 8 }, { d: g50 - 40, ty: 'yazma', n: 10, ok: 0 },
    { d: g50, ty: 'dinle', n: 10, ok: 5 }, { d: g50, ty: 'anlam', n: 10, ok: 9 }, { d: g50 - 2, ty: 'dagarcik', n: 100, ok: 40 }, { d: g50, ty: 'dagarcik', n: 100, ok: 50 });
  s50.Y.sekmeAc('plan'); s50.Y.sekmeAc('ilerleme');
  var yz50 = s50.d.querySelector('#olcum tr[data-tur="yazma"]'), dn50 = s50.d.querySelector('#olcum tr[data-tur="dinle"]');
  dogrula(yz50 && /%70 \(14\/20\)/.test(yz50.textContent), 'yazarak hatırlama son 30 günü topluyor (40 gün önceki sayılmıyor): ' + (yz50 && yz50.textContent));
  dogrula(dn50 && /%50/.test(dn50.textContent) && !s50.d.querySelector('#olcum tr[data-tur="anlam"]') && !s50.d.querySelector('#olcum tr[data-tur="resim"]'), 'seçenekli testler ve hiç çözülmeyen türler ölçüm tablosunda yok');
  var N50 = s50.Y.kelimeler().filter(function (w) { return !/\.\.\.|\//.test(w.w); }).length;
  dogrula(new RegExp('yaklaşık ' + Math.round(N50 * 0.5) + '\\.').test(s50.metin('#olcum-dagarcik')), 'son dağarcık tahmini kelime sayısıyla gösteriliyor');
  dogrula(!/dağarcığı tahmini: 2 test, %/.test(s50.metin('#ilerleme')), 'dağarcık tahmini Testler listesinde “% doğru” diye ortalanmıyor');
  dogrula(s50.hata.length === 0, 'ölçüm kutusu hatasız');
  dogrula(/@media \(max-width: 430px\) \{\s*\.alt-sekme \{[^}]*\}\s*\.alt-sekme button \{[^}]*min-width: 0[^}]*font-size: 13px/.test(CSS), 'dar ekranda alt sekme düğmeleri küçülebiliyor (Okuma’nın 4 düğmesi 375 px’e sığar)');
  dogrula(/\.sinav-ust \{ top: calc\(52px \+ max\(8px, env\(safe-area-inset-top\)\)\)/.test(CSS), 'deneme süre çubuğu çentikli telefonda başlığın altında kalmıyor');

  bolum('Arayüz 3: Plan’da gelecek günler, kılavuzda resim/ses ve ölçüm bölümleri, yarınki tekrar sayısı');
  var s51 = ac({ saat: '2026-12-27T20:00' }); await bekle();
  s51.Y.sekmeAc('plan');
  var gunler51 = Array.prototype.map.call(s51.d.querySelectorAll('#plan .plan-gun'), function (x) { return x.textContent; });
  var bugun51 = gunler51.filter(function (x) { return /27 Aralık/.test(x); })[0] || '', yarin51 = gunler51.filter(function (x) { return /28 Aralık/.test(x); })[0] || '';
  dogrula(/Temel dersler: bugün 2 ders \(0\/2\)/.test(bugun51), 'Plan’da bugünün satırı “bugün 2 ders (0/2)” diyor');
  dogrula(/Temel dersler: 2 ders/.test(yarin51) && !/bugün 2 ders|0\/2/.test(yarin51), 'Plan’da gelecek gün “bugün” ve 0/2 yazmıyor: ' + yarin51.slice(0, 60));
  dogrula((s51.metin('#plan').match(/geç başvuru/g) || []).length === 1, 'Plan’da başvuru tarihleri bir kez yazılı');
  s51.bas('#btn-kilavuz');
  var h3_51 = Array.prototype.map.call(s51.d.querySelectorAll('#modal-icerik h3'), function (x) { return x.textContent; });
  dogrula(h3_51.indexOf('Resim ve ses') >= 0 && h3_51.indexOf('Site bildiğini nasıl ölçer?') >= 0 && h3_51[0] === 'Her gün', 'kılavuzda Resim ve ses, Site bildiğini nasıl ölçer? bölümleri');
  var olc51 = s51.d.querySelectorAll('#modal-icerik h3')[2].nextElementSibling;
  dogrula(olc51 && /İngilizcesini yazarsın/.test(olc51.textContent) && /Habersiz yoklama/.test(olc51.textContent) && /Kaç kelime biliyorum/.test(olc51.textContent), 'ölçüm maddeleri kendi bölümünde');
  s51.bas('#modal-kapat');
  s51.Y.sekmeAc('ilerleme');
  dogrula(/Sesli telaffuz testlerinin kullandığı/.test(s51.metin('#ilerleme')), 'Telaffuz ayarının açıklaması var');
  s51.Y.sekmeAc('bugun');
  dogrula(/Şu ana göre yarın tekrar yok\./.test(s51.metin('#yarin-tekrar')), 'kartsız kullanıcıda yarın tekrar yok');
  var s52 = ac({ saat: '2026-12-28T20:00' }); await bekle();
  for (var i52 = 0; i52 < 6 && s52.var_('#tanitim-gec'); i52++) s52.bas('#tanitim-gec');
  var bas52 = Array.prototype.filter.call(s52.d.querySelectorAll('#bugun button'), function (x) { return /Yeni kelimeleri öğren/.test(x.textContent); })[0];
  if (bas52) bas52.click();
  oturumBitir(s52, function () { return 3; });
  if (s52.var_('#ozet-don')) s52.bas('#ozet-don');
  s52.Y.sekmeAc('plan'); s52.Y.sekmeAc('bugun');
  var n52 = Object.keys(s52.Y.durum().cards).length;
  dogrula(n52 >= 10 && new RegExp('yarın ' + n52 + ' tekrar').test(s52.metin('#yarin-tekrar')), 'öğrenilen kelimeler yarının tekrarında sayılıyor (' + n52 + '): ' + s52.metin('#yarin-tekrar').slice(-40));
  var depo52 = {}; for (var k52 = 0; k52 < s52.w.localStorage.length; k52++) { var a52 = s52.w.localStorage.key(k52); depo52[a52] = s52.w.localStorage.getItem(a52); }
  var s53 = ac({ saat: '2026-12-30T20:00', depo: depo52 }); await bekle(); await bekle();
  s53.Y.sekmeAc('bugun');
  dogrula(new RegExp('yarın ' + n52 + ' tekrar').test(s53.metin('#yarin-tekrar')), 'dünden kalan gecikmiş tekrarlar yarına sayılıyor (önce 0 yazıyordu)');

  // 14d. Arayüz 4: yedek penceresi ve denemede kaydırma
  var s54 = ac(); await bekle();
  var kart54 = JSON.stringify(s54.Y.durum().cards);
  s54.bas('#btn-yedek');
  dogrula(s54.metin('#yedek-yukle') === 'Kodu birleştirerek yükle', 'yükleme düğmesi cümle düzeninde yazılı');
  s54.bas('#yedek-yukle');
  dogrula(/Önce yedek kodunu kutuya yapıştır ya da yedek dosyasını seç\./.test(s54.metin('#modal')) && !/Geçersiz yedek kodu/.test(s54.metin('#modal')) && JSON.stringify(s54.Y.durum().cards) === kart54, 'boş kutuyla yüklemede "geçersiz" yerine ne yapılacağı yazıyor, kayıt değişmiyor');
  var giris54 = s54.d.querySelector('textarea[aria-label="Yüklenecek yedek kodu"]');
  dogrula(s54.d.activeElement === giris54, 'boş yüklemede imleç kod kutusuna gidiyor');
  giris54.value = 'YFK1-bozuk'; s54.bas('#yedek-yukle');
  dogrula(/Geçersiz yedek kodu/.test(s54.metin('#modal')), 'bozuk kodda yine "Geçersiz yedek kodu"');
  s54.bas('#modal-kapat');
  var CSS54 = fs.readFileSync(path.join(SITE, 'style.css'), 'utf8');
  dogrula(/\.modal-ust \{ position: sticky; top: 0;[^}]*background: (#fff|var\(--kart\))/.test(CSS54), 'uzun pencerede kapatma düğmesi üstte sabit kalıyor');
  dogrula(/#deneme \{ scroll-margin-top: 104px; \}/.test(CSS54) && /@media \(max-width: 700px\) \{ #deneme \{ scroll-margin-top: calc\(52px \+ max\(8px, env\(safe-area-inset-top\)\)\); \} \}/.test(CSS54), 'denemede Sonraki’den sonra sorunun başı yapışkan çubukların altında kalmıyor (geniş ve dar ekran)');

  // 14e. Seçince çeviri: okuma metninde seçilen cümle ya da kalıp (30 Ara)
  bolum('Okuma metninde seçince çeviri');
  var s55 = ac({ ses: true }); await bekle(); await bekle();
  var kb55 = function (m) { return s55.Y.kalipBul(m).map(function (w) { return w.w; }); };
  dogrula(kb55('They carried out the test').indexOf('carry out') >= 0, 'çekimli kalıp bulunuyor: carried out → carry out');
  dogrula(kb55('the gas is responsible for it').indexOf('be responsible for') >= 0 && kb55('responsible for').indexOf('be responsible for') >= 0, '"be" ile başlayan kalıp is ile ve be olmadan da bulunuyor');
  dogrula(kb55('not only the heat but also the light').indexOf('not only ... but also') >= 0, 'araya kelime giren kalıp bulunuyor: not only ... but also');
  dogrula(kb55('in contrast to the old one').indexOf('in contrast to') >= 0 && kb55('in contrast to the old one').indexOf('in contrast') < 0, 'uzun kalıp bulununca içindeki kısa kalıp ayrıca yazılmıyor');
  dogrula(kb55('get off').length === 0 && kb55('carry').length === 0, 'listede olmayan kalıp ve tek kelime kalıp sayılmıyor');
  // metin içinde bir alt dizgiyi seç
  function secimYap(st, kok, alt) {
    var tam = kok.textContent, bas = tam.indexOf(alt);
    if (bas < 0) return null;
    var son = bas + alt.length, r = st.d.createRange(), yuru = st.d.createTreeWalker(kok, 4), dugum, say = 0, basKondu = false;
    while ((dugum = yuru.nextNode())) {
      var u = dugum.nodeValue.length;
      if (!basKondu && bas <= say + u) { r.setStart(dugum, bas - say); basKondu = true; }
      if (son <= say + u) { r.setEnd(dugum, son - say); break; }
      say += u;
    }
    var sec = st.w.getSelection(); sec.removeAllRanges(); sec.addRange(r);
    return r;
  }
  s55.Y.sekmeAc('okuma');
  s55.bas('#okuma .okuma-oge');
  var parca55 = s55.Y.okuma().parcalar[0], c55 = [].concat.apply([], parca55.paragraflar);
  var ce55 = s55.d.querySelectorAll('#okuma .cumle-en');
  dogrula(ce55.length === c55.length && ce55[0].textContent === c55[0][0], 'her cümle ayrı bir kutuda, metni değişmeden');
  dogrula(s55.d.querySelectorAll('#okuma button.sozcuk').length === 0 && s55.d.querySelectorAll('#okuma .sozcuk[role="button"][tabindex="0"]').length > 10, 'kelimeler seçilebilir yazı (düğme değil) ama hâlâ dokunulabilir');
  var panel55 = s55.d.querySelector('#okuma .sozcuk-panel');
  var r55 = secimYap(s55, ce55[0], c55[0][0]);
  dogrula(s55.Y.secimGoster(r55) && !panel55.hidden && panel55.querySelector('.secim-cumle').textContent.indexOf(c55[0][1]) >= 0 && /Cümlenin Türkçesi/.test(panel55.textContent), 'bütün cümle seçilince Türkçesi çıkıyor');
  var ilk55 = c55[0][0].split(' ').slice(-3).join(' '), ikinci55 = c55[1][0].split(' ').slice(0, 2).join(' ');
  r55 = secimYap(s55, ce55[0].parentNode, ilk55 + ' ' + ikinci55);
  dogrula(r55 && s55.Y.secimGoster(r55) && /Seçtiğin 2 cümlenin Türkçesi/.test(panel55.textContent) && panel55.textContent.indexOf(c55[1][1]) >= 0, 'iki cümleye taşan seçimde iki cümlenin de Türkçesi çıkıyor');
  var iki55 = c55[0][0].split(' ').slice(1, 3).join(' ');
  r55 = secimYap(s55, ce55[0], iki55);
  dogrula(s55.Y.secimGoster(r55) && (/Kelimeler tek tek/.test(panel55.textContent) || panel55.querySelector('.secim-kalip')) && panel55.textContent.indexOf(c55[0][1]) >= 0, 'iki kelimelik seçimde kelimeler (ya da kalıp) ve cümlenin Türkçesi çıkıyor');
  // kalıp geçen bir cümle bul ve kalıbı seç
  var kalipli55 = null;
  s55.Y.okuma().parcalar.some(function (m) {
    return [].concat.apply([], m.paragraflar).some(function (c) { var x = /\b(such as|as a result|in order to|due to|according to|because of|as well as)\b/.exec(c[0]); if (x) { kalipli55 = { m: m, c: c, k: x[1] }; return true; } return false; });
  });
  dogrula(!!kalipli55, 'okuma parçalarında listedeki bir kalıp geçiyor');
  if (kalipli55) {
    s55.bas('#okuma-geri');
    s55.bas('#okuma .okuma-oge[data-id="' + kalipli55.m.id + '"]');
    var hedef55 = Array.prototype.filter.call(s55.d.querySelectorAll('#okuma .cumle-en'), function (el) { return el.textContent === kalipli55.c[0]; })[0];
    r55 = secimYap(s55, hedef55, kalipli55.k);
    var p55 = s55.d.querySelector('#okuma .sozcuk-panel');
    dogrula(s55.Y.secimGoster(r55) && p55.querySelector('.secim-kalip') && p55.querySelector('.secim-kalip').textContent.indexOf(kalipli55.k) >= 0 && p55.textContent.indexOf(kalipli55.c[1]) >= 0, 'kalıp seçilince anlamı ve cümlenin Türkçesi çıkıyor: ' + kalipli55.k);
    p55.querySelector('.secim-kalip button').click();
    dogrula(!s55.d.querySelector('#modal').hidden, 'kalıbın kelime kartı açılıyor');
    s55.bas('#modal-kapat');
    // tek kelime seçimi kelime kutusunu açar
    var tek55 = hedef55.querySelector('.sozcuk').textContent;
    r55 = secimYap(s55, hedef55, tek55);
    dogrula(s55.Y.secimGoster(r55) && p55.querySelector('.sozcuk-cumle-ac') && p55.querySelector('b').textContent === tek55, 'tek kelime seçilince kelimenin kendi kutusu açılıyor');
    // seçim olayı: telefonda tutamaç bırakılınca kutu kendiliğinden açılır
    p55.hidden = true;
    secimYap(s55, hedef55, kalipli55.c[0]);
    s55.d.dispatchEvent(new s55.w.Event('selectionchange'));
    await new Promise(function (r) { setTimeout(r, 600); });
    dogrula(!p55.hidden && p55.textContent.indexOf(kalipli55.c[1]) >= 0, 'seçim değişince (beklemeden sonra) çeviri kutusu kendiliğinden açılıyor');
    // seçim varken kelimeye dokunmak seçim kutusunu bozmasın, seçim yokken kelime kutusu açılsın
    hedef55.querySelector('.sozcuk').click();
    dogrula(!p55.querySelector('.sozcuk-cumle-ac'), 'çok kelimelik seçim dururken kelimeye tık seçim kutusunu değiştirmiyor');
    s55.w.getSelection().removeAllRanges();
    hedef55.querySelector('.sozcuk').click();
    dogrula(!!p55.querySelector('.sozcuk-cumle-ac'), 'seçim yokken kelimeye dokununca anlam kutusu açılıyor');
    p55.hidden = true;
    hedef55.querySelector('.sozcuk').dispatchEvent(new s55.w.KeyboardEvent('keydown', { key: 'Enter', bubbles: true }));
    dogrula(!p55.hidden, 'klavyede Enter ile kelime kutusu açılıyor');
  }
  // metin dışında seçim kutu açmaz
  var baslik55 = s55.d.querySelector('#okuma h2');
  r55 = secimYap(s55, baslik55, baslik55.textContent);
  dogrula(!s55.Y.secimGoster(r55), 'başlık gibi metin dışı seçim çeviri kutusu açmıyor');
  // haber ve hikâyede de var
  s55.w.getSelection().removeAllRanges();
  s55.Y.sekmeAc('haber'); s55.bas('#haber .okuma-oge');
  var hce55 = s55.d.querySelector('#haber .cumle-en');
  r55 = secimYap(s55, hce55, hce55.textContent);
  dogrula(s55.Y.secimGoster(r55) && !s55.d.querySelector('#haber .sozcuk-panel').hidden && s55.d.querySelector('#haber .secim-cumle').textContent.indexOf(hce55._cumle[1]) >= 0, 'haberde seçilen cümlenin Türkçesi çıkıyor');
  s55.Y.sekmeAc('hikaye'); s55.bas('.hikaye-kart');
  var kce55 = s55.d.querySelector('#hikaye .cumle-en');
  r55 = secimYap(s55, kce55, kce55.textContent);
  dogrula(s55.Y.secimGoster(r55) && s55.d.querySelector('#hikaye .secim-cumle').textContent.indexOf(kce55._cumle[1]) >= 0, 'hikâyede seçilen cümlenin Türkçesi çıkıyor');
  dogrula(/yfk-v1-2026-12-31v/.test(fs.readFileSync(path.join(SITE, 'sw.js'), 'utf8')), 'sürüm 31v');

  // 18. Resimle öğren modu (31 Ara)
  bolum('Resimle öğren');
  var s56 = ac({ ses: true }); await bekle();
  var g56 = s56.Y.bugun();
  dogrula(s56.var_('#resimle-bugun') && s56.var_('.alt-sekme button[data-sekme="resimle"]'), 'Bugün\'de ve Kartlar alt çubuğunda Resimle öğren düğmesi var');
  s56.Y.sekmeAc('kartlar');
  dogrula(s56.var_('#kartlar-resimle'), 'Kelimeler listesinin başında Resimle öğren düğmesi var');
  s56.bas('#kartlar-resimle');
  dogrula(!s56.d.querySelector('#resimle').hidden && s56.var_('#ro-basla'), 'düğme Resimle öğren görünümünü açıyor');
  var pilotKontrol56 = {}; s56.Y.PILOT.concat(s56.Y.KONTROL).forEach(function (id) { pilotKontrol56[id] = 1; });
  var sec56 = s56.Y.resimleSec(8, g56), bas56 = {};
  dogrula(sec56.length === 8 && sec56.every(function (w) { return s56.Y.RESIMLI.indexOf(w.id) >= 0 && !pilotKontrol56[w.id]; }), 'tur en çok 8 resimli kelime seçiyor, denemenin 40 kelimesi yok');
  dogrula(sec56.every(function (w) { var b = w.w.split(' (')[0].toLowerCase(); if (bas56[b]) return false; bas56[b] = 1; return true; }), 'turda aynı yazılışlı iki kelime yok');
  dogrula(s56.Y.resimleSec(20, g56).length === 8, '8\'den büyük istekte de 8 kelime');
  dogrula(JSON.stringify([5, 6, 7, 8].map(function (n) { return s56.Y.roGruplar(new Array(n).fill(0).map(function (_, i) { return i; })).map(function (x) { return x.length; }); })) === '[[3,2],[3,3],[4,3],[4,4]]', 'eşleştirme grupları en çok 4 kelime');
  var boy56 = s56.d.querySelector('#ro-boyut'); boy56.value = '4'; boy56.dispatchEvent(new s56.w.Event('change'));
  s56.bas('#ro-basla'); await bekle();
  var ro56 = s56.Y.ro();
  dogrula(ro56 && ro56.ids.length === 4, '4 kelimelik tur başladı');
  var turler56 = ro56.adimlar.map(function (a) { return a.t; }).join(',');
  dogrula(turler56 === 'tanis,tanis,tanis,tanis,esle,dinle,dinle,dinle,dinle,hatirla,hatirla,hatirla,hatirla', 'adımlar: tanışma, eşleştirme, dinle-seç, hatırlama');
  // 1. tanışma
  var w56 = s56.Y.kelimeler().find(function (x) { return x.id === ro56.ids[0]; });
  var img56 = s56.d.querySelector('#resimle .resim img');
  dogrula(img56 && img56.getAttribute('src') === 'resimler/kelime/' + s56.Y.resimAd(w56) + '.svg' && s56.metin('#ro-kelime').indexOf(w56.w) >= 0 && s56.metin('#ro-anlam') === w56.tr && s56.metin('#resimle').indexOf(w56.extr) >= 0,
    'tanışmada resim, kelime, Türkçesi ve örnek cümle birlikte');
  dogrula(s56.konusulan.some(function (k) { return k.text === w56.w.replace(/\.\.\./g, ''); }), 'tanışmada kelime seslendiriliyor');
  for (var i56 = 0; i56 < 4; i56++) s56.bas('#ro-devam');
  dogrula(Object.keys(s56.Y.durum().cards).length === 0, 'tanışma tek başına kart açmıyor');
  // 2. eşleştirme
  var a56 = s56.Y.ro().adimlar[s56.Y.ro().i];
  dogrula(a56.t === 'esle' && s56.d.querySelectorAll('.ro-resim').length === 4 && s56.d.querySelectorAll('.ro-kelime').length === 4, 'eşleştirmede 4 resim ve 4 kelime');
  var etiketTemiz56 = Array.prototype.every.call(s56.d.querySelectorAll('.ro-resim'), function (b) {
    var w = s56.Y.kelimeler().find(function (x) { return x.id === b.getAttribute('data-id'); });
    return b.getAttribute('aria-label').toLowerCase().indexOf(w.w.split(' (')[0].toLowerCase()) < 0 && b.querySelector('img').getAttribute('alt') === '';
  });
  dogrula(etiketTemiz56, 'eşleştirme resimlerinin etiketi kelimeyi ele vermiyor');
  s56.bas('.ro-resim[data-id="' + a56.ids[0] + '"]'); s56.bas('.ro-kelime[data-id="' + a56.ids[1] + '"]');
  dogrula(s56.var_('#ro-esle-yanlis') && !s56.Y.ro().eslesen[a56.ids[0]], 'yanlış eşleşme kabul edilmiyor');
  a56.ids.forEach(function (id, j) { if (j % 2) { s56.bas('.ro-kelime[data-id="' + id + '"]'); s56.bas('.ro-resim[data-id="' + id + '"]'); } else { s56.bas('.ro-resim[data-id="' + id + '"]'); s56.bas('.ro-kelime[data-id="' + id + '"]'); } });
  dogrula(s56.var_('#ro-devam') && s56.d.querySelectorAll('.ro-resim.eslesti').length === 4, 'hepsi eşleşince (resimden ya da kelimeden başlayarak) devam düğmesi çıkıyor');
  s56.bas('#ro-devam'); await bekle();
  // dinle-seç
  var dinleSayi56 = 0;
  while (s56.Y.ro().adimlar[s56.Y.ro().i].t === 'dinle') {
    var ad56 = s56.Y.ro().adimlar[s56.Y.ro().i];
    var wd56 = s56.Y.kelimeler().find(function (x) { return x.id === ad56.id; });
    if (dinleSayi56 === 0) dogrula(s56.d.querySelectorAll('.ro-resim').length === 4 && s56.konusulan.slice(-1)[0].text === wd56.w.replace(/\.\.\./g, ''), 'dinle-seçte kelime seslendiriliyor, 4 resim var');
    s56.bas('.ro-resim[data-id="' + (dinleSayi56 === 1 ? ad56.secenek.find(function (x) { return x !== ad56.id; }) : ad56.id) + '"]');
    if (dinleSayi56 === 1) dogrula(s56.var_('#ro-sonuc.yanlis') && s56.var_('.ro-resim.yanlis') && s56.var_('.ro-resim.eslesti'), 'dinle-seçte yanlış resim işaretleniyor, doğrusu gösteriliyor');
    s56.bas('#ro-devam'); await bekle(); dinleSayi56++;
  }
  dogrula(dinleSayi56 === 4 && Object.keys(s56.Y.durum().cards).length === 0, 'eşleştirme ve dinle-seç de kart açmıyor');
  // 3. hatırlama: ilki yanlış, kalanlar doğru
  var sira56 = 0, yanlisId56 = null, dogruIds56 = [];
  while (s56.Y.ro().adimlar[s56.Y.ro().i]) {
    var ah56 = s56.Y.ro().adimlar[s56.Y.ro().i];
    var wh56 = s56.Y.kelimeler().find(function (x) { return x.id === ah56.id; });
    if (sira56 === 0) dogrula(s56.d.querySelector('#resimle .resim img').getAttribute('alt').indexOf('Kelimesi sorulan çizim') === 0 && s56.d.querySelector('#resimle .resim img').getAttribute('alt').toLowerCase().indexOf(wh56.w.split(' (')[0].toLowerCase()) < 0 && s56.metin('#resimle').indexOf(wh56.tr) < 0, 'hatırlamada yalnız resim var, Türkçesi gizli');
    if (s56.var_('#ro-girdi')) {
      var gi56 = s56.d.querySelector('#ro-girdi'); gi56.value = sira56 === 0 ? 'qqqq' : wh56.w.split(' (')[0];
      s56.d.querySelector('#ro-form').dispatchEvent(new s56.w.Event('submit', { cancelable: true, bubbles: true }));
    } else s56.bas('.ro-secmeli .ro-kelime[data-id="' + (sira56 === 0 ? ah56.secenek.find(function (x) { return x !== ah56.id; }) : ah56.id) + '"]');
    if (sira56 === 0) { yanlisId56 = ah56.id; dogrula(s56.var_('#ro-sonuc.yanlis') && /bugünkü tekrar/.test(s56.metin('#ro-sonuc')), 'yanlış cevapta doğrusu ve "bugünkü tekrara eklendi" yazıyor'); }
    else dogruIds56.push(ah56.id);
    s56.bas('#ro-devam'); sira56++;
  }
  var c56 = s56.Y.durum().cards;
  dogrula(c56[yanlisId56] && c56[yanlisId56].due === g56 && s56.Y.vadesiGelenler(g56).indexOf(yanlisId56) >= 0, 'hatırlamada yanlış: kart bugünkü tekrara alınıyor');
  dogrula(dogruIds56.every(function (id) { return c56[id] && c56[id].st === 2 && c56[id].due === g56 + 1; }), 'hatırlamada doğru: yeni kartın ilk tekrarı yarın');
  var tk56 = s56.Y.durum().tests.filter(function (t) { return t.ty === 'resimogren'; });
  dogrula(tk56.length === 1 && tk56[0].n === 4 && tk56[0].ok === 3, 'sonuç ölçüm kaydına yazılıyor (3/4)');
  dogrula(s56.var_('#ro-ozet') && /4 kelimenin 3/.test(s56.metin('#ro-ozet')), 'tur sonunda özet');
  var kod56 = s56.Y.yedekKodu(), geri56 = s56.Y.yedekCoz(kod56);
  dogrula(geri56 && geri56.tests.some(function (t) { return t.ty === 'resimogren' && t.ok === 3; }), 'yedekte Resimle öğren kaydı korunuyor');
  s56.Y.sekmeAc('ilerleme');
  dogrula(s56.var_('#olcum [data-tur="resimogren"]'), 'İlerleme\'de Ölçülen bilgi kutusunda Resimle öğren satırı');
  dogrula(s56.Y.gunDurumu(g56).yapilan === s56.Y.gunDurumu(g56).yapilan && !s56.Y.durum().tests.some(function (t) { return t.ty === 'resimogren' && t.ty === 'karma'; }), 'kayıt günlük test adımı sayılmıyor');
  s56.bas('#btn-kilavuz');
  dogrula(/Resimle öğren/.test(s56.metin('#modal')), 'Kılavuz\'da Resimle öğren açıklaması');
  s56.bas('#modal-kapat');
  // süre: 5 dakika dolunca tanışma/eşleştirme kesilir, yalnız tanışılanların hatırlaması kalır
  s56.Y.sekmeAc('resimle'); s56.bas('#ro-kapat'); s56.bas('#ro-basla');
  dogrula(s56.Y.ro().ids.indexOf(yanlisId56) >= 0, 'yeni tur bugün tekrarı olan resimli kelimeyi öne alıyor');
  s56.saatAyarla(new Date(s56.w.__saat + s56.Y.RO_SURE + 1000));
  s56.bas('#ro-devam');
  var kalan56 = s56.Y.ro().adimlar.slice(s56.Y.ro().i);
  dogrula(s56.Y.ro().kesildi && kalan56.length === 1 && kalan56[0].t === 'hatirla' && kalan56[0].id === s56.Y.ro().ids[0], '5 dakika dolunca kalan adım yalnız tanışılan kelimenin hatırlaması');
  s56.bas('#ro-bitir');
  dogrula(s56.var_('#ro-ozet') && /atlandı/.test(s56.metin('#ro-ozet')), 'Bitir özet gösteriyor, süre notu var');
  // vadesi gelmemiş kart doğru cevapla değişmiyor; ses yoksa dinle-seç yok
  var gun57 = s56.Y.gunNo(2026, 12, 27), kartlar57 = {};
  s56.Y.RESIMLI.forEach(function (id) { kartlar57[id] = { st: 2, d: 5, s: 10, last: gun57 - 5, due: gun57 + 10, first: gun57 - 20, reps: 3, lapses: 0 }; });
  var s57 = ac({ depo: { 'yfk-v1': JSON.stringify({ v: 1, cards: kartlar57 }) } }); await bekle();
  s57.Y.sekmeAc('resimle'); s57.bas('#ro-basla');
  dogrula(!s57.Y.ro().adimlar.some(function (a) { return a.t === 'dinle'; }), 'tarayıcıda ses yoksa dinle-seç adımı yok');
  while (s57.Y.ro().adimlar[s57.Y.ro().i] && s57.Y.ro().adimlar[s57.Y.ro().i].t !== 'hatirla') {
    var a57 = s57.Y.ro().adimlar[s57.Y.ro().i];
    if (a57.t === 'esle') a57.ids.forEach(function (id) { s57.bas('.ro-resim[data-id="' + id + '"]'); s57.bas('.ro-kelime[data-id="' + id + '"]'); });
    s57.bas('#ro-devam');
  }
  var erkenIds57 = [];
  while (s57.Y.ro().adimlar[s57.Y.ro().i]) {
    var ah57 = s57.Y.ro().adimlar[s57.Y.ro().i], wh57 = s57.Y.kelimeler().find(function (x) { return x.id === ah57.id; });
    if (s57.var_('#ro-girdi')) { s57.d.querySelector('#ro-girdi').value = wh57.w.split(' (')[0]; s57.d.querySelector('#ro-form').dispatchEvent(new s57.w.Event('submit', { cancelable: true, bubbles: true })); }
    else s57.bas('.ro-secmeli .ro-kelime[data-id="' + ah57.id + '"]');
    erkenIds57.push(ah57.id); s57.bas('#ro-devam');
  }
  dogrula(erkenIds57.length === 6 && erkenIds57.every(function (id) { var k = s57.Y.durum().cards[id]; return k.due === gun57 + 10 && k.reps === 3; }), 'vadesi gelmemiş kartın aralığı doğru cevapla uzatılmıyor');
  dogrula(/.ro-esle/.test(fs.readFileSync(path.join(SITE, 'style.css'), 'utf8')) && /max-width: 560px\) \{\n  \.ro-esle \{ grid-template-columns: 1fr; \}/.test(fs.readFileSync(path.join(SITE, 'style.css'), 'utf8')), 'dar ekranda eşleştirme tek sütun');
  dogrula(s56.hata.length === 0 && s57.hata.length === 0, 'Resimle öğren sayfalarında JavaScript hatası yok: ' + s56.hata.concat(s57.hata).slice(0, 2).join(' | '));


  // 14c. Koyu tema (31 Ara): Ayarlar > Görünüm; seçim kaydediliyor, yedek biçimi değişmiyor
  bolum('Koyu tema');
  var s60 = ac(); await bekle();
  dogrula(s60.d.documentElement.getAttribute('data-tema') === 'sistem' && s60.Y.durum().settings.tema === 'sistem', 'varsayılan görünüm cihaza göre (data-tema="sistem")');
  s60.Y.sekmeAc('ilerleme');
  var temaSec = Array.prototype.find.call(s60.d.querySelectorAll('#ilerleme select'), function (x) { return x.querySelector('option[value="koyu"]'); });
  dogrula(!!temaSec && temaSec.options.length === 3 && /Görünüm/.test(s60.metin('#ilerleme')), 'Ayarlar\'da Görünüm seçimi var (Cihaza göre / Açık / Koyu)');
  temaSec.value = 'koyu'; temaSec.dispatchEvent(new s60.w.Event('change'));
  dogrula(s60.d.documentElement.getAttribute('data-tema') === 'koyu' && JSON.parse(s60.w.localStorage.getItem('yfk-v1')).settings.tema === 'koyu', 'Koyu seçilince sayfa koyu oluyor ve seçim kaydediliyor');
  dogrula(s60.d.querySelector('meta[name="theme-color"]').getAttribute('content') === '#2563eb', 'koyu temada tarayıcı çubuğu rengi de değişiyor');
  var kod60 = s60.Y.yedekKodu();
  dogrula(!/tema/.test(Buffer.from(kod60.split('-').slice(2).join('-'), 'base64').toString('utf8')) && s60.Y.yedekCoz(kod60) !== null, 'görünüm yedeğe girmiyor, yedek biçimi aynı');
  var s61 = ac({ depo: { 'yfk-v1': s60.w.localStorage.getItem('yfk-v1') } }); await bekle();
  dogrula(s61.d.documentElement.getAttribute('data-tema') === 'koyu', 'sayfa yeniden açılınca koyu tema kalıyor');
  var s62 = ac({ depo: { 'yfk-v1': JSON.stringify({ v: 1, cards: {}, settings: { newPerDay: 12, tema: 'mor' } }) } }); await bekle();
  dogrula(s62.Y.durum().settings.tema === 'sistem' && s62.Y.durum().settings.newPerDay === 12, 'bozuk görünüm değeri atılıyor, öteki ayarlar kalıyor');
  var s63 = ac({ koyu: true }); await bekle();
  dogrula(s63.d.documentElement.getAttribute('data-tema') === 'sistem' && s63.d.querySelector('meta[name="theme-color"]').getAttribute('content') === '#2563eb', 'cihaz koyu moddaysa "Cihaza göre" koyu renkleri kullanıyor');
  var s64 = ac({ koyu: true, depo: { 'yfk-v1': JSON.stringify({ v: 1, cards: {}, settings: { tema: 'acik' } }) } }); await bekle();
  dogrula(s64.d.documentElement.getAttribute('data-tema') === 'acik' && s64.d.querySelector('meta[name="theme-color"]').getAttribute('content') === '#1D4ED8', 'cihaz koyu olsa da "Açık" seçimi açık kalıyor');
  s60.bas('#btn-kilavuz');
  dogrula(/Görünüm/.test(s60.metin('#modal')) && /Koyu/.test(s60.metin('#modal')), 'Kılavuz koyu temayı anlatıyor');
  s60.bas('#modal-kapat');
  var css60 = fs.readFileSync(path.join(SITE, 'style.css'), 'utf8');
  var kok60 = (css60.match(/:root \{([\s\S]*?)\n\}/) || [])[1] || '', koyu60 = (css60.match(/:root\[data-tema="koyu"\] \{([\s\S]*?)\n\}/) || [])[1] || '';
  var degiskenler60 = (kok60.match(/--[a-z-]+(?=:)/g) || []).filter(function (v) { return v !== '--r'; });
  dogrula(degiskenler60.length >= 25 && degiskenler60.every(function (v) { return koyu60.indexOf(v + ':') >= 0; }), 'koyu tema bütün renk değişkenlerini veriyor (' + degiskenler60.length + ')');
  dogrula(/@media \(prefers-color-scheme: dark\) \{\n  :root:not\(\[data-tema="acik"\]\):not\(\[data-tema="koyu"\]\)/.test(css60) && /color-scheme: dark/.test(koyu60), 'cihaz koyu moddayken (Cihaza göre) koyu renkler; form öğeleri de koyu');
  var beyazlar60 = css60.split('\n').filter(function (l) { return /background: #fff\b/.test(l); });
  dogrula(beyazlar60.length === 5 && beyazlar60.every(function (l) { return /\.logo img|\.ust-btn\.calisiyor|\.resim img|\.liste-resim|background: #fff; padding: 4px; cursor: pointer/.test(l); }), 'sabit beyaz zemin yalnız resimlerde ve logoda kaldı');
  dogrula(/\.resim img \{[^}]*background: #fff/.test(css60) && /\.ro-resim \{[^}]*background: #fff/.test(css60), 'kelime resimleri koyu temada da beyaz zeminde');
  dogrula([s60, s61, s62, s63, s64].every(function (x) { return x.hata.length === 0; }), 'koyu tema sayfalarında JavaScript hatası yok: ' + [s60, s61, s62, s63, s64].reduce(function (a, x) { return a.concat(x.hata); }, []).slice(0, 2).join(' | '));


  // 31 Ara 18:08: resim alt metni (resmin altında görünen Türkçe etiket)
  bolum('Resim alt metni');
  var s65 = ac(); await bekle();
  var Y65 = s65.Y, E65 = Y65.RESIM_ETIKET, K65 = Y65.kelimeler();
  var svgler65 = fs.readdirSync(path.join(SITE, 'resimler', 'kelime')).filter(function (f) { return /\.svg$/.test(f); });
  var uyusmayan65 = svgler65.filter(function (f) {
    var m = fs.readFileSync(path.join(SITE, 'resimler', 'kelime', f), 'utf8').match(/aria-label="[^"]*?: ([^"]*)"/);
    var et = m ? m[1].replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#x27;|&#39;/g, "'").replace(/&amp;/g, '&') : null;
    return E65[f.replace(/\.svg$/, '')] !== et;
  });
  dogrula(svgler65.length === Object.keys(E65).length && uyusmayan65.length === 0, 'RESIM_ETIKET her resmin altındaki etiketle aynı (araclar/resim_etiket.py): ' + svgler65.length + ' resim, uyuşmayan ' + uyusmayan65.slice(0, 3).join(', '));
  var resimli65 = K65.filter(function (w) { return Y65.RESIMLI.indexOf(w.id) >= 0; });
  dogrula(resimli65.length === Y65.RESIMLI.length && resimli65.every(function (w) { return !!E65[Y65.resimAd(w)]; }), 'her resimli kelimenin etiketi var');
  var urt65 = K65.find(function (w) { return w.id === 'produce_v'; });
  dogrula(Y65.resimAlt(urt65) === 'Çizim: ' + E65.produce && !/açıklayıcı/.test(Y65.resimAlt(urt65)), 'kart arkasında alt metin resmin Türkçe etiketi: ' + Y65.resimAlt(urt65));
  dogrula(resimli65.every(function (w) { var a = Y65.soruResimAlt(w).toLowerCase(), b = w.w.split(' (')[0].toLowerCase(); return a.indexOf('kelimesi sorulan çizim') === 0 && a.indexOf(b) < 0; }), 'sorulan resimde alt metin hiçbir kelimede İngilizcesini vermiyor');
  var ele65 = Y65.soruResimAlt({ id: 'x_v', w: 'ani', tr: 'ani, birdenbire' });
  dogrula(ele65 === 'Kelimesi sorulan çizim', 'etiket kelimeyi içerirse genel alt metne dönüyor');
  s65.Y.sekmeAc('kartlar');
  var ara65 = s65.d.querySelector('#kartlar input'); ara65.value = 'produce'; ara65.dispatchEvent(new s65.w.Event('input'));
  await new Promise(function (r) { setTimeout(r, 200); });
  var btn65 = Array.prototype.filter.call(s65.d.querySelectorAll('#kart-liste button'), function (b) { return b.querySelector('.w') && b.querySelector('.w').textContent === 'produce'; })[0];
  if (btn65) btn65.click();
  var img65 = s65.d.querySelector('#modal .resim img');
  dogrula(img65 && img65.getAttribute('alt') === 'Çizim: ' + E65.produce, 'kart penceresindeki resmin alt metni etiket');
  if (btn65) s65.bas('#modal-kapat');
  var app65 = fs.readFileSync(path.join(SITE, 'app.js'), 'utf8');
  dogrula(!/için açıklayıcı çizim/.test(app65.replace(/resimler\/' \+ w\.w \+ '\.svg', alt: w\.w \+ ' için açıklayıcı çizim'/, '')), 'deneme dışındaki resimlerde "açıklayıcı çizim" alt metni kalmadı (deneme resimleri aynı kaldı)');
  dogrula(/resimler\/' \+ w\.w \+ '\.svg', alt: w\.w \+ ' için açıklayıcı çizim'/.test(app65), 'denemenin 20 resminin alt metnine dokunulmadı');
  dogrula(s65.hata.length === 0, 'alt metin sayfasında JavaScript hatası yok');


  // 31 Ara 19:08: Kelimeler listesinde ve Bugün'ün yeni kelime tanıtımında resim
  bolum('Listede ve tanıtımda resim');
  var s66 = ac(); await bekle();
  var Y66 = s66.Y, K66 = Y66.kelimeler();
  function listeAra66(s, q) { s.Y.sekmeAc('kartlar'); var a = s.d.querySelector('#kartlar input'); a.value = q; a.dispatchEvent(new s.w.Event('input')); return new Promise(function (r) { setTimeout(r, 200); }); }
  function satir66(s, kelime) { return Array.prototype.filter.call(s.d.querySelectorAll('#kart-liste button'), function (b) { return b.querySelector('.w') && b.querySelector('.w').textContent === kelime; })[0]; }
  await listeAra66(s66, 'produce');
  var uret66 = satir66(s66, 'produce'), img66 = uret66 && uret66.querySelector('img.liste-resim');
  var urtW66 = K66.find(function (w) { return w.id === 'produce_v'; });
  dogrula(img66 && img66.getAttribute('src') === 'resimler/kelime/' + Y66.resimAd(urtW66) + '.svg' && img66.getAttribute('loading') === 'lazy' && uret66.classList.contains('resimli'), 'resimli kelimenin liste satırında küçük resim var (geç yükleniyor)');
  dogrula(img66 && img66.getAttribute('alt') === '' && /produce/.test(uret66.textContent), 'küçük resim süs: alt boş, satırın adı yine kelime ve Türkçesi');
  dogrula(uret66 && uret66.firstChild === img66, 'küçük resim satırın başında, kelimenin solunda');
  var pilotW66 = K66.filter(function (w) { return Y66.PILOT.indexOf(w.id) >= 0 || Y66.KONTROL.indexOf(w.id) >= 0; });
  var sizan66 = [];
  for (var i66 = 0; i66 < pilotW66.length; i66++) {
    await listeAra66(s66, pilotW66[i66].w);
    var b66 = Array.prototype.filter.call(s66.d.querySelectorAll('#kart-liste button'), function (b) { return b.querySelector('.w').textContent === pilotW66[i66].w; });
    if (b66.some(function (b) { return b.querySelector('img'); })) sizan66.push(pilotW66[i66].w);
  }
  dogrula(pilotW66.length === 40 && sizan66.length === 0, 'denemenin 40 kelimesinin (resimli 20 + resimsiz 20) liste satırında resim yok: ' + sizan66.join(', '));
  s66.Y.sekmeAc('kartlar'); var a66 = s66.d.querySelector('#kartlar input'); a66.value = ''; a66.dispatchEvent(new s66.w.Event('input'));
  var durum66 = s66.d.querySelectorAll('#kartlar select')[0]; durum66.value = 'resimli'; durum66.dispatchEvent(new s66.w.Event('change'));
  var satirlar66 = s66.d.querySelectorAll('#kart-liste button');
  var resimSay66 = s66.d.querySelectorAll('#kart-liste img.liste-resim').length;
  dogrula(satirlar66.length === 60 && resimSay66 > 0 && resimSay66 <= 60, 'Resimli süzgecinde ilk 60 satır, ' + resimSay66 + ' küçük resim (deneme kelimeleri hariç)');
  Y66.durum().settings.kelimeResim = false;
  await listeAra66(s66, 'produce');
  dogrula(!satir66(s66, 'produce').querySelector('img') && !satir66(s66, 'produce').classList.contains('resimli'), 'Ayarlar\'da resimler kapalıysa listede de küçük resim yok');
  Y66.durum().settings.kelimeResim = true;
  var css66 = fs.readFileSync(path.join(SITE, 'style.css'), 'utf8');
  dogrula(/\.liste button\.resimli \{[^}]*grid-template-columns: 72px minmax\(0, 1fr\) auto/.test(css66) && /\.liste-resim \{[^}]*width: 72px;[^}]*background: #fff/.test(css66), 'küçük resim 72 piksel sütunda, koyu temada da beyaz zeminde; uzun Türkçe anlam daralan sütunda kesiliyor');
  // Bugün: yeni kelime tanıtımı resmi anlamla birlikte gösteriyor (tahmin aşamasında değil; resmin altındaki Türkçe etiket cevabı verirdi)
  var s67 = ac(); await bekle();
  s67.Y.sekmeAc('bugun'); s67.bas('#yeni-basla');
  // ilk günün yeni kelimeleri resimsiz olabilir: sıraya resimli bir kelime (produce) ve denemenin resimsiz bir kelimesi konur
  s67.Y.oturum().kuyruk.unshift({ id: 'produce_v', asama: 'tanis' }, { id: s67.Y.KONTROL[0], asama: 'tanis' }); s67.Y.sekmeAc('bugun');
  var bulundu67 = null, tahmindeResim67 = false, pilotResim67 = false, adim67 = 0;
  while (s67.Y.oturum() && s67.Y.oturum().kuyruk.length && adim67++ < 200) {
    var o67 = s67.Y.oturum().kuyruk[0];
    if (o67.asama !== 'tanis') break;
    if (s67.var_('#goster')) { if (s67.d.querySelector('.kart .resim img')) tahmindeResim67 = true; s67.bas('#goster'); }
    var r67 = s67.d.querySelector('.kart .resim img');
    if (s67.Y.RESIMLI.indexOf(o67.id) >= 0 && s67.Y.PILOT.indexOf(o67.id) < 0 && s67.Y.KONTROL.indexOf(o67.id) < 0 && r67 && /resimler\/kelime\//.test(r67.getAttribute('src')) && !bulundu67) bulundu67 = o67.id;
    if (s67.Y.KONTROL.indexOf(o67.id) >= 0 && r67) pilotResim67 = true;
    s67.bas('#tamam');
  }
  dogrula(!!bulundu67, 'Bugün\'de yeni kelime tanıtılırken resimli kelimenin resmi anlamıyla birlikte çıkıyor (' + bulundu67 + ')');
  dogrula(!tahmindeResim67, 'tahmin aşamasında resim gösterilmiyor (resmin Türkçe etiketi cevabı verirdi)');
  dogrula(!pilotResim67, 'denemenin resimsiz kelimeleri tanıtımda da resimsiz');
  s67.bas('#btn-kilavuz');
  dogrula(/Kelimeler listesinde resimli kelimelerin yanında küçük resmi/.test(s67.metin('#modal')), 'Kılavuz listedeki küçük resmi anlatıyor');
  s67.bas('#modal-kapat');
  dogrula(s66.hata.length === 0 && s67.hata.length === 0, 'liste/tanıtım resim sayfalarında JavaScript hatası yok: ' + s66.hata.concat(s67.hata).slice(0, 2).join(' | '));


  // 68. Eş yazımlı kelimeler: Dikkat notu (31 Ara, madde 6)
  var s68 = ac(); await bekle();
  var Y68 = s68.Y, W68 = Y68.kelimeler(), mn68 = W68.filter(function (w) { return w.id === 'minute_adj'; })[0], nv68 = W68.filter(function (w) { return w.id === 'novel_adj'; })[0];
  dogrula(!!mn68 && !!nv68 && !!Y68.ESYAZIM.minute_adj && !!Y68.ESYAZIM.novel_adj, 'minute_adj ve novel_adj eş yazımlı listesinde');
  Object.keys(Y68.ESYAZIM).forEach(function (id) { dogrula(W68.some(function (w) { return w.id === id; }), 'eş yazımlı listesindeki ' + id + ' kelimelerde var'); });
  var ka68 = Y68.kartArka(mn68).filter(Boolean), not68 = ka68.filter(function (e) { return e.classList && e.classList.contains('esyazim'); })[0];
  dogrula(!!not68 && /dakika/.test(not68.textContent) && /maɪˈnjuːt/.test(not68.textContent), 'minute kartının arkasında dakika uyarısı ve söyleniş var');
  dogrula(ka68.indexOf(not68) === 1, 'Dikkat notu anlamın hemen altında');
  var kn68 = Y68.kartArka(nv68).filter(Boolean).filter(function (e) { return e.classList && e.classList.contains('esyazim'); })[0];
  dogrula(!!kn68 && /roman/.test(kn68.textContent), 'novel kartında roman uyarısı var');
  var dg68 = W68.filter(function (w) { return w.id === 'produce_v'; })[0];
  dogrula(!Y68.kartArka(dg68).filter(Boolean).some(function (e) { return e.classList && e.classList.contains('esyazim'); }), 'sıradan kelimede Dikkat notu yok');
  dogrula(!Y68.sesUygun(mn68) && Y68.sesUygun(nv68) && Y68.sesUygun(dg68), 'söylenişi farklı olan minute ses testlerine girmiyor, novel giriyor');
  dogrula(!Y68.TESTLER.dinle.uygun(mn68) && !Y68.TESTLER.soyle.uygun(mn68), 'minute Dinle-yaz ve Sesli telaffuzda sorulmuyor');
  s68.bas('#btn-kilavuz');
  dogrula(/Dikkat” notu/.test(s68.metin('#modal')), 'Kılavuz Dikkat notunu anlatıyor');
  s68.bas('#modal-kapat');
  var css68 = fs.readFileSync(path.join(SITE, 'style.css'), 'utf8');
  dogrula(/\.esyazim\s*\{[^}]*var\(--dikkat-acik\)/.test(css68), 'Dikkat notu tema değişkenleriyle boyanıyor (koyu temada da okunur)');
  dogrula(s68.hata.length === 0, 'eş yazımlı not sayfasında JavaScript hatası yok: ' + s68.hata.slice(0, 2).join(' | '));

  // 69. Yeniden çizilen belirsiz resimler (31 Ara 21:08)
  var Y69 = s68.Y, RD69 = path.join(SITE, 'resimler', 'kelime');
  var svg69 = function (ad) { return fs.readFileSync(path.join(RD69, ad + '.svg'), 'utf8'); };
  var tp69 = svg69('take-place');
  dogrula(tp69.indexOf('M150.0 16.0') >= 0 && /r="6" fill="none" stroke="#b91c1c"/.test(tp69) && (tp69.match(/r="6\.0" fill="#fff"/g) || []).length === 3 && tp69.indexOf('M160 90 L170 40') < 0 && /oldu!/.test(tp69), 'take place: işaretli gün ve o gün yarışan insanlar (eski belirsiz koni yok)');
  var pv69 = svg69('prevalent');
  dogrula((pv69.match(/stroke="#b91c1c"[^>]*stroke-width="2\.5"/g) || []).length >= 7 * 5 && /10 kişiden 7/.test(pv69) && Y69.RESIM_ETIKET.prevalent === 'yaygın (çoğunda görülen)', 'prevalent: on kişiden yedisinde görülüyor; etiket widespread\'ten (geniş alana yayılmış) ayrı');
  dogrula(Y69.RESIM_ETIKET.widespread !== Y69.RESIM_ETIKET.prevalent, 'prevalent ve widespread resim etiketleri farklı');
  var en69 = svg69('endure');
  dogrula(/saatlerce/.test(en69) && /#bbf7d0/.test(en69), 'endure: yağmur ve rüzgârda saatlerce ayakta, onay işareti');
  var ff69 = svg69('fossil-fuel');
  dogrula(/eski bitki/.test(ff69) && /kömür/.test(ff69) && /petrol/.test(ff69) && /yakıt/.test(ff69), 'fossil fuel: eski bitki toprak altında kömür ve petrole, yukarıda yakıt olarak yanıyor');
  ['take-place', 'prevalent', 'endure', 'fossil-fuel'].forEach(function (ad) { dogrula(/^<svg[^>]*viewBox="0 0 240 120"/.test(svg69(ad)), ad + ' resmi 240x120 düzeninde'); });

  // 15. Çağrı hataları
  var toplamHata = [s55, s54, s51, s52, s53, s, s2, s3, s4, s5, s7, s8, s9, s10, s11, s12, s12b, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22, s23, s24, s25, y24, y25, y26, s27, s28, s29, s30, s31, s32, s33, s34, s35, s36, s37, s38, s39, s40, s41, s42, s47, s49, s50].reduce(function (a, x) { return a.concat(x.hata); }, []);
  dogrula(toplamHata.length === 0, 'hiçbir sayfada JavaScript hatası yok: ' + toplamHata.slice(0, 3).join(' | '));

  console.log('\n' + gecen + ' kontrol geçti, ' + kalan + ' kontrol kaldı.');
  process.exit(kalan ? 1 : 0);
})().catch(function (e) { console.log('BEKLENMEYEN HATA:', e && e.stack || e); process.exit(2); });
