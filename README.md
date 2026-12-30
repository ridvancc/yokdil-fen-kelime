# YÖKDİL Fen Kelime

YÖKDİL Fen Bilimleri sınavı için kelime, bağlaç ve edat çalışma sitesi. Tek sayfa, çevrimdışı çalışır, hesap istemez.
İlerleme tarayıcıda (localStorage) tutulur; cihaz değiştirirken "Yedekle" ile alınan kod başka cihazda yüklenince iki cihazın ilerlemesi birleşir.

## Ne var

- **673 kelime**: 193 fiil, 148 sıfat, 88 isim, 52 zarf, 62 bağlaç, 40 edat kalıbı, 32 deyimsel fiil, 58 bilim terimi. Her birinde Türkçe anlam, eş anlamlılar, Fen alanından örnek cümle ve çevirisi, kelime ailesi, kök, kalıp ve karıştırılan kelimeler var.
- **77 kök ve ek**, örnek kelimeleriyle; eklerle 10 soruluk test.
- **Aralıklı tekrar**: FSRS-6 (ts-fsrs 5.4.2 ile birebir aynı sonuç verdiği 144.000 adımda doğrulandı). Günde 15 yeni kelime önerilir; sınavdan önceki son iki hafta yalnız tekrar.
- **Kendini sınama**: kart önce yalnız kelimeyi gösterir, anlam cevabı görmeden hatırlanır. Yeni kelime önce bir kez tanıtılır, birkaç kart sonra hatırlanması istenir.
- **Kelime ölçümü (30 Ara'da güçlendiriliyor)**: yapılanlar:
  - *Yazarak hatırlama* (yapıldı): en az iki kez görülmüş, düzenli tekrardaki kartlarda ikide bir Türkçe anlam ve boşluklu örnek cümle gösterilir, İngilizcesi yazılır. Doğru/yanlış kararını site verir: yanlış ya da "Bilmiyorum" → yalnız Tekrar; 1 harf hata (10+ harfte 2) ya da ilk harf ipucu → en çok Zor; doğru → İyi önerilir, Kolay seçilebilir. Eş anlamlı yazılırsa bir deneme hakkı daha (ilk harf açılır). İngiliz/Amerikan yazımı (analyse/analyze) ikisi de doğru; bağlaç ve edat kalıpları yazdırılmaz. İlk karşılaşmada yazdırma yok. Günün sonucu Testler'de "Yazarak hatırlama (kart tekrarı)" olarak görünür. Ayarlardan kapatılabilir.
  - *Dinle-yaz* (yapıldı): Testler'de; kelime kendiliğinden söylenir ("Yeniden dinle", "Yavaş dinle"), yalnız türü yazılı, kullanıcı duyduğunu yazar. Yazım ölçüldüğü için küçük yazım hatası da yanlış sayılır. Tarayıcıda SpeechSynthesis yoksa bu tür hiç görünmez.
  - *Resimden kelime* (yapıldı): Testler'de; sık kelime çizimi (denemenin PILOT/KONTROL grupları hariç) + tür + harf sayısı, İngilizcesi yazılır. 1 harf yazım hatası doğru sayılır ve gösterilir.
  - İki türde de: eş anlamlı yazılırsa bir deneme hakkı daha (ilk harf açılır); "İlk harfi göster" ile bulunan doğru sayılmaz; "Bilmiyorum" yanlış. Kartlara (FSRS) not gitmez, yalnız test kaydı (`dinle`, `resim`); karışık teste girmez.
  - *Sesli telaffuz* (yapıldı): Testler'de; kelime ve anlamı görünür, kendiliğinden söylenir, kullanıcı "Söyle"ye basıp söyler. Tarayıcının konuşma tanıması (SpeechRecognition, en-GB, 5 seçenek) kelimeyi duyarsa doğru; üç denemede anlaşılmazsa yanlış. "Geç" denen soru puana girmez; mikrofon izni yoksa açık mesaj. Tanıma yoksa (ör. Firefox) bu tür hiç görünmez. Kayıt `soyle`.
  - *Habersiz yoklama* (yapıldı): Bugün'de ayrı adım; 2–7 gün önce ilk kez görülen, o gün tekrarı olmayan en çok 5 kelime (en az 3 varsa), Türkçe anlamı görüp İngilizcesi yazılır, resim yok. Seçim gün içinde sabit. Kayıt `yoklama`; kartlara not gitmez, yanlışlar "bugün tekrar et" ile eklenebilir.
  - *Kaç kelime biliyorum?* (yapıldı): Testler'de; 30 gerçek + 6 uydurma kelimeye Biliyorum/Bilmiyorum, sonra "biliyorum" denenlerden 6'sının anlamı sorulur. Tahmin = N × (h − f)/(1 − f) × anlam oranı. Kayıt `dagarcik`, yüzde olarak (n = 100).
  - *İlerleme'de ölçülen bilgi* (30 Ara 19:00): son 30 günde sitenin karar verdiği ölçümler (yazarak hatırlama, habersiz yoklama, dinle-yaz, resimden kelime, sesli telaffuz) kendi puanınla hatırlama oranının yanında gösterilir; son dağarcık tahmini kelime sayısıyla yazılır.
  - Kart tekrarındaki yazma kaydı ve yoklama/dağarcık kayıtları Bugün'deki "Kelime testi" adımını artık tamamlamıyor.
- **Testler** (cevap sonrası açıklamalı): 5 seçenekli boşluk doldurma, İngilizce→Türkçe, Türkçe→İngilizce, eş anlamlı, bağlaç işlevi, edat, karıştırılanlar, karışık; yazarak cevaplı Dinle-yaz ve Resimden kelime; Sesli telaffuz; kelime dağarcığı tahmini.
- **Telefon arayüzü** (30 Ara): 700 px altında üst düğmeler, ses, ince düğmeler, alt sekmeler ve çipler en az 40 px; pencere kapatma 44 px; yazı kutuları 16 px (iOS odakta yakınlaşmaz). 560 px altında test türleri iki sütun, yalnız seçili türün açıklaması görünür, böylece "Testi başlat" ekranın üstüne yakın kalır. Hiç kelime çalışmamış kullanıcı Sorular'da "Bütün listeden başlat" ile tek dokunuşla başlar. Telaffuz kontrolü çok kelimeli ifadeleri (carry out, give rise to) cümle içinde de tanır.
- **Sık kelimelerin resimleri**: soru bankalarında (a1, d1, d2, g1) en çok geçen ve resme uygun 223 kelimenin kart arkasında kodla çizilmiş resim (`site/resimler/kelime/`, `araclar/kelime_resim_ciz.py`). Kartlar sekmesinde "Resimli" süzgeci; ayarlardan kapatılabilir. Resim denemesinin 20 resimsiz kelimesi bilerek resimsiz bırakıldı.
- **Hafıza eklemeleri**: yeni kelimenin ilk tekrarı ertesi gün (arada uyku); kök veya Türkçe benzeri olan kelimelerde önce tahmin; yanlış dost uyarısı (ör. fragment ≠ fragman); 4 kez unutulan kelimeye kendi hafıza notu; oturmuş kelimelerde (kararlılık 21 gün ve üstü) arada bir kendi cümleni yazma.
- **Temel dersler**: İngilizceyi sıfırdan anlatan 33 kısa Türkçe ders (cümle yapısı, olmak fiili, zamanlar, edilgen, bağlaçlar, 8 resimli bağlaç dersi, ilgi cümleleri, uzun cümle çözme, 4 çeviri dersi, 3 boşluklu metin dersi, paragraf tamamlama ve anlamı bozan cümle dersleri, sınav taktikleri); her ders kısa sorularla biter. Çeviri, boşluklu metin ve paragraf derslerinin sonunda o bölümden 5 soruluk alıştırma düğmesi var (`& bölüm | sayı | yazı` satırı).
- **Günlük alıştırma bankası** (`veri/deneme/g1`, `"serbest": true`): denemelerden ayrı, günlük alıştırmayı besleyen sorular; numaralar 101'den başlar, bölüm `b` alanından okunur. Şu an 8 İngilizce-Türkçe ve 8 Türkçe-İngilizce çeviri sorusu 4 boşluklu metin (20 soru), 6 paragraf tamamlama ve 6 anlamı bozan cümle sorusu.
- **Hikâyeler**: A1’den B2’ye korku-gerilim ağırlıklı, bölümlü 10 özgün hikâye; resimli; her bölümün ortasında ve sonunda 3’er İngilizce soru (cevaplamadan devam edilmez), hikâye bitince 3 soru daha; tam ekran okuma. Sorular `veri/hikaye_sorular.txt`, resimler `araclar/resim_ciz.py`.
- **Kelime bavulu**: okurken dokunulan kelime cümlesiyle bavula atılır; uygulama aralıklarla sorar.
- **Haberler**: tarihli ve kaynaklı kısa bilim/yapay zekâ haberleri (`veri/haberler.txt`, elle eklenir) ve her gün güncellenen sade İngilizce sitelere bağlantılar.
- **Okuma parçaları**: üç seviyede 20 özgün parça (65-200 kelime). Kelimeye dokununca Türkçe anlamı, açılan kutudan cümlenin çevirisine de bakılır; sesli okuma ve sonunda anlama soruları vardır.
- **Bugün ekranı ve çalışma planı**: Bugün ekranında sınava kalan gün, başvuru tarihleri ve "Bugünün adımları" (tekrar, temel ders, yeni kelime, kısa test, okuma parçası, günün bölüm alıştırması) ilerleme çubuğuyla gösterilir. Plan sekmesi 27 Aralık'tan 28 Şubat 2027'ye kadar her günü listeler: Temel dönem, 24 Ocak Deneme 1, Pekiştirme, son iki hafta yalnız tekrar ve 21 Şubat Deneme 2. Geçmiş günler çalışıldı ya da çalışılmadı olarak işaretlenir.
- **Deneme sınavları**: gerçek YÖKDİL Fen sırasıyla iki özgün tam deneme (80 soru, 180 dakika sayaç, soru haritası, sonuçta puan = doğru × 1,25, bölüm bölüm döküm ve her sorunun Türkçe açıklaması). Süren deneme sayfa yenilense de kaldığı yerden sürer; süre gerçek saate göre işler.
- **Bölüm alıştırması**: ayrı 80 soruluk alıştırma bankasından tek bölüm (kelime, edat, dilbilgisi, boşluk doldurma metni, cümle tamamlama, iki yönlü çeviri, paragraf tamamlama, anlamı bozan cümle, okuma) ve yanlış yapılan soruların tekrarı. Çözülmemiş denemelerin soruları alıştırmaya karışmaz.
- **Çıkmış sorular**: yalnız ÖSYM'nin soru kitapçığı sayfalarına bağlantı. Sitedeki bütün sorular ve metinler bu proje için yazıldı; ÖSYM sorusu kopyalanmadı.
- **Resim denemesi**: 20 kelimenin kart arkasında açıklayıcı çizim var, onlara denk 20 kelimede yok. İki grup aynı günlerde öğretilir; İlerleme sekmesi ilk tekrardaki hatırlama oranlarını karşılaştırır. Her grupta 15 ilk tekrar birikmeden yorum yapılmaz; 10 puandan küçük fark "belirgin değil" sayılır.

## Güvenlik ve sağlamlık

- Veriden ya da kullanıcıdan gelen hiçbir metin `innerHTML` ile basılmaz; bütün arayüz `createElement` ve `textContent` ile kurulur. İçerik Güvenlik Politikası (CSP) yalnız sitenin kendi dosyalarına izin verir.
- Yedek kodu (`YFK1-<sağlama>-<base64>`) yüklenmeden önce baştan sona doğrulanır. Tek bir bozuk parça varsa hiçbir şey yazılmaz ve "Geçersiz yedek kodu." denir.
- Açılışta kayıt bozuksa site çökmez: bozuk parçalar atlanır, kayıt tamamen okunamıyorsa ham hâli `yfk-v1-bozuk-<zaman>` anahtarında saklanır.
- Çevrimdışı çalışma (service worker) yalnız `yfk-` ile başlayan kendi önbelleklerine dokunur.

## Klasörler

- `site/`: yayınlanacak site (index.html, app.js, fsrs.js, style.css, sw.js, data/, resimler/).
- `veri/`: düzenlenebilir kelime listeleri (`*.txt`) ve `kokler.txt`.
- `araclar/kontrol.py`: listeleri denetleyip `site/data/*.json` üretir.
- `veri/deneme/<id>/`: deneme ve alıştırma soruları (parça parça JSON). `araclar/deneme_kontrol.py --yaz` denetleyip `site/data/denemeler/` altına yazar (bölüm aralıkları, 5 farklı seçenek, şık dağılımı, boşluk ve metin kontrolleri).
- `veri/dersler.txt`, `veri/okuma.txt`, `veri/sozluk.txt`: dersler, okuma parçaları ve dokununca çıkan anlamlar. `araclar/okuma_uret.py --yaz` denetleyip `site/data/` altına yazar; anlamı olmayan bir kelime kalırsa hata verir.
- `testler/`: FSRS doğrulaması ve sitenin uçtan uca denemesi.

## Kelime listesini düzenleme

Her satır `|` ile ayrılmış alanlardan oluşur (ayrıntı `veri/README.md`):
`kelime|tür|Türkçe anlam|eş anlamlılar (;)|örnek|çeviri|aile (;)|kök notu|kalıp|karıştırılan (;)|Türkçe benzeri`

Son alan isteğe bağlıdır. Başına `!` konursa yanlış dost olarak işaretlenir (ör. `!fragman: Türkçede film tanıtımı; burada parça`).
Kimlikler kelimeden üretilir (`enhance_v`), satır sırası değişse de ilerleme kaybolmaz.

```
python3 -I araclar/kontrol.py --yaz site/data/kelimeler.json   # kokler.json da aynı klasöre yazılır
```

Liste değişince `site/sw.js` içindeki `SURUM` değerini de değiştirin ki telefonlar yeni dosyaları alsın.

## Testleri çalıştırma

```
npm install ts-fsrs@5.4.2 jsdom@24   # ayrı bir klasöre
node testler/fsrs.test.js <ts-fsrs klasörü>/dist/index.cjs
node testler/site.test.js <jsdom klasörü>
```

Site denemesi 171 kontrol yapar: temiz açılış, yeni kelime ve tekrar oturumları, unutma ve zor kelime, geri alma, bozuk kayıt, zararlı ve bozuk yedek kodu, iki cihazın birleşmesi, bütün test türlerinde her kelime için üretilen soruların taranması (5 farklı seçenek, tek doğru), ayarlar, silme, resim denemesi, sınav takvimi, depolamanın kapalı olduğu durum, gün gün plan ve Bugünün adımları, bölüm alıştırması, tam deneme (cevaplama, klavye, soru haritası, sayfa yenilenince devam, süre dolunca kendiliğinden bitme, sonuç ve puan, yedeğe dahil olma), bozuk deneme kaydı ve soru metnindeki HTML'in metin olarak kalması; ayrıca ders ve okuma ekranları (bitirme, kayıt, yedek).

```
python3 -I araclar/deneme_kontrol.py          # deneme verisini denetler
python3 -I araclar/okuma_uret.py              # ders ve okuma verisini denetler
```

## Kaynaklar ve lisans

- Aralık hesabı: [FSRS](https://github.com/open-spaced-repetition/ts-fsrs) algoritmasının JavaScript'e aktarımı (MIT lisansı, `site/LISANS-FSRS.txt`).
- Sınav tarihleri ÖSYM 2027 sınav takvimine göredir (YÖKDİL/1: 28 Şubat 2027). Başvurudan önce ÖSYM'nin sitesinden kontrol edin.
- Kelime listesi, örnek cümleler ve çizimler bu proje için hazırlandı.

## Yayın

GitHub Pages kapalı. `main` dalına gönderilen `site/` klasörünü yayın sunucusu kendiliğinden çeker (en geç 15 dakika).

Sitede bir dosya değiştiyse `site/sw.js` içindeki `SURUM` değerini de artırın; sunucu ve telefonlar yeni sürümü ona bakarak anlar.
