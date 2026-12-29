# Paragraf tamamlama ve anlamı bozan cümle derslerinin resimlerini çizer: site/resimler/paragraf/*.svg
# Çalıştırma:  python3 -I araclar/paragraf_resim_ciz.py
# Bütün çizimler bu projede kodla yapıldı; dış kaynaktan resim yok.
import pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ceviri_resim_ciz import (yazi, kutu, ok, isaretler, MAVI, KOYU_MAVI, ACIK_MAVI, KIRMIZI, KOYU_KIRMIZI,
                              ACIK_KIRMIZI, YESIL, KOYU_YESIL, ACIK_YESIL, SARI, ACIK_SARI, GRI)

HEDEF = pathlib.Path(__file__).resolve().parent.parent / 'site' / 'resimler' / 'paragraf'


def zincir():
    # Üç halka: önceki cümle, boşluk, sonraki cümle; boşluk iki yana da bağlanmalı.
    s = isaretler(('g', GRI)) + yazi(180, 18, 'Boşluk iki komşusuna da bağlanır', 13.5, GRI, kalin=True)
    s += kutu(10, 40, 100, 40, ACIK_MAVI, MAVI, 'önceki cümle', KOYU_MAVI)
    s += ('<rect x="130" y="40" width="100" height="40" rx="7" fill="' + ACIK_SARI + '" stroke="' + SARI
          + '" stroke-width="2" stroke-dasharray="6 4"/>' + yazi(180, 65, '---- ?', 14, SARI, kalin=True))
    s += kutu(250, 40, 100, 40, ACIK_YESIL, YESIL, 'sonraki cümle', KOYU_YESIL)
    s += ok(110, 60, 128, 60, GRI, 'g') + ok(230, 60, 248, 60, GRI, 'g')
    s += yazi(60, 108, 'konuyu sürdürür', 12, KOYU_MAVI) + yazi(300, 108, 'This, such, however', 12, KOYU_YESIL)
    s += yazi(300, 124, 'geriye işaret eder', 12, KOYU_YESIL)
    s += yazi(180, 160, 'İki yana da uyan şık doğrudur', 12.5, GRI)
    return s


def sapma():
    # Beş kutu aynı çizgide ilerler, biri (III) yoldan çıkar.
    s = isaretler(('g', GRI)) + yazi(180, 18, 'Bir cümle konudan çıkar', 13.5, GRI, kalin=True)
    xs = [12, 82, 152, 222, 292]
    for i, x in enumerate(xs):
        if i == 2:
            s += kutu(x, 112, 56, 32, ACIK_KIRMIZI, KIRMIZI, 'III', KOYU_KIRMIZI, 14)
        else:
            s += kutu(x, 52, 56, 32, ACIK_MAVI, MAVI, ['I', 'II', '', 'IV', 'V'][i], KOYU_MAVI, 14)
    s += ok(68, 68, 80, 68, GRI, 'g') + ok(138, 68, 220, 68, GRI, 'g') + ok(278, 68, 290, 68, GRI, 'g')
    s += ok(140, 82, 160, 108, KIRMIZI, 'g')
    s += yazi(180, 44, 'aynı konu: aynı anahtar kelime', 12, KOYU_MAVI)
    s += yazi(180, 166, 'Konuya benziyor ama başka şeyden söz ediyor', 12, KOYU_KIRMIZI)
    return s


CIZIMLER = {
    'zincir': (zincir, 'Paragraf tamamlama: boşluk hem önceki hem sonraki cümleye bağlanmalı'),
    'sapma': (sapma, 'Anlamı bozan cümle: beş cümleden biri aynı çizgiden çıkıp başka konuya gider'),
}

if __name__ == '__main__':
    HEDEF.mkdir(parents=True, exist_ok=True)
    for ad, (f, aciklama) in CIZIMLER.items():
        (HEDEF / f'{ad}.svg').write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 180" width="360" height="180" role="img" aria-label="{aciklama}">'
            f'<title>{aciklama}</title><rect width="360" height="180" fill="#fff"/>' + f() + '</svg>\n', encoding='utf-8')
        print('yazıldı:', ad)
