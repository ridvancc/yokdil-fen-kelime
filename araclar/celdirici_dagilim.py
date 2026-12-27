"""Aynı yanlış şıkkın çok fazla kelimede tekrar edip etmediğini gösterir.

Kullanım: python3 -I araclar/celdirici_dagilim.py [--sinir 0.25] [--siki]

Bir yanlış şık aynı türden kelimelerin çoğunun listesinde varsa öğrenci onu
tanır ve "bu hiç doğru çıkmıyor" diye eler. Betik her tür (fiil, sıfat, isim...)
için her yanlış şıkkın kaç listede geçtiğini sayar ve sınırı aşanları yazar.
--siki verilirse sınırı aşan şık varken çıkış kodu 1 olur.
"""
import json, pathlib, sys, collections

KOK = pathlib.Path(__file__).resolve().parent.parent


def main():
    sinir = float(sys.argv[sys.argv.index('--sinir') + 1]) if '--sinir' in sys.argv else 0.25
    K = json.loads((KOK / 'site' / 'data' / 'kelimeler.json').read_text(encoding='utf-8'))
    tur = collections.defaultdict(list)
    for k in K:
        if k.get('yanlis'):
            tur[k['pos']].append(k)
    asan = 0
    for p, liste in sorted(tur.items()):
        say = collections.Counter(y for k in liste for y in set(k['yanlis']))
        cok = [(y, n) for y, n in say.most_common() if n / len(liste) > sinir]
        print(f'{p}: {len(liste)} kelime, {len(say)} farklı yanlış şık')
        for y, n in cok:
            print(f'  {y}: {n} listede (%{100 * n / len(liste):.0f})')
        asan += len(cok)
    print(f'Sınırı (%{100 * sinir:.0f}) aşan şık: {asan}')
    return 1 if asan and '--siki' in sys.argv else 0


if __name__ == '__main__':
    sys.exit(main())
