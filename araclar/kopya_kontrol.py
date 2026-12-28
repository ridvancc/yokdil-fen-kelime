"""Farklı deneme setlerinde neredeyse aynı soruları bulur.

Kullanım: python3 -I araclar/kopya_kontrol.py [--sinir 0.6] [--siki]

Bir öğrenci önce alıştırma bankasını, sonra denemeleri çözer. Aynı cümle iki
sette varsa ikinci sette ezberden doğru yapar ve puanı yüksek çıkar. Betik soru
köklerini ve doğru şıkları birlikte karşılaştırır. "What is the passage mainly
about?" gibi kalıp kökler doğru şık farklıysa sayılmaz. --siki ile kopya
varken çıkış kodu 1 olur.
"""
import difflib, itertools, json, pathlib, re, sys

KOK = pathlib.Path(__file__).resolve().parent.parent
DATA = KOK / 'site' / 'data'


def norm(t):
    return re.sub(r'\s+', ' ', re.sub(r'[^a-zçğıöşü ]', ' ', t.lower())).strip()


def main():
    sinir = float(sys.argv[sys.argv.index('--sinir') + 1]) if '--sinir' in sys.argv else 0.6
    Q = []
    for x in json.loads((DATA / 'denemeler.json').read_text(encoding='utf-8')):
        d = json.loads((DATA / 'denemeler' / (x['id'] + '.json')).read_text(encoding='utf-8'))
        for s in d['sorular']:
            if s.get('k') and len(s['k']) >= 50:
                Q.append((d['id'], s['n'], norm(s['k']), norm(s['s'][s['c']])))
    bulunan = []
    for a, b in itertools.combinations(Q, 2):
        if a[0] == b[0]:
            continue
        rk = difflib.SequenceMatcher(None, a[2], b[2]).ratio()
        if rk < sinir:
            continue
        rc = difflib.SequenceMatcher(None, a[3], b[3]).ratio()
        if rc >= 0.6:
            bulunan.append((rk, rc, a, b))
    for rk, rc, a, b in sorted(bulunan, reverse=True):
        print(f'{a[0]}/{a[1]} ~ {b[0]}/{b[1]}  kök %{100 * rk:.0f}, doğru şık %{100 * rc:.0f}')
    print(f'Kopya şüphesi: {len(bulunan)} çift')
    return 1 if bulunan and '--siki' in sys.argv else 0


if __name__ == '__main__':
    sys.exit(main())
