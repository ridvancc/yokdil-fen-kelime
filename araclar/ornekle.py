"""İçerikten rastgele örnek çekip elle denetim listesi üretir.

Kullanım: python3 -I araclar/ornekle.py [--n 59] [--tohum 20261227] > denetim.md

Neden 59: Örnekteki n kayıtta hiç hata bulunmazsa, tüm içerikteki hata oranı
%95 güvenle ln(0.05)/n'den küçüktür (sıfır hata kuralı, yaklaşık 3/n).
n=59 için bu sınır yaklaşık %5, n=299 için yaklaşık %1'dir. Bir hata bulunursa
oran sınırı yükselir; o zaman aynı türden kayıtlara daha geniş bakılmalıdır.

Örnek iki katmandan eşit çekilir: kelime kayıtları ve deneme soruları.
Aynı tohumla aynı örnek çıkar; böylece iki kişi aynı listeyi denetleyebilir.
"""
import json, math, pathlib, random, sys

KOK = pathlib.Path(__file__).resolve().parent.parent
DATA = KOK / 'site' / 'data'


def arg(ad, varsayilan):
    if ad in sys.argv:
        return int(sys.argv[sys.argv.index(ad) + 1])
    return varsayilan


def main():
    n = arg('--n', 59)
    tohum = arg('--tohum', 20261227)
    r = random.Random(tohum)
    kelimeler = json.loads((DATA / 'kelimeler.json').read_text(encoding='utf-8'))
    liste = json.loads((DATA / 'denemeler.json').read_text(encoding='utf-8'))
    sorular = []
    for x in liste:
        d = json.loads((DATA / 'denemeler' / (x['id'] + '.json')).read_text(encoding='utf-8'))
        for s in d['sorular']:
            sorular.append((d['id'], s, d.get('parcalar') or {}))
    nk = n // 2
    ns = n - nk
    print(f'# İçerik denetimi (tohum {tohum}, {nk} kelime + {ns} soru)\n')
    print(f'Hiç hata çıkmazsa hata oranı %95 güvenle %{100 * (1 - 0.05 ** (1 / n)):.1f} altındadır.\n')
    print('## Kelimeler\n')
    for k in r.sample(kelimeler, nk):
        print(f"- [ ] **{k['w']}** ({k['pos']}) {k['tr']}")
        print(f"  - Örnek: {k['ex']}")
        print(f"  - Çeviri: {k['extr']}")
        print(f"  - Eş anlamlı: {', '.join(k.get('syn') or [])}; yanlış şıklar: {', '.join((k.get('yanlis') or [])[:6])}")
        print('  - Kontrol: anlam doğru mu, çeviri örnekle uyuşuyor mu, eş anlamlılar aynı türden mi, yanlış şıklardan biri örneğe uyuyor mu?')
    print('\n## Deneme soruları\n')
    for did, s, parcalar in r.sample(sorular, ns):
        harf = 'ABCDE'[s['c']]
        print(f"- [ ] **{did} / {s['n']}** ({s['b']}) doğru: {harf}")
        if s.get('p') and s['p'] in parcalar:
            print(f"  - Parça: {parcalar[s['p']]['metin'][:300]}…")
        print(f"  - Kök: {s['k']}")
        for i, sec in enumerate(s['s']):
            print(f"  - {'ABCDE'[i]}) {sec}")
        print('  - Kontrol: tek doğru mu, anahtar doğru mu, açıklama doğru mu, şıklardan biri dilbilgisinden ya da uzunluktan ele veriyor mu?')


if __name__ == '__main__':
    main()
