# YÖKDİL Fen kelime öğretme yöntemi (özet)

Ayrıntılı sürüm: Claude Doc "YÖKDİL Fen kelime öğretme yöntemi ve site planı" (27 Ara 2026).

## Sınav
- 80 soru, 180 dk, 5 seçenek, yanlış doğruyu götürmez. 2027 YÖKDİL/1: 28 Şub 2027; başvuru 12–20 Oca, geç 28 Oca.
- Fen kitapçığı sırası: 1–6 kelime boşluğu, 7–12 edat, 13–20 bağlaç/dil bilgisi, 21–30 iki cloze, 31–41 cümle tamamlama, 42–53 çeviri, 54–65 paragraf tamamlama/anlam bütünlüğü, 66–80 okuma.

## Yöntem
1. Hatırlama pratiği (Karpicke ve Roediger 2008): kart önce cevap düşünülerek çalışılır.
2. Oturum içinde en az bir doğru hatırlama (Nakata 2017), sonra FSRS ile aralıklı tekrar, hedef hatırlama 0,90.
3. Anlamca yakın kelimeler aynı yeni gruba konmaz (Nakata ve Suzuki 2019); eş anlamlı çalışması kelime olgunlaşınca.
4. Sınav biçimli test: aynı türden 5 seçenekli boşluk, bağlaç işlevi, edat kalıbı, eş anlamlı, karıştırılan çiftler.
5. Öncelik: akademik fiil/sıfat/zarf/isim, bağlaç, edat kalıbı, phrasal verb, fen terimi (Coxhead ve Hirsh 2007).
6. Kök ve ek: yalnız şeffaf ekler (Bauer ve Nation 1993).
7. Günde 15–20 yeni kelime; son iki hafta yalnız tekrar ve test.

## Veri
- veri/*.txt: satır başına 10 alan (README.md). araclar/kontrol.py denetler, `--yaz veri/kelimeler.json` üretir.
- 27 Ara: 673 kelime, bağımsız denetim düzeltmeleri işlendi (kayan alanlar, yanlış eş anlamlılar, bilgi hataları).

## Resimle anlatma (27 Ara ek araştırma)
- Türkçe anlam + resim, yalnız Türkçe anlamdan iyi (hemen testte g=0,33; gecikmeli testte fark belirsiz) — Zhang, Sala, Gobet, Educational Research Review 47.
- Soyut kelimede resim faydası yalnız hemen testte (Farley, Pahom, Ramonda 2014, Hispania 97(4)).
- Riskler: biçimden dikkat dağıtma (Boers 2008/2009), aşırı özelleştirme (Ramonda 2022), yanlış güven (Carpenter ve Geller 2020).
- Karar: kodla çizilmiş SVG, kartın arka yüzünde, cevap denendikten sonra; testler resimsiz. 2. gün 20 kelimelik deneme ve resimsiz 20 kelimeyle karşılaştırma.
- Deneme kelimeleri: expand, shrink, accumulate, fluctuate, decline, absorb, emit, penetrate, dissolve, evaporate, erosion, photosynthesis, catalyst, wavelength, velocity, insulate, orbit, however, therefore, whereas.
- resimler/: 3 örnek SVG (expand, fluctuate, however), her biri 0,5–1,2 KB.
- 29 Ara: sık kelimelere 43 resim daha (resimler/kelime/). Seçim: kelimenin (ve ailesinin) 4 soru bankasındaki 384 soru/parçadan kaçında geçtiği; bağlaç, edat ve deyimsel fiil dışarıda (bağlaçların resimli dersi var), soyut kelimeler dışarıda. Denemenin resimsiz 20 kelimesine (KONTROL) resim eklenmedi; onların eş anlamlısı olan degrade/concentrate/deplete de atlandı.

## Kalıcı hafıza teknikleri (27 Ara ek araştırma)
- Temel değişmedi: hatırlama + aralıklı tekrar (Dunlosky ve diğ. 2013: en yüksek sınıf).
- Uyku: iki oturum arasında uyku yeniden öğrenmeyi yarıya indirdi, 6 ayda daha iyi (Mazza ve diğ. 2016) → yeni kelime akşam, ilk tekrar ertesi sabah.
- Kendin üretme: d=0,40, >1 gün aralıkta d=0,64 (Bertsch ve diğ. 2007) → yalnız olgun kelimede "kendi cümleni yaz". İlk karşılaşmada cümle yazma zararlı (Barcroft 2004; Kida ve Barcroft 2018).
- Önce tahmin: yalnız ipucu ilişkiliyse işe yarıyor (Grimaldi ve Karpicke 2012) → kökü ya da Türkçe karşılığı belli kelimede.
- Anahtar kelime: hemen iyi, 2 gün sonra kötü, tekrarla düzeliyor (Wang ve Thomas 1995) → yalnız sık unutulan (4 kez) kelimeye kişisel not.
- Hafıza sarayı: sıralı liste için, kanıt kalitesi düşük → kullanılmıyor.
- Kök/ek: türetim bilgisi–kelime bilgisi r=0,50 (Lee ve diğ. 2023) → aile kartın arkasında, kök bölümü.
- Karışık tekrar: yabancı dil kelimesinde fayda gösterilmedi → ayrı özellik yok.
- Türkçe ortak kelime (katalizör, erozyon, izole) köprü; yalancı eşler (actual/aktüel) işaretli — çıkarım, kaynak okunmadı.
- 2. gün eklemeleri: akşam/sabah düzeni, önce tahmin, olgun kelimede cümle yazma, sık unutulan işareti + not, `tk` (Türkçe ortak kelime) ve yalancı eş alanı.
