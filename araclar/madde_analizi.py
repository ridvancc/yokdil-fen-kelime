"""Gönüllü yedek kodlarından deneme sorularının madde analizini çıkarır.

Kullanım: python3 -I araclar/madde_analizi.py kod1.txt kod2.txt ... > analiz.md

Her dosyada bir yedek kodu (YFK1-...) olur. Kodlar sitenin Yedek penceresinden
kopyalanır. Betik koddan yalnız deneme cevaplarını (exams) okur; kartlara ve
notlara bakmaz, hiçbir şey yazmaz ve ağa çıkmaz. Kodu paylaşan kişiden önce izin
alın: kod o kişinin bütün çalışma geçmişini taşır.

Her kişi ve her deneme için ilk çözüm sayılır (ikinci çözüm ezberden etkilenir).
Her soru için:
  p   : doğru oranı (zorluk). 5 şıkta en ayırt edici bölge yaklaşık 0.5-0.8.
  r   : düzeltilmiş nokta çift serili korelasyon (soru ile o soru dışındaki puan).
        0.30 üstü iyi, 0.10-0.30 orta, 0.10 altı zayıf; eksi değer anahtar
        hatası ya da yanıltıcı soru demektir.
  şık : her şıkkı seçen kişi sayısı; hiç seçilmeyen yanlış şık işe yaramıyor.
Kişi sayısı 30'un altındaysa sayılar yalnız kaba bir işarettir.
"""
import base64, json, math, re, sys, pathlib, collections

KOK = pathlib.Path(__file__).resolve().parent.parent
DATA = KOK / 'site' / 'data'


def coz(kod):
    m = re.match(r'^YFK1-([0-9a-f]{8})-([A-Za-z0-9+/]+={0,2})$', re.sub(r'\s+', '', kod))
    if not m:
        return None
    try:
        obj = json.loads(base64.b64decode(m.group(2)).decode('utf-8'))
    except Exception:
        return None
    return obj if obj.get('app') == 'yfk' else None


def pbis(x, y):
    n = len(x)
    if n < 3:
        return None
    mx, my = sum(x) / n, sum(y) / n
    sx = math.sqrt(sum((a - mx) ** 2 for a in x))
    sy = math.sqrt(sum((b - my) ** 2 for b in y))
    if sx == 0 or sy == 0:
        return None
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sx * sy)


def main():
    denemeler = {}
    for x in json.loads((DATA / 'denemeler.json').read_text(encoding='utf-8')):
        d = json.loads((DATA / 'denemeler' / (x['id'] + '.json')).read_text(encoding='utf-8'))
        if d.get('tur') == 'deneme':
            denemeler[d['id']] = d
    cevaplar = collections.defaultdict(list)  # deneme -> [80 harflik dizi]
    okunamayan = 0
    for yol in sys.argv[1:]:
        obj = coz(pathlib.Path(yol).read_text(encoding='utf-8', errors='replace'))
        if not obj:
            okunamayan += 1
            continue
        ilk = {}
        for e in sorted(obj.get('exams') or [], key=lambda e: e.get('d', '')):
            if e.get('id') in denemeler and e['id'] not in ilk and len(e.get('cv', '')) == 80:
                ilk[e['id']] = e['cv']
        for k, v in ilk.items():
            cevaplar[k].append(v)
    print('# Madde analizi\n')
    if okunamayan:
        print(f'{okunamayan} dosya okunamadı.\n')
    for did, d in denemeler.items():
        cv = cevaplar.get(did) or []
        print(f"## {d.get('ad', did)} ({len(cv)} kişi)\n")
        if len(cv) < 5:
            print('Analiz için en az 5 kişi gerekir.\n')
            continue
        if len(cv) < 30:
            print('Kişi sayısı 30\'un altında: sayılar kaba bir işarettir.\n')
        anahtar = {s['n']: 'ABCDE'[s['c']] for s in d['sorular']}
        puan = [sum(1 for i, h in enumerate(c) if h == anahtar.get(i + 1)) for c in cv]
        print('| Soru | Bölüm | p | r | A B C D E boş | Not |')
        print('|---|---|---|---|---|---|')
        for s in d['sorular']:
            i, dogru = s['n'] - 1, anahtar[s['n']]
            x = [1 if c[i] == dogru else 0 for c in cv]
            y = [p - a for p, a in zip(puan, x)]
            p = sum(x) / len(x)
            r = pbis(x, y)
            say = collections.Counter(c[i] for c in cv)
            notlar = []
            if r is not None and r < 0:
                notlar.append('eksi r: anahtarı kontrol et')
            elif r is not None and r < 0.10:
                notlar.append('ayırt etmiyor')
            if p > 0.95:
                notlar.append('çok kolay')
            if p < 0.20:
                notlar.append('çok zor')
            bos = [h for h in 'ABCDE' if h != dogru and say[h] == 0]
            if len(bos) >= 2:
                notlar.append('seçilmeyen şık: ' + ', '.join(bos))
            ust = sorted(range(len(cv)), key=lambda k: -puan[k])[:max(1, len(cv) // 3)]
            ust_say = collections.Counter(cv[k][i] for k in ust)
            for h in 'ABCDE':
                if h != dogru and ust_say[h] > ust_say[dogru]:
                    notlar.append(f'üst grup en çok {h} seçmiş')
            rs = '-' if r is None else f'{r:.2f}'
            dag = ' '.join(str(say[h]) for h in 'ABCDE') + f" {say['-']}"
            print(f"| {s['n']} ({dogru}) | {s['b']} | {p:.2f} | {rs} | {dag} | {'; '.join(notlar)} |")
        print()


if __name__ == '__main__':
    main()
