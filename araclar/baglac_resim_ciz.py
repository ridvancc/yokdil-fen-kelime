# Bağlaç derslerinin resimlerini çizer: site/resimler/baglac/*.svg
# Çalıştırma:  python3 -I araclar/baglac_resim_ciz.py
# Bütün çizimler bu projede kodla yapıldı; dış kaynaktan resim yok.
import pathlib

HEDEF = pathlib.Path(__file__).resolve().parent.parent / 'site' / 'resimler' / 'baglac'
MAVI, KOYU_MAVI, ACIK_MAVI = '#1D4ED8', '#1e3a8a', '#dbeafe'
KIRMIZI, KOYU_KIRMIZI, ACIK_KIRMIZI = '#b91c1c', '#7f1d1d', '#fee2e2'
YESIL, KOYU_YESIL, ACIK_YESIL = '#15803d', '#14532d', '#dcfce7'
SARI, GRI = '#f59e0b', '#334155'


def yazi(x, y, t, boy=13, renk=GRI, hiza='middle', kalin=False):
    t = t.replace('&', '&amp;').replace('<', '&lt;')
    return (f'<text x="{x}" y="{y}" font-size="{boy}" text-anchor="{hiza}" fill="{renk}" '
            f'font-family="sans-serif"{" font-weight=\"bold\"" if kalin else ""}>{t}</text>')


def kutu(x, y, w, h, dolgu, cizgi, metin, metin_renk):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{dolgu}" stroke="{cizgi}" stroke-width="2"/>'
            + yazi(x + w / 2, y + h / 2 + 5, metin, 13, metin_renk))


def ok(x1, y1, x2, y2, renk, kimlik, kalinlik=3):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{renk}" stroke-width="{kalinlik}" marker-end="url(#{kimlik})"/>'


def isaretler(*renkler):
    return '<defs>' + ''.join(
        f'<marker id="{k}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M0 0L10 5L0 10z" fill="{r}"/></marker>' for k, r in renkler) + '</defs>'


def zitlik():
    return (isaretler(('m', MAVI), ('k', KIRMIZI))
            + yazi(180, 22, 'ZITLIK: iki fikir ters yöne gider', 14, GRI, kalin=True)
            + ok(40, 56, 320, 56, MAVI, 'm', 4) + yazi(180, 48, 'A: Hava çok soğuktu.', 13, KOYU_MAVI)
            + ok(320, 96, 40, 96, KIRMIZI, 'k', 4) + yazi(180, 116, 'B: ama bitki yaşadı.', 13, KOYU_KIRMIZI)
            + yazi(180, 140, 'although / even though / though + CÜMLE', 12)
            + yazi(180, 157, 'despite / in spite of + İSİM', 12)
            + yazi(180, 174, 'A. However, B.  ·  A, whereas / while B', 12))


def sebep():
    def tas(x, aci, renk, cizgi, harf):
        return (f'<g transform="rotate({aci} {x + 14} 120)"><rect x="{x}" y="52" width="28" height="68" rx="4" fill="{renk}" stroke="{cizgi}" stroke-width="2"/>'
                + f'<circle cx="{x + 14}" cy="72" r="4" fill="{cizgi}"/><circle cx="{x + 14}" cy="100" r="4" fill="{cizgi}"/></g>'
                + yazi(x + 14, 138, harf, 12, cizgi))
    return (isaretler(('y', YESIL))
            + yazi(180, 22, 'SEBEP → SONUÇ: biri ötekini devirir', 14, GRI, kalin=True)
            + tas(40, 28, ACIK_KIRMIZI, KIRMIZI, 'sebep') + tas(130, 14, '#fef3c7', SARI, '')
            + tas(220, 0, ACIK_YESIL, YESIL, 'sonuç')
            + ok(270, 86, 330, 86, YESIL, 'y')
            + yazi(180, 158, 'because / since / as + CÜMLE  ·  due to / owing to + İSİM', 11.5)
            + yazi(180, 175, 'sonuçtan önce: therefore / thus / consequently / so', 11.5))


def amac():
    halkalar = ''.join(f'<circle cx="290" cy="78" r="{r}" fill="{f}" stroke="{KIRMIZI}" stroke-width="2"/>'
                       for r, f in ((40, '#fff'), (27, ACIK_KIRMIZI), (13, KIRMIZI)))
    return (isaretler(('m', MAVI))
            + yazi(180, 22, 'AMAÇ: bir şeyi bir hedef için yaparız', 14, GRI, kalin=True)
            + kutu(16, 60, 110, 36, ACIK_MAVI, MAVI, 'yapılan iş', KOYU_MAVI)
            + ok(130, 78, 262, 78, MAVI, 'm', 4)
            + halkalar + yazi(290, 136, 'hedef', 12, KOYU_KIRMIZI)
            + yazi(180, 158, 'in order to / so as to + FİİL (to measure)', 12)
            + yazi(180, 175, 'so that + CÜMLE (so that we can measure)', 12))


def kosul():
    return (isaretler(('s', SARI))
            + yazi(180, 22, 'KOŞUL: şalter kapanırsa lamba yanar', 14, GRI, kalin=True)
            + f'<circle cx="40" cy="80" r="6" fill="{GRI}"/><circle cx="110" cy="80" r="6" fill="{GRI}"/>'
            + f'<line x1="40" y1="80" x2="104" y2="62" stroke="{GRI}" stroke-width="4"/>'
            + f'<path d="M110 80 H200" stroke="{GRI}" stroke-width="3" fill="none"/>'
            + yazi(75, 108, 'koşul (if ...)', 12)
            + f'<circle cx="240" cy="72" r="26" fill="#fef9c3" stroke="{SARI}" stroke-width="3"/>'
            + f'<rect x="230" y="98" width="20" height="14" fill="{GRI}"/>'
            + ''.join(f'<line x1="{240 + 34 * dx}" y1="{72 + 34 * dy}" x2="{240 + 46 * dx}" y2="{72 + 46 * dy}" stroke="{SARI}" stroke-width="3"/>'
                      for dx, dy in ((1, 0), (0.7, -0.7), (0, -1), (-0.7, -0.7)))
            + yazi(300, 120, 'sonuç', 12, '#92400e')
            + yazi(180, 145, 'if = eğer  ·  unless = -mezse (if ... not)', 12)
            + yazi(180, 161, 'provided that / as long as = -mesi şartıyla', 12)
            + yazi(180, 177, 'otherwise = aksi hâlde (ikinci cümlenin başında)', 12))


def zaman():
    c = f'<line x1="20" y1="80" x2="340" y2="80" stroke="{GRI}" stroke-width="3" marker-end="url(#g)"/>'
    c += f'<circle cx="180" cy="80" r="8" fill="{KIRMIZI}"/>' + yazi(180, 40, 'olay B', 12, KOYU_KIRMIZI)
    c += f'<rect x="30" y="92" width="150" height="10" rx="4" fill="{ACIK_MAVI}" stroke="{MAVI}"/>' + yazi(105, 118, 'until B: B olana kadar sürer', 11, KOYU_MAVI)
    c += f'<circle cx="150" cy="80" r="6" fill="{YESIL}"/>' + yazi(88, 56, 'by the time B: B olduğunda', 11, KOYU_YESIL)
    c += yazi(88, 69, 'A çoktan olmuştur', 11, KOYU_YESIL)
    c += f'<circle cx="196" cy="80" r="6" fill="{SARI}"/>' + yazi(262, 104, 'as soon as B: B olur olmaz', 11, '#92400e')
    return (isaretler(('g', GRI)) + yazi(180, 22, 'ZAMAN: olayları çizgiye diz', 14, GRI, kalin=True) + c
            + yazi(180, 145, 'when = -dığında  ·  once = -dıktan sonra, bir kez -ınca', 12)
            + yazi(180, 163, 'Hepsi + CÜMLE alır; gelecekte bile will almaz:', 12)
            + yazi(180, 179, 'as soon as it rains (it will rain değil)', 12))


def ekleme():
    blok = lambda y, m: f'<rect x="40" y="{y}" width="110" height="28" rx="5" fill="{ACIK_YESIL}" stroke="{YESIL}" stroke-width="2"/>' + yazi(95, y + 19, m, 12, KOYU_YESIL)
    return (yazi(180, 22, 'EKLEME: aynı yöne bir fikir daha', 14, GRI, kalin=True)
            + blok(108, 'fikir 1') + blok(78, '+ fikir 2') + blok(48, '+ fikir 3')
            + yazi(250, 60, 'moreover', 13, KOYU_YESIL) + yazi(250, 78, 'furthermore', 13, KOYU_YESIL)
            + yazi(250, 96, 'in addition', 13, KOYU_YESIL) + yazi(250, 114, 'besides', 13, KOYU_YESIL)
            + yazi(250, 132, '= ayrıca, üstelik', 12)
            + yazi(180, 160, 'not only A but also B = yalnız A değil, B de', 12)
            + yazi(180, 176, 'in addition to / besides + İSİM ya da -ing', 12))


def benzer():
    return (isaretler(('m', MAVI), ('k', KIRMIZI))
            + yazi(180, 20, 'BENZERLİK ve SEÇENEK', 14, GRI, kalin=True)
            + f'<circle cx="40" cy="60" r="16" fill="{ACIK_MAVI}" stroke="{MAVI}" stroke-width="2"/>'
            + yazi(75, 66, '=', 20, MAVI, kalin=True)
            + f'<circle cx="110" cy="60" r="16" fill="{ACIK_MAVI}" stroke="{MAVI}" stroke-width="2"/>'
            + yazi(75, 100, 'likewise / similarly', 11.5, KOYU_MAVI) + yazi(75, 114, '= benzer şekilde', 11.5, KOYU_MAVI)
            + f'<path d="M200 62 H232" stroke="{GRI}" stroke-width="3"/>'
            + f'<path d="M232 62 L270 40" stroke="{YESIL}" stroke-width="3" fill="none"/><path d="M232 62 L270 84" stroke="{YESIL}" stroke-width="3" fill="none"/>'
            + yazi(285, 44, 'A', 13, KOYU_YESIL, 'start') + yazi(285, 90, 'B', 13, KOYU_YESIL, 'start')
            + yazi(262, 114, 'either A or B = ya A ya B', 11.5, KOYU_YESIL)
            + yazi(262, 128, 'whether A or B = A olsun B olsun', 11.5, KOYU_YESIL)
            + f'<path d="M34 144 L48 158 M48 144 L34 158 M54 144 L68 158 M68 144 L54 158" stroke="{KIRMIZI}" stroke-width="3"/>'
            + yazi(200, 156, 'neither A nor B = ne A ne B (ikisi de değil)', 12, KOYU_KIRMIZI)
            + yazi(200, 174, 'both A and B = hem A hem B', 12))


CIZIMLER = {
    'zitlik': (zitlik, 'Zıtlık: iki fikir ters yöne giden oklarla'),
    'sebep': (sebep, 'Sebep ve sonuç: birbirini deviren domino taşları'),
    'amac': (amac, 'Amaç: bir işten hedefe giden ok'),
    'kosul': (kosul, 'Koşul: şalter kapanınca yanan lamba'),
    'zaman': (zaman, 'Zaman: olayların bir çizgi üzerindeki sırası'),
    'ekleme': (ekleme, 'Ekleme: üst üste konan fikir blokları'),
    'benzer': (benzer, 'Benzerlik ve seçenek: eşit iki daire ve ikiye ayrılan yol'),
}

if __name__ == '__main__':
    HEDEF.mkdir(parents=True, exist_ok=True)
    for ad, (f, aciklama) in CIZIMLER.items():
        (HEDEF / f'{ad}.svg').write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 180" width="360" height="180" role="img" aria-label="{aciklama}">'
            f'<title>{aciklama}</title><rect width="360" height="180" fill="#fff"/>' + f() + '</svg>\n', encoding='utf-8')
        print('yazıldı:', ad)
