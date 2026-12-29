# Çeviri derslerinin resimlerini çizer: site/resimler/ceviri/*.svg
# Çalıştırma:  python3 -I araclar/ceviri_resim_ciz.py
# Bütün çizimler bu projede kodla yapıldı; dış kaynaktan resim yok.
import pathlib

HEDEF = pathlib.Path(__file__).resolve().parent.parent / 'site' / 'resimler' / 'ceviri'
MAVI, KOYU_MAVI, ACIK_MAVI = '#1D4ED8', '#1e3a8a', '#dbeafe'
KIRMIZI, KOYU_KIRMIZI, ACIK_KIRMIZI = '#b91c1c', '#7f1d1d', '#fee2e2'
YESIL, KOYU_YESIL, ACIK_YESIL = '#15803d', '#14532d', '#dcfce7'
SARI, ACIK_SARI, GRI = '#b45309', '#fef3c7', '#334155'


def yazi(x, y, t, boy=13, renk=GRI, hiza='middle', kalin=False):
    t = t.replace('&', '&amp;').replace('<', '&lt;')
    return (f'<text x="{x}" y="{y}" font-size="{boy}" text-anchor="{hiza}" fill="{renk}" '
            f'font-family="sans-serif"{" font-weight=\"bold\"" if kalin else ""}>{t}</text>')


def kutu(x, y, w, h, dolgu, cizgi, metin, metin_renk, boy=12.5):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{dolgu}" stroke="{cizgi}" stroke-width="2"/>'
            + yazi(x + w / 2, y + h / 2 + 4.5, metin, boy, metin_renk))


def ok(x1, y1, x2, y2, renk, kimlik, kalinlik=2.5):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{renk}" stroke-width="{kalinlik}" marker-end="url(#{kimlik})"/>'


def isaretler(*renkler):
    return '<defs>' + ''.join(
        f'<marker id="{k}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M0 0L10 5L0 10z" fill="{r}"/></marker>' for k, r in renkler) + '</defs>'


def sira():
    # Üstte İngilizce sıra (özne, YÜKLEM, nesne), altta Türkçe sıra (özne, nesne, YÜKLEM); yüklem sona kayar.
    return (isaretler(('k', KIRMIZI))
            + yazi(180, 20, 'Yüklem İngilizcede ortada, Türkçede sonda', 13.5, GRI, kalin=True)
            + yazi(14, 52, 'EN', 12, GRI, 'start', True)
            + kutu(40, 34, 90, 28, ACIK_MAVI, MAVI, 'Bacteria', KOYU_MAVI)
            + kutu(136, 34, 104, 28, ACIK_KIRMIZI, KIRMIZI, 'produced', KOYU_KIRMIZI)
            + kutu(246, 34, 100, 28, ACIK_YESIL, YESIL, 'the gas', KOYU_YESIL)
            + yazi(14, 132, 'TR', 12, GRI, 'start', True)
            + kutu(40, 114, 90, 28, ACIK_MAVI, MAVI, 'Bakteriler', KOYU_MAVI)
            + kutu(136, 114, 100, 28, ACIK_YESIL, YESIL, 'gazı', KOYU_YESIL)
            + kutu(242, 114, 104, 28, ACIK_KIRMIZI, KIRMIZI, 'üretti', KOYU_KIRMIZI)
            + ok(188, 64, 290, 110, KIRMIZI, 'k')
            + yazi(180, 166, 'Önce yüklem: produced = üretti (geçmiş zaman)', 12))


def adimlar():
    satirlar = [('1', 'Yüklemi ve zamanını bul', ACIK_KIRMIZI, KIRMIZI, KOYU_KIRMIZI),
                ('2', 'Bağlacı bul: ama mı, çünkü mü, -sa mı?', ACIK_MAVI, MAVI, KOYU_MAVI),
                ('3', 'Şıklarda yüklemi tutmayanları ele', ACIK_SARI, SARI, SARI),
                ('4', 'Kalan 2 şıkta ayrıntıya bak', ACIK_YESIL, YESIL, KOYU_YESIL)]
    s = isaretler(('g', GRI)) + yazi(180, 18, 'Çeviri sorusu: 4 adım', 13.5, GRI, kalin=True)
    for i, (no, metin, dolgu, cizgi, renk) in enumerate(satirlar):
        y = 28 + i * 37
        s += (f'<circle cx="30" cy="{y + 14}" r="12" fill="{cizgi}"/>' + yazi(30, y + 19, no, 13, '#fff', kalin=True)
              + kutu(50, y, 296, 28, dolgu, cizgi, metin, renk))
        if i < 3:
            s += ok(30, y + 27, 30, y + 37, GRI, 'g', 2)
    return s


CIZIMLER = {
    'sira': (sira, 'İngilizcede yüklem ortada, Türkçede sonda: Bacteria produced the gas, Bakteriler gazı üretti'),
    'adimlar': (adimlar, 'Çeviri sorusu dört adım: yüklem ve zaman, bağlaç, şıkları eleme, ayrıntı'),
}

if __name__ == '__main__':
    HEDEF.mkdir(parents=True, exist_ok=True)
    for ad, (f, aciklama) in CIZIMLER.items():
        (HEDEF / f'{ad}.svg').write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 180" width="360" height="180" role="img" aria-label="{aciklama}">'
            f'<title>{aciklama}</title><rect width="360" height="180" fill="#fff"/>' + f() + '</svg>\n', encoding='utf-8')
        print('yazıldı:', ad)
