# Boşluklu metin (cloze) derslerinin resimlerini çizer: site/resimler/cloze/*.svg
# Çalıştırma:  python3 -I araclar/cloze_resim_ciz.py
# Bütün çizimler bu projede kodla yapıldı; dış kaynaktan resim yok.
import pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ceviri_resim_ciz import (yazi, kutu, ok, isaretler, MAVI, KOYU_MAVI, ACIK_MAVI, KIRMIZI, KOYU_KIRMIZI,
                              ACIK_KIRMIZI, YESIL, KOYU_YESIL, ACIK_YESIL, SARI, ACIK_SARI, GRI)

HEDEF = pathlib.Path(__file__).resolve().parent.parent / 'site' / 'resimler' / 'cloze'


def turler():
    # Ortada boşluklu bir cümle, çevresinde şıkların söylediği 4 boşluk türü.
    s = isaretler(('g', GRI)) + yazi(180, 18, 'Önce şıklara bak: boşluk hangi türden?', 13.5, GRI, kalin=True)
    s += ('<rect x="70" y="30" width="220" height="30" rx="7" fill="#f1f5f9" stroke="#334155" stroke-width="2"/>'
          + yazi(180, 50, '... produced (21) ---- light ...', 12.5, GRI))
    kartlar = [(10, 78, 'Bağlaç: although, so', 'iki fikrin ilişkisi', ACIK_MAVI, MAVI, KOYU_MAVI),
               (186, 78, 'Edat: through, of', 'yanındaki kalıp', ACIK_YESIL, YESIL, KOYU_YESIL),
               (10, 128, 'Biçim: grow, grown', 'zaman ipucu, -ing', ACIK_KIRMIZI, KIRMIZI, KOYU_KIRMIZI),
               (186, 128, 'Kelime: reduce, emit', 'anlam ve kalıp', ACIK_SARI, SARI, SARI)]
    for x, y, ust, alt, dolgu, cizgi, renk in kartlar:
        s += (f'<rect x="{x}" y="{y}" width="164" height="42" rx="7" fill="{dolgu}" stroke="{cizgi}" stroke-width="2"/>'
              + yazi(x + 82, y + 17, ust, 12, renk, kalin=True) + yazi(x + 82, y + 34, alt, 11.5, renk))
    s += ok(150, 61, 100, 76, GRI, 'g', 2) + ok(210, 61, 260, 76, GRI, 'g', 2)
    return s


def adimlar():
    satirlar = [('1', 'İlk cümleyi oku: konu ne?', ACIK_MAVI, MAVI, KOYU_MAVI),
                ('2', 'Şıklara bak: boşluğun türü ne?', ACIK_SARI, SARI, SARI),
                ('3', 'Boşluğun solunu ve sağını oku', ACIK_KIRMIZI, KIRMIZI, KOYU_KIRMIZI),
                ('4', 'Şıkkı yerine koy, cümleyi oku', ACIK_YESIL, YESIL, KOYU_YESIL)]
    s = isaretler(('g', GRI)) + yazi(180, 18, 'Boşluklu metin: 4 adım', 13.5, GRI, kalin=True)
    for i, (no, metin, dolgu, cizgi, renk) in enumerate(satirlar):
        y = 28 + i * 37
        s += (f'<circle cx="30" cy="{y + 14}" r="12" fill="{cizgi}"/>' + yazi(30, y + 19, no, 13, '#fff', kalin=True)
              + kutu(50, y, 296, 28, dolgu, cizgi, metin, renk))
        if i < 3:
            s += ok(30, y + 27, 30, y + 37, GRI, 'g', 2)
    return s


CIZIMLER = {
    'turler': (turler, 'Boşluklu metinde 4 boşluk türü: bağlaç, edat, fiil biçimi, kelime; türü şıklar söyler'),
    'adimlar': (adimlar, 'Boşluklu metin dört adım: konu, şıkların türü, boşluğun solu ve sağı, yerine koyup okuma'),
}

if __name__ == '__main__':
    HEDEF.mkdir(parents=True, exist_ok=True)
    for ad, (f, aciklama) in CIZIMLER.items():
        (HEDEF / f'{ad}.svg').write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 180" width="360" height="180" role="img" aria-label="{aciklama}">'
            f'<title>{aciklama}</title><rect width="360" height="180" fill="#fff"/>' + f() + '</svg>\n', encoding='utf-8')
        print('yazıldı:', ad)
