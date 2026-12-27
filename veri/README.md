# Kelime veri biçimi

Her `.txt` dosyası bir kategoridir. `#` ile başlayan satır yorumdur. `@oncelik N` satırı, altındaki kelimelerin önceliğini (1 en yüksek) belirler.

Alanlar `|` ile ayrılır:

`kelime | tür | Türkçe anlam | eş anlamlılar (;) | örnek cümle | örnek cümlenin çevirisi | kelime ailesi (;) | kök/ek notu | kalıp/edat | karıştırılan | Türkçe benzeri (isteğe bağlı)`

Son alan kelimenin Türkçede benzeri varsa yazılır (ör. `analiz`). `!` ile başlarsa yanlış dosttur ve kartta uyarı olarak çıkar (ör. `!fragman: Türkçede film tanıtımı; burada parça`).

Tür kodları: v fiil, adj sıfat, adv zarf, n isim, conj bağlaç/geçiş, prep edat kalıbı, phr deyimsel fiil, term bilim terimi.

Örnek cümlelerin tamamı bu proje için yazılmıştır; sınav kitapçıklarından alınmamıştır.

Kategori olmayan tek dosya `celdirici.txt`: boşluk doldurma ve karıştırılanlar testlerinde her örnek cümleye hangi kelimelerin yanlış şık olabileceğini tutar. Yeni örnek cümle eklerken ya da değiştirirken oradaki satırı da güncelle; cümleye uyan bir kelime yazılırsa soruda iki doğru cevap çıkar.
