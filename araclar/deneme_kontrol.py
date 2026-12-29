"""Deneme sınavlarını denetler ve site/data/denemeler/ altına yazar.

Kullanım: python3 -I araclar/deneme_kontrol.py [--yaz] [d1 d2 ...]
Her deneme veri/deneme/<id>/ klasöründedir: meta.json ({"id","ad"}) ve bölüm
parçaları (*.json, her biri {"parcalar": {...}, "sorular": [...]}).

Soru: {"n": 1-80, "b": bölüm, "p": parça kimliği ya da null, "k": soru kökü,
       "s": [5 seçenek], "c": 0-4 doğru seçenek, "a": Türkçe açıklama,
       "w": [listeden kelime kimlikleri]}
Parça: {"tur": "cloze" | "okuma", "metin": "..."}; cloze boşlukları "(21) ----" biçimindedir.
"""
import json, sys, pathlib, re, collections

KOK = pathlib.Path(__file__).resolve().parent.parent
BOLUMLER = [('kelime', 1, 6), ('edat', 7, 12), ('dilbilgisi', 13, 20), ('cloze', 21, 30),
            ('tamamlama', 31, 41), ('ceviri_it', 42, 47), ('ceviri_ti', 48, 53),
            ('paragraf', 54, 59), ('bozan', 60, 65), ('okuma', 66, 80)]
BOLUM_NO = {}
for ad, a, b in BOLUMLER:
    for n in range(a, b + 1):
        BOLUM_NO[n] = ad
BOLUM_ADLARI = {ad for ad, _, _ in BOLUMLER}
ROMA = ['I', 'II', 'III', 'IV', 'V']
YASAK = re.compile(r'[<>]')


def denetle(klasor):
    hatalar, uyarilar = [], []
    meta = json.loads((klasor / 'meta.json').read_text(encoding='utf-8'))
    parcalar, sorular = {}, []
    for f in sorted(klasor.glob('*.json')):
        if f.name == 'meta.json':
            continue
        try:
            d = json.loads(f.read_text(encoding='utf-8'))
        except Exception as e:
            hatalar.append(f'{f.name}: JSON okunamadı: {e}')
            continue
        for pid, p in (d.get('parcalar') or {}).items():
            if pid in parcalar:
                hatalar.append(f'{f.name}: parça {pid} iki kez')
            parcalar[pid] = p
        sorular += d.get('sorular') or []
    kelimeler = {w['id'] for w in json.loads((KOK / 'site/data/kelimeler.json').read_text(encoding='utf-8'))}
    # Serbest alıştırma bankası (meta "serbest": true): soru sayısı ve sırası serbest,
    # numaralar 81-999 arası, bölüm "b" alanından okunur. Diğer bütün kalite kuralları aynıdır.
    serbest = bool(meta.get('serbest'))
    if serbest and meta.get('tur') != 'alistirma':
        hatalar.append('serbest yalnız alıştırma bankasında olur')
    gorulen = collections.Counter(s.get('n') for s in sorular)
    if serbest:
        for n, adet in gorulen.items():
            if adet != 1:
                hatalar.append(f'soru {n}: {adet} kez var (1 olmalı)')
    else:
        for n in range(1, 81):
            if gorulen[n] != 1:
                hatalar.append(f'soru {n}: {gorulen[n]} kez var (1 olmalı)')
    alt, ust = (81, 999) if serbest else (1, 80)
    for n in gorulen:
        if not isinstance(n, int) or not alt <= n <= ust:
            hatalar.append(f'geçersiz soru numarası: {n!r}')
    bolum_bul = (lambda s: s.get('b') if s.get('b') in BOLUM_ADLARI else None) if serbest else (lambda s: BOLUM_NO.get(s.get('n')))
    sorular = sorted((s for s in sorular if isinstance(s.get('n'), int)), key=lambda s: s['n'])
    kullanilan = set()
    for s in sorular:
        n = s['n']; yer = f'soru {n}'
        if s.get('b') != bolum_bul(s):
            hatalar.append(f'{yer}: bölüm {s.get("b")!r}, olması gereken {bolum_bul(s)!r}')
        sec = s.get('s')
        if not (isinstance(sec, list) and len(sec) == 5 and all(isinstance(x, str) and x.strip() for x in sec)):
            hatalar.append(f'{yer}: 5 dolu seçenek yok'); continue
        if len({x.strip().lower() for x in sec}) != 5:
            hatalar.append(f'{yer}: aynı seçenek iki kez')
        if not (isinstance(s.get('c'), int) and 0 <= s['c'] <= 4):
            hatalar.append(f'{yer}: c 0-4 olmalı')
        k, a = s.get('k', ''), s.get('a', '')
        if not isinstance(a, str) or len(a.strip()) < 40:
            hatalar.append(f'{yer}: açıklama yok ya da çok kısa')
        for alan in [k, a] + sec + [str(s.get('p') or '')]:
            if YASAK.search(alan or ''):
                hatalar.append(f'{yer}: < veya > karakteri kullanılmaz')
        for w in s.get('w') or []:
            if w not in kelimeler:
                hatalar.append(f'{yer}: listede olmayan kelime kimliği {w}')
            kullanilan.add(w)
        b = bolum_bul(s); p = s.get('p')
        if b in ('cloze', 'okuma'):
            if p not in parcalar:
                hatalar.append(f'{yer}: parça {p!r} yok'); continue
            if parcalar[p].get('tur') != b:
                hatalar.append(f'{yer}: parça {p} türü {parcalar[p].get("tur")!r}')
            if b == 'cloze' and f'({n}) ----' not in parcalar[p].get('metin', ''):
                hatalar.append(f'{yer}: parça {p} içinde "({n}) ----" yok')
            if b == 'okuma' and not k.strip():
                hatalar.append(f'{yer}: okuma sorusunun kökü boş')
        else:
            if p:
                hatalar.append(f'{yer}: bu bölümde parça olmaz')
            if b in ('kelime', 'edat', 'dilbilgisi', 'tamamlama', 'paragraf') and '----' not in k:
                hatalar.append(f'{yer}: kökte ---- boşluğu yok')
            if b == 'paragraf' and k.count('----') != 1:
                hatalar.append(f'{yer}: paragrafta tek boşluk olmalı')
            if b == 'bozan':
                if sec != ROMA:
                    hatalar.append(f'{yer}: seçenekler I, II, III, IV, V olmalı')
                if not all(f'({r})' in k for r in ROMA):
                    hatalar.append(f'{yer}: kökte (I)-(V) cümle numaraları yok')
            if b in ('ceviri_it', 'ceviri_ti') and '----' in k:
                hatalar.append(f'{yer}: çeviri sorusunda boşluk olmaz')
    for pid, p in parcalar.items():
        if p.get('tur') not in ('cloze', 'okuma') or not isinstance(p.get('metin'), str):
            hatalar.append(f'parça {pid}: tür ya da metin hatalı'); continue
        if YASAK.search(p['metin']):
            hatalar.append(f'parça {pid}: < veya > karakteri kullanılmaz')
        adet = sum(1 for s in sorular if s.get('p') == pid)
        bekle = 5 if p['tur'] == 'cloze' else 3
        if adet != bekle:
            hatalar.append(f'parça {pid}: {adet} soru, {bekle} olmalı')
        kelime_say = len(p['metin'].split())
        if p['tur'] == 'okuma' and not 150 <= kelime_say <= 330:
            uyarilar.append(f'parça {pid}: {kelime_say} kelime (okuma için 150-330 beklenir)')
    harfler = collections.Counter(s.get('c') for s in sorular)
    toplam = len(sorular)
    alt_h, ust_h = (12, 20) if not serbest else (int(toplam * 0.12), -(-toplam * 28 // 100))
    for i, h in enumerate('ABCDE'):
        if not alt_h <= harfler[i] <= ust_h:
            hatalar.append(f'cevap anahtarı dengesiz: {h} {harfler[i]} kez ({alt_h}-{ust_h} olmalı)')
    # Doğru seçenek tek başına en uzun olmamalı: aksi hâlde soru, okumadan
    # "en uzun şıkkı seç" taktiğiyle çözülür. Bozan sorularında şıklar I-V'dir.
    en_uzun = collections.Counter(); bolum_say = collections.Counter()
    for s in sorular:
        b = bolum_bul(s); sec = s.get('s')
        if b == 'bozan' or not isinstance(sec, list) or len(sec) != 5 or not isinstance(s.get('c'), int):
            continue
        bolum_say[b] += 1
        L = [len(x) for x in sec]
        if L[s['c']] == max(L) and L.count(max(L)) == 1:
            en_uzun[b] += 1
    for b, adet in en_uzun.items():
        if adet / bolum_say[b] > 0.34:
            hatalar.append(f'{b}: {adet}/{bolum_say[b]} soruda doğru şık en uzun (en çok üçte bir)')
    if sum(en_uzun.values()) > 0.2 * sum(bolum_say.values()):
        hatalar.append(f'doğru şık {sum(en_uzun.values())}/{sum(bolum_say.values())} soruda en uzun (en çok %20)')
    seri, onceki = 0, None
    for s in sorular:
        seri = seri + 1 if s.get('c') == onceki else 1
        onceki = s.get('c')
        if seri > 3:
            hatalar.append(f'soru {s["n"]}: aynı cevap harfi 4 kez üst üste')
    ozet = {'id': meta['id'], 'ad': meta['ad'], 'soru': len(sorular), 'parca': len(parcalar),
            'listeden_kelime': len(kullanilan), 'harf': ''.join(f'{h}{harfler[i]} ' for i, h in enumerate('ABCDE')).strip(),
            'en_uzun_dogru': sum(en_uzun.values())}
    return meta, parcalar, sorular, hatalar, uyarilar, ozet


def main():
    yaz = '--yaz' in sys.argv
    adlar = [a for a in sys.argv[1:] if not a.startswith('--')]
    kok = KOK / 'veri/deneme'
    klasorler = [kok / a for a in adlar] if adlar else sorted(p for p in kok.iterdir() if (p / 'meta.json').exists())
    toplam_hata, dizin = 0, []
    for k in klasorler:
        meta, parcalar, sorular, hatalar, uyarilar, ozet = denetle(k)
        print(json.dumps(ozet, ensure_ascii=False))
        for u in uyarilar: print('  uyarı:', u)
        for h in hatalar: print('  HATA:', h)
        toplam_hata += len(hatalar)
        if yaz and not hatalar:
            hedef = KOK / 'site/data/denemeler'; hedef.mkdir(parents=True, exist_ok=True)
            veri = {'id': meta['id'], 'ad': meta['ad'], 'tur': meta.get('tur', 'deneme'), 'parcalar': parcalar,
                    'sorular': [{key: s[key] for key in ('n', 'b', 'p', 'k', 's', 'c', 'a', 'w') if key in s} for s in sorular]}
            (hedef / f'{meta["id"]}.json').write_text(json.dumps(veri, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
            dizin.append({'id': meta['id'], 'ad': meta['ad'], 'tur': meta.get('tur', 'deneme')})
    if yaz and dizin and not toplam_hata:
        (KOK / 'site/data/denemeler.json').write_text(json.dumps(dizin, ensure_ascii=False), encoding='utf-8')
        print('yazıldı:', ', '.join(d['id'] for d in dizin))
    sys.exit(1 if toplam_hata else 0)


if __name__ == '__main__':
    main()
