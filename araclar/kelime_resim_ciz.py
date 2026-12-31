# Sık çıkan kelimelerin kart resimlerini çizer: site/resimler/kelime/*.svg
# Çalıştırma:  python3 -I araclar/kelime_resim_ciz.py
# Bütün çizimler bu projede kodla yapıldı; dış kaynaktan resim yok.
# Üslup: resim denemesindeki 20 çizimle aynı (240x120, düz renkler, altta tek satır Türkçe etiket).
# Her resim tek bir fikri gösterir; resmin içindeki yazılar birkaç kelimeyi geçmez.
# Liste site/app.js içindeki RESIMLI dizisiyle aynı olmalı (testler denetler).
import json
import math
import pathlib

HEDEF = pathlib.Path(__file__).resolve().parent.parent / 'site' / 'resimler' / 'kelime'

MAVI, ACIK_MAVI, KOYU_MAVI = '#1D4ED8', '#bfdbfe', '#1e3a8a'
KIRMIZI, ACIK_KIRMIZI = '#b91c1c', '#fecaca'
YESIL, ACIK_YESIL, KOYU_YESIL = '#15803d', '#bbf7d0', '#14532d'
SARI, ACIK_SARI = '#d97706', '#fde68a'
GRI, OK_GRI, ACIK_GRI = '#334155', '#475569', '#cbd5e1'
KAHVE = '#92400e'


def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def yazi(x, y, t, boy=10.5, renk=GRI, hiza='middle', kalin=False):
    k = ' font-weight="bold"' if kalin else ''
    return f'<text x="{x}" y="{y}" font-size="{boy}" text-anchor="{hiza}" fill="{renk}" font-family="sans-serif"{k}>{esc(t)}</text>'


def ok(x1, y1, x2, y2, renk=OK_GRI, k=3, im=None):
    # ok başı, çizginin rengini taşır (her renk için bir işaret, aşağıda ISARETLER)
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{renk}" stroke-width="{k}" marker-end="url(#o{renk[1:]})"/>'


def cizgi(x1, y1, x2, y2, renk=OK_GRI, k=2, ek=''):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{renk}" stroke-width="{k}" stroke-linecap="round"{ek}/>'


def daire(x, y, r, dolgu, cizgi_=None, k=2, ek=''):
    c = f' stroke="{cizgi_}" stroke-width="{k}"' if cizgi_ else ''
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{dolgu}"{c}{ek}/>'


def dik(x, y, w, h, dolgu, cizgi_=None, k=2, rx=0, ek=''):
    c = f' stroke="{cizgi_}" stroke-width="{k}"' if cizgi_ else ''
    r = f' rx="{rx}"' if rx else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{dolgu}"{c}{r}{ek}/>'


def yol(d, dolgu='none', cizgi_=None, k=2, ek=''):
    c = f' stroke="{cizgi_}" stroke-width="{k}" stroke-linecap="round" stroke-linejoin="round"' if cizgi_ else ''
    return f'<path d="{d}" fill="{dolgu}"{c}{ek}/>'


def eksen(x0=30, y0=92, x1=220, y1=10):
    return cizgi(x0, y0, x1, y0, OK_GRI, 2) + cizgi(x0, y0, x0, y1, OK_GRI, 2)


def bitki(x, y, renk=YESIL, solgun=False, boy=1.0):
    """(x, y) toprağa değdiği nokta."""
    b = boy
    if solgun:
        return (yol(f'M{x} {y} Q{x + 2} {y - 22 * b} {x + 14 * b} {y - 26 * b}', cizgi_=renk, k=3)
                + yol(f'M{x + 1} {y - 12 * b} Q{x - 12 * b} {y - 14 * b} {x - 16 * b} {y - 4 * b} Q{x - 6 * b} {y - 6 * b} {x + 1} {y - 12 * b}', renk)
                + yol(f'M{x + 14 * b} {y - 26 * b} Q{x + 24 * b} {y - 20 * b} {x + 22 * b} {y - 10 * b} Q{x + 14 * b} {y - 16 * b} {x + 14 * b} {y - 26 * b}', renk))
    return (cizgi(x, y, x, y - 34 * b, renk, 3)
            + yol(f'M{x} {y - 18 * b} Q{x - 18 * b} {y - 22 * b} {x - 20 * b} {y - 34 * b} Q{x - 4 * b} {y - 32 * b} {x} {y - 18 * b}', renk)
            + yol(f'M{x} {y - 26 * b} Q{x + 18 * b} {y - 30 * b} {x + 20 * b} {y - 42 * b} Q{x + 4 * b} {y - 40 * b} {x} {y - 26 * b}', renk))


def mikrop(x, y, r, dolgu=ACIK_KIRMIZI, renk=KIRMIZI):
    s = ''
    for i in range(8):
        a = i * math.pi / 4
        s += cizgi(x + r * math.cos(a), y + r * math.sin(a), x + (r + 4) * math.cos(a), y + (r + 4) * math.sin(a), renk, 1.6)
    return s + daire(x, y, r, dolgu, renk, 1.6)


# ---------------------------------------------------------------- çizimler

def produce():
    s = yazi(30, 26, 'hammadde', 9.5, OK_GRI)
    for i, (x, y) in enumerate(((20, 44), (34, 52), (24, 62), (40, 40))):
        s += daire(x, y, 5, ACIK_SARI, SARI, 1.5)
    s += ok(52, 52, 78, 52)
    s += yol('M84 78 V44 L104 32 V44 L124 32 V44 L144 32 V78 Z', ACIK_MAVI, MAVI, 2.5)
    s += dik(150, 18, 12, 60, ACIK_MAVI, MAVI, 2.5)
    s += yol('M156 14 Q150 6 160 2', cizgi_=ACIK_GRI, k=4)
    s += dik(96, 58, 14, 20, '#fff', MAVI, 2)
    s += ok(166, 64, 186, 64)
    for x, y in ((192, 56), (210, 56), (201, 40)):
        s += dik(x, y, 15, 15, ACIK_YESIL, YESIL, 2, 2)
    s += yazi(208, 88, 'ürün', 9.5, YESIL)
    return s, 'üretmek (yeni bir şey ortaya çıkarmak)'


def store():
    s = yol('M28 18 L44 18 L36 40 L50 40 L26 74 L32 48 L20 48 Z', ACIK_SARI, SARI, 2)
    s += yazi(36, 88, 'enerji', 9.5, SARI)
    s += ok(60, 48, 92, 48)
    s += dik(104, 22, 92, 52, '#fff', MAVI, 3, 6) + dik(196, 38, 8, 20, MAVI, rx=2)
    for i in range(3):
        s += dik(110 + i * 28, 28, 22, 40, ACIK_YESIL, YESIL, 2, 3)
    s += yazi(150, 90, 'sonra kullanmak için', 9.5, OK_GRI)
    return s, 'depolamak, saklamak'


def _iki_cubuk(once, sonra, renk, acik, okrenk, yukari):
    s = cizgi(30, 92, 210, 92, OK_GRI, 2)
    s += dik(54, 92 - once, 36, once, acik, renk, 2)
    s += dik(150, 92 - sonra, 36, sonra, acik, renk, 2)
    if yukari:
        s += ok(118, 76, 118, 30, okrenk, 4, 'b')
    else:
        s += ok(118, 30, 118, 76, okrenk, 4, 'b')
    s += yazi(72, 102 - 10 - once - 2 if False else 92 - once - 5, 'önce', 9.5, OK_GRI)
    s += yazi(168, 92 - sonra - 5, 'sonra', 9.5, OK_GRI)
    return s


def reduce():
    return _iki_cubuk(70, 22, KIRMIZI, ACIK_KIRMIZI, KIRMIZI, False), 'azaltmak (daha az yapmak ≠ increase)'


def increase():
    return _iki_cubuk(22, 70, YESIL, ACIK_YESIL, YESIL, True), 'artmak, artırmak (daha çok ≠ decrease)'


def atmosphere():
    s = daire(120, 54, 46, '#e0f2fe', '#7dd3fc', 2, ' opacity="0.9"')
    s += daire(120, 54, 32, ACIK_MAVI, MAVI, 2.5)
    s += yol('M100 40 Q110 30 122 38 Q130 46 120 56 Q106 60 100 40 Z', ACIK_YESIL, YESIL, 1.5)
    s += yol('M126 62 Q140 58 144 70 Q134 80 126 62 Z', ACIK_YESIL, YESIL, 1.5)
    s += cizgi(160, 24, 190, 14, OK_GRI, 1.5) + yazi(196, 14, 'gaz', 10, OK_GRI, 'start')
    s += yazi(196, 26, 'katmanı', 10, OK_GRI, 'start')
    s += yazi(50, 96, 'Dünya', 10, MAVI)
    s += cizgi(66, 92, 90, 74, OK_GRI, 1.5)
    return s, 'atmosfer (gezegeni saran gaz örtüsü)'


def resist():
    s = ''
    for y in (30, 50, 70):
        s += ok(20, y, 98, y, MAVI, 3, 'b')
    s += yazi(56, 22, 'itme', 9.5, MAVI)
    s += dik(104, 16, 30, 76, ACIK_GRI, OK_GRI, 2.5, 3)
    for y in (32, 52, 72):
        s += cizgi(104, y, 134, y, OK_GRI, 1.2)
    s += dik(92, 90, 54, 6, OK_GRI, rx=2)
    s += yol('M156 52 l8 8 l16 -18', cizgi_=YESIL, k=4)
    s += yazi(184, 82, 'yerinden', 10, YESIL)
    s += yazi(184, 94, 'oynamaz', 10, YESIL)
    return s, 'direnmek, dayanmak (karşı koymak)'


def protect():
    s = ''
    for x, y in ((40, 14), (70, 8), (100, 18), (140, 10), (172, 16), (204, 8), (56, 34), (190, 34)):
        s += yol(f'M{x} {y} l-3 8 a3 3 0 0 0 6 0 Z', ACIK_MAVI, MAVI, 1.2)
    s += yol('M66 50 Q120 6 174 50 Q160 42 147 50 Q133 42 120 50 Q107 42 93 50 Q80 42 66 50 Z', ACIK_KIRMIZI, KIRMIZI, 2.5)
    s += cizgi(120, 46, 120, 92, OK_GRI, 2.5)
    s += bitki(104, 92, YESIL, boy=0.9)
    s += cizgi(30, 92, 210, 92, KAHVE, 2)
    return s, 'korumak (zarardan uzak tutmak)'


def cell():
    s = yol('M24 54 Q24 18 66 20 Q112 22 110 54 Q108 90 64 88 Q24 86 24 54 Z', ACIK_YESIL, YESIL, 3)
    s += daire(70, 52, 13, '#a78bfa', '#6d28d9', 2)
    for x, y in ((40, 40), (46, 70), (92, 72), (96, 36)):
        s += daire(x, y, 3, YESIL)
    s += yazi(67, 104 - 6, 'canlı hücresi', 10, YESIL)
    s += cizgi(124, 12, 124, 92, ACIK_GRI, 1.5, ' stroke-dasharray="4 4"')
    s += dik(160, 30, 40, 58, ACIK_SARI, SARI, 2.5, 4) + dik(172, 24, 16, 6, SARI, rx=1)
    s += yazi(180, 52, '+', 14, KAHVE, kalin=True) + yazi(180, 80, '−', 14, KAHVE, kalin=True)
    s += yazi(180, 98, 'pil', 10, SARI)
    return s, 'hücre (canlı) · pil (elektrik)'


def convert():
    s = daire(30, 40, 14, ACIK_SARI, SARI, 2)
    for i in range(8):
        a = i * math.pi / 4
        s += cizgi(30 + 18 * math.cos(a), 40 + 18 * math.sin(a), 30 + 24 * math.cos(a), 40 + 24 * math.sin(a), SARI, 2)
    s += yazi(30, 82, 'ışık', 10, SARI)
    s += ok(60, 48, 86, 48)
    s += yol('M92 70 L108 28 L152 28 L136 70 Z', ACIK_MAVI, MAVI, 2.5)
    s += cizgi(100, 49, 144, 49, MAVI, 1.2) + cizgi(122, 28, 114, 70, MAVI, 1.2)
    s += ok(156, 48, 182, 48)
    s += yol('M200 22 L212 22 L204 42 L216 42 L196 76 L202 52 L190 52 Z', ACIK_SARI, KIRMIZI, 2)
    s += yazi(203, 92, 'elektrik', 10, KIRMIZI)
    return s, 'dönüştürmek (başka bir şeye çevirmek)'


def gradual():
    s = eksen()
    pts = ' '.join(f'{30 + 18 * i},{88 - 7 * i} {48 + 18 * i},{88 - 7 * i}' for i in range(10))
    s += f'<polyline points="{pts}" fill="none" stroke="{MAVI}" stroke-width="3" stroke-linejoin="round"/>'
    s += yazi(160, 82, 'küçük küçük adımlarla', 10, MAVI)
    return s, 'kademeli, yavaş yavaş (≠ abrupt)'


def abrupt():
    s = eksen()
    s += yol('M30 82 H128 V22 H212', cizgi_=KIRMIZI, k=3)
    s += yazi(160, 14, 'bir anda', 10.5, KIRMIZI)
    return s, 'ani, birdenbire (≠ gradual)'


def steady():
    s = eksen()
    s += yol('M30 70 Q48 50 66 70 T102 70 T138 70', cizgi_=ACIK_GRI, k=2, ek=' stroke-dasharray="3 3"')
    s += cizgi(32, 52, 212, 52, YESIL, 3.5)
    s += yazi(168, 44, 'hep aynı', 10.5, YESIL)
    s += yazi(86, 86, 'iniş çıkış yok', 9.5, OK_GRI)
    return s, 'sabit, düzenli (değişmeden sürer)'


def harmful():
    s = yol('M60 14 L88 64 L32 64 Z', ACIK_SARI, SARI, 3)
    s += cizgi(60, 32, 60, 48, KAHVE, 4) + daire(60, 56, 2.5, KAHVE)
    s += ''.join(daire(x, y, r, ACIK_GRI) for x, y, r in ((108, 42, 10), (122, 36, 13), (138, 42, 10), (124, 48, 9)))
    s += yazi(122, 18, 'zehirli gaz', 9.5, OK_GRI)
    s += ok(140, 52, 152, 66, OK_GRI, 2)
    s += bitki(168, 92, '#a16207', solgun=True, boy=1.2)
    s += cizgi(130, 92, 220, 92, KAHVE, 2)
    s += yazi(196, 54, 'soldu', 10, KIRMIZI)
    return s, 'zararlı (zarar veren)'


def detect():
    import random
    r = random.Random(7)
    s = ''
    for _ in range(46):
        x, y = r.randint(16, 224), r.randint(10, 94)
        if (x - 150) ** 2 + (y - 48) ** 2 < 900:
            continue
        s += daire(x, y, 3, ACIK_GRI)
    s += daire(150, 48, 26, '#fff', MAVI, 4) + daire(142, 54, 3, ACIK_GRI) + daire(160, 40, 3, ACIK_GRI)
    s += daire(152, 50, 5, KIRMIZI)
    s += cizgi(169, 67, 190, 88, MAVI, 7)
    return s, 'tespit etmek (arayıp bulmak)'


def expose():
    s = daire(36, 26, 14, ACIK_SARI, SARI, 2)
    for i in range(4):
        s += ok(82 + i * 22, 20, 114 + i * 22, 64, SARI, 2.2)
    s += yazi(150, 12, 'güneş ışını', 9.5, SARI)
    s += '<ellipse cx="156" cy="78" rx="46" ry="9" fill="#bfdbfe" stroke="#1D4ED8" stroke-width="2"/>' + bitki(156, 78, YESIL, boy=0.5)
    s += yazi(156, 100, 'gölgesiz, açıkta', 9.5, OK_GRI)
    return s, 'maruz bırakmak (bir etkiye açık bırakmak)'


def survive():
    s = yol('M20 92 H220', cizgi_=KAHVE, k=2)
    s += yol('M40 92 l6 -6 l4 6 M150 92 l5 -5 l6 5 M190 92 l4 -6 l5 6', cizgi_=KAHVE, k=1.5)
    s += bitki(60, 92, '#a8a29e', solgun=True) + bitki(178, 92, '#a8a29e', solgun=True)
    s += bitki(120, 92, YESIL, boy=1.25)
    s += yazi(120, 20, 'kuraklıktan sonra', 10, OK_GRI)
    s += yazi(120, 104 - 4, '', 1)
    return s, 'hayatta kalmak (zor durumu atlatmak)'


def virus():
    s = '<ellipse cx="182" cy="52" rx="46" ry="38" fill="#bbf7d0" stroke="#15803d" stroke-width="2.5"/>'
    s += yazi(182, 82, 'hücre', 10, YESIL)
    s += mikrop(70, 50, 22)
    for x, y in ((164, 40), (190, 56), (168, 62), (200, 34)):
        s += mikrop(x, y, 7)
    s += ok(98, 50, 136, 50, KIRMIZI, 2.5, 'b')
    s += yazi(70, 94, 'virüs', 10, KIRMIZI)
    return s, 'virüs (hücreye girip orada çoğalır)'


def measure():
    s = yol('M40 40 Q90 12 166 38 Q118 56 40 40 Z', ACIK_YESIL, YESIL, 2)
    s += cizgi(40, 40, 166, 38, YESIL, 1.2)
    s += dik(36, 58, 150, 22, ACIK_SARI, SARI, 2, 2)
    for i in range(16):
        x = 40 + i * 9
        s += cizgi(x, 58, x, 58 + (10 if i % 5 == 0 else 5), KAHVE, 1.4)
    for i, x in enumerate((40, 85, 130)):
        s += yazi(x, 77, str(i * 5), 8, KAHVE)
    s += cizgi(40, 46, 40, 58, KIRMIZI, 1.5, ' stroke-dasharray="2 2"') + cizgi(166, 42, 166, 58, KIRMIZI, 1.5, ' stroke-dasharray="2 2"')
    s += yazi(206, 72, '14 cm', 11, KIRMIZI, kalin=True)
    return s, 'ölçmek (ne kadar olduğunu bulmak)'


def _ampul(x, y, acik):
    renk = (ACIK_SARI, SARI) if acik else ('#e2e8f0', '#94a3b8')
    s = daire(x, y, 16, renk[0], renk[1], 2.5) + dik(x - 8, y + 14, 16, 12, ACIK_GRI, OK_GRI, 2, 2)
    if acik:
        for i in range(5):
            a = -math.pi + i * math.pi / 4
            s += cizgi(x + 21 * math.cos(a), y + 21 * math.sin(a), x + 27 * math.cos(a), y + 27 * math.sin(a), SARI, 2)
    return s


def replace():
    s = _ampul(56, 46, False)
    s += yol('M42 30 L70 62 M70 30 L42 62', cizgi_=KIRMIZI, k=3)
    s += yazi(56, 92, 'eskisi çıkar', 10, OK_GRI)
    s += yol('M160 24 Q120 0 82 22', cizgi_=OK_GRI, k=2.5, ek=f' marker-end="url(#o{OK_GRI[1:]})"')
    s += _ampul(184, 46, True)
    s += yazi(184, 92, 'yenisi girer', 10, YESIL)
    return s, 'yerini almak, değiştirmek'


def molecule():
    s = cizgi(120, 50, 82, 74, OK_GRI, 5) + cizgi(120, 50, 158, 74, OK_GRI, 5)
    s += daire(120, 48, 24, '#f87171', KIRMIZI, 2.5) + yazi(120, 53, 'O', 15, '#fff', kalin=True)
    s += daire(78, 78, 15, '#f8fafc', OK_GRI, 2.5) + yazi(78, 83, 'H', 13, GRI, kalin=True)
    s += daire(162, 78, 15, '#f8fafc', OK_GRI, 2.5) + yazi(162, 83, 'H', 13, GRI, kalin=True)
    s += yazi(204, 30, 'su: H₂O', 11, MAVI, kalin=True)
    return s, 'molekül (birbirine bağlı atomlar)'


def gene():
    s = ''
    for i in range(0, 200, 4):
        x = 20 + i
        y1 = 50 + 22 * math.sin(i / 16)
        y2 = 50 - 22 * math.sin(i / 16)
        if i % 12 == 0:
            vurgu = 96 <= i <= 144
            s += cizgi(x, y1, x, y2, KIRMIZI if vurgu else ACIK_GRI, 2.5 if vurgu else 2)
    a = ' '.join(f'{20 + i},{50 + 22 * math.sin(i / 16):.1f}' for i in range(0, 201, 4))
    b = ' '.join(f'{20 + i},{50 - 22 * math.sin(i / 16):.1f}' for i in range(0, 201, 4))
    s += f'<polyline points="{a}" fill="none" stroke="{MAVI}" stroke-width="3"/>'
    s += f'<polyline points="{b}" fill="none" stroke="#7c3aed" stroke-width="3"/>'
    s += dik(110, 20, 58, 60, 'none', KIRMIZI, 2, 6, ' stroke-dasharray="4 3"')
    s += yazi(139, 92, 'bu parça bir gen', 10, KIRMIZI)
    s += yazi(46, 92, 'DNA', 10, MAVI, kalin=True)
    return s, 'gen (DNA\'nın kalıtım bilgisi taşıyan parçası)'


def scarce():
    s = yol('M80 12 V84 Q80 92 88 92 H152 Q160 92 160 84 V12', '#fff', MAVI, 3)
    s += yol('M82 80 H158 V84 Q158 90 152 90 H88 Q82 90 82 84 Z', ACIK_MAVI)
    s += cizgi(80, 30, 92, 30, OK_GRI, 1.5) + yazi(72, 34, 'gereken', 9.5, OK_GRI, 'end')
    s += cizgi(160, 80, 172, 80, KIRMIZI, 1.5) + yazi(176, 84, 'olan', 10, KIRMIZI, 'start')
    s += yol('M200 34 l-6 12 a6 6 0 0 0 12 0 Z', ACIK_MAVI, MAVI, 1.5)
    s += yazi(200, 66, 'çok az', 10, KIRMIZI)
    return s, 'kıt, az bulunan (ihtiyaca yetmez)'


def source():
    s = yol('M10 70 L60 14 L96 50 L120 30 L170 82 Z', '#e7e5e4', '#78716c', 2)
    s += daire(70, 36, 6, ACIK_MAVI, MAVI, 2)
    s += yol('M70 42 Q76 60 100 68 Q130 76 150 90 Q170 98 228 96', cizgi_=MAVI, k=5)
    s += yol('M70 42 Q76 60 100 68 Q130 76 150 90 Q170 98 228 96', cizgi_=ACIK_MAVI, k=2)
    s += cizgi(76, 30, 112, 16, KIRMIZI, 1.5) + yazi(116, 16, 'kaynak: su buradan çıkar', 10, KIRMIZI, 'start')
    s += yazi(206, 86, 'dere', 9.5, MAVI)
    return s, 'kaynak (bir şeyin çıktığı yer)'


def sample():
    s = yol('M14 70 Q70 52 126 70 Q126 96 70 96 Q14 96 14 70 Z', ACIK_MAVI, MAVI, 2)
    s += yazi(50, 88, 'göl', 10, MAVI)
    s += daire(100, 78, 9, 'none', KIRMIZI, 2, ' stroke-dasharray="3 2"')
    s += yol('M108 70 Q130 40 164 44', cizgi_=OK_GRI, k=2.5, ek=f' marker-end="url(#o{OK_GRI[1:]})"')
    s += yol('M176 18 V78 Q176 88 186 88 Q196 88 196 78 V18', '#fff', OK_GRI, 2.5)
    s += yol('M178 60 H194 V78 Q194 86 186 86 Q178 86 178 78 Z', ACIK_MAVI)
    s += yazi(208, 100, 'küçük bir parça', 9.5, OK_GRI, 'end')
    return s, 'örnek, numune (bütünden alınan parça)'


def particle():
    import random
    r = random.Random(3)
    s = dik(18, 20, 80, 70, '#f1f5f9', OK_GRI, 2, 4)
    s += yazi(58, 104 - 6, 'toz', 10, OK_GRI)
    s += daire(56, 52, 1.6, OK_GRI)
    s += cizgi(66, 48, 130, 30, OK_GRI, 1.2, ' stroke-dasharray="3 3"') + cizgi(66, 58, 130, 80, OK_GRI, 1.2, ' stroke-dasharray="3 3"')
    s += daire(56, 52, 10, 'none', OK_GRI, 1.5)
    s += daire(176, 55, 40, '#fff', MAVI, 3)
    for _ in range(26):
        a, d = r.uniform(0, 2 * math.pi), r.uniform(0, 32)
        s += daire(176 + d * math.cos(a), 55 + d * math.sin(a), 3.2, '#78716c')
    s += yazi(176, 110 - 4, '', 1)
    return s, 'parçacık, tanecik (çok küçük parça)'


def pressure():
    s = yol('M70 20 V92 H170 V20', 'none', OK_GRI, 3)
    s += dik(73, 40, 94, 12, '#94a3b8', OK_GRI, 2)
    s += dik(114, 24, 12, 16, '#94a3b8', OK_GRI, 2)
    s += ok(120, 0, 120, 20, KIRMIZI, 3.5) + yazi(110, 12, 'kuvvet', 9.5, KIRMIZI, 'end')
    s += dik(73, 52, 94, 37, ACIK_MAVI)
    for x, y in ((90, 64), (110, 76), (130, 62), (150, 78), (100, 84), (146, 60)):
        s += daire(x, y, 3, MAVI)
    for x1, y1, x2, y2 in ((120, 70, 120, 86), (100, 70, 78, 70), (140, 70, 162, 70)):
        s += ok(x1, y1, x2, y2, MAVI, 1.8, 'c2')
    s += yazi(200, 66, 'gaz duvara', 9.5, MAVI)
    s += yazi(200, 78, 'bastırır', 9.5, MAVI)
    return s, 'basınç (bir yüzeye bastıran kuvvet)'


def remove():
    s = yol('M60 46 V90 H180 V46', ACIK_SARI, SARI, 2.5)
    s += dik(72, 58, 22, 22, ACIK_MAVI, MAVI, 2, 3) + dik(146, 58, 22, 22, ACIK_MAVI, MAVI, 2, 3)
    s += dik(109, 58, 22, 22, 'none', KIRMIZI, 1.5, 3, ' stroke-dasharray="3 3"')
    s += dik(109, 8, 22, 22, ACIK_KIRMIZI, KIRMIZI, 2, 3)
    s += ok(120, 54, 120, 36, KIRMIZI, 3, 'b')
    s += yazi(200, 22, 'dışarı', 10, KIRMIZI)
    return s, 'çıkarmak, kaldırmak (yerinden almak)'


def react():
    def kap(x, renk, cizgi_, harf):
        return (yol(f'M{x} 40 V80 Q{x} 88 {x + 8} 88 H{x + 28} Q{x + 36} 88 {x + 36} 80 V40', '#fff', OK_GRI, 2)
                + yol(f'M{x + 2} 60 H{x + 34} V80 Q{x + 34} 86 {x + 28} 86 H{x + 8} Q{x + 2} 86 {x + 2} 80 Z', renk)
                + yazi(x + 18, 32, harf, 12, cizgi_, kalin=True))
    s = kap(14, ACIK_MAVI, MAVI, 'A') + yazi(66, 70, '+', 18, GRI, kalin=True) + kap(78, ACIK_SARI, SARI, 'B')
    s += ok(122, 66, 146, 66)
    s += yol('M156 40 V80 Q156 88 164 88 H196 Q204 88 204 80 V40', '#fff', OK_GRI, 2)
    s += yol('M158 56 H202 V80 Q202 86 196 86 H164 Q158 86 158 80 Z', '#d9f99d')
    for x, y, r in ((168, 72, 4), (184, 64, 5), (194, 76, 3), (178, 48, 4), (190, 40, 3), (172, 30, 3)):
        s += daire(x, y, r, '#fff', YESIL, 1.5)
    s += yazi(180, 99, 'yeni madde', 9.5, YESIL)
    return s, 'tepkimeye girmek (yeni madde oluşur)'


def limit():
    s = cizgi(30, 92, 210, 92, OK_GRI, 2)
    s += cizgi(30, 34, 210, 34, KIRMIZI, 3, ' stroke-dasharray="7 5"')
    s += yazi(208, 26, 'sınır', 10.5, KIRMIZI, 'end')
    s += yol('M40 88 Q90 86 120 50 Q134 36 160 36 H200', cizgi_=MAVI, k=3)
    s += yazi(176, 76, 'daha yukarı çıkamaz', 9.5, MAVI)
    return s, 'sınırlamak (belli bir miktarda tutmak)'


def exceed():
    s = cizgi(30, 92, 210, 92, OK_GRI, 2)
    s += cizgi(30, 44, 210, 44, KIRMIZI, 3, ' stroke-dasharray="7 5"')
    s += yazi(208, 36, 'sınır', 10.5, KIRMIZI, 'end')
    s += dik(60, 56, 34, 36, ACIK_MAVI, MAVI, 2)
    s += dik(136, 44, 34, 48, ACIK_MAVI, MAVI, 2) + dik(136, 14, 34, 30, ACIK_KIRMIZI, KIRMIZI, 2)
    s += yazi(153, 10 + 0, '', 1)
    s += yazi(110, 26, 'aşan kısım', 9.5, KIRMIZI, 'end')
    s += cizgi(112, 24, 134, 28, KIRMIZI, 1.2)
    return s, 'aşmak (sınırın ötesine geçmek)'


def prevent():
    s = yol('M14 52 H150 L150 96 M150 52 V96', cizgi_=KAHVE, k=2.5)
    s += yol('M14 52 H150', cizgi_=KAHVE, k=3)
    s += daire(108, 40, 12, ACIK_MAVI, MAVI, 2.5)
    s += ok(62, 40, 88, 40, MAVI, 2.5, 'b')
    s += dik(124, 18, 10, 34, ACIK_KIRMIZI, KIRMIZI, 2.5, 2)
    s += yazi(196, 66, 'düşmedi', 10, YESIL)
    s += yol('M184 34 l6 6 l12 -14', cizgi_=YESIL, k=3)
    return s, 'önlemek (olmadan önce durdurmak)'


def spread():
    import random
    r = random.Random(5)
    s = daire(120, 52, 9, KIRMIZI)
    for i in range(8):
        a = i * math.pi / 4 + 0.3
        s += ok(120 + 13 * math.cos(a), 52 + 13 * math.sin(a), 120 + 36 * math.cos(a), 52 + 36 * math.sin(a), KIRMIZI, 2, 'b')
    for _ in range(30):
        a, d = r.uniform(0, 2 * math.pi), r.uniform(44, 100)
        x, y = 120 + d * math.cos(a), 50 + d * 0.42 * math.sin(a)
        if 6 < x < 234 and 6 < y < 84 and not (84 < x < 156 and 18 < y < 84):
            s += daire(x, y, 3.5, '#f87171')
    s += yazi(120, 100, 'bir noktadan her yöne', 9.5, KIRMIZI)
    return s, 'yayılmak (bir yerden çevreye geçmek)'


def consume():
    def mum(x, boy):
        y = 92 - boy
        return (dik(x, y, 26, boy, '#fff7ed', SARI, 2, 2) + cizgi(x + 13, y, x + 13, y - 6, GRI, 1.5)
                + yol(f'M{x + 13} {y - 22} Q{x + 22} {y - 10} {x + 13} {y - 6} Q{x + 4} {y - 10} {x + 13} {y - 22} Z', '#fbbf24', SARI, 1.2))
    s = cizgi(20, 92, 220, 92, OK_GRI, 2)
    s += mum(46, 60) + yazi(59, 104 - 4 - 0, '', 1)
    s += ok(92, 60, 148, 60)
    s += mum(170, 16)
    s += dik(170, 32, 26, 44, 'none', ACIK_GRI, 1.5, 2, ' stroke-dasharray="3 3"')
    s += yazi(120, 52, 'yandıkça biter', 9.5, OK_GRI)
    return s, 'tüketmek (kullanıp bitirmek)'


def glacier():
    s = yol('M0 96 L40 16 L90 70 L130 12 L180 70 L240 30 V96 Z', '#e7e5e4', '#78716c', 2)
    s += yol('M86 66 Q110 44 132 20 Q148 50 166 70 Q178 84 214 96 H120 Q102 84 86 66 Z', '#e0f2fe', '#0ea5e9', 2.5)
    s += ok(146, 58, 176, 84, '#0369a1', 2.5, 'c')
    s += yazi(54, 90, 'buz yavaşça akar', 9.5, '#0369a1')
    return s, 'buzul (yavaşça akan dev buz kütlesi)'


def compound():
    import random
    s = dik(14, 14, 90, 76, '#f8fafc', OK_GRI, 2, 6)
    r = random.Random(2)
    for i in range(6):
        s += daire(r.randint(24, 94), r.randint(24, 80), 5, '#f87171', KIRMIZI, 1.2)
        s += daire(r.randint(24, 94), r.randint(24, 80), 5, ACIK_MAVI, MAVI, 1.2)
    s += yazi(59, 104 - 4, 'karışım: ayrı ayrı', 9.5, OK_GRI)
    s += dik(136, 14, 90, 76, '#f8fafc', YESIL, 2.5, 6)
    for x, y in ((152, 32), (194, 30), (166, 66), (206, 66), (180, 48)):
        s += cizgi(x, y, x + 12, y, GRI, 3) + daire(x, y, 6, '#f87171', KIRMIZI, 1.2) + daire(x + 12, y, 6, ACIK_MAVI, MAVI, 1.2)
    s += yazi(181, 104 - 4, 'bileşik: bağlanmış', 9.5, YESIL, kalin=True)
    return s, '', 'bileşik (elementler bağlanır ≠ mixture)'


def habitat():
    s = yol('M0 60 Q60 50 120 56 Q180 62 240 54 V100 H0 Z', ACIK_YESIL)
    s += yol('M40 80 Q120 58 200 80 Q200 98 120 98 Q40 98 40 80 Z', ACIK_MAVI, MAVI, 2)
    s += yol('M100 84 Q112 74 126 84 Q112 92 100 84 Z M126 84 l8 -6 v12 Z', '#fb923c', '#c2410c', 1.5)
    s += daire(106, 82, 1.5, GRI)
    for x in (52, 60, 188):
        s += yol(f'M{x} 76 Q{x - 2} 56 {x + 2} 46', cizgi_=YESIL, k=2)
    s += cizgi(200, 56, 200, 26, KAHVE, 5) + daire(200, 22, 16, ACIK_YESIL, YESIL, 2)
    s += yazi(60, 22, 'balığın evi: göl', 10.5, MAVI)
    return s, 'yaşam alanı (canlının doğal evi)'


def eliminate():
    s = dik(16, 18, 80, 66, '#fff', OK_GRI, 2, 6)
    for x, y in ((34, 36), (58, 30), (80, 44), (40, 62), (66, 66), (54, 48)):
        s += mikrop(x, y, 5)
    s += ok(104, 51, 134, 51)
    s += dik(144, 18, 80, 66, '#fff', YESIL, 2.5, 6)
    s += yol('M166 52 l10 10 l22 -24', cizgi_=YESIL, k=4)
    s += yazi(56, 98, 'mikroplar', 9.5, KIRMIZI) + yazi(184, 98, 'hiç kalmadı', 9.5, YESIL)
    return s, 'ortadan kaldırmak (tamamen yok etmek)'


def separate():
    import random
    r = random.Random(4)
    s = dik(14, 16, 80, 72, '#f8fafc', OK_GRI, 2, 6)
    for i in range(7):
        s += daire(r.randint(24, 84), r.randint(26, 78), 5, '#f87171', KIRMIZI, 1.2)
        s += daire(r.randint(24, 84), r.randint(26, 78), 5, ACIK_MAVI, MAVI, 1.2)
    s += ok(100, 52, 126, 52)
    s += dik(134, 16, 92, 72, '#f8fafc', OK_GRI, 2, 6)
    s += cizgi(180, 20, 180, 84, OK_GRI, 2.5)
    for i in range(7):
        s += daire(146 + (i % 3) * 12, 30 + (i // 3) * 16, 5, '#f87171', KIRMIZI, 1.2)
        s += daire(192 + (i % 3) * 12, 30 + (i // 3) * 16, 5, ACIK_MAVI, MAVI, 1.2)
    s += yazi(54, 100, 'karışık', 9.5, OK_GRI) + yazi(180, 100, 'ayrıldı', 9.5, OK_GRI)
    return s, 'ayırmak (karışık olanı bölmek)'


def bacterium():
    s = yol('M60 50 Q20 30 10 54 M60 50 Q30 70 16 80 M60 50 Q30 50 8 34', cizgi_=YESIL, k=1.8)
    s += dik(58, 30, 126, 40, ACIK_YESIL, YESIL, 3, 20)
    s += yol('M80 50 Q100 38 120 50 T160 50', cizgi_='#7c3aed', k=2.5)
    for x, y in ((90, 40), (150, 60), (170, 42)):
        s += daire(x, y, 2.5, YESIL)
    s += yazi(120, 92, 'çoğulu: bacteria', 10, YESIL)
    return s, 'bakteri (tek hücreli küçük canlı)'


def vaccine():
    s = dik(30, 40, 90, 22, '#f1f5f9', MAVI, 2.5, 3)
    s += dik(32, 42, 50, 18, ACIK_MAVI)
    for i in range(4):
        s += cizgi(42 + i * 18, 40, 42 + i * 18, 48, MAVI, 1.5)
    s += cizgi(120, 51, 146, 51, OK_GRI, 2)
    s += cizgi(4, 51, 30, 51, MAVI, 4) + dik(0, 38, 6, 26, MAVI, rx=2)
    s += yol('M190 20 L218 30 Q218 66 190 86 Q162 66 162 30 Z', ACIK_YESIL, YESIL, 3)
    s += yol('M178 52 l8 8 l16 -18', cizgi_=YESIL, k=3.5)
    s += mikrop(222, 82, 5)
    s += yazi(84, 86, 'vücut hastalığa hazırlanır', 9.5, OK_GRI)
    return s, 'aşı (hastalığa karşı korur)'


def combine():
    s = yol('M40 26 A26 26 0 0 0 40 78 Z', ACIK_MAVI, MAVI, 2.5)
    s += yazi(68, 56, '+', 18, GRI, kalin=True)
    s += yol('M86 26 A26 26 0 0 1 86 78 Z', ACIK_SARI, SARI, 2.5)
    s += ok(122, 52, 150, 52)
    s += yol('M188 26 A26 26 0 0 0 188 78 Z', ACIK_MAVI, MAVI, 2.5)
    s += yol('M188 26 A26 26 0 0 1 188 78 Z', ACIK_SARI, SARI, 2.5)
    s += yazi(188, 96, 'tek bütün', 10, OK_GRI)
    return s, 'birleştirmek (ikisini bir yapmak)'


def fragment():
    s = yol('M24 30 Q30 12 56 14 Q86 12 92 34 Q98 64 72 76 Q40 84 26 64 Q16 48 24 30 Z', '#d6d3d1', '#57534e', 2.5)
    s += yazi(58, 96, 'bütün taş', 9.5, '#57534e')
    s += ok(106, 46, 132, 46)
    for d, tx, ty in (('M0 0 L18 -6 L24 10 L6 16 Z', 150, 24), ('M0 0 L14 2 L10 14 Z', 186, 18), ('M0 0 L20 4 L14 20 L-2 14 Z', 162, 52),
                      ('M0 0 L10 -4 L14 8 L2 10 Z', 204, 46), ('M0 0 L8 2 L4 8 Z', 192, 76), ('M0 0 L12 0 L8 10 Z', 214, 70), ('M0 0 L6 2 L2 6 Z', 146, 80)):
        s += f'<path transform="translate({tx} {ty})" d="{d}" fill="#d6d3d1" stroke="#57534e" stroke-width="2" stroke-linejoin="round"/>'
    s += yazi(184, 100, 'parçalar', 9.5, '#57534e')
    return s, 'parça, kırıntı (kırılan bir bütünden)'


def extinct():
    d = ('M60 70 Q58 46 86 44 Q100 44 110 40 Q124 14 136 14 Q146 14 146 22 Q140 22 134 26 Q126 40 120 54 '
         'Q140 62 176 66 Q200 68 212 74 Q190 74 166 76 L162 92 L152 92 L150 78 L104 80 L102 92 L92 92 L90 78 Q70 82 60 70 Z')
    s = yol(d, '#e2e8f0', '#94a3b8', 2, ' stroke-dasharray="5 4"')
    s += yazi(42, 22, 'eskiden vardı', 10, OK_GRI, 'start')
    s += yazi(220, 22, 'artık hiç yok', 10.5, KIRMIZI, 'end')
    s += cizgi(20, 96, 220, 96, OK_GRI, 1.5)
    return s, 'soyu tükenmiş (hiç kalmamış)'


# ---------------------------------------------------------------- 30 Ara: 1. grup (soru bankalarında en sık geçenler)

def damla(x, y, r=4, dolgu=ACIK_MAVI, renk=MAVI):
    return yol(f'M{x} {y - r * 1.8} Q{x + r * 1.1} {y - r * 0.2} {x} {y + r} Q{x - r * 1.1} {y - r * 0.2} {x} {y - r * 1.8} Z', dolgu, renk, 1.5)


def _saat(x, y, r=22):
    s = daire(x, y, r, '#fff', OK_GRI, 2.5)
    for i in range(12):
        a = i * math.pi / 6
        s += cizgi(x + (r - 4) * math.cos(a), y + (r - 4) * math.sin(a), x + (r - 1) * math.cos(a), y + (r - 1) * math.sin(a), OK_GRI, 1.4)
    return s + cizgi(x, y, x, y - r + 7, GRI, 2.5) + cizgi(x, y, x + r - 10, y, GRI, 2.5) + daire(x, y, 2, GRI)


def _beher(x, y, w, h, dolgu_h, dolgu=ACIK_MAVI, renk=MAVI):
    """(x, y) sol üst; dolgu_h: sıvının yüksekliği."""
    s = ''
    if dolgu_h:
        s += dik(x + 2, y + h - dolgu_h, w - 4, dolgu_h - 2, dolgu, rx=2)
    return s + yol(f'M{x - 3} {y} H{x} V{y + h - 4} Q{x} {y + h} {x + 4} {y + h} H{x + w - 4} Q{x + w} {y + h} {x + w} {y + h - 4} V{y}', cizgi_=renk, k=2.5)


def _balik(x, y, dolgu, renk, b=1.0, yon=1):
    d = yon
    s = f'<ellipse cx="{x}" cy="{y}" rx="{16 * b}" ry="{9 * b}" fill="{dolgu}" stroke="{renk}" stroke-width="2"/>'
    s += yol(f'M{x - d * 15 * b} {y} L{x - d * 27 * b} {y - 8 * b} L{x - d * 27 * b} {y + 8 * b} Z', dolgu, renk, 2)
    return s + daire(x + d * 8 * b, y - 2 * b, 1.8 * b, renk)


def _pasta(x, y, r, oran, renk, acik):
    s = daire(x, y, r, '#e2e8f0', '#94a3b8', 2)
    if oran >= 1:
        return daire(x, y, r, acik, renk, 2.5)
    a = -math.pi / 2 + 2 * math.pi * oran
    bx, by = x + r * math.cos(a), y + r * math.sin(a)
    buyuk = 1 if oran > 0.5 else 0
    return s + yol(f'M{x} {y} L{x} {y - r} A{r} {r} 0 {buyuk} 1 {bx:.1f} {by:.1f} Z', acik, renk, 2.5)


def rate():
    s = dik(14, 12, 44, 10, ACIK_GRI, OK_GRI, 2, 2) + dik(48, 12, 10, 22, ACIK_GRI, OK_GRI, 2, 2)
    for y in (46, 62):
        s += damla(53, y)
    s += _beher(34, 70, 38, 26, 10)
    s += _saat(150, 44, 26)
    s += yazi(150, 88, 'dakikada 3 damla', 10.5, MAVI, kalin=True)
    s += ok(84, 50, 116, 50, OK_GRI, 2)
    return s, 'oran, hız (birim zamanda ne kadar)'


def _gosterge(cx, cy, r, deger):
    s = ''
    for i, renk in enumerate((YESIL, SARI, KIRMIZI)):
        a0, a1 = math.pi - i * math.pi / 3, math.pi - (i + 1) * math.pi / 3
        p0 = (cx + r * math.cos(a0), cy - r * math.sin(a0))
        p1 = (cx + r * math.cos(a1), cy - r * math.sin(a1))
        s += f'<path d="M{p0[0]:.1f} {p0[1]:.1f} A{r} {r} 0 0 1 {p1[0]:.1f} {p1[1]:.1f}" fill="none" stroke="{renk}" stroke-width="9"/>'
    a = math.pi - deger * math.pi
    return s + cizgi(cx, cy, cx + (r - 6) * math.cos(a), cy - (r - 6) * math.sin(a), GRI, 3.5) + daire(cx, cy, 4, GRI)


def severe():
    s = _gosterge(62, 70, 40, 0.15) + yazi(62, 94, 'hafif', 10.5, OK_GRI)
    s += _gosterge(178, 70, 40, 0.9) + yazi(178, 94, 'şiddetli', 11, KIRMIZI, kalin=True)
    return s, 'şiddetli, ciddi, ağır'


def species():
    s = '<ellipse cx="78" cy="48" rx="66" ry="36" fill="#eff6ff" stroke="#1D4ED8" stroke-width="2" stroke-dasharray="5 4"/>'
    for x, y in ((56, 32), (102, 36), (72, 62)):
        s += _balik(x, y, ACIK_MAVI, MAVI, 0.9)
    s += yazi(78, 99, 'aynı tür', 10.5, MAVI, kalin=True)
    s += _balik(190, 44, ACIK_SARI, SARI, 1.0, -1)
    s += yol('M176 64 L170 72 M190 64 L190 74 M204 64 L210 72', cizgi_=SARI, k=2)
    s += yazi(190, 96, 'başka tür', 10, SARI)
    return s, 'tür (aynı özellikteki canlılar)'


def _tas(x, y, aci, dolgu, renk):
    return f'<rect x="{x - 7}" y="{y - 36}" width="14" height="36" rx="2" fill="{dolgu}" stroke="{renk}" stroke-width="2" transform="rotate({aci} {x + 7} {y})"/>'


def cause():
    s = cizgi(14, 82, 226, 82, OK_GRI, 2)
    s += _tas(46, 82, 28, ACIK_KIRMIZI, KIRMIZI)
    s += ok(14, 50, 34, 56, KIRMIZI, 3)
    for i, x in enumerate((82, 114, 146, 178)):
        s += _tas(x, 82, 12 if i == 0 else 0, ACIK_GRI, OK_GRI)
    s += yol('M50 40 Q120 10 186 38', cizgi_=OK_GRI, k=2, ek=f' stroke-dasharray="4 3" marker-end="url(#o{OK_GRI[1:]})"')
    s += yazi(46, 98, 'neden', 10.5, KIRMIZI, kalin=True) + yazi(182, 98, 'sonuç', 10.5, OK_GRI)
    return s, 'neden olmak (bir şeyi başlatmak)'


def amount():
    s = ''
    for i, (h, ad) in enumerate(((8, 'az'), (24, 'orta'), (44, 'çok'))):
        x = 34 + i * 68
        s += _beher(x, 16, 40, 56, h)
        s += yazi(x + 20, 90, ad, 10.5, MAVI if i == 2 else OK_GRI, kalin=(i == 2))
    return s, 'miktar (ne kadar olduğu)'


def organism():
    s = '<ellipse cx="44" cy="54" rx="26" ry="18" fill="#bbf7d0" stroke="#15803d" stroke-width="2.5"/>' + daire(50, 52, 6, YESIL)
    s += bitki(120, 80, YESIL, boy=1.3) + cizgi(100, 80, 140, 80, KAHVE, 2)
    s += _balik(196, 52, ACIK_MAVI, MAVI, 1.2)
    s += yol('M20 90 Q20 98 30 98 H210 Q220 98 220 90', cizgi_=OK_GRI, k=2)
    s += yazi(120, 14, 'hepsi canlı', 10.5, YESIL, kalin=True)
    return s, 'organizma (canlı varlık)'


def effect():
    s = daire(80, 18, 9, '#d6d3d1', '#57534e', 2) + ok(80, 30, 80, 52, OK_GRI, 2.5)
    s += yazi(100, 18, 'taş', 9.5, '#57534e', 'start')
    s += '<rect x="10" y="60" width="220" height="36" fill="#dbeafe"/>'
    for i, r in enumerate((10, 24, 40, 58)):
        s += f'<ellipse cx="80" cy="74" rx="{r * 1.2}" ry="{r * 0.3 + 2}" fill="none" stroke="{MAVI}" stroke-width="{2.5 - i * 0.4:.1f}"/>'
    s += yazi(184, 46, 'etkisi yayılır', 10.5, MAVI, kalin=True)
    return s, 'etki, sonuç (bir şeyin yol açtığı değişiklik)'


def process():
    s = ''
    xs = (30, 86, 142, 198)
    for i, x in enumerate(xs):
        s += daire(x, 26, 10, ACIK_SARI, SARI, 2) + yazi(x, 30, str(i + 1), 10, KAHVE, kalin=True)
        if i < 3:
            s += ok(x + 14, 26, xs[i + 1] - 14, 26, OK_GRI, 2)
    s += cizgi(10, 86, 230, 86, KAHVE, 2)
    s += '<ellipse cx="30" cy="82" rx="6" ry="4" fill="#d97706"/>'
    s += bitki(86, 86, YESIL, boy=0.45)
    s += bitki(142, 86, YESIL, boy=0.9)
    s += bitki(198, 86, YESIL, boy=1.2)
    return s, 'süreç (adım adım ilerleyen olaylar)'


def dependent():
    s = _beher(28, 26, 70, 60, 46)
    s += _balik(64, 60, ACIK_SARI, SARI, 0.9)
    s += yazi(63, 100, 'suda yaşar', 10, MAVI)
    s += ok(108, 56, 138, 56, OK_GRI, 2)
    s += _balik(186, 64, '#e2e8f0', '#94a3b8', 0.9)
    s += cizgi(150, 76, 226, 76, KAHVE, 2)
    s += yazi(186, 34, 'su yoksa', 10, KIRMIZI) + yazi(186, 48, 'yaşayamaz', 10, KIRMIZI)
    return s, 'bağımlı (başka bir şeye bağlı)'


def structure():
    s = cizgi(14, 80, 226, 80, OK_GRI, 4)
    noktalar = [(14 + i * 35.3, 80) for i in range(7)]
    ust = [(31.7 + i * 35.3, 34) for i in range(6)]
    s += cizgi(31.7, 34, 208.3, 34, MAVI, 4)
    for i in range(6):
        s += cizgi(*noktalar[i], *ust[i], MAVI, 3) + cizgi(*ust[i], *noktalar[i + 1], MAVI, 3)
    for x, y in noktalar + ust:
        s += daire(x, y, 3.5, KOYU_MAVI)
    s += dik(4, 80, 20, 18, '#d6d3d1', '#78716c', 2) + dik(216, 80, 20, 18, '#d6d3d1', '#78716c', 2)
    s += yazi(120, 20, 'parçalar böyle dizilir', 10, OK_GRI)
    return s, 'yapı (parçaların düzenlenişi)'


def rare():
    s = ''
    for i in range(10):
        for j in range(4):
            x, y = 26 + i * 21, 20 + j * 22
            if (i, j) == (6, 2):
                s += yol(f'M{x} {y - 9} L{x + 3} {y - 3} L{x + 9} {y - 3} L{x + 4} {y + 2} L{x + 6} {y + 9} L{x} {y + 5} L{x - 6} {y + 9} L{x - 4} {y + 2} L{x - 9} {y - 3} L{x - 3} {y - 3} Z', ACIK_SARI, SARI, 2)
            else:
                s += daire(x, y, 5, '#e2e8f0', '#94a3b8', 1.2)
    return s, 'nadir (çok az görülen, seyrek)'


def require():
    s = dik(22, 22, 70, 74, '#fef3c7', KAHVE, 3, 3)
    s += daire(76, 60, 4, KAHVE)
    s += daire(57, 52, 8, '#fff', GRI, 2.5) + yol('M54 58 L52 74 H62 L60 58', '#fff', GRI, 2.5)
    s += ok(178, 56, 104, 56, OK_GRI, 2, )
    s += daire(196, 56, 12, ACIK_SARI, SARI, 3) + daire(196, 56, 4, '#fff')
    s += cizgi(184, 56, 150, 56, SARI, 5) + cizgi(160, 56, 160, 64, SARI, 4) + cizgi(168, 56, 168, 62, SARI, 4)
    s += yazi(178, 92, 'anahtar şart', 10.5, SARI, kalin=True)
    return s, 'gerektirmek (olmadan olmaz)'


def solution():
    s = yol('M42 40 V30 A16 16 0 0 1 74 30 V40', cizgi_=OK_GRI, k=4)
    s += dik(34, 40, 48, 38, ACIK_SARI, SARI, 2.5, 4) + daire(58, 56, 4, KAHVE) + cizgi(58, 56, 58, 66, KAHVE, 3)
    s += yazi(58, 96, 'çözüm (cevap)', 10, SARI, kalin=True)
    s += cizgi(120, 14, 120, 96, ACIK_GRI, 1.5, ' stroke-dasharray="3 3"')
    s += _beher(150, 24, 60, 60, 44)
    for x, y in ((162, 52), (178, 70), (194, 56), (170, 62), (186, 46), (200, 72)):
        s += daire(x, y, 1.8, MAVI)
    s += yazi(180, 96, 'çözelti (karışım)', 10, MAVI, kalin=True)
    return s, 'çözüm; çözelti (sıvıda erimiş karışım)'


def observe():
    s = yol('M14 52 Q44 22 74 52 Q44 82 14 52 Z', '#fff', GRI, 2.5) + daire(44, 52, 11, MAVI) + daire(44, 52, 4, GRI)
    s += cizgi(78, 44, 156, 30, OK_GRI, 1.5, ' stroke-dasharray="4 3"') + cizgi(78, 60, 156, 76, OK_GRI, 1.5, ' stroke-dasharray="4 3"')
    s += cizgi(150, 82, 226, 82, KAHVE, 2) + bitki(190, 82, YESIL, boy=1.2)
    s += yol('M166 30 q6 -8 12 0 q6 -8 12 0', cizgi_=GRI, k=2)
    s += yazi(44, 96, 'dikkatle izler', 10, OK_GRI)
    return s, 'gözlemlemek (dikkatle izlemek)'


def generate():
    s = cizgi(50, 34, 50, 96, OK_GRI, 4)
    for a in (-90, 30, 150):
        r = math.radians(a)
        s += cizgi(50, 34, 50 + 30 * math.cos(r), 34 + 30 * math.sin(r), MAVI, 5)
    s += daire(50, 34, 5, GRI)
    s += yol('M12 20 q8 -6 16 0 M12 30 q8 -6 16 0', cizgi_=ACIK_GRI, k=2)
    s += ok(90, 56, 128, 56, OK_GRI, 2.5)
    s += yol('M168 14 L150 56 H166 L156 96 L190 44 H172 L184 14 Z', ACIK_SARI, SARI, 2.5)
    s += yazi(212, 60, 'elektrik', 10, SARI)
    return s, 'üretmek (enerji, ısı vb. oluşturmak)'


def respond():
    s = _ampul(34, 34, True)
    s += yol('M60 34 Q90 34 112 44', cizgi_=SARI, k=2, ek=' stroke-dasharray="4 3"')
    s += cizgi(110, 92, 226, 92, KAHVE, 2)
    s += yol('M180 92 Q182 64 160 46', cizgi_=YESIL, k=3)
    s += yol('M160 46 Q146 32 132 40 Q144 52 160 46 Z', YESIL)
    s += yol('M176 70 Q196 62 202 48 Q186 54 176 70 Z', YESIL)
    s += yazi(34, 74, 'uyarı', 10, SARI, kalin=True)
    s += yazi(196, 26, 'tepki: ışığa döner', 10, YESIL, kalin=True)
    return s, 'tepki vermek, yanıt vermek'


def efficient():
    s = dik(82, 26, 70, 56, '#f1f5f9', OK_GRI, 2.5, 6) + yazi(117, 58, 'makine', 10, OK_GRI)
    s += dik(14, 38, 60, 30, ACIK_SARI) + yol('M74 30 L82 53 L74 76 Z', ACIK_SARI)
    s += yazi(42, 58, '100', 11, KAHVE, kalin=True)
    s += dik(152, 40, 54, 26, ACIK_YESIL) + yol('M206 32 L226 53 L206 74 Z', ACIK_YESIL)
    s += yazi(184, 58, '90 iş', 10.5, KOYU_YESIL, kalin=True)
    s += cizgi(117, 82, 117, 96, KIRMIZI, 3) + yazi(124, 98, '10 kayıp', 9.5, KIRMIZI, 'start')
    return s, 'verimli (az kayıpla çok iş)'


def infection():
    s = yol('M14 40 Q120 30 226 40 V82 Q120 92 14 82 Z', '#fde2cf', '#c2410c', 2)
    s += yol('M96 52 L104 58 L100 64 L112 70', cizgi_=KIRMIZI, k=3)
    s += mikrop(70, 18, 6) + mikrop(132, 16, 5)
    s += ok(76, 26, 94, 48, KIRMIZI, 2) + ok(128, 24, 110, 50, KIRMIZI, 2)
    for x, y in ((146, 64), (162, 58), (154, 74), (176, 68), (170, 52)):
        s += mikrop(x, y, 4)
    s += yazi(190, 24, 'girer, çoğalır', 10, KIRMIZI, kalin=True)
    return s, 'enfeksiyon (mikrop bulaşıp çoğalır)'


def current():
    s = dik(26, 40, 22, 36, ACIK_SARI, SARI, 2.5, 2) + dik(32, 34, 10, 6, SARI)
    s += yazi(37, 56, '+', 12, KAHVE, kalin=True) + yazi(37, 72, '−', 12, KAHVE, kalin=True)
    s += yol('M37 34 V16 H200 V40', cizgi_=GRI, k=2.5) + yol('M37 76 V96 H200 V72', cizgi_=GRI, k=2.5)
    s += _ampul(200, 50, True)
    for x in (80, 120, 160):
        s += ok(x - 12, 16, x + 8, 16, MAVI, 3)
    for x in (160, 120, 80):
        s += ok(x + 12, 96, x - 8, 96, MAVI, 3)
    s += yazi(112, 60, 'yük akar', 10.5, MAVI, kalin=True)
    return s, 'akım (elektrik yükünün akışı)'


def climate():
    s = daire(70, 54, 40, ACIK_YESIL, YESIL, 2)
    s += f'<path d="M30 54 A40 40 0 0 1 110 54 Z" fill="none"/>'
    s += yol('M41 26 A40 40 0 0 1 99 26 Z', ACIK_MAVI, MAVI, 1.5) + yol('M41 82 A40 40 0 0 0 99 82 Z', ACIK_MAVI, MAVI, 1.5)
    s += dik(31, 46, 78, 16, '#fecaca') + daire(70, 54, 40, 'none', GRI, 2.5)
    s += yazi(70, 58, 'sıcak', 9, KIRMIZI, kalin=True) + yazi(16, 22, 'soğuk', 9, MAVI)
    for i in range(10):
        s += dik(136 + i * 9, 70 - (i % 3) * 4, 6, 20 + (i % 3) * 4, ACIK_SARI if i % 2 else ACIK_MAVI)
    s += cizgi(132, 66, 228, 66, KIRMIZI, 2, ' stroke-dasharray="4 3"')
    s += yazi(182, 50, '30 yılın ortalaması', 9.5, OK_GRI)
    return s, 'iklim (uzun yıllar ortalama hava)'


def _hedef(x, y, r, soluk=False):
    renk = ('#e2e8f0', '#94a3b8') if soluk else (ACIK_KIRMIZI, KIRMIZI)
    s = ''
    for k in (1, 0.66, 0.33):
        s += daire(x, y, r * k, '#fff' if k == 0.66 else renk[0], renk[1], 2)
    return s


def accurate():
    s = _hedef(70, 44, 34)
    for dx, dy in ((-3, 2), (2, -3), (3, 3)):
        s += daire(70 + dx, 44 + dy, 3, GRI)
    s += yazi(70, 96, 'tam hedefte', 10.5, KIRMIZI, kalin=True)
    s += _hedef(184, 50, 28, True)
    for dx, dy in ((-20, -14), (18, 10), (-6, 22), (24, -18)):
        s += daire(184 + dx, 50 + dy, 2.5, '#94a3b8')
    s += yazi(184, 98, 'isabetsiz', 9.5, '#94a3b8')
    return s, 'doğru, isabetli (tam hedefte)'


def pollution():
    s = yol('M14 92 V52 L34 40 V52 L54 40 V92 Z', '#d6d3d1', '#57534e', 2) + dik(58, 20, 12, 72, '#d6d3d1', '#57534e', 2)
    s += ''.join(daire(x, y, r, '#64748b', ek=' opacity="0.85"') for x, y, r in ((70, 12, 8), (86, 10, 10), (104, 14, 9), (120, 10, 7)))
    s += yol('M54 80 H96 V86', cizgi_='#57534e', k=4)
    s += yol('M90 86 Q150 80 226 88 V100 H90 Z', '#a8a29e', '#78716c', 1.5)
    s += yol('M96 88 Q100 86 104 90', cizgi_='#57534e', k=1.5)
    s += _balik(186, 92, '#e2e8f0', '#94a3b8', 0.6)
    s += yazi(180, 40, 'hava ve su kirlenir', 10, OK_GRI, kalin=True)
    return s, 'kirlilik (havaya, suya zararlı madde)'


def predict():
    s = eksen()
    s += yol('M30 80 L58 72 L80 74 L104 60 L126 54', cizgi_=MAVI, k=3)
    s += yol('M126 54 L160 42 L200 26', cizgi_=MAVI, k=3, ek=' stroke-dasharray="6 4"')
    s += cizgi(126, 14, 126, 92, OK_GRI, 1.5, ' stroke-dasharray="2 3"')
    s += yazi(100, 26, 'şimdi', 9.5, OK_GRI) + yazi(190, 50, 'tahmin', 10.5, MAVI, kalin=True)
    s += yazi(80, 88, 'geçmiş', 9, OK_GRI) + yazi(170, 88, 'gelecek', 9, OK_GRI)
    return s, 'öngörmek (önceden tahmin etmek)'


def frequency():
    a = ' '.join(f'{56 + i},{30 + 12 * math.sin(i / 160 * 2 * math.pi * 2):.1f}' for i in range(0, 181, 2))
    b = ' '.join(f'{56 + i},{78 + 12 * math.sin(i / 160 * 2 * math.pi * 7):.1f}' for i in range(0, 181, 2))
    s = f'<polyline points="{a}" fill="none" stroke="#94a3b8" stroke-width="2.5"/>'
    s += f'<polyline points="{b}" fill="none" stroke="{MAVI}" stroke-width="2.5"/>'
    s += yazi(50, 34, 'düşük', 9.5, '#94a3b8', 'end') + yazi(50, 82, 'yüksek', 10, MAVI, 'end', True)
    return s, 'sıklık; frekans (saniyede kaç kez)'


def dense():
    import random
    r = random.Random(11)
    s = dik(18, 14, 90, 80, '#fff', MAVI, 2.5, 4)
    for _ in range(70):
        s += daire(r.uniform(24, 102), r.uniform(20, 88), 3, MAVI)
    s += yazi(63, 108 - 4, '', 1)
    s += dik(134, 14, 90, 80, '#fff', ACIK_GRI, 2, 4)
    for _ in range(8):
        s += daire(r.uniform(140, 218), r.uniform(20, 88), 3, '#94a3b8')
    return s, 'yoğun, sık (aynı yerde çok)'


def mainly():
    s = _pasta(70, 52, 40, 0.8, MAVI, ACIK_MAVI)
    s += yazi(150, 46, 'büyük kısmı', 11, MAVI, 'start', True)
    s += yazi(150, 62, '(yaklaşık 4/5)', 9.5, OK_GRI, 'start')
    return s, 'başlıca, çoğunlukla (büyük kısmı)'


def partly():
    s = _pasta(70, 52, 40, 0.35, YESIL, ACIK_YESIL)
    s += yazi(150, 46, 'bir kısmı', 11, YESIL, 'start', True)
    s += yazi(150, 62, '(hepsi değil)', 9.5, OK_GRI, 'start')
    return s, 'kısmen (bir kısmı, hepsi değil)'


def solely():
    s = ''
    for i, y in enumerate((18, 40, 62, 84)):
        secili = i == 1
        s += daire(40, y, 9, ACIK_SARI if secili else '#e2e8f0', SARI if secili else '#94a3b8', 2)
        if secili:
            s += ok(52, y, 160, 50, SARI, 3.5)
        else:
            s += cizgi(54, y, 140, 50 + (y - 50) * 0.3, '#cbd5e1', 1.5, ' stroke-dasharray="3 4"')
            s += yol(f'M{92} {y + (50 - y) * 0.45 - 5} l8 8 m0 -8 l-8 8', cizgi_=KIRMIZI, k=2)
    s += dik(170, 32, 50, 36, ACIK_SARI, SARI, 2.5, 4) + yazi(195, 54, 'sonuç', 10, KAHVE)
    s += yazi(195, 84, 'yalnız bu biri', 10, SARI, kalin=True)
    return s, 'yalnızca, sadece (başka hiçbiri değil)'


def acid():
    renkler = ('#dc2626', '#ea580c', '#f59e0b', '#eab308', '#84cc16', '#22c55e', '#16a34a', '#0d9488', '#0891b2', '#2563eb', '#4f46e5', '#7c3aed', '#9333ea', '#a21caf')
    s = ''
    for i, r in enumerate(renkler):
        s += dik(15 + i * 15, 52, 15, 18, r)
    s += dik(15, 52, 210, 18, 'none', GRI, 1.5)
    for n in (0, 7, 14):
        s += yazi(15 + n * 15, 82, str(n), 9, OK_GRI)
    s += yol('M15 46 V40 H112 V46', cizgi_=KIRMIZI, k=2)
    s += yazi(63, 34, 'asit (7\'den küçük)', 10, KIRMIZI, kalin=True)
    s += yazi(180, 34, 'baz', 9.5, '#7c3aed')
    return s, 'asit (pH değeri 7\'den küçük)'


def capacity():
    s = _beher(70, 14, 100, 80, 46)
    s += cizgi(66, 22, 174, 22, KIRMIZI, 2, ' stroke-dasharray="5 3"')
    s += yazi(180, 26, 'en çok', 10, KIRMIZI, 'start', True)
    s += yazi(180, 38, '100 L', 10, KIRMIZI, 'start')
    s += yazi(120, 76, 'şu an 60 L', 9.5, KOYU_MAVI)
    return s, 'kapasite (alabileceği en çok miktar)'


RESIMLER_30A = [
    ('rate_n', rate), ('severe_adj', severe), ('species_term', species), ('cause_v', cause), ('amount_n', amount),
    ('organism_term', organism), ('effect_n', effect), ('process_n', process), ('dependent_adj', dependent), ('structure_n', structure),
    ('rare_adj', rare), ('require_v', require), ('solution_n', solution), ('observe_v', observe), ('generate_v', generate),
    ('respond_v', respond), ('efficient_adj', efficient), ('infection_term', infection), ('current_term', current), ('climate_term', climate),
    ('accurate_adj', accurate), ('pollution_n', pollution), ('predict_v', predict), ('frequency_n', frequency), ('dense_adj', dense),
    ('mainly_adv', mainly), ('partly_adv', partly), ('solely_adv', solely), ('acid_term', acid), ('capacity_n', capacity),
]


# ---------------------------------------------------------------- 30 Ara 10:00 çizimleri

def consist():
    # su molekülü = 2 H + 1 O
    s = daire(56, 58, 20, ACIK_KIRMIZI, KIRMIZI, 2.5) + yazi(56, 62, 'O', 12, KIRMIZI, kalin=True)
    for x, y in ((30, 36), (82, 36)):
        s += daire(x, y, 11, ACIK_MAVI, MAVI, 2) + yazi(x, y + 4, 'H', 10, MAVI, kalin=True)
    s += yazi(56, 96, 'su', 10.5, GRI, kalin=True)
    s += yazi(118, 58, '=', 22, GRI, kalin=True)
    for i, x in enumerate((150, 180)):
        s += daire(x, 52, 11, ACIK_MAVI, MAVI, 2) + yazi(x, 56, 'H', 10, MAVI, kalin=True)
    s += daire(214, 52, 16, ACIK_KIRMIZI, KIRMIZI, 2.5) + yazi(214, 56, 'O', 11, KIRMIZI, kalin=True)
    s += yazi(182, 96, 'parçaları', 10, OK_GRI)
    return s, 'oluşmak (-den): bütün, parçalardan oluşur'


def component():
    s = dik(18, 14, 110, 72, '#f1f5f9', OK_GRI, 2.5, 6)
    s += dik(28, 28, 34, 24, ACIK_YESIL, YESIL, 2, 3) + dik(28, 60, 34, 20, ACIK_MAVI, MAVI, 2, 3)
    s += dik(76, 60, 40, 20, ACIK_GRI, OK_GRI, 2, 3)
    s += dik(76, 28, 40, 24, '#fff', SARI, 2, 3, ' stroke-dasharray="4 3"')
    s += ok(122, 40, 160, 40, SARI, 3)
    s += dik(168, 26, 46, 30, ACIK_SARI, SARI, 2.5, 3)
    for i in range(4):
        s += cizgi(176 + i * 10, 56, 176 + i * 10, 64, SARI, 2)
    s += yazi(191, 82, 'bir parça', 10.5, KAHVE, kalin=True)
    s += yazi(73, 98, 'cihazın bütünü', 9.5, OK_GRI)
    return s, 'bileşen (bütünün bir parçası)'


def vulnerable():
    s = '<ellipse cx="120" cy="50" rx="24" ry="32" fill="#fff7ed" stroke="#92400e" stroke-width="2.5"/>'
    s += yol('M106 34 l8 8 l-6 6 l10 8', cizgi_=KAHVE, k=2)
    s += yol('M134 62 l-7 -6 l6 -6', cizgi_=KAHVE, k=2)
    for x1, y1, x2, y2 in ((28, 14, 88, 36), (24, 72, 90, 60), (214, 18, 150, 38), (216, 76, 150, 62)):
        s += ok(x1, y1, x2, y2, KIRMIZI, 3)
    s += yazi(120, 98, 'koruması yok, kolay zarar görür', 9.5, KIRMIZI)
    return s, 'savunmasız, zarara açık'


def _cubuk_cift(once, sonra, renk, acik, x0, baslik, k=4):
    s = cizgi(x0 - 6, 84, x0 + 92, 84, OK_GRI, 2)
    s += dik(x0, 84 - once, 30, once, ACIK_GRI, OK_GRI, 2)
    s += dik(x0 + 56, 84 - sonra, 30, sonra, acik, renk, 2)
    s += ok(x0 + 36, 84 - once - 2, x0 + 52, 84 - sonra - 2, renk, 2.5)
    return s + yazi(x0 + 43, 98, baslik, 10.5, renk, kalin=True)


def considerably():
    s = _cubuk_cift(20, 76, YESIL, ACIK_YESIL, 70, 'çok arttı', 4)
    return s, 'önemli ölçüde, epeyce (büyük fark)'


def slightly():
    s = _cubuk_cift(50, 56, MAVI, ACIK_MAVI, 70, 'biraz arttı', 2)
    return s, 'biraz, hafifçe (küçük fark)'


def transmit():
    s = cizgi(40, 82, 40, 40, OK_GRI, 3) + yol('M28 82 L40 40 L52 82', cizgi_=OK_GRI, k=2.5)
    s += daire(40, 36, 5, KIRMIZI)
    for r in (12, 22, 32):
        s += yol(f'M{40 + r * 0.7:.1f} {36 - r * 0.7:.1f} A{r} {r} 0 0 1 {40 + r * 0.7:.1f} {36 + r * 0.7:.1f}', cizgi_=KIRMIZI, k=2)
    s += yol('M80 36 H168', cizgi_=KIRMIZI, k=2, ek=f' stroke-dasharray="6 5" marker-end="url(#o{KIRMIZI[1:]})"')
    s += dik(178, 22, 30, 52, ACIK_GRI, GRI, 2.5, 5) + dik(183, 28, 20, 32, ACIK_MAVI)
    s += daire(193, 67, 3, GRI)
    s += yazi(40, 96, 'gönderen', 9.5, OK_GRI) + yazi(193, 92, 'alan', 9.5, OK_GRI)
    return s, 'iletmek, aktarmak (birinden ötekine)'


def rigid():
    s = ''
    for x in (14, 104):
        s += yol(f'M{x} 60 l8 14 h-16 Z', ACIK_GRI, OK_GRI, 2)
        s += yol(f'M{x + 104 - 0} 60 l8 14 h-16 Z', ACIK_GRI, OK_GRI, 2) if False else ''
    s = yol('M22 62 l9 14 h-18 Z', ACIK_GRI, OK_GRI, 2) + yol('M98 62 l9 14 h-18 Z', ACIK_GRI, OK_GRI, 2)
    s += dik(14, 54, 92, 8, '#94a3b8', GRI, 2)
    s += dik(50, 34, 20, 20, ACIK_KIRMIZI, KIRMIZI, 2) + yazi(60, 48, 'yük', 8.5, KIRMIZI)
    s += yazi(60, 96, 'katı: bükülmez', 10.5, GRI, kalin=True)
    s += yol('M142 62 l9 14 h-18 Z', ACIK_GRI, OK_GRI, 2) + yol('M218 62 l9 14 h-18 Z', ACIK_GRI, OK_GRI, 2)
    s += yol('M134 58 Q180 92 226 58', cizgi_='#f59e0b', k=7)
    s += dik(170, 52, 20, 20, ACIK_KIRMIZI, KIRMIZI, 2) + yazi(180, 66, 'yük', 8.5, KIRMIZI)
    s += yazi(180, 96, 'esnek: bükülür', 10, OK_GRI)
    return s, 'katı, sert, esnemez'


def porous():
    s = dik(70, 40, 100, 42, '#e7e5e4', '#78716c', 2.5, 8)
    for x, y, r in ((84, 52, 4), (100, 64, 5), (118, 50, 3.5), (132, 70, 4), (150, 54, 5), (92, 74, 3), (160, 72, 3), (140, 46, 2.5), (112, 70, 3), (126, 58, 2.5)):
        s += daire(x, y, r, '#fff', '#a8a29e', 1.2)
    for x in (90, 120, 150):
        s += damla(x, 16) + ok(x, 22, x, 36, MAVI, 2)
    s += damla(120, 96, 3.5)
    s += yazi(204, 64, 'delikli', 10.5, KAHVE, kalin=True)
    s += yazi(36, 64, 'su geçer', 9.5, MAVI)
    return s, 'gözenekli (küçük deliklerle dolu)'


def extend():
    s = dik(30, 26, 70, 14, ACIK_GRI, OK_GRI, 2, 3) + yazi(20, 37, 'önce', 9.5, OK_GRI, 'end') if False else ''
    s = yazi(26, 38, 'önce', 9.5, OK_GRI, 'end') + dik(32, 28, 70, 14, ACIK_GRI, OK_GRI, 2, 3)
    s += yazi(26, 76, 'sonra', 9.5, OK_GRI, 'end') + dik(32, 66, 70, 14, ACIK_GRI, OK_GRI, 2, 3)
    s += dik(102, 66, 110, 14, ACIK_YESIL, YESIL, 2, 3)
    s += ok(108, 56, 206, 56, YESIL, 3)
    s += cizgi(102, 24, 102, 90, OK_GRI, 1.2, ' stroke-dasharray="3 3"')
    return s, 'uzatmak, genişletmek (daha uzun yapmak)'


def evolve():
    s = ok(14, 84, 226, 84, OK_GRI, 2)
    s += daire(30, 60, 9, ACIK_YESIL, YESIL, 2)
    s += _balik(84, 60, ACIK_YESIL, YESIL, 0.8)
    s += _balik(146, 56, ACIK_YESIL, YESIL, 0.9)
    s += yol('M138 64 l-4 12 M156 64 l4 12', cizgi_=YESIL, k=2.5)
    s += yol('M190 60 Q206 46 222 58 L226 52 M200 64 l-4 14 M214 64 l4 14', cizgi_=YESIL, k=2.5)
    s += '<ellipse cx="206" cy="58" rx="16" ry="8" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/>' + daire(218, 55, 1.8, YESIL)
    for x in (48, 112, 174):
        s += ok(x, 40, x + 12, 40, OK_GRI, 2)
    s += yazi(120, 98, 'milyonlarca yıl', 9.5, OK_GRI)
    return s, 'evrimleşmek (nesiller boyu yavaşça değişmek)'


def enzyme():
    s = yol('M20 30 H80 V44 L66 56 L80 68 V82 H20 Z', ACIK_MAVI, MAVI, 2.5)
    s += yazi(42, 60, 'enzim', 9.5, KOYU_MAVI, kalin=True)
    s += yol('M100 44 L86 56 L100 68 H124 V44 Z', ACIK_SARI, SARI, 2) + cizgi(112, 44, 112, 68, SARI, 2, ' stroke-dasharray="3 2"')
    s += ok(104, 30, 86, 42, OK_GRI, 2) if False else ''
    s += ok(132, 56, 160, 56, OK_GRI, 3)
    s += yol('M176 30 L168 38 L176 46 H190 V30 Z', ACIK_SARI, SARI, 2) + yol('M190 66 V82 H204 L212 74 L204 66 Z', ACIK_SARI, SARI, 2)
    s += yazi(108, 90, 'kilit-anahtar', 9, OK_GRI) + yazi(196, 98, 'hızla ayrıldı', 9, SARI)
    return s, 'enzim (tepkimeyi hızlandıran protein)'


def distinguish():
    s = ''
    for x, nokta in ((64, False), (176, True)):
        s += '<ellipse cx="%d" cy="58" rx="34" ry="24" fill="#fde68a" stroke="#d97706" stroke-width="2.5"/>' % x
        if nokta:
            s += daire(x + 10, 52, 5, KIRMIZI)
    s += daire(186, 52, 18, 'none', GRI, 3.5) + cizgi(199, 65, 214, 82, GRI, 5)
    s += yazi(120, 64, '≠', 22, KIRMIZI, kalin=True)
    s += yazi(120, 100, 'farkı görmek', 10.5, KIRMIZI, kalin=True)
    return s, 'ayırt etmek (iki şeyin farkını görmek)'


def _harita(x, y, w, h):
    return yol(f'M{x} {y + 8} Q{x + w * 0.3} {y - 6} {x + w * 0.6} {y + 4} Q{x + w} {y} {x + w - 4} {y + h * 0.5} Q{x + w + 4} {y + h} {x + w * 0.5} {y + h - 2} Q{x + 6} {y + h + 4} {x + 4} {y + h * 0.6} Z', ACIK_YESIL, YESIL, 2)


def widespread():
    s = _harita(14, 16, 92, 64) + _harita(134, 16, 92, 64)
    for dx, dy in ((20, 26), (26, 32), (16, 36)):
        s += daire(14 + dx, 16 + dy, 3.5, KIRMIZI)
    for dx, dy in ((16, 20), (36, 14), (60, 22), (78, 34), (24, 44), (48, 40), (70, 52), (32, 58), (54, 60), (84, 18), (44, 26), (64, 36)):
        s += daire(134 + dx, 16 + dy, 3.5, KIRMIZI)
    s += yazi(60, 97, 'tek yerde', 10, OK_GRI) + yazi(180, 97, 'her yerde: yaygın', 10.5, KIRMIZI, kalin=True)
    return s, 'yaygın (geniş alana yayılmış)'


def alloy():
    s = dik(14, 40, 44, 32, '#fdba74', '#c2410c', 2.5, 3) + yazi(36, 88, 'bakır', 9.5, '#c2410c')
    s += yazi(70, 62, '+', 18, GRI, kalin=True)
    s += dik(84, 40, 44, 32, '#e2e8f0', '#64748b', 2.5, 3) + yazi(106, 88, 'kalay', 9.5, '#64748b')
    s += ok(136, 56, 160, 56, OK_GRI, 3)
    s += dik(170, 36, 56, 40, '#fcd34d', '#a16207', 2.5, 3)
    for x, y in ((178, 44), (194, 52), (210, 44), (184, 64), (204, 66), (218, 58)):
        s += daire(x, y, 2.5, '#c2410c') + daire(x + 6, y + 4, 2, '#64748b')
    s += yazi(198, 92, 'bronz', 10.5, '#a16207', kalin=True)
    return s, 'alaşım (metallerin karışımı)'


def renewable():
    s = daire(120, 54, 38, 'none', YESIL, 3, ' stroke-dasharray="150 30"')
    s += ok(150, 30, 144, 24, YESIL, 3) + ok(90, 78, 96, 84, YESIL, 3)
    s += daire(120, 54, 14, ACIK_SARI, SARI, 2.5)
    for i in range(8):
        a = i * math.pi / 4
        s += cizgi(120 + 18 * math.cos(a), 54 + 18 * math.sin(a), 120 + 24 * math.cos(a), 54 + 24 * math.sin(a), SARI, 2)
    s += yazi(36, 58, 'kullan', 10, OK_GRI) + yazi(206, 58, 'yine gelir', 10, YESIL, kalin=True)
    return s, 'yenilenebilir (bitmeyen, kendini yenileyen)'


def permanent():
    s = ok(40, 30, 226, 30, OK_GRI, 2) + ok(40, 72, 226, 72, OK_GRI, 2)
    s += yazi(34, 34, 'geçici', 9.5, OK_GRI, 'end') + yazi(34, 76, 'kalıcı', 10, YESIL, 'end', True)
    s += dik(44, 22, 60, 16, ACIK_GRI, '#94a3b8', 2, 3) + dik(104, 22, 20, 16, '#f1f5f9', '#cbd5e1', 1.5, 3, ' stroke-dasharray="3 3"')
    s += dik(44, 64, 172, 16, ACIK_YESIL, YESIL, 2.5, 3)
    s += yazi(130, 97, 'zaman geçse de kalır', 9.5, YESIL)
    return s, 'kalıcı, sürekli (geçmeyen)'


def _yuz(x, y, r, dolgu, renk):
    s = daire(x, y, r, dolgu, renk, 2)
    s += yol(f'M{x - r} {y - r * 0.2} Q{x - r * 0.6} {y - r * 1.3} {x} {y - r * 1.05} Q{x + r * 0.6} {y - r * 1.3} {x + r} {y - r * 0.2} Q{x} {y - r * 0.7} {x - r} {y - r * 0.2} Z', KAHVE)
    s += daire(x - r * 0.35, y, r * 0.1, GRI) + daire(x + r * 0.35, y, r * 0.1, GRI)
    s += yol(f'M{x - r * 0.35} {y + r * 0.4} Q{x} {y + r * 0.65} {x + r * 0.35} {y + r * 0.4}', cizgi_=GRI, k=2)
    return s


def resemble():
    s = _yuz(66, 52, 28, '#fde68a', SARI) + _yuz(176, 60, 19, '#fde68a', SARI)
    s += yazi(124, 66, '≈', 26, MAVI, kalin=True)
    s += yazi(66, 97, 'anne', 9.5, OK_GRI) + yazi(176, 97, 'çocuk', 9.5, OK_GRI)
    return s, 'benzemek (birbirine benzer olmak)'


def presence():
    s = _beher(80, 20, 80, 72, 50)
    s += mikrop(110, 62, 8) + mikrop(132, 74, 6)
    s += yol('M180 52 l10 12 l22 -26', cizgi_=YESIL, k=5)
    s += yazi(196, 88, 'var', 11, YESIL, kalin=True)
    return s, 'varlık, bulunma (orada olması)'


def absence():
    s = _beher(80, 20, 80, 72, 50)
    s += daire(116, 66, 9, 'none', '#94a3b8', 1.6, ' stroke-dasharray="3 3"')
    s += yol('M182 34 l26 26 m0 -26 l-26 26', cizgi_=KIRMIZI, k=5)
    s += yazi(196, 88, 'yok', 11, KIRMIZI, kalin=True)
    return s, 'yokluk, bulunmama (orada olmaması)'


def rapid():
    s = ''
    for i, y in enumerate((38, 50, 62)):
        s += cizgi(16 + i * 6, y, 70, y, '#94a3b8', 3)
    s += daire(92, 50, 16, ACIK_KIRMIZI, KIRMIZI, 2.5)
    s += ok(112, 50, 150, 50, KIRMIZI, 3)
    s += _saat(190, 48, 24)
    s += yazi(190, 88, '1 saniyede', 10.5, KIRMIZI, kalin=True)
    return s, 'hızlı, çabuk (kısa sürede)'


def protein():
    renk = (KIRMIZI, MAVI, YESIL, SARI, '#7c3aed')
    s = ''
    noktalar = [(14 + i * 13, 40) for i in range(7)]
    for i, (x, y) in enumerate(noktalar):
        if i:
            s += cizgi(noktalar[i - 1][0], y, x, y, OK_GRI, 2)
        s += daire(x, y, 5.5, '#fff', renk[i % 5], 2.5)
    s += yazi(54, 64, 'amino asit zinciri', 9, OK_GRI)
    s += ok(108, 40, 134, 40, OK_GRI, 3)
    yolu = [(160, 30), (176, 22), (194, 28), (198, 44), (184, 52), (168, 48), (164, 64), (180, 74), (198, 68), (214, 56), (212, 38)]
    for i, (x, y) in enumerate(yolu):
        if i:
            s += cizgi(yolu[i - 1][0], yolu[i - 1][1], x, y, OK_GRI, 2)
    for i, (x, y) in enumerate(yolu):
        s += daire(x, y, 5, '#fff', renk[i % 5], 2.5)
    s += yazi(188, 94, 'katlanmış protein', 9.5, GRI, kalin=True)
    return s, 'protein (katlanmış amino asit zinciri)'


def immune():
    s = daire(120, 48, 26, ACIK_YESIL, YESIL, 3)
    for i in range(8):
        a = i * math.pi / 4
        x0, y0 = 120 + 26 * math.cos(a), 48 + 26 * math.sin(a)
        x1, y1 = 120 + 34 * math.cos(a), 48 + 34 * math.sin(a)
        s += cizgi(x0, y0, x1, y1, MAVI, 2)
        p = a + math.pi / 2
        s += cizgi(x1, y1, x1 + 4 * math.cos(a + 0.6), y1 + 4 * math.sin(a + 0.6), MAVI, 2) + cizgi(x1, y1, x1 + 4 * math.cos(a - 0.6), y1 + 4 * math.sin(a - 0.6), MAVI, 2)
    s += yazi(120, 52, 'sağlam', 10, KOYU_YESIL, kalin=True)
    s += mikrop(30, 22, 7) + yol('M42 26 L72 38 L44 50', cizgi_=KIRMIZI, k=2, ek=f' stroke-dasharray="4 3" marker-end="url(#o{KIRMIZI[1:]})"')
    s += mikrop(212, 72, 7) + yol('M198 70 L168 60 L196 48', cizgi_=KIRMIZI, k=2, ek=f' stroke-dasharray="4 3" marker-end="url(#o{KIRMIZI[1:]})"')
    s += yazi(120, 98, 'mikrop etki edemez', 9.5, YESIL)
    return s, 'bağışık (hastalıktan etkilenmeyen)'


def fertile():
    s = dik(10, 70, 104, 14, '#78350f') + dik(126, 70, 104, 14, '#d6b48a')
    for x in (24, 50, 76, 100):
        s += bitki(x, 70, YESIL, boy=1.0)
    s += yol('M140 76 l10 4 l6 -6 m30 2 l8 6 l10 -4 m14 -2 l8 6', cizgi_='#92400e', k=1.5)
    s += bitki(178, 70, '#a16207', solgun=True, boy=0.7)
    s += yazi(62, 97, 'verimli: bol ürün', 10, YESIL, kalin=True) + yazi(178, 97, 'verimsiz', 10, KAHVE)
    return s, 'verimli (bol ürün veren toprak)'


def microscopic():
    s = dik(28, 76, 60, 8, OK_GRI) + dik(52, 26, 10, 50, ACIK_GRI, OK_GRI, 2)
    s += dik(46, 14, 22, 14, GRI) + dik(36, 58, 44, 4, '#94a3b8')
    s += daire(58, 56, 1.5, KIRMIZI)
    s += yol('M62 56 L152 24 M62 56 L152 84', cizgi_='#cbd5e1', k=1.2, ek=' stroke-dasharray="3 3"')
    s += daire(186, 54, 36, '#f0fdf4', GRI, 3)
    for x, y in ((170, 40), (198, 46), (180, 66), (204, 66)):
        s += f'<ellipse cx="{x}" cy="{y}" rx="9" ry="5" fill="{ACIK_YESIL}" stroke="{YESIL}" stroke-width="1.6" transform="rotate(25 {x} {y})"/>'
    s += yazi(58, 97, 'gözle: nokta', 9.5, OK_GRI)
    return s, 'mikroskobik (gözle görülmeyecek kadar küçük)'


def magnitude():
    s = cizgi(14, 46, 226, 46, '#cbd5e1', 1.2) + cizgi(14, 46, 226, 46, '#cbd5e1', 1)
    d = 'M14 46'
    for i in range(10):
        x = 18 + i * 9
        d += f' L{x} {46 + (6 if i % 2 else -6)}'
    d += ' L110 46'
    for i in range(10):
        x = 116 + i * 10
        h = 34 * math.sin(math.pi * (i + 1) / 11)
        d += f' L{x} {46 + (h if i % 2 else -h):.1f}'
    d += ' L226 46'
    s += yol(d, cizgi_=KIRMIZI, k=2)
    s += yazi(58, 72, 'küçük', 10, OK_GRI) + yazi(170, 97, 'büyük: şiddetli deprem', 10, KIRMIZI, kalin=True)
    return s, 'büyüklük, şiddet (ne kadar büyük)'


def range_():
    s = cizgi(20, 60, 220, 60, OK_GRI, 2)
    for i, x in enumerate(range(20, 221, 25)):
        s += cizgi(x, 55, x, 65, OK_GRI, 2) + yazi(x, 80, str(i * 5), 9, OK_GRI)
    s += dik(70, 52, 100, 16, ACIK_MAVI, MAVI, 2.5, 3)
    s += yol('M70 40 V30 H170 V40', cizgi_=MAVI, k=2.5)
    s += yazi(70, 24, 'en az', 9.5, MAVI) + yazi(170, 24, 'en çok', 9.5, MAVI)
    s += yazi(120, 98, '10 ile 30 arası', 10.5, MAVI, kalin=True)
    return s, 'aralık (en azdan en çoğa)'


def pattern():
    s = ''
    sekil = ('d', 'k', 'd', 'k', 'd', 'k')
    for i, t in enumerate(sekil):
        x = 22 + i * 32
        if t == 'd':
            s += daire(x, 50, 11, ACIK_MAVI, MAVI, 2.5)
        else:
            s += dik(x - 11, 39, 22, 22, ACIK_SARI, SARI, 2.5, 2)
    s += dik(206, 37, 26, 26, '#fff', OK_GRI, 2, 4, ' stroke-dasharray="4 3"') + yazi(219, 56, '?', 14, GRI, kalin=True)
    s += yol('M16 72 Q38 86 60 72', cizgi_=OK_GRI, k=1.5) + yol('M80 72 Q102 86 124 72', cizgi_=OK_GRI, k=1.5) + yol('M144 72 Q166 86 188 72', cizgi_=OK_GRI, k=1.5)
    s += yazi(120, 100, 'aynı düzen tekrar eder', 10, GRI)
    return s, 'örüntü (tekrar eden düzen)'


def variety():
    renkler = ((KIRMIZI, ACIK_KIRMIZI), (SARI, ACIK_SARI), (MAVI, ACIK_MAVI), ('#7c3aed', '#ddd6fe'), (YESIL, ACIK_YESIL), ('#db2777', '#fbcfe8'))
    s = cizgi(10, 84, 230, 84, KAHVE, 2)
    for i, (r, a) in enumerate(renkler):
        x = 28 + i * 37
        s += cizgi(x, 84, x, 48, YESIL, 2.5)
        n = 4 + i
        for j in range(n):
            ang = j * 2 * math.pi / n
            s += daire(x + 9 * math.cos(ang), 38 + 9 * math.sin(ang), 5 + (i % 3), a, r, 1.5)
        s += daire(x, 38, 4, SARI if i != 1 else KAHVE)
    s += yazi(120, 98, 'birçok farklı çeşit', 10, GRI)
    return s, 'çeşitlilik (birçok farklı tür)'


def reveal():
    s = dik(74, 44, 92, 46, '#fff', OK_GRI, 2.5, 3)
    s += yol('M120 50 L126 62 L139 63 L129 71 L132 84 L120 77 L108 84 L111 71 L101 63 L114 62 Z', ACIK_SARI, SARI, 2)
    s += f'<rect x="70" y="14" width="100" height="22" rx="3" fill="#94a3b8" stroke="#334155" stroke-width="2.5" transform="rotate(-14 70 36)"/>'
    s += ok(190, 50, 190, 18, OK_GRI, 3)
    s += yazi(36, 72, 'gizli olan', 9.5, OK_GRI) + yazi(36, 84, 'görünür', 9.5, SARI, kalin=True)
    return s, 'ortaya çıkarmak (gizliyi göstermek)'


def excessive():
    s = _beher(80, 30, 80, 60, 60)
    s += yol('M82 32 Q84 22 100 26 Q120 18 140 26 Q156 22 158 32', ACIK_MAVI, MAVI, 2)
    for x, y in ((70, 50), (64, 70), (172, 46), (178, 66), (68, 88), (176, 86)):
        s += damla(x, y, 3.5)
    s += cizgi(76, 68, 164, 68, YESIL, 2.5, ' stroke-dasharray="6 4"')
    s += yazi(200, 72, 'gereken', 9.5, YESIL, 'start') if False else yazi(36, 66, 'gereken', 9.5, YESIL)
    s += yazi(204, 30, 'aşırı', 11, KIRMIZI, kalin=True)
    return s, 'aşırı, fazla (gerekenden çok)'


RESIMLER_30B = [
    ('consist_v', consist), ('component_n', component), ('vulnerable_adj', vulnerable), ('considerably_adv', considerably), ('slightly_adv', slightly),
    ('transmit_v', transmit), ('rigid_adj', rigid), ('porous_adj', porous), ('extend_v', extend), ('evolve_v', evolve),
    ('enzyme_term', enzyme), ('distinguish_v', distinguish), ('widespread_adj', widespread), ('alloy_term', alloy), ('renewable_adj', renewable),
    ('permanent_adj', permanent), ('resemble_v', resemble), ('presence_n', presence), ('absence_n', absence), ('rapid_adj', rapid),
    ('protein_term', protein), ('immune_adj', immune), ('fertile_adj', fertile), ('microscopic_adj', microscopic), ('magnitude_n', magnitude),
    ('range_n', range_), ('pattern_n', pattern), ('variety_n', variety), ('reveal_v', reveal), ('excessive_adj', excessive),
]



# ---------------------------------------------------------------- 30 Ara 11:00: 30 kelime daha (etki, yöntem, kanıt, kaynak)

def resistant():
    s = ''
    for i, x in enumerate((24, 24, 24)):
        y = 24 + i * 28
        s += mikrop(x, y, 6) + ok(36, y, 86, 34 + i * 20, KIRMIZI, 2.5)
        s += ok(96, 40 + i * 14, 118 - i * 6, 14 + i * 34, OK_GRI, 1.5) if False else ''
    s += yol('M120 22 L150 12 L180 22 V56 Q150 92 120 56 Z', ACIK_MAVI, MAVI, 3)
    s += bitki(150, 66, YESIL, boy=0.9)
    s += yol('M100 30 Q92 20 84 14 M100 54 Q90 54 84 62 M100 74 Q92 84 84 90', cizgi_=OK_GRI, k=1.5, ek=' stroke-dasharray="3 2"')
    s += yazi(208, 46, 'zarar', 10, YESIL, kalin=True) + yazi(208, 60, 'görmez', 10, YESIL, kalin=True)
    s += yazi(150, 98, 'mikroplar geri döner', 9.5, OK_GRI)
    return s, 'dirençli, dayanıklı (kolay etkilenmez)'


def effective():
    s = yazi(60, 16, 'ilaç A', 10, OK_GRI) + yazi(180, 16, 'ilaç B', 10, YESIL, kalin=True)
    for i in range(6):
        s += mikrop(30 + (i % 3) * 30, 36 + (i // 3) * 26, 6)
    s += mikrop(150, 50, 6)
    for x, y in ((180, 36), (210, 62), (174, 70)):
        s += yol(f'M{x - 5} {y - 5} L{x + 5} {y + 5} M{x + 5} {y - 5} L{x - 5} {y + 5}', cizgi_=YESIL, k=3)
    s += cizgi(120, 22, 120, 92, ACIK_GRI, 2)
    s += yazi(60, 96, 'işe yaramadı', 9.5, OK_GRI) + yazi(180, 96, 'işe yaradı', 9.5, YESIL, kalin=True)
    return s, 'etkili (işe yarayan)'


def rarely():
    s = yazi(120, 14, 'bir ay', 9.5, OK_GRI)
    for i in range(30):
        x = 22 + (i % 10) * 20
        y = 22 + (i // 10) * 20
        s += dik(x, y, 16, 16, ACIK_SARI if i == 17 else '#fff', SARI if i == 17 else ACIK_GRI, 1.5, 2)
    s += daire(30 + 7 * 20 - 2 + 2, 52 + 0, 3, SARI)
    s += yazi(120, 96, 'ayda yalnız bir kez', 10.5, SARI, kalin=True)
    return s, 'nadiren (çok seyrek)'


def method():
    s = yazi(120, 20, 'adım adım yapılan yol', 10, GRI)
    for i, (ad, renk, acik) in enumerate((('tart', MAVI, ACIK_MAVI), ('karıştır', SARI, ACIK_SARI), ('ısıt', KIRMIZI, ACIK_KIRMIZI), ('ölç', YESIL, ACIK_YESIL))):
        x = 10 + i * 58
        s += dik(x, 34, 48, 34, acik, renk, 2, 6)
        s += yazi(x + 24, 47, str(i + 1), 9, renk, kalin=True) + yazi(x + 24, 61, ad, 9.5, renk, kalin=True)
        if i < 3:
            s += ok(x + 49, 51, x + 57, 51, OK_GRI, 2)
    s += yazi(120, 90, 'hep aynı sırayla', 9.5, OK_GRI)
    return s, 'yöntem (bir işi yapma yolu)'


def allow():
    s = dik(12, 20, 70, 72, ACIK_GRI, OK_GRI, 2, 3)
    s += dik(82, 20, 10, 72, OK_GRI)
    s += yol('M92 20 L130 30 V82 L92 92 Z', '#fff', OK_GRI, 2)
    s += dik(150, 20, 78, 72, ACIK_YESIL, YESIL, 1.5, 3)
    s += ok(40, 56, 196, 56, YESIL, 4)
    s += daire(40, 56, 8, ACIK_SARI, SARI, 2)
    s += yazi(190, 36, 'geçebilirsin', 9.5, YESIL, kalin=True)
    return s, 'izin vermek, olanak tanımak'


def infer():
    # tepenin ardından duman yükselir; adam görmediği ateşi düşünür
    s = cizgi(10, 92, 230, 92, KAHVE, 2)
    s += yol('M62 72 Q54 62 62 54 Q70 46 62 38', cizgi_='#94a3b8', k=5)
    s += _bulut(64, 34, 0.55, '#e2e8f0', '#94a3b8') + _bulut(84, 18, 0.7, '#e2e8f0', '#94a3b8')
    s += yol('M14 92 Q60 40 106 92 Z', ACIK_YESIL, YESIL, 2)
    s += yazi(128, 18, 'duman', 9.5, OK_GRI, kalin=True)
    s += _cop_adam(140, 92, GRI, 1.0)
    s += daire(150, 44, 2.5, '#fff', OK_GRI, 1.5) + daire(158, 36, 3.5, '#fff', OK_GRI, 1.5)
    s += '<ellipse cx="192" cy="28" rx="26" ry="18" fill="#fff" stroke="#475569" stroke-width="2"/>'
    s += yol('M192 42 Q178 32 187 16 Q189 26 194 24 Q204 32 192 42 Z', '#fdba74', KIRMIZI, 2)
    s += yazi(194, 76, 'öyleyse ateş var', 9, KIRMIZI, kalin=True)
    return s, 'sonuç çıkarmak (ipucundan anlamak)'


def originate():
    s = daire(40, 60, 13, ACIK_SARI, SARI, 2.5)
    s += cizgi(40, 40, 40, 30, SARI, 2) + yazi(40, 24, 'başlangıç', 9.5, SARI, kalin=True)
    for i, x in enumerate((80, 120, 160, 200)):
        s += daire(x, 60, 7 + i * 2, ACIK_MAVI, MAVI, 2)
    s += ok(56, 60, 70, 60, OK_GRI, 2.5)
    s += yol('M40 76 Q120 104 200 78', cizgi_=OK_GRI, k=1.5, ek=' stroke-dasharray="4 3"')
    s += yazi(150, 38, 'hepsi buradan doğdu', 9.5, OK_GRI)
    return s, 'kaynaklanmak, ilk olarak buradan başlamak'


def alter():
    s = dik(26, 34, 50, 40, ACIK_MAVI, MAVI, 2.5, 3)
    s += ok(92, 54, 134, 54, OK_GRI, 3)
    s += yol('M150 74 V44 L174 32 L198 44 V74 Z', ACIK_MAVI, MAVI, 2.5)
    s += yazi(51, 90, 'önce', 9.5, OK_GRI) + yazi(174, 90, 'sonra: biraz farklı', 9.5, MAVI, kalin=True)
    s += yazi(113, 44, 'değiştir', 9.5, OK_GRI)
    return s, 'değiştirmek (biçimini başka yapmak)'


def affect():
    s = daire(40, 30, 14, ACIK_SARI, SARI, 2.5)
    for i in range(8):
        a = i * math.pi / 4
        s += cizgi(40 + 18 * math.cos(a), 30 + 18 * math.sin(a), 40 + 24 * math.cos(a), 30 + 24 * math.sin(a), SARI, 2)
    s += ok(62, 44, 92, 64, SARI, 3)
    s += cizgi(100, 88, 226, 88, KAHVE, 2)
    s += bitki(120, 88, YESIL) + ok(150, 60, 176, 60, OK_GRI, 2.5) + bitki(200, 88, YESIL, solgun=True)
    s += yazi(40, 70, 'sıcak', 9.5, SARI)
    s += yazi(200, 100, 'değişti', 9.5, KAHVE, kalin=True)
    return s, 'etkilemek (bir şeyde değişiklik yapmak)'


def determine():
    s = _beher(28, 34, 46, 54, 34)
    s += cizgi(52, 18, 52, 64, KIRMIZI, 3) + daire(52, 70, 5, KIRMIZI)
    s += ok(88, 54, 118, 54, OK_GRI, 3)
    s += dik(128, 30, 92, 46, '#fff', GRI, 2.5, 5)
    s += yazi(174, 60, '37,2 °C', 15, GRI, kalin=True)
    s += yazi(174, 92, 'kesin değeri bulmak', 9.5, GRI)
    return s, 'belirlemek, saptamak (kesin olarak bulmak)'


def conventional():
    s = yazi(60, 16, 'alışılmış', 9.5, OK_GRI, kalin=True) + yazi(180, 16, 'yeni', 9.5, MAVI)
    s += _ampul_kor(60, 50, False)
    s += dik(160, 34, 40, 46, ACIK_MAVI, MAVI, 2, 6)
    for i in range(3):
        s += cizgi(166, 44 + i * 10, 194, 44 + i * 10, MAVI, 2)
    s += cizgi(120, 24, 120, 92, ACIK_GRI, 2)
    s += yazi(60, 96, 'herkesin bildiği', 9.5, OK_GRI) + yazi(180, 96, 'LED panel', 9.5, MAVI)
    return s, 'geleneksel, alışılagelmiş'


def _ampul_kor(x, y, yanik=True):
    s = daire(x, y - 6, 18, ACIK_SARI if yanik else '#fef3c7', SARI, 2.5)
    s += dik(x - 9, y + 10, 18, 14, ACIK_GRI, OK_GRI, 2, 2)
    s += yol(f'M{x - 6} {y - 2} l4 -8 l4 8 l4 -8', cizgi_=SARI, k=1.5)
    return s


def consequence():
    # çalışmadan sınava girmek → düşük not
    s = _kitap(46, 40) + yol('M18 30 L74 72 M74 30 L18 72', cizgi_=KIRMIZI, k=3)
    s += yazi(46, 92, 'çalışmadı', 10, OK_GRI)
    s += ok(90, 54, 128, 54, OK_GRI, 3)
    s += dik(146, 18, 56, 66, '#fff', OK_GRI, 2, 3)
    s += cizgi(154, 30, 194, 30, ACIK_GRI, 2) + cizgi(154, 38, 184, 38, ACIK_GRI, 2)
    s += yazi(174, 70, '30', 22, KIRMIZI, kalin=True)
    s += '<ellipse cx="174" cy="62" rx="20" ry="15" fill="none" stroke="#b91c1c" stroke-width="2"/>'
    s += yazi(174, 98, 'kötü sonuç', 10, KIRMIZI, kalin=True)
    return s, 'sonuç (çoğu kez olumsuz netice)'


def capable():
    s = cizgi(20, 90, 220, 90, OK_GRI, 2)
    s += dik(44, 30, 10, 60, OK_GRI) + cizgi(49, 30, 130, 30, OK_GRI, 4) + cizgi(120, 30, 120, 54, OK_GRI, 1.5)
    s += dik(108, 54, 24, 20, ACIK_GRI, GRI, 2, 2) + yazi(120, 68, '5 t', 9, GRI, kalin=True)
    s += yol('M40 90 V78 H58 V90', OK_GRI)
    s += yol('M170 50 l10 10 l20 -24', cizgi_=YESIL, k=4)
    s += yazi(184, 82, 'kaldırabilir', 10, YESIL, kalin=True)
    return s, '-ebilecek güçte, yapabilen'


def reliable():
    s = ''
    for i in range(5):
        x = 26 + i * 38
        s += _saat(x, 44, 14)
        s += yol(f'M{x - 6} 72 l4 4 l8 -9', cizgi_=YESIL, k=3)
    s += yazi(120, 96, 'her seferinde doğru sonuç', 10, YESIL, kalin=True)
    s += yazi(120, 18, 'pzt   sal   çar   per   cum', 9, OK_GRI)
    return s, 'güvenilir (hep doğru çalışan)'


def roughly():
    s = yazi(70, 18, 'tam değer', 9.5, OK_GRI) + yazi(180, 18, 'kabaca', 9.5, MAVI, kalin=True)
    s += dik(26, 30, 90, 34, '#fff', OK_GRI, 2, 4) + yazi(71, 53, '98,7 kg', 13, OK_GRI)
    s += ok(122, 47, 140, 47, OK_GRI, 2.5)
    s += dik(146, 30, 70, 34, ACIK_MAVI, MAVI, 2.5, 4) + yazi(181, 53, '~100', 14, MAVI, kalin=True)
    s += yazi(120, 88, 'aşağı yukarı, yaklaşık', 10, GRI)
    return s, 'kabaca, aşağı yukarı'


def impact():
    s = cizgi(10, 84, 230, 84, KAHVE, 3)
    s += yol('M80 84 Q120 108 160 84', '#e7e5e4', KAHVE, 2)
    s += daire(60, 26, 10, '#d6d3d1', '#57534e', 2)
    s += yol('M48 18 L30 4 M52 30 L32 24 M58 14 L48 2', cizgi_=SARI, k=2)
    s += ok(70, 36, 108, 74, '#57534e' if False else OK_GRI, 3)
    for a in (-60, -30, 0, 30, 60):
        r = math.radians(a - 90)
        s += cizgi(120 + 14 * math.cos(r), 80 + 14 * math.sin(r), 120 + 26 * math.cos(r), 80 + 26 * math.sin(r), KIRMIZI, 2.5)
    s += yazi(190, 44, 'çarpma ve', 10, KIRMIZI, kalin=True) + yazi(190, 58, 'güçlü etki', 10, KIRMIZI, kalin=True)
    return s, 'çarpma; güçlü etki'


def evidence():
    s = yol('M24 40 Q24 22 46 22 Q68 22 68 44 Q68 66 46 66 Q24 66 24 44 Z', '#fff', OK_GRI, 2.5)
    s += cizgi(62, 60, 84, 84, OK_GRI, 6)
    for r in (4, 8, 12):
        s += f'<ellipse cx="46" cy="44" rx="{r}" ry="{r * 1.3:.1f}" fill="none" stroke="{KAHVE}" stroke-width="1.5"/>'
    s += yazi(46, 98, 'parmak izi', 9.5, KAHVE)
    s += ok(98, 48, 132, 48, OK_GRI, 3)
    s += dik(142, 22, 80, 54, '#fff', GRI, 2, 3)
    s += yazi(182, 40, 'iddia', 10, GRI) + yol('M168 52 l8 8 l16 -16', cizgi_=YESIL, k=3.5)
    s += yazi(182, 94, 'iddiayı doğrular', 9.5, YESIL, kalin=True)
    return s, 'kanıt (doğruluğu gösteren şey)'


def device():
    s = dik(30, 20, 100, 66, ACIK_GRI, GRI, 2.5, 6)
    s += dik(40, 30, 52, 30, '#fff', GRI, 2, 2) + yol('M44 52 L54 40 L64 48 L74 36 L86 44', cizgi_=YESIL, k=2)
    s += daire(110, 38, 8, '#fff', GRI, 2) + daire(110, 64, 6, ACIK_KIRMIZI, KIRMIZI, 2)
    s += dik(44, 68, 44, 8, OK_GRI, rx=2)
    s += yol('M130 60 Q160 60 170 80 Q180 96 210 90', cizgi_=OK_GRI, k=3)
    s += yazi(184, 40, 'belli bir iş', 9.5, OK_GRI) + yazi(184, 52, 'için alet', 9.5, OK_GRI)
    return s, 'cihaz, aygıt'


def contribute():
    s = _beher(150, 22, 60, 58, 40)
    s += yazi(180, 96, 'toplam', 9.5, MAVI, kalin=True)
    for i, y in enumerate((30, 56, 82)):
        s += damla(30, y - 6, 5)
        s += ok(42, y - 6, 136, 40 + i * 12, OK_GRI, 2)
    s += yazi(84, 16, 'her biri biraz katar', 9.5, OK_GRI)
    return s, 'katkıda bulunmak (bir paya katılmak)'


def concentrate():
    s = dik(14, 24, 90, 64, '#fff', OK_GRI, 2, 4)
    for x, y in ((24, 34), (90, 36), (34, 76), (80, 72), (56, 52), (22, 58), (94, 60), (60, 80)):
        s += daire(x, y, 4, ACIK_KIRMIZI, KIRMIZI, 1.5)
    s += ok(110, 56, 134, 56, OK_GRI, 3)
    s += dik(140, 24, 90, 64, '#fff', OK_GRI, 2, 4)
    s += daire(185, 56, 18, '#fff', KIRMIZI, 1, ' stroke-dasharray="3 2"')
    for i in range(8):
        a = i * math.pi / 4
        s += daire(185 + 9 * math.cos(a), 56 + 9 * math.sin(a), 4, ACIK_KIRMIZI, KIRMIZI, 1.5)
    s += yazi(60, 100, 'dağınık', 9.5, OK_GRI) + yazi(185, 100, 'bir yerde toplu', 9.5, KIRMIZI, kalin=True)
    return s, 'yoğunlaşmak, bir yerde toplanmak'


def withstand():
    for_ = ''
    for y in (24, 44, 64):
        for_ += yol(f'M10 {y} Q40 {y - 8} 70 {y} Q90 {y + 8} 110 {y}', cizgi_=MAVI, k=3)
    s = for_ + ok(110, 46, 132, 46, MAVI, 3)
    s += yazi(60, 90, 'büyük dalgalar', 9.5, MAVI)
    s += dik(140, 16, 40, 64, ACIK_GRI, GRI, 2.5) + dik(180, 16, 40, 64, ACIK_GRI, GRI, 2.5)
    s += yol('M196 30 l8 8 l14 -16', cizgi_=YESIL, k=3.5)
    s += yazi(180, 96, 'set yıkılmaz', 10, YESIL, kalin=True)
    return s, 'dayanmak (zarar görmeden katlanmak)'


def deplete():
    s = ''
    for i, h in enumerate((60, 40, 20, 4)):
        x = 22 + i * 54
        s += dik(x, 24, 30, 64, '#fff', OK_GRI, 2, 3) + dik(x + 2, 86 - h, 26, h, '#1f2937' if True else '', rx=2)
        if i < 3:
            s += ok(x + 34, 56, x + 50, 56, OK_GRI, 2)
    s += yazi(37, 18, 'petrol', 9.5, GRI) + yazi(199, 18, 'bitti', 10, KIRMIZI, kalin=True)
    s += yazi(120, 100, 'kullandıkça azalır', 9.5, OK_GRI)
    return s, 'tüketmek (kaynağı azaltıp bitirmek)'


def pathogen():
    s = mikrop(46, 46, 16) + daire(40, 42, 3, KIRMIZI) + daire(52, 50, 3, KIRMIZI)
    s += yazi(46, 86, 'mikrop', 9.5, KIRMIZI, kalin=True)
    s += ok(76, 46, 118, 46, KIRMIZI, 3)
    s += daire(160, 46, 20, '#fde7d4', KAHVE, 2)
    s += daire(153, 42, 2, GRI) + daire(167, 42, 2, GRI)
    s += yol('M152 58 Q160 50 168 58', cizgi_=GRI, k=2)
    s += dik(150, 22, 20, 6, ACIK_MAVI, MAVI, 1.5, 2)
    s += cizgi(186, 30, 200, 20, KIRMIZI, 2) + cizgi(188, 46, 204, 44, KIRMIZI, 2)
    s += yazi(160, 86, 'hastalanır', 9.5, KIRMIZI)
    return s, 'patojen (hastalık yapan mikrop)'


def improve():
    s = eksen(26, 88, 220, 14)
    s += yol('M30 80 L70 72 L110 58 L150 44 L190 24', cizgi_=YESIL, k=3)
    for x, y in ((30, 80), (70, 72), (110, 58), (150, 44), (190, 24)):
        s += daire(x, y, 4, ACIK_YESIL, YESIL, 2)
    s += yazi(70, 30, 'giderek daha iyi', 10, YESIL, kalin=True)
    s += yazi(120, 100, 'zaman', 9.5, OK_GRI)
    return s, 'geliştirmek, iyileştirmek'


def factor():
    s = bitki(120, 84, YESIL, boy=1.3)
    s += cizgi(80, 84, 160, 84, KAHVE, 3)
    s += daire(30, 24, 10, ACIK_SARI, SARI, 2) + yazi(30, 48, 'güneş', 9, SARI)
    s += damla(30, 72, 6) + yazi(30, 96, 'su', 9, MAVI)
    s += daire(210, 30, 8, '#fff', OK_GRI, 2) + yazi(210, 52, 'hava', 9, OK_GRI)
    s += dik(200, 66, 20, 12, '#d6d3d1', KAHVE, 1.5, 2) + yazi(210, 94, 'toprak', 9, KAHVE)
    s += ok(44, 28, 96, 42, SARI, 2) + ok(42, 68, 96, 66, MAVI, 2) + ok(198, 34, 146, 44, OK_GRI, 2) + ok(196, 72, 146, 70, KAHVE, 2)
    return s, 'etken (sonucu belirleyen şeylerden biri)'


def alternative():
    s = daire(30, 56, 8, ACIK_SARI, SARI, 2)
    s += yol('M40 56 H90', cizgi_=OK_GRI, k=3)
    s += yol('M90 56 Q120 56 130 30 H200', cizgi_=KIRMIZI, k=3) + yol('M90 56 Q120 56 130 82 H200', cizgi_=YESIL, k=3)
    s += yol('M196 24 l10 12 M206 24 l-10 12', cizgi_=KIRMIZI, k=3)
    s += ok(186, 82, 214, 82, YESIL, 3)
    s += yazi(160, 20, 'kapalı', 9.5, KIRMIZI) + yazi(160, 100, 'başka bir yol', 10, YESIL, kalin=True)
    return s, 'seçenek, başka bir yol'


def tissue():
    s = ''
    for r in range(3):
        for c in range(6):
            x = 34 + c * 30 + (15 if r % 2 else 0)
            y = 22 + r * 22
            s += f'<ellipse cx="{x}" cy="{y}" rx="14" ry="10" fill="{ACIK_KIRMIZI}" stroke="{KIRMIZI}" stroke-width="1.6"/>' + daire(x, y, 3.5, KIRMIZI)
    s += yazi(120, 96, 'benzer hücreler bir arada', 10, KIRMIZI, kalin=True)
    return s, 'doku (birlikte çalışan hücreler)'


def synthetic():
    s = bitki(50, 82, YESIL, boy=1.2) + cizgi(20, 82, 80, 82, KAHVE, 2)
    s += yazi(50, 98, 'doğal', 9.5, YESIL)
    s += cizgi(120, 18, 120, 92, ACIK_GRI, 2)
    s += dik(150, 40, 60, 40, ACIK_GRI, OK_GRI, 2, 4) + yazi(180, 64, 'fabrika', 9, OK_GRI)
    s += dik(160, 22, 8, 18, OK_GRI) + dik(188, 26, 8, 14, OK_GRI)
    s += yazi(180, 98, 'insan yapımı', 9.5, MAVI, kalin=True)
    return s, 'sentetik, yapay (insan yapımı)'


def drawback():
    s = cizgi(60, 20, 60, 84, OK_GRI, 3) + cizgi(20, 40, 100, 40, OK_GRI, 3)
    s += yol('M20 40 L10 62 H30 Z', ACIK_YESIL, YESIL, 2) + yol('M100 40 L90 62 H110 Z', ACIK_YESIL, YESIL, 2)
    s += yazi(20, 76, 'ucuz', 9, YESIL) + yazi(100, 76, 'hızlı', 9, YESIL)
    s += dik(44, 84, 32, 6, OK_GRI, rx=2)
    s += yazi(166, 38, 'ama:', 10, GRI, kalin=True)
    s += dik(132, 46, 68, 26, ACIK_KIRMIZI, KIRMIZI, 2, 4) + yazi(166, 64, 'çok gürültülü', 9.5, KIRMIZI, kalin=True)
    s += yazi(166, 92, 'olumsuz yanı', 9.5, KIRMIZI)
    return s, 'dezavantaj, sakınca (olumsuz yan)'


def conserve():
    s = dik(40, 20, 16, 40, ACIK_GRI, OK_GRI, 2, 2) + dik(44, 60, 8, 8, OK_GRI)
    s += yol('M48 68 V72', cizgi_=OK_GRI, k=2)
    s += damla(48, 82, 4)
    s += yazi(48, 100, 'musluğu kapat', 9.5, MAVI)
    s += ok(76, 50, 110, 50, OK_GRI, 3)
    s += _beher(134, 22, 70, 66, 58)
    s += yol('M160 56 l7 7 l14 -14', cizgi_=YESIL, k=3.5)
    s += yazi(169, 100, 'su korunur', 9.5, YESIL, kalin=True)
    return s, 'korumak, tasarruf etmek (boşa harcamamak)'


RESIMLER_30C = [
    ('resistant_adj', resistant), ('effective_adj', effective), ('rarely_adv', rarely), ('method_n', method), ('allow_v', allow),
    ('infer_v', infer), ('originate_v', originate), ('alter_v', alter), ('affect_v', affect), ('determine_v', determine),
    ('conventional_adj', conventional), ('consequence_n', consequence), ('capable_adj', capable), ('reliable_adj', reliable), ('roughly_adv', roughly),
    ('impact_n', impact), ('evidence_n', evidence), ('device_n', device), ('contribute_v', contribute), ('concentrate_v', concentrate),
    ('withstand_v', withstand), ('deplete_v', deplete), ('pathogen_term', pathogen), ('improve_v', improve), ('factor_n', factor),
    ('alternative_n', alternative), ('tissue_term', tissue), ('synthetic_adj', synthetic), ('drawback_n', drawback), ('conserve_v', conserve),
]


# ---------------------------------------------------------------- 30 Ara 12:00: 4. grup (bulgu, zaman, derece, tehlike)

def finding():
    s = _beher(24, 30, 40, 50, 30, ACIK_YESIL, YESIL)
    s += daire(112, 46, 22, '#e0f2fe', MAVI, 3) + cizgi(128, 62, 146, 80, MAVI, 5)
    for x, y in ((104, 42), (118, 50), (110, 54)):
        s += mikrop(x, y, 3.5)
    s += ok(70, 52, 86, 52, OK_GRI, 2)
    s += dik(160, 26, 64, 40, '#fff', YESIL, 2, 4) + yazi(192, 44, 'sonuç:', 9.5, YESIL)
    s += yazi(192, 58, 'mikrop var', 9.5, YESIL, kalin=True)
    s += yazi(192, 90, 'araştırmada bulunan', 9, OK_GRI)
    return s, 'bulgu (araştırmanın ortaya çıkardığı)'


def increasingly():
    s = cizgi(24, 92, 216, 92, OK_GRI, 2)
    for i, h in enumerate((8, 14, 24, 40, 64)):
        s += dik(36 + i * 36, 92 - h, 24, h, ACIK_YESIL, YESIL, 2)
    s += yol('M48 80 Q140 78 200 22', cizgi_=YESIL, k=2.5, ek=' stroke-dasharray="4 3"')
    s += yazi(72, 30, 'her yıl daha da çok', 9.5, YESIL, kalin=True)
    return s, 'giderek artan biçimde'


def eventually():
    s = yol('M20 84 Q50 40 80 70 Q110 98 130 56 Q150 18 176 46', cizgi_=ACIK_GRI, k=6)
    for x, y in ((40, 62), (80, 70), (128, 60)):
        s += daire(x, y, 3, OK_GRI)
    s += cizgi(196, 70, 196, 26, GRI, 2.5) + yol('M196 26 L220 33 L196 40 Z', ACIK_YESIL, YESIL, 2)
    s += ok(176, 46, 190, 60, OK_GRI, 2.5)
    s += yazi(26, 22, 'uzun yoldan sonra', 9.5, OK_GRI, 'start')
    s += yazi(206, 88, 'sonunda!', 10, YESIL, kalin=True)
    return s, 'sonunda, eninde sonunda'


def entirely():
    s = _pasta(60, 50, 32, 0.6, SARI, ACIK_SARI) + yazi(60, 98, 'kısmen', 9.5, OK_GRI)
    s += ok(104, 50, 132, 50, OK_GRI, 2.5)
    s += _pasta(178, 50, 32, 1, YESIL, ACIK_YESIL) + yazi(178, 54, '%100', 12, KOYU_YESIL, kalin=True)
    s += yazi(178, 98, 'tamamen', 10, YESIL, kalin=True)
    return s, 'tamamen, bütünüyle'


def suitable():
    s = dik(30, 30, 40, 44, ACIK_SARI, SARI, 2.5, 4) + daire(50, 46, 6, '#fff', SARI, 2) + dik(47, 50, 6, 12, '#fff', SARI, 1.5)
    s += yol('M80 48 H130', cizgi_=YESIL, k=4) + daire(140, 48, 10, ACIK_YESIL, YESIL, 3)
    s += yol('M80 48 V56 M90 48 V54', cizgi_=YESIL, k=3)
    s += yol('M170 40 l9 9 l17 -17', cizgi_=YESIL, k=4)
    s += yazi(184, 74, 'tam uyuyor', 10, YESIL, kalin=True)
    s += yazi(110, 92, 'bu iş için doğru', 9.5, OK_GRI)
    return s, 'uygun, elverişli (işe uyan)'


def evident():
    # kırık cam ve yerde top: ne olduğu apaçık
    s = cizgi(10, 92, 230, 92, KAHVE, 2)
    s += dik(40, 14, 80, 62, ACIK_MAVI, MAVI, 3) + cizgi(80, 14, 80, 76, MAVI, 3)
    s += yol('M52 30 L60 24 L66 34 L74 26 L72 40 L66 48 L58 44 L54 52 L48 40 Z', '#fff', GRI, 1.5)
    s += cizgi(60, 24, 54, 18, GRI, 1.5) + cizgi(74, 40, 78, 46, GRI, 1.5) + cizgi(54, 52, 50, 60, GRI, 1.5)
    for x, y in ((132, 88), (142, 90), (126, 90)):
        s += yol(f'M{x} {y} L{x + 4} {y - 5} L{x + 8} {y} Z', ACIK_MAVI, MAVI, 1.2)
    s += daire(176, 78, 13, '#fff', GRI, 2) + yol('M176 72 L182 76 L180 83 L172 83 L170 76 Z', GRI)
    s += yazi(180, 34, 'kim kırdı?', 9.5, OK_GRI) + yazi(180, 50, 'belli!', 11, KIRMIZI, kalin=True)
    return s, 'açık, belli, apaçık'


def estimate():
    s = _beher(26, 26, 64, 66, 54, '#fff', MAVI)
    for i in range(42):
        x = 35 + (i % 6) * 9.2
        y = 84 - (i // 6) * 8
        s += daire(x, y, 3.5, ACIK_SARI, SARI, 1.2)
    s += yol('M126 32 Q126 18 150 18 H196 Q216 18 216 32 V44 Q216 58 196 58 H150 L136 70 L140 58 Q126 58 126 44 Z', '#fff', OK_GRI, 2)
    s += yazi(171, 44, '≈ 50 tane?', 11, MAVI, kalin=True)
    s += yazi(171, 88, 'saymadan kestirmek', 9.5, OK_GRI)
    return s, 'tahmin etmek, kestirmek'


def deliberately():
    s = _hedef(186, 50, 30)
    s += daire(186, 50, 3, GRI)
    s += daire(36, 34, 8, ACIK_SARI, SARI, 2) + cizgi(36, 42, 36, 70, GRI, 3)
    s += cizgi(36, 70, 28, 90, GRI, 3) + cizgi(36, 70, 44, 90, GRI, 3) + cizgi(36, 50, 58, 48, GRI, 3)
    s += ok(64, 48, 176, 50, MAVI, 3)
    s += yazi(110, 30, 'nişan alıp bilerek', 10, MAVI, kalin=True)
    s += yazi(110, 92, 'kaza değil', 9.5, OK_GRI)
    return s, 'kasıtlı olarak, bilerek'


def refute():
    s = dik(18, 26, 92, 40, '#fff', OK_GRI, 2, 4) + yazi(64, 44, 'iddia:', 9.5, OK_GRI)
    s += yazi(64, 58, 'Dünya düzdür', 10, GRI, kalin=True)
    s += cizgi(22, 30, 106, 62, KIRMIZI, 3, ' opacity="0.55"') + cizgi(22, 62, 106, 30, KIRMIZI, 3, ' opacity="0.55"')
    s += ok(150, 46, 118, 46, YESIL, 3)
    s += daire(184, 46, 24, ACIK_MAVI, MAVI, 2.5) + yol('M170 38 Q180 30 190 38 Q196 48 186 54 Q174 54 170 38 Z', ACIK_YESIL, YESIL, 1.5)
    s += yazi(184, 90, 'kanıt', 10, YESIL, kalin=True)
    s += yazi(64, 90, 'yanlış çıktı', 9.5, KIRMIZI)
    return s, 'çürütmek (yanlış olduğunu kanıtlamak)'


def nearly():
    s = dik(24, 40, 170, 24, '#fff', OK_GRI, 2, 4) + dik(26, 42, 150, 20, ACIK_YESIL, rx=3)
    s += cizgi(194, 26, 194, 78, GRI, 2.5) + yazi(204, 34, 'son', 9.5, GRI, 'start')
    s += yazi(100, 56, '%95', 11, KOYU_YESIL, kalin=True)
    s += yazi(120, 92, 'az kaldı, tam değil', 10, OK_GRI)
    return s, 'neredeyse (tam değil, çok yakın)'


def lack():
    s = ''
    for r in range(2):
        for c in range(3):
            if (r, c) == (1, 1):
                s += dik(70 + c * 34, 22 + r * 34, 34, 34, '#fff', KIRMIZI, 2, 0, ' stroke-dasharray="4 3"')
            else:
                s += dik(70 + c * 34, 22 + r * 34, 34, 34, ACIK_MAVI, MAVI, 2)
    s += yazi(121, 77, '?', 16, KIRMIZI, kalin=True)
    s += yazi(196, 54, 'bir parça', 9.5, KIRMIZI)
    s += yazi(196, 66, 'yok', 10, KIRMIZI, kalin=True)
    return s, 'eksiklik, yokluk'


def identify():
    s = ''
    for i in range(5):
        x = 34 + i * 30
        s += mikrop(x, 58, 9, ACIK_GRI if i != 3 else ACIK_KIRMIZI, OK_GRI if i != 3 else KIRMIZI)
    s += daire(124, 58, 18, 'none', MAVI, 3) + cizgi(137, 71, 152, 86, MAVI, 5)
    s += ok(184, 30, 132, 50, KIRMIZI, 2.5)
    s += yazi(196, 24, 'bu o!', 10, KIRMIZI, kalin=True)
    s += yazi(70, 22, 'hangisi?', 9.5, OK_GRI)
    return s, 'belirlemek, teşhis etmek (hangisi olduğunu)'


def exhaust():
    s = dik(30, 34, 70, 36, '#fff', OK_GRI, 3, 4) + dik(100, 44, 8, 16, OK_GRI, rx=2)
    for i in range(4):
        s += dik(36 + i * 16, 40, 12, 24, ACIK_YESIL, YESIL, 1.5)
    s += yazi(66, 88, 'dolu', 9.5, YESIL)
    s += ok(118, 52, 142, 52, OK_GRI, 2.5)
    s += dik(150, 34, 60, 36, '#fff', KIRMIZI, 3, 4) + dik(210, 44, 8, 16, KIRMIZI, rx=2)
    s += dik(155, 40, 6, 24, ACIK_KIRMIZI, KIRMIZI, 1.5)
    s += yazi(180, 88, 'hepsi bitti', 9.5, KIRMIZI, kalin=True)
    return s, 'tüketmek, bitirmek (hepsini)'


def element():
    s = ''
    for i, (ad, renk, acik) in enumerate((('H', MAVI, ACIK_MAVI), ('O', KIRMIZI, ACIK_KIRMIZI), ('C', GRI, ACIK_GRI), ('Fe', KAHVE, ACIK_SARI))):
        x = 24 + i * 50
        s += dik(x, 24, 42, 46, acik, renk, 2.5, 3)
        s += yazi(x + 21, 54, ad, 18, renk, kalin=True)
        s += yazi(x + 8, 36, str((1, 8, 6, 26)[i]), 8.5, renk, 'start')
    s += yazi(120, 90, 'tek tür atomdan oluşan madde', 9.5, OK_GRI)
    return s, 'element (tek tür atom)'


def risk():
    s = yol('M20 50 H120 L130 96 H20 Z', '#e7e5e4', KAHVE, 2)
    s += daire(104, 30, 6, ACIK_SARI, SARI, 2) + cizgi(104, 36, 104, 48, GRI, 3)
    s += cizgi(104, 48, 98, 50, GRI, 3) + cizgi(104, 48, 112, 50, GRI, 3) + cizgi(104, 40, 114, 36, GRI, 3)
    s += yol('M150 20 L172 58 H128 Z', ACIK_SARI, SARI, 2.5) + yazi(150, 52, '!', 16, SARI, kalin=True)
    s += yazi(178, 80, 'kötü bir şey', 9.5, KIRMIZI)
    s += yazi(178, 92, 'olabilir', 9.5, KIRMIZI, kalin=True)
    return s, 'risk, tehlike (kötü olma olasılığı)'


def _yildiz(x, y, r, dolgu, renk):
    p = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        p.append(f'{x + rr * math.cos(a):.1f} {y + rr * math.sin(a):.1f}')
    return yol('M' + ' L'.join(p) + ' Z', dolgu, renk, 2)


def remarkable():
    s = ''
    for i in range(12):
        x = 30 + (i % 6) * 34
        y = 30 + (i // 6) * 40
        if i != 8:
            s += daire(x, y, 7, ACIK_GRI, OK_GRI, 1.5)
    s += _yildiz(98, 70, 18, ACIK_SARI, SARI)
    s += yazi(196, 96, 'göze çarpıyor', 9.5, SARI, kalin=True)
    return s, 'dikkate değer, olağanüstü'


def previous():
    s = ok(20, 70, 224, 70, OK_GRI, 2)
    for i, ad in enumerate(('1', '2', '3')):
        x = 50 + i * 64
        renk, acik = ((SARI, ACIK_SARI), (MAVI, ACIK_MAVI), (ACIK_GRI, '#f1f5f9'))[i]
        s += dik(x - 20, 34, 40, 28, acik, renk if i != 2 else OK_GRI, 2, 4) + yazi(x, 53, ad, 12, GRI, kalin=True)
    s += yazi(114, 88, 'şimdi', 9.5, MAVI)
    s += yazi(50, 88, 'önceki', 10, SARI, kalin=True)
    s += yazi(178, 88, 'sonraki', 9.5, OK_GRI)
    return s, 'önceki (bundan önce gelen)'


def _takvim(x, y, isaret):
    s = dik(x, y, 70, 56, '#fff', OK_GRI, 2, 3) + dik(x, y, 70, 12, ACIK_KIRMIZI, KIRMIZI, 2, 3)
    for i in range(10):
        cx, cy = x + 9 + (i % 5) * 13, y + 24 + (i // 5) * 16
        if i == isaret:
            s += daire(cx, cy, 6, 'none', KIRMIZI, 2)
        s += daire(cx, cy, 1.8, OK_GRI)
    return s


def postpone():
    s = _takvim(20, 24, 1) + yazi(55, 96, 'toplantı: salı', 9.5, OK_GRI)
    s += ok(98, 52, 136, 52, SARI, 3)
    s += _takvim(146, 24, 8) + yazi(181, 96, 'yeni gün: gelecek hafta', 9, SARI, kalin=True)
    return s, 'ertelemek (daha sonraya bırakmak)'


def phenomenon():
    s = ''
    for i, renk in enumerate((KIRMIZI, SARI, '#facc15', YESIL, MAVI, '#7c3aed')):
        r = 74 - i * 7
        s += yol(f'M{120 - r} 92 A{r} {r} 0 0 1 {120 + r} 92', cizgi_=renk, k=6)
    s += yol('M28 40 Q36 28 50 34 Q62 26 70 38 Q80 40 74 50 H30 Q20 48 28 40 Z', '#fff', ACIK_GRI, 2)
    s += yazi(200, 22, 'doğada', 9.5, OK_GRI)
    s += yazi(200, 34, 'gözlenen olay', 9.5, OK_GRI)
    return s, 'olgu, doğa olayı (fenomen)'


def favourable():
    s = daire(40, 30, 14, ACIK_SARI, SARI, 2)
    for i in range(8):
        a = i * math.pi / 4
        s += cizgi(40 + 18 * math.cos(a), 30 + 18 * math.sin(a), 40 + 24 * math.cos(a), 30 + 24 * math.sin(a), SARI, 2)
    for x in (92, 112):
        s += damla(x, 40, 4)
    s += cizgi(130, 90, 220, 90, KAHVE, 3) + bitki(175, 90, YESIL, boy=1.5)
    s += yazi(70, 82, 'güneş + su', 9.5, OK_GRI)
    s += yazi(70, 96, 'iyi koşullar', 10, YESIL, kalin=True)
    return s, 'uygun, elverişli, olumlu (koşullar)'


def essential():
    s = dik(40, 74, 20, 18, ACIK_GRI, OK_GRI, 2) + dik(180, 74, 20, 18, ACIK_GRI, OK_GRI, 2)
    for i in range(7):
        a0 = math.pi + i * math.pi / 7
        a1 = math.pi + (i + 1) * math.pi / 7
        renk, acik = (KIRMIZI, ACIK_KIRMIZI) if i == 3 else (OK_GRI, ACIK_GRI)
        x0o, y0o = 120 + 80 * math.cos(a0), 74 + 60 * math.sin(a0)
        x1o, y1o = 120 + 80 * math.cos(a1), 74 + 60 * math.sin(a1)
        x0i, y0i = 120 + 60 * math.cos(a0), 74 + 44 * math.sin(a0)
        x1i, y1i = 120 + 60 * math.cos(a1), 74 + 44 * math.sin(a1)
        s += yol(f'M{x0o:.1f} {y0o:.1f} L{x1o:.1f} {y1o:.1f} L{x1i:.1f} {y1i:.1f} L{x0i:.1f} {y0i:.1f} Z', acik, renk, 2)
    s += yazi(120, 64, 'bu olmazsa', 9.5, KIRMIZI)
    s += yazi(120, 78, 'kemer çöker', 9.5, KIRMIZI, kalin=True)
    return s, 'temel, zorunlu (olmazsa olmaz)'


def degrade():
    s = dik(20, 30, 22, 50, ACIK_MAVI, MAVI, 2, 5) + dik(26, 22, 10, 10, MAVI, rx=2)
    s += ok(52, 54, 74, 54, OK_GRI, 2)
    s += yol('M84 34 L104 30 L102 52 L108 80 L86 80 L90 56 Z', ACIK_MAVI, MAVI, 2)
    s += ok(118, 54, 140, 54, OK_GRI, 2)
    for x, y in ((152, 40), (166, 58), (150, 74), (176, 78), (182, 46)):
        s += yol(f'M{x} {y} l8 -3 l-2 8 z', ACIK_MAVI, MAVI, 1.5)
    s += yazi(97, 22, 'zamanla', 9.5, OK_GRI)
    s += yazi(120, 98, 'yavaş yavaş parçalanır', 9.5, MAVI)
    return s, 'bozunmak, bozulmak (parçalanmak)'


def constant():
    s = eksen(30, 86, 220, 14)
    s += cizgi(32, 48, 214, 48, MAVI, 4)
    for x in (70, 120, 170):
        s += daire(x, 48, 4, MAVI)
    s += yazi(120, 36, 'hep aynı: 37 °C', 10, MAVI, kalin=True)
    s += yazi(200, 100, 'zaman', 9, OK_GRI)
    return s, 'sabit, değişmeyen'


def comparable():
    s = cizgi(30, 92, 210, 92, OK_GRI, 2)
    s += dik(60, 32, 40, 60, ACIK_MAVI, MAVI, 2) + dik(140, 36, 40, 56, ACIK_YESIL, YESIL, 2)
    s += yazi(120, 64, '≈', 26, OK_GRI, kalin=True)
    s += yazi(80, 26, 'A', 11, MAVI, kalin=True) + yazi(160, 30, 'B', 11, YESIL, kalin=True)
    return s, 'karşılaştırılabilir, benzer (aşağı yukarı eş)'


def barely():
    s = cizgi(150, 92, 150, 50, GRI, 3) + cizgi(210, 92, 210, 50, GRI, 3) + cizgi(146, 50, 214, 50, KIRMIZI, 3)
    s += yol('M30 88 Q100 4 168 40', cizgi_=OK_GRI, k=2, ek=' stroke-dasharray="4 3"')
    s += daire(170, 44, 6, ACIK_SARI, SARI, 2)
    s += yazi(92, 22, 'kıl payı geçti', 10, SARI, kalin=True)
    return s, 'ancak, zar zor, güçbela'


def attribute():
    s = daire(178, 50, 26, ACIK_GRI, OK_GRI, 2)
    for x, y in ((166, 40), (184, 58), (190, 40)):
        s += daire(x, y, 3, GRI)
    s += yazi(178, 92, 'kirli hava', 9.5, OK_GRI)
    s += ok(146, 50, 82, 50, MAVI, 3)
    s += dik(20, 30, 54, 40, ACIK_GRI, OK_GRI, 2, 3) + dik(30, 14, 8, 16, OK_GRI) + dik(54, 18, 8, 12, OK_GRI)
    s += yazi(47, 92, 'fabrika', 9.5, OK_GRI)
    s += yazi(114, 34, 'nedeni bu', 10, MAVI, kalin=True)
    return s, '(bir nedene) bağlamak, atfetmek'


def trigger():
    s = cizgi(20, 86, 220, 86, OK_GRI, 2)
    s += ok(20, 50, 40, 50, KIRMIZI, 3)
    s += f'<rect x="48" y="40" width="10" height="46" fill="{ACIK_KIRMIZI}" stroke="{KIRMIZI}" stroke-width="2" transform="rotate(25 58 86)"/>'
    for i in range(4):
        s += dik(82 + i * 34, 40, 10, 46, ACIK_GRI, OK_GRI, 2)
    s += yazi(42, 32, 'ilk itiş', 9.5, KIRMIZI, kalin=True)
    s += yazi(150, 30, 'gerisi başlar', 9.5, OK_GRI)
    return s, 'tetiklemek, başlatmak'


def transparent():
    s = daire(22, 50, 10, ACIK_SARI, SARI, 2)
    s += dik(70, 20, 14, 64, '#e0f2fe', '#7dd3fc', 2, 2)
    s += cizgi(34, 50, 220, 50, SARI, 3, ' stroke-dasharray="6 3"')
    s += dik(150, 20, 14, 64, ACIK_GRI, OK_GRI, 2, 2)
    s += yazi(77, 100, 'saydam', 10, MAVI, kalin=True)
    s += yazi(157, 100, 'ışığı geçirmez', 9, OK_GRI)
    s = s.replace(cizgi(34, 50, 220, 50, SARI, 3, ' stroke-dasharray="6 3"'), cizgi(34, 50, 148, 50, SARI, 3, ' stroke-dasharray="6 3"'))
    s += yazi(118, 40, 'ışık geçer', 9, SARI)
    return s, 'saydam (ışığı geçiren); şeffaf'


def toxic():
    s = dik(56, 36, 50, 56, ACIK_YESIL, YESIL, 2.5, 6) + dik(70, 20, 22, 16, YESIL, rx=2)
    s += daire(81, 58, 10, '#fff', GRI, 2) + daire(77, 57, 2.2, GRI) + daire(85, 57, 2.2, GRI)
    s += cizgi(72, 74, 90, 82, GRI, 2.5) + cizgi(72, 82, 90, 74, GRI, 2.5)
    s += bitki(170, 86, OK_GRI, solgun=True, boy=1.4) + cizgi(140, 86, 210, 86, KAHVE, 2)
    s += ok(112, 60, 140, 66, YESIL, 2.5)
    s += yazi(178, 30, 'canlıya zarar verir', 9.5, KIRMIZI, kalin=True)
    return s, 'zehirli, toksik'


def recycle():
    s = ''
    for i in range(3):
        a0 = -math.pi / 2 + i * 2 * math.pi / 3 + 0.35
        a1 = a0 + 2 * math.pi / 3 - 0.7
        x0, y0 = 120 + 30 * math.cos(a0), 48 + 30 * math.sin(a0)
        x1, y1 = 120 + 30 * math.cos(a1), 48 + 30 * math.sin(a1)
        s += yol(f'M{x0:.1f} {y0:.1f} A30 30 0 0 1 {x1:.1f} {y1:.1f}', cizgi_=YESIL, k=3, ek=f' marker-end="url(#o{YESIL[1:]})"')
    s += dik(111, 36, 18, 26, ACIK_MAVI, MAVI, 2, 4) + dik(116, 30, 8, 6, MAVI, rx=1)
    s += yazi(40, 40, 'eski şişe', 9.5, OK_GRI) + yazi(200, 40, 'yeni şişe', 9.5, YESIL)
    s += yazi(120, 100, 'atmak yerine yeniden kullan', 9, OK_GRI)
    return s, 'geri dönüştürmek'


RESIMLER_30D = [
    ('finding_n', finding), ('increasingly_adv', increasingly), ('eventually_adv', eventually), ('entirely_adv', entirely), ('suitable_adj', suitable),
    ('evident_adj', evident), ('estimate_v', estimate), ('deliberately_adv', deliberately), ('refute_v', refute), ('nearly_adv', nearly),
    ('lack_n', lack), ('identify_v', identify), ('exhaust_v', exhaust), ('element_term', element), ('risk_n', risk),
    ('remarkable_adj', remarkable), ('previous_adj', previous), ('postpone_v', postpone), ('phenomenon_n', phenomenon), ('favourable_adj', favourable),
    ('essential_adj', essential), ('degrade_v', degrade), ('constant_adj', constant), ('comparable_adj', comparable), ('barely_adv', barely),
    ('attribute_v', attribute), ('trigger_v', trigger), ('transparent_adj', transparent), ('toxic_adj', toxic), ('recycle_v', recycle),
]


# ---------------------------------------------------------------- 30 Ara 13:00

def _bulut(x, y, b=1.0, dolgu=ACIK_GRI, renk=OK_GRI):
    return yol(f'M{x - 26 * b} {y + 8 * b} Q{x - 30 * b} {y - 6 * b} {x - 14 * b} {y - 6 * b} Q{x - 8 * b} {y - 20 * b} {x + 6 * b} {y - 12 * b} '
               f'Q{x + 24 * b} {y - 16 * b} {x + 24 * b} {y} Q{x + 34 * b} {y + 8 * b} {x + 22 * b} {y + 12 * b} H{x - 22 * b} Q{x - 30 * b} {y + 12 * b} {x - 26 * b} {y + 8 * b} Z', dolgu, renk, 2)


def _disli(x, y, r, dolgu, renk, n=8):
    s = ''
    for i in range(n):
        a = i * 2 * math.pi / n
        s += cizgi(x + r * math.cos(a), y + r * math.sin(a), x + (r + 5) * math.cos(a), y + (r + 5) * math.sin(a), renk, 4)
    return s + daire(x, y, r, dolgu, renk, 2) + daire(x, y, r * 0.3, '#fff', renk, 1.5)


def _cop_adam(x, y, renk=GRI, b=1.0):
    """(x, y) ayakların değdiği nokta."""
    return (daire(x, y - 40 * b, 6 * b, '#fff', renk, 2) + cizgi(x, y - 34 * b, x, y - 16 * b, renk, 2.5)
            + cizgi(x, y - 16 * b, x - 7 * b, y, renk, 2.5) + cizgi(x, y - 16 * b, x + 7 * b, y, renk, 2.5)
            + cizgi(x, y - 28 * b, x - 9 * b, y - 20 * b, renk, 2.5) + cizgi(x, y - 28 * b, x + 9 * b, y - 20 * b, renk, 2.5))


def accordingly():
    s = _bulut(46, 34, 1.0, ACIK_GRI, OK_GRI)
    for x in (30, 44, 58):
        s += cizgi(x, 52, x - 4, 62, MAVI, 2) + cizgi(x + 6, 66, x + 2, 76, MAVI, 2)
    s += yazi(46, 94, 'yağmur var', 9.5, OK_GRI)
    s += ok(92, 50, 130, 50, MAVI, 3)
    s += yol('M150 54 Q178 18 206 54 Z', ACIK_MAVI, MAVI, 2.5) + cizgi(178, 54, 178, 84, GRI, 3) + yol('M178 84 Q178 90 172 88', cizgi_=GRI, k=3)
    s += yazi(178, 98, 'şemsiye açılır', 9.5, MAVI, kalin=True)
    s += yazi(111, 40, 'buna göre', 9.5, MAVI)
    return s, 'buna göre, buna uygun olarak'


def significant():
    s = eksen(30, 90, 220, 10)
    for x, y in ((62, 72), (70, 76), (78, 70), (66, 80), (74, 68), (82, 76)):
        s += daire(x, y, 3, '#94a3b8')
    for x, y in ((152, 34), (160, 28), (168, 36), (156, 40), (164, 26), (172, 32)):
        s += daire(x, y, 3, MAVI)
    s += cizgi(72, 58, 72, 52, GRI, 2) + cizgi(72, 52, 162, 52, GRI, 2) + cizgi(162, 52, 162, 46, GRI, 2)
    s += yazi(117, 46, '*', 18, KIRMIZI, kalin=True)
    s += yazi(117, 70, 'fark gerçek', 9.5, KIRMIZI, kalin=True)
    s += yazi(72, 102 - 4, 'A', 9.5, OK_GRI) + yazi(162, 98, 'B', 9.5, OK_GRI)
    return s, 'önemli, kayda değer; anlamlı (fark)'


def relatively():
    s = daire(28, 60, 6, ACIK_GRI, OK_GRI, 2) + daire(66, 56, 18, ACIK_MAVI, MAVI, 2.5)
    s += yazi(54, 24, 'büyük görünür', 9.5, MAVI, kalin=True)
    s += cizgi(110, 14, 110, 96, ACIK_GRI, 1.5, ' stroke-dasharray="3 3"')
    s += daire(144, 64, 18, ACIK_MAVI, MAVI, 2.5) + daire(196, 54, 36, ACIK_GRI, OK_GRI, 2)
    s += yazi(150, 98, 'küçük görünür', 9.5, MAVI, kalin=True)
    s += yazi(66, 98, 'aynı daire', 9, OK_GRI)
    return s, 'görece, nispeten (başkasına göre)'


def role():
    s = ''
    for i, (x, y) in enumerate(((40, 36), (82, 36), (124, 36), (40, 70), (82, 70))):
        s += dik(x, y, 38, 30, ACIK_GRI, OK_GRI, 2, 3)
    s += dik(124, 70, 38, 30, ACIK_SARI, SARI, 3, 3)
    s += ok(200, 86, 168, 86, SARI, 3)
    s += yazi(204, 70, 'bu parçanın', 9, SARI, 'middle')
    s += yazi(204, 82, 'işi ayrı', 9, SARI, 'middle', True)
    s += yazi(100, 26, 'her parçanın bir görevi var', 9.5, OK_GRI)
    return s, 'rol, görev (bütün içindeki işi)'


def analyse():
    s = daire(40, 52, 26, ACIK_MAVI, MAVI, 2.5)
    s += cizgi(40, 26, 40, 78, MAVI, 1.5) + cizgi(14, 52, 66, 52, MAVI, 1.5)
    s += ok(74, 52, 104, 52, OK_GRI, 2.5)
    for x, y, d in ((124, 24, 'A'), (172, 24, 'B'), (124, 60, 'C'), (172, 60, 'D')):
        s += yol(f'M{x} {y} l18 0 a18 18 0 0 1 -18 18 z', ACIK_MAVI, MAVI, 2)
        s += yazi(x + 6, y + 12, d, 9, KOYU_MAVI, kalin=True)
    s += daire(210, 50, 9, '#fff', GRI, 2.5) + cizgi(216, 57, 224, 66, GRI, 3.5)
    s += yazi(40, 96, 'bütün', 9.5, OK_GRI) + yazi(150, 98, 'parça parça incele', 9.5, MAVI, kalin=True)
    return s, 'çözümlemek, analiz etmek'


def adopt():
    s = _ampul(48, 40, True)
    s += yazi(48, 92, 'yeni yöntem', 9.5, SARI)
    s += ok(80, 46, 128, 46, YESIL, 3)
    s += _cop_adam(170, 92, GRI, 1.4)
    s += _yildiz(212, 50, 9, ACIK_SARI, SARI)
    s += yazi(170, 16, 'alır, uygular', 9.5, YESIL, kalin=True)
    return s, 'benimsemek, uygulamaya koymak'


def verify():
    s = dik(24, 22, 110, 62, '#fff', OK_GRI, 2, 4)
    s += yazi(79, 48, '12 × 3 = 36', 13, GRI, kalin=True)
    s += yazi(79, 72, '36 ÷ 3 = 12', 11, MAVI)
    s += daire(176, 52, 26, ACIK_YESIL, YESIL, 2.5)
    s += yol('M162 52 L172 63 L192 40', cizgi_=YESIL, k=5)
    s += yazi(176, 96, 'doğru çıktı', 9.5, YESIL, kalin=True)
    s += yazi(79, 98, 'tersinden kontrol', 9.5, OK_GRI)
    return s, 'doğrulamak, sağlamasını yapmak'


def vary():
    s = cizgi(20, 88, 220, 88, KAHVE, 2)
    for x, b in ((40, 0.6), (80, 1.3), (120, 0.9), (160, 1.6), (200, 0.75)):
        s += bitki(x, 88, YESIL, boy=b)
    s += yazi(120, 100, 'boyları birbirinden farklı', 9.5, OK_GRI)
    return s, 'değişmek, farklılık göstermek'


def threat():
    s = cizgi(20, 88, 220, 88, KAHVE, 2)
    s += yol('M150 88 V62 L172 46 L194 62 V88 Z', ACIK_SARI, SARI, 2.5) + dik(166, 70, 12, 18, '#fff', SARI, 2)
    s += _bulut(56, 30, 1.0, '#94a3b8', GRI)
    s += yol('M58 44 L50 60 L58 60 L50 76', cizgi_=SARI, k=3)
    s += ok(90, 40, 132, 48, KIRMIZI, 3)
    s += yazi(110, 26, 'yaklaşıyor', 9.5, KIRMIZI, kalin=True)
    s += yazi(172, 100, 'henüz zarar yok', 9, OK_GRI)
    return s, 'tehdit (gelebilecek tehlike)'


def substantial():
    s = cizgi(20, 88, 220, 88, OK_GRI, 2)
    s += daire(50, 84, 4, ACIK_GRI, OK_GRI, 2) + yazi(50, 74, 'küçük', 9, OK_GRI)
    s += yol('M100 88 Q96 40 140 30 Q190 26 200 60 Q206 82 196 88 Z', ACIK_GRI, GRI, 2.5)
    s += yazi(150, 20, 'büyük, hatırı sayılır', 9.5, GRI, kalin=True)
    return s, 'önemli, büyük, kayda değer'


def solvent():
    s = _beher(110, 30, 70, 62, 44)
    for x, y in ((128, 66), (146, 76), (160, 60), (170, 80), (138, 82)):
        s += daire(x, y, 2, '#fff', MAVI, 1)
    for i, x in enumerate((36, 50, 64)):
        s += dik(x, 24 + i * 4, 9, 9, '#fff', SARI, 2)
    s += ok(70, 50, 106, 60, SARI, 2.5)
    s += yazi(50, 60, 'şeker', 9.5, SARI)
    s += yazi(50, 72, '(çözünen)', 9, SARI)
    s += yazi(145, 22, 'su', 10, MAVI, kalin=True)
    s += yazi(204, 70, 'çözücü', 10, MAVI, kalin=True)
    s += cizgi(184, 66, 178, 66, MAVI, 1.5)
    return s, 'çözücü (içinde başka maddeyi eriten)'


def soluble():
    s = _beher(26, 26, 64, 60, 44, '#dbeafe')
    s += yazi(58, 100, 'çözünür: kaybolur', 9, MAVI, kalin=True)
    s += _beher(148, 26, 64, 60, 44)
    for x in range(154, 206, 7):
        s += daire(x, 81, 3, '#d6b48a', KAHVE, 1)
        s += daire(x + 3, 76, 2.6, '#d6b48a', KAHVE, 1)
    s += yazi(180, 100, 'çözünmez: dibe çöker', 9, KAHVE)
    s += yazi(58, 18, 'şeker', 9.5, OK_GRI) + yazi(180, 18, 'kum', 9.5, OK_GRI)
    return s, 'çözünür (sıvıda eriyebilen)'


def scale():
    s = dik(14, 16, 110, 70, ACIK_YESIL, YESIL, 2, 4)
    s += yol('M30 70 Q50 30 80 44 Q100 54 110 30', cizgi_=MAVI, k=2.5)
    s += dik(24, 76, 40, 5, GRI) + dik(64, 76, 40, 5, '#fff', GRI, 1)
    s += yazi(64, 98, '1 cm = 10 km', 10, GRI, kalin=True)
    s += cizgi(180, 30, 180, 86, GRI, 3) + cizgi(150, 34, 210, 34, GRI, 3) + dik(168, 84, 24, 6, GRI)
    for x in (150, 210):
        s += cizgi(x, 34, x - 10, 56, OK_GRI, 1.5) + cizgi(x, 34, x + 10, 56, OK_GRI, 1.5)
        s += yol(f'M{x - 14} 56 H{x + 14} Q{x} 70 {x - 14} 56 Z', ACIK_SARI, SARI, 2)
    s += yazi(180, 100, 'terazi', 9.5, SARI)
    return s, 'ölçek, boyut; terazi'


def recover():
    s = eksen(30, 90, 220, 10)
    s += yol('M32 30 H70 Q90 30 100 70 Q110 82 124 70 Q140 36 160 30 H214', cizgi_=YESIL, k=3)
    s += daire(110, 76, 4, KIRMIZI)
    s += yazi(80, 84, 'hastalık', 9, KIRMIZI)
    s += yazi(186, 22, 'eski hâline döner', 9, YESIL, kalin=True)
    s += ok(142, 56, 154, 36, YESIL, 2)
    return s, 'iyileşmek, toparlanmak; geri kazanmak'


def readily():
    s = yol('M20 30 L220 88', cizgi_=OK_GRI, k=3) + yol('M20 30 L20 88 L220 88', cizgi_=ACIK_GRI, k=1.5)
    s += daire(60, 32, 10, ACIK_MAVI, MAVI, 2.5)
    s += ok(80, 46, 150, 66, MAVI, 3)
    s += yazi(150, 24, 'kendiliğinden, zorlanmadan', 9.5, MAVI, kalin=True)
    return s, 'kolayca, hemen'


def purpose():
    s = yol('M20 90 Q80 86 120 60 Q160 34 196 30', cizgi_=ACIK_GRI, k=4, ek=' stroke-dasharray="6 4"')
    s += _cop_adam(50, 88, GRI, 1.2)
    s += cizgi(200, 30, 200, 4, GRI, 2.5) + yol('M200 4 L222 10 L200 16 Z', KIRMIZI)
    s += yazi(196, 48, 'varılmak istenen', 9, KIRMIZI)
    s += yazi(196, 60, 'yer', 9, KIRMIZI, kalin=True)
    return s, 'amaç (ulaşılmak istenen şey)'


def proportion():
    s = ''
    for i in range(10):
        x = 40 + (i % 5) * 24
        y = 26 + (i // 5) * 26
        dolgu, renk = (ACIK_MAVI, MAVI) if i in (0, 1, 5) else ('#f1f5f9', '#94a3b8')
        s += dik(x, y, 20, 20, dolgu, renk, 2, 3)
    s += yazi(200, 52, '3 / 10', 16, MAVI, kalin=True)
    s += yazi(98, 90, 'bütünün içindeki pay', 9.5, OK_GRI)
    return s, 'oran, pay (bütüne göre)'


def predator():
    s = cizgi(14, 92, 226, 92, '#7dd3fc', 1.5)
    s += _balik(70, 52, '#94a3b8', GRI, 1.8)
    s += yol('M98 48 l4 4 l4 -4 l4 4', cizgi_='#fff', k=1.5)
    s += ok(112, 52, 150, 52, KIRMIZI, 3)
    s += _balik(186, 54, ACIK_SARI, SARI, 0.7)
    s += yazi(70, 84, 'avcı', 10, GRI, kalin=True) + yazi(186, 84, 'av', 10, SARI)
    return s, 'yırtıcı, avcı hayvan'


def persist():
    s = cizgi(20, 80, 220, 80, OK_GRI, 2)
    for i, x in enumerate((40, 80, 120, 160)):
        s += _bulut(x, 34, 0.55, '#94a3b8', GRI)
        s += cizgi(x - 4, 48, x - 6, 56, MAVI, 2) + cizgi(x + 6, 48, x + 4, 56, MAVI, 2)
        s += cizgi(x, 76, x, 84, OK_GRI, 2) + yazi(x, 96, f'{i + 1}. gün', 9, OK_GRI)
    s += ok(186, 80, 222, 80, OK_GRI, 2)
    s += yazi(204, 66, 'hâlâ', 9.5, MAVI, kalin=True)
    return s, 'sürmek, devam etmek'


def nutrient():
    s = dik(14, 66, 212, 34, '#fde7c8') + cizgi(14, 66, 226, 66, KAHVE, 2)
    s += bitki(120, 66, YESIL, boy=1.3)
    s += yol('M120 66 L120 86 M120 74 L104 88 M120 76 L136 90', cizgi_=KAHVE, k=2)
    for x, y in ((80, 84), (90, 92), (152, 86), (164, 94), (100, 78), (144, 78)):
        s += daire(x, y, 3, ACIK_YESIL, YESIL, 1.5)
    s += ok(86, 80, 108, 72, YESIL, 2) + ok(156, 82, 132, 72, YESIL, 2)
    s += yazi(50, 30, 'besin', 9.5, YESIL, kalin=True) + yazi(50, 42, 'maddesi', 9.5, YESIL, kalin=True)
    return s, 'besin maddesi (canlıyı besleyen)'


def merely():
    s = yol('M24 76 L36 50 L80 44 L104 30 L150 30 L176 46 L206 50 L216 76 Z', ACIK_MAVI, MAVI, 2.5)
    s += daire(66, 78, 11, GRI) + daire(176, 78, 11, GRI)
    s += cizgi(124, 54, 136, 50, KIRMIZI, 2)
    s += cizgi(128, 46, 140, 22, OK_GRI, 1.5) + yazi(146, 18, 'yalnızca bir çizik', 9.5, KIRMIZI, 'start' if False else 'middle', True)
    s += yazi(120, 100, 'başka bir şey yok', 9, OK_GRI)
    return s, 'sadece, yalnızca (o kadar)'


def mechanism():
    s = cizgi(14, 70, 30, 54, GRI, 3) + daire(32, 52, 4, GRI)
    s += _disli(52, 52, 14, ACIK_SARI, SARI)
    s += _disli(92, 52, 14, ACIK_MAVI, MAVI)
    s += _disli(132, 52, 14, ACIK_SARI, SARI)
    s += cizgi(132, 52, 176, 52, GRI, 3) + cizgi(176, 52, 176, 34, GRI, 2) + dik(166, 20, 20, 14, ACIK_GRI, GRI, 2)
    s += ok(200, 46, 200, 22, YESIL, 2.5)
    s += yazi(92, 92, 'çevir → dönsün → kalksın', 9.5, OK_GRI)
    return s, 'mekanizma, işleyiş (nasıl çalıştığı)'


def investigate():
    for x, y in ((24, 84), (46, 76), (68, 84), (90, 76), (112, 84)):
        s = '' if x == 24 else s
        s += f'<ellipse cx="{x}" cy="{y}" rx="5" ry="8" fill="{ACIK_GRI}" stroke="{OK_GRI}" stroke-width="1.5"/>'
    s += daire(150, 46, 24, '#e0f2fe', GRI, 4) + cizgi(168, 64, 194, 90, GRI, 7)
    s += f'<ellipse cx="146" cy="48" rx="5" ry="8" fill="{ACIK_GRI}" stroke="{OK_GRI}" stroke-width="1.5"/>'
    s += yazi(196, 26, 'izi sür', 10, MAVI, kalin=True)
    s += yazi(60, 60, 'ipuçları', 9, OK_GRI)
    return s, 'araştırmak, soruşturmak'


def hypothesis():
    s = _yuz(36, 66, 18, '#fde68a', SARI)
    s += daire(60, 42, 3, '#fff', OK_GRI, 1.5) + daire(70, 34, 5, '#fff', OK_GRI, 1.5)
    s += yol('M78 30 Q80 6 116 8 Q150 8 148 28 Q148 46 114 46 Q86 46 78 30 Z', '#fff', OK_GRI, 2)
    s += yazi(113, 32, 'belki A → B?', 10, MAVI, kalin=True)
    s += ok(150, 54, 176, 62, OK_GRI, 2)
    s += yol('M186 50 V74 A8 8 0 0 0 202 74 V50', ACIK_YESIL, YESIL, 2.5) + cizgi(182, 50, 206, 50, YESIL, 2.5)
    s += yazi(194, 98, 'deneyle sına', 9, YESIL, kalin=True)
    return s, 'hipotez, varsayım (sınanacak tahmin)'


def humid():
    s = dik(14, 14, 132, 72, '#f0f9ff', '#7dd3fc', 2, 6)
    for x, y in ((30, 30), (54, 44), (78, 28), (102, 46), (126, 30), (40, 66), (66, 78), (92, 64), (118, 76), (132, 56)):
        s += damla(x, y)
    s += daire(190, 50, 30, '#fff', GRI, 2.5)
    s += yol('M166 62 A26 26 0 0 1 214 62', cizgi_=ACIK_GRI, k=4)
    s += cizgi(190, 50, 210, 36, MAVI, 3) + daire(190, 50, 3, GRI)
    s += yazi(190, 98, 'nem %90', 10, MAVI, kalin=True)
    s += yazi(80, 98, 'havada çok su buharı', 9, MAVI)
    return s, 'nemli (havada çok su olan)'


def extensive():
    s = ''
    for i in range(6):
        for j in range(4):
            dolgu = ACIK_YESIL if not (i == 0 and j == 3) else '#fff'
            s += dik(20 + i * 22, 14 + j * 18, 20, 16, dolgu, YESIL if dolgu != '#fff' else ACIK_GRI, 1.5)
    s += dik(170, 52, 20, 16, ACIK_YESIL, YESIL, 1.5) + dik(192, 52, 20, 16, '#fff', ACIK_GRI, 1.5) + dik(170, 70, 20, 16, '#fff', ACIK_GRI, 1.5) + dik(192, 70, 20, 16, '#fff', ACIK_GRI, 1.5)
    s += yazi(86, 98, 'geniş alanı kaplar', 9.5, YESIL, kalin=True)
    s += yazi(192, 44, 'dar', 9.5, OK_GRI)
    return s, 'kapsamlı, geniş'


def enable():
    s = dik(14, 70, 60, 30, ACIK_YESIL) + dik(166, 70, 60, 30, ACIK_YESIL)
    s += dik(74, 78, 92, 22, ACIK_MAVI)
    s += yol('M74 78 Q100 72 120 78 Q140 84 166 78', cizgi_=MAVI, k=1.5)
    s += dik(60, 62, 120, 8, '#e7c9a0', KAHVE, 2)
    s += cizgi(86, 70, 86, 82, KAHVE, 3) + cizgi(154, 70, 154, 82, KAHVE, 3)
    s += _cop_adam(110, 62, GRI, 0.9)
    s += ok(124, 40, 160, 40, YESIL, 2.5)
    s += yazi(50, 36, 'köprü sayesinde', 9.5, OK_GRI)
    s += yazi(196, 32, 'geçebilir', 9.5, YESIL, kalin=True)
    return s, 'olanak sağlamak, mümkün kılmak'


def abundant():
    s = dik(112, 62, 16, 30, '#d6b48a', KAHVE, 2) + cizgi(40, 92, 200, 92, KAHVE, 2)
    s += daire(120, 40, 40, ACIK_YESIL, YESIL, 2.5)
    for x, y in ((96, 28), (110, 18), (130, 22), (146, 34), (100, 48), (118, 40), (136, 50), (150, 54), (90, 60), (108, 62), (128, 66), (144, 20), (160, 42), (82, 42)):
        s += daire(x, y, 4, '#f87171', KIRMIZI, 1.2)
    s += yazi(200, 26, 'bol bol', 10, KIRMIZI, kalin=True)
    return s, 'bol, çok miktarda'


def assess():
    s = dik(30, 14, 84, 84, '#fff', OK_GRI, 2, 4) + dik(56, 8, 32, 10, OK_GRI, rx=2)
    for i, y in enumerate((32, 50, 68)):
        s += dik(40, y, 10, 10, '#fff', OK_GRI, 1.5) + cizgi(58, y + 5, 104, y + 5, ACIK_GRI, 3)
        if i < 2:
            s += yol(f'M41 {y + 5} L45 {y + 9} L51 {y + 1}', cizgi_=YESIL, k=2.5)
    s += _gosterge(176, 66, 34, 0.7)
    s += yazi(176, 88, '7 / 10', 11, MAVI, kalin=True)
    return s, 'değerlendirmek, ölçmek'


def exploit():
    s = dik(14, 56, 212, 44, '#fde7c8') + cizgi(14, 56, 226, 56, KAHVE, 2)
    s += f'<ellipse cx="160" cy="88" rx="50" ry="9" fill="{GRI}"/>'
    s += yol('M64 56 L80 10 L96 56', cizgi_=GRI, k=2.5) + cizgi(70, 40, 90, 40, GRI, 2) + cizgi(74, 26, 86, 26, GRI, 2)
    s += cizgi(80, 56, 80, 76, GRI, 3) + cizgi(80, 76, 130, 86, GRI, 3)
    s += ok(80, 48, 80, 16, OK_GRI, 2)
    s += yazi(170, 30, 'kaynaktan yararlan', 9.5, GRI, kalin=True)
    s += yazi(170, 42, '(petrol çıkar)', 9, OK_GRI)
    return s, 'yararlanmak, işletmek; sömürmek'


RESIMLER_30E = [
    ('accordingly_adv', accordingly), ('significant_adj', significant), ('relatively_adv', relatively), ('role_n', role), ('analyse_v', analyse),
    ('adopt_v', adopt), ('verify_v', verify), ('vary_v', vary), ('threat_n', threat), ('substantial_adj', substantial),
    ('solvent_term', solvent), ('soluble_adj', soluble), ('scale_n', scale), ('recover_v', recover), ('readily_adv', readily),
    ('purpose_n', purpose), ('proportion_n', proportion), ('predator_term', predator), ('persist_v', persist), ('nutrient_term', nutrient),
    ('merely_adv', merely), ('mechanism_n', mechanism), ('investigate_v', investigate), ('hypothesis_n', hypothesis), ('humid_adj', humid),
    ('extensive_adj', extensive), ('enable_v', enable), ('abundant_adj', abundant), ('assess_v', assess), ('exploit_v', exploit),
]


# ---------------------------------------------------------------- 30 Ara 14:00

def apply():
    s = dik(120, 14, 100, 78, '#fff', OK_GRI, 2, 3)
    s += dik(122, 16, 52, 74, ACIK_MAVI)
    s += dik(78, 40, 30, 14, KAHVE, rx=2) + dik(104, 36, 18, 22, ACIK_GRI, OK_GRI, 1.5, 2)
    s += cizgi(122, 38, 122, 58, MAVI, 6)
    s += ok(56, 47, 74, 47, OK_GRI, 2.5)
    s += yazi(40, 30, 'boyayı sür', 9.5, GRI, kalin=True)
    return s, 'uygulamak; başvurmak'


def tolerate():
    s = daire(36, 30, 14, ACIK_SARI, SARI, 2)
    for i in range(8):
        a = i * math.pi / 4
        s += cizgi(36 + 18 * math.cos(a), 30 + 18 * math.sin(a), 36 + 24 * math.cos(a), 30 + 24 * math.sin(a), SARI, 2)
    s += dik(150, 34, 20, 56, ACIK_YESIL, YESIL, 2.5, 10) + cizgi(150, 56, 140, 50, YESIL, 4) + cizgi(140, 50, 140, 40, YESIL, 4)
    s += cizgi(170, 50, 180, 44, YESIL, 4) + cizgi(180, 44, 180, 36, YESIL, 4)
    s += daire(156, 50, 1.6, GRI) + daire(164, 50, 1.6, GRI) + yol('M155 58 Q160 63 165 58', cizgi_=GRI, k=1.5)
    s += cizgi(120, 90, 210, 90, KAHVE, 2)
    s += dik(84, 30, 8, 50, '#fff', KIRMIZI, 2, 4) + dik(86, 40, 4, 40, KIRMIZI) + daire(88, 82, 6, KIRMIZI)
    s += yazi(88, 24, '45°', 9.5, KIRMIZI, kalin=True)
    s += yazi(160, 22, 'sıcağa dayanır', 9.5, YESIL, kalin=True)
    return s, 'katlanmak, dayanmak'


def tendency():
    s = eksen()
    pts = [(44, 80), (60, 70), (76, 76), (92, 62), (108, 66), (124, 52), (140, 58), (156, 42), (172, 46), (188, 32), (204, 36)]
    for x, y in pts:
        s += daire(x, y, 3.5, ACIK_MAVI, MAVI, 1.5)
    s += ok(40, 84, 210, 26, YESIL, 2.5)
    s += yazi(90, 22, 'genel yön: yukarı', 9.5, YESIL, kalin=True)
    return s, 'eğilim'


def temporary():
    s = cizgi(20, 70, 220, 70, OK_GRI, 2)
    for x in (20, 70, 120, 170, 220):
        s += cizgi(x, 66, x, 74, OK_GRI, 2)
    s += dik(70, 56, 50, 28, ACIK_SARI, SARI, 2.5, 3) + _saat(95, 32, 14)
    s += yazi(150, 40, 'kısa süre', 9.5, SARI, kalin=True)
    s += yazi(160, 90, 'sonra yok', 9, OK_GRI) + yazi(40, 90, 'önce yok', 9, OK_GRI)
    return s, 'geçici'


def symptom():
    s = _cop_adam(70, 96, GRI, 1.4)
    s += dik(82, 36, 22, 4, '#fff', KIRMIZI, 1.5, 2) + dik(84, 37, 14, 2, KIRMIZI)
    for x, y in ((56, 30), (60, 44)):
        s += damla(x, y, 3)
    s += yazi(170, 30, 'ateş', 10, KIRMIZI, kalin=True) + yazi(170, 46, 'öksürük', 10, KIRMIZI, kalin=True)
    s += yazi(170, 62, 'baş ağrısı', 10, KIRMIZI, kalin=True)
    s += yazi(170, 84, '→ hastalığın işareti', 9, OK_GRI)
    return s, 'belirti'


def stable():
    s = cizgi(14, 90, 226, 90, KAHVE, 2)
    s += yol('M30 90 L70 30 L110 90 Z', ACIK_YESIL, YESIL, 2.5)
    s += yazi(70, 22, 'sağlam durur', 9.5, YESIL, kalin=True)
    s += yol('M170 90 L150 40 L190 40 Z', ACIK_KIRMIZI, KIRMIZI, 2.5)
    s += yol('M196 30 Q206 40 200 52', cizgi_=KIRMIZI, k=2) + yol('M144 30 Q134 40 140 52', cizgi_=KIRMIZI, k=2)
    s += yazi(170, 22, 'devrilir', 9.5, KIRMIZI, kalin=True)
    return s, 'kararlı, dengeli, istikrarlı'


def restore():
    s = yol('M30 30 H66 L62 52 L50 46 L56 90 H40 Z', ACIK_SARI, SARI, 2) + yol('M74 50 L80 30 H90 L86 90 H72 Z', ACIK_SARI, SARI, 2)
    s += ok(104, 60, 136, 60, OK_GRI, 3)
    s += yol('M150 30 H200 L194 90 H156 Z', ACIK_SARI, SARI, 2.5)
    s += cizgi(150, 30, 200, 30, SARI, 3)
    s += yazi(175, 22, 'eski hâli', 9.5, YESIL, kalin=True) + yazi(60, 22, 'kırık', 9.5, KIRMIZI, kalin=True)
    return s, 'onarmak, eski hâline getirmek'


def regulate():
    s = eksen(30, 92, 220, 14)
    s += dik(32, 40, 186, 24, ACIK_YESIL)
    s += yol('M32 30 Q50 22 60 40 Q80 70 100 50 Q120 44 140 54 Q160 58 180 52 Q200 50 218 52', cizgi_=MAVI, k=2.5)
    s += yazi(120, 86, 'istenen aralıkta tut', 9.5, YESIL, kalin=True)
    return s, 'düzenlemek, denetlemek'


def property_():
    s = dik(30, 34, 50, 50, '#e2e8f0', OK_GRI, 2.5, 3) + cizgi(36, 40, 50, 40, '#fff', 3)
    s += yazi(55, 26, 'demir', 10, GRI, kalin=True)
    s += ok(86, 46, 112, 34, OK_GRI, 2) + ok(86, 59, 112, 59, OK_GRI, 2) + ok(86, 72, 112, 84, OK_GRI, 2)
    s += yazi(118, 38, 'sert', 10, MAVI, kalin=True, hiza='start')
    s += yazi(118, 63, 'parlak', 10, MAVI, kalin=True, hiza='start')
    s += yazi(118, 88, 'akım iletir', 10, MAVI, kalin=True, hiza='start')
    return s, 'özellik (madde); mülk'


def prone():
    s = yol('M14 74 Q60 66 120 72 T226 70 V100 H14 Z', ACIK_MAVI, MAVI, 2)
    s += dik(96, 50, 40, 40, '#fff', GRI, 2) + yol('M92 52 L116 32 L140 52', ACIK_KIRMIZI, KIRMIZI, 2) + dik(98, 70, 36, 18, ACIK_MAVI)
    for y in (78, 72, 66):
        s += cizgi(96, y, 136, y, MAVI, 1.2, ' stroke-dasharray="3 2"')
    s += yazi(40, 40, 'sık sık', 9.5, KIRMIZI, kalin=True) + yazi(40, 52, 'su basar', 9.5, KIRMIZI, kalin=True)
    s += yazi(186, 46, 'nehir kenarı', 9, OK_GRI)
    return s, 'eğilimli, yatkın (kötü bir şeye)'


def primary():
    s = cizgi(20, 92, 220, 92, OK_GRI, 2)
    for x, h, renk, acik in ((40, 30, OK_GRI, ACIK_GRI), (90, 72, MAVI, ACIK_MAVI), (140, 44, OK_GRI, ACIK_GRI), (190, 22, OK_GRI, ACIK_GRI)):
        s += dik(x - 16, 92 - h, 32, h, acik, renk, 2, 2)
    s += yazi(90, 46, '1', 16, MAVI, kalin=True)
    s += yazi(160, 24, 'en önemli, asıl', 9.5, MAVI, kalin=True)
    return s, 'birincil, temel, asıl'


def preserve():
    s = dik(30, 34, 50, 58, '#e0f2fe', '#7dd3fc', 2.5, 6) + dik(28, 26, 54, 10, GRI, rx=2)
    s += daire(55, 66, 14, KIRMIZI) + cizgi(55, 52, 58, 46, KAHVE, 2) + yol('M58 48 Q66 42 70 48 Q62 52 58 48', ACIK_YESIL, YESIL, 1)
    s += yazi(55, 22, 'kavanozda: taze', 9.5, YESIL, kalin=True)
    s += yol('M160 80 Q150 66 166 56 Q182 54 186 70 Q186 84 172 86 Q164 86 160 80 Z', '#a16207', KAHVE, 2)
    for x, y in ((168, 66), (176, 74)):
        s += daire(x, y, 3, '#713f12')
    s += yazi(172, 44, 'dışarıda: çürük', 9.5, KAHVE)
    return s, 'korumak, muhafaza etmek'


def variable():
    s = dik(26, 38, 36, 36, ACIK_SARI, SARI, 2.5, 4) + yazi(44, 62, 'x', 18, SARI, kalin=True)
    for i, (x, t) in enumerate(((110, '10 °C'), (150, '20 °C'), (190, '30 °C'))):
        s += dik(x - 18, 30 + i * 0, 36, 20, '#fff', OK_GRI, 1.5, 3) + yazi(x, 44, t, 9, GRI)
    s += ok(66, 50, 86, 42, OK_GRI, 2)
    s += yol('M100 64 Q150 86 200 64', cizgi_=SARI, k=2) + yazi(150, 92, 'değeri değişir', 9.5, SARI, kalin=True)
    return s, 'değişken'


def support():
    s = dik(30, 30, 180, 12, ACIK_GRI, OK_GRI, 2, 2)
    for x in (54, 186):
        s += dik(x - 8, 42, 16, 48, ACIK_SARI, SARI, 2)
    s += ok(54, 86, 54, 48, YESIL, 2.5) + ok(186, 86, 186, 48, YESIL, 2.5)
    s += dik(100, 14, 40, 16, ACIK_KIRMIZI, KIRMIZI, 2, 2)
    s += cizgi(20, 90, 220, 90, KAHVE, 2)
    s += yazi(120, 66, 'ayaklar taşır', 9.5, YESIL, kalin=True)
    return s, 'desteklemek'


def obstacle():
    s = cizgi(14, 78, 226, 78, KAHVE, 2)
    s += yol('M100 78 Q98 50 120 46 Q142 48 140 78 Z', ACIK_GRI, OK_GRI, 2.5)
    s += _cop_adam(60, 78, GRI, 1.0)
    s += ok(74, 60, 94, 60, OK_GRI, 2.5)
    s += cizgi(84, 52, 94, 68, KIRMIZI, 2.5) + cizgi(94, 52, 84, 68, KIRMIZI, 2.5)
    s += yazi(120, 30, 'yolu kapatan şey', 9.5, KIRMIZI, kalin=True)
    return s, 'engel'


def hinder():
    s = cizgi(14, 80, 226, 80, KAHVE, 2)
    s += dik(90, 68, 120, 12, '#a16207') + yazi(150, 94, 'çamur', 9, KAHVE)
    s += _cop_adam(110, 80, GRI, 1.0) + dik(118, 70, 12, 10, GRI, rx=2) + cizgi(110, 64, 122, 72, GRI, 1.5)
    s += ok(30, 40, 90, 40, YESIL, 3) + ok(130, 40, 160, 40, KIRMIZI, 3)
    s += yazi(60, 30, 'hızlı', 9.5, YESIL, kalin=True) + yazi(150, 30, 'yavaşladı', 9.5, KIRMIZI, kalin=True)
    return s, 'engellemek, sekteye uğratmak'


def negligible():
    s = cizgi(20, 92, 220, 92, OK_GRI, 2)
    s += dik(50, 14, 50, 78, ACIK_MAVI, MAVI, 2, 2)
    s += dik(150, 89, 50, 3, KIRMIZI)
    s += ok(175, 60, 175, 84, KIRMIZI, 2)
    s += yazi(175, 50, '≈ 0', 12, KIRMIZI, kalin=True) + yazi(175, 36, 'önemsiz', 9.5, KIRMIZI, kalin=True)
    return s, 'göz ardı edilebilir, önemsiz'


def fragile():
    s = yol('M60 24 H110 L104 86 H66 Z', '#e0f2fe', '#7dd3fc', 2.5)
    s += yol('M86 30 L80 46 L90 54 L82 72', cizgi_=GRI, k=1.5)
    s += cizgi(50, 92, 120, 92, KAHVE, 2)
    s += yol('M150 90 L160 80 L166 88 L174 76 L180 90 Z', '#e0f2fe', '#7dd3fc', 2) + yol('M188 90 L194 82 L200 90 Z', '#e0f2fe', '#7dd3fc', 2)
    s += cizgi(140, 92, 210, 92, KAHVE, 2)
    s += ok(116, 50, 150, 70, OK_GRI, 2)
    s += yazi(176, 34, 'kolay kırılır', 9.5, KIRMIZI, kalin=True)
    return s, 'kırılgan, narin'


def durable():
    s = ''
    for i, (x, t) in enumerate(((50, '1 yıl'), (120, '10 yıl'), (190, '50 yıl'))):
        s += yol(f'M{x - 18} 76 V54 L{x - 4} 54 L{x - 4} 40 H{x + 6} V60 Q{x + 18} 62 {x + 18} 72 V76 Z', '#a16207', KAHVE, 2)
        s += dik(x - 20, 76, 40, 6, GRI, rx=1)
        s += yazi(x, 98, t, 9.5, GRI)
    s += ok(76, 60, 92, 60, OK_GRI, 2) + ok(146, 60, 162, 60, OK_GRI, 2)
    s += yazi(120, 22, 'yıllarca bozulmaz', 9.5, YESIL, kalin=True)
    return s, 'dayanıklı, uzun ömürlü'


def identical():
    s = ''
    for x in (60, 180):
        s += daire(x, 54, 14, ACIK_KIRMIZI, KIRMIZI, 2) + daire(x - 18, 40, 8, '#fff', OK_GRI, 2) + daire(x + 18, 40, 8, '#fff', OK_GRI, 2)
        s += cizgi(x - 8, 46, x - 12, 44, OK_GRI, 2) + cizgi(x + 8, 46, x + 12, 44, OK_GRI, 2)
    s += cizgi(108, 48, 132, 48, GRI, 3) + cizgi(108, 58, 132, 58, GRI, 3)
    s += yazi(120, 90, 'tıpatıp aynı', 10, MAVI, kalin=True)
    return s, 'aynı, özdeş'


def distribute():
    s = dik(20, 40, 44, 34, ACIK_SARI, SARI, 2.5, 4) + yazi(42, 62, '■■■', 9, SARI)
    for yy in (16, 40, 64, 88):
        s += ok(68, 57, 150, yy, OK_GRI, 2)
        s += dik(156, yy - 8, 18, 14, '#fff', GRI, 1.5) + yol(f'M154 {yy - 8} L165 {yy - 15} L176 {yy - 8}', cizgi_=GRI, k=1.5)
        s += dik(180, yy - 4, 6, 6, SARI)
    s += yazi(42, 30, 'paylaştır', 9.5, GRI, kalin=True)
    return s, 'dağıtmak, yaymak'


def isolate():
    s = ''
    for x, y in ((30, 40), (50, 60), (36, 78), (64, 36), (70, 80), (84, 56)):
        s += daire(x, y, 7, ACIK_MAVI, MAVI, 2)
    s += dik(140, 30, 64, 56, '#fff', GRI, 3, 4)
    s += daire(172, 58, 8, ACIK_KIRMIZI, KIRMIZI, 2)
    s += ok(98, 58, 134, 58, OK_GRI, 2.5)
    s += yazi(172, 22, 'ayrı tutulur', 9.5, KIRMIZI, kalin=True)
    return s, 'ayırmak, yalıtmak, izole etmek'


def indicate():
    s = _beher(30, 40, 46, 50, 34, ACIK_YESIL, YESIL) + yazi(53, 30, 'sıvı', 9, OK_GRI)
    s += dik(110, 26, 14, 64, '#ede9fe', '#7c3aed', 1.5, 2)
    s += ok(132, 58, 156, 58, OK_GRI, 2)
    s += dik(166, 26, 14, 64, '#ede9fe', '#7c3aed', 1.5, 2) + dik(167, 56, 12, 33, ACIK_KIRMIZI) + dik(167, 56, 12, 33, 'none', KIRMIZI, 1.5)
    s += yazi(173, 18, 'kızardı', 9.5, KIRMIZI, kalin=True) + yazi(206, 66, '= asit', 9.5, KIRMIZI, kalin=True)
    return s, 'göstermek, işaret etmek'


def mitigate():
    s = ''
    for x, renk, acik, h, t in ((60, KIRMIZI, ACIK_KIRMIZI, 64, 'önlemsiz'), (170, YESIL, ACIK_YESIL, 26, 'önlemle')):
        s += yol(f'M{x - 30} 88 Q{x - 14} {88 - h} {x} {88 - h} Q{x + 14} {88 - h} {x + 30} 88 Z', acik, renk, 2)
        s += yazi(x, 80 - h, t, 9.5, renk, kalin=True)
    s += dik(132, 50, 8, 38, ACIK_GRI, OK_GRI, 2)
    s += cizgi(20, 88, 220, 88, OK_GRI, 2)
    s += yazi(170, 30, 'zarar hafifler', 9.5, YESIL, kalin=True)
    return s, 'hafifletmek, etkisini azaltmak'


def metabolism():
    s = _cop_adam(120, 98, GRI, 1.5) + _disli(120, 64, 7, ACIK_SARI, SARI, 6)
    s += daire(34, 52, 12, KIRMIZI) + cizgi(34, 40, 37, 34, KAHVE, 2) + yazi(34, 82, 'besin', 9.5, GRI)
    s += ok(52, 54, 100, 60, OK_GRI, 2.5)
    s += ok(142, 56, 186, 48, SARI, 2.5)
    s += yol('M196 30 L188 48 L198 48 L190 66', cizgi_=SARI, k=3)
    s += yazi(200, 82, 'enerji', 9.5, SARI, kalin=True)
    return s, 'metabolizma'


def ecosystem():
    # göl: güneş, su, bitki, balık, kuş; hepsi tek bir sistem (kesikli çerçeve)
    s = '<rect x="8" y="6" width="224" height="94" rx="12" fill="none" stroke="#15803d" stroke-width="2" stroke-dasharray="6 4"/>'
    s += _gunes(30, 26, 9)
    s += yol('M86 92 Q140 58 220 92 Z', ACIK_MAVI, MAVI, 2)
    s += cizgi(16, 92, 224, 92, KAHVE, 2)
    s += bitki(52, 92, YESIL, boy=1.1)
    s += _balik(156, 82, '#fed7aa', SARI, 0.7)
    s += _kus(196, 30)
    s += yazi(112, 24, 'hepsi bir arada', 9.5, YESIL, kalin=True)
    return s, 'ekosistem (canlılar ve çevreleri)'


def hazardous():
    s = yol('M70 20 L110 88 H30 Z', ACIK_SARI, SARI, 3)
    s += cizgi(70, 42, 70 , 68, GRI, 5) + daire(70, 78, 3.5, GRI)
    s += dik(150, 40, 46, 50, '#e2e8f0', OK_GRI, 2.5, 4) + cizgi(150, 56, 196, 56, OK_GRI, 2) + cizgi(150, 74, 196, 74, OK_GRI, 2)
    s += yol('M166 40 Q160 28 170 20 Q172 30 178 26 Q184 34 176 40 Z', '#fdba74', KIRMIZI, 2)
    return s, 'tehlikeli, riskli'


def exception():
    s = ''
    for i in range(10):
        x, y = 30 + (i % 5) * 34, 36 + (i // 5) * 30
        if i == 7:
            s += yol(f'M{x} {y - 10} L{x + 10} {y + 8} H{x - 10} Z', ACIK_KIRMIZI, KIRMIZI, 2)
        else:
            s += daire(x, y, 9, ACIK_MAVI, MAVI, 2)
    s += yazi(120, 94, 'kurala uymayan tek örnek', 9.5, KIRMIZI, kalin=True)
    return s, 'istisna'


def potential():
    s = cizgi(14, 90, 226, 90, KAHVE, 2)
    s += bitki(60, 90, YESIL, boy=0.8)
    s += ok(84, 70, 120, 62, OK_GRI, 2)
    s += yol('M170 90 V56', cizgi_=KAHVE, k=3, ek=' stroke-dasharray="4 3"')
    s += f'<ellipse cx="170" cy="40" rx="36" ry="26" fill="none" stroke="{YESIL}" stroke-width="2" stroke-dasharray="5 4"/>'
    s += yazi(170, 44, 'olabilir', 9.5, YESIL, kalin=True)
    s += yazi(60, 30, 'fidan', 9.5, GRI)
    return s, 'olası, potansiyel'


def precaution():
    s = _cop_adam(70, 96, GRI, 1.5)
    s += dik(60, 34, 20, 6, ACIK_MAVI, MAVI, 1.5, 3)
    s += daire(54, 66, 5, ACIK_YESIL, YESIL, 1.5) + daire(86, 66, 5, ACIK_YESIL, YESIL, 1.5)
    s += _beher(150, 46, 40, 44, 24, ACIK_YESIL, YESIL)
    s += yazi(170, 38, 'önceden koru', 9.5, YESIL, kalin=True)
    s += yazi(100, 18, 'gözlük, eldiven', 9, OK_GRI, hiza='start')
    return s, 'önlem, tedbir'


RESIMLER_30F = [
    ('apply_v', apply), ('tolerate_v', tolerate), ('tendency_n', tendency), ('temporary_adj', temporary), ('symptom_term', symptom),
    ('stable_adj', stable), ('restore_v', restore), ('regulate_v', regulate), ('property_n', property_), ('prone_adj', prone),
    ('primary_adj', primary), ('preserve_v', preserve), ('variable_n', variable), ('support_v', support), ('obstacle_n', obstacle),
    ('hinder_v', hinder), ('negligible_adj', negligible), ('fragile_adj', fragile), ('durable_adj', durable), ('identical_adj', identical),
    ('distribute_v', distribute), ('isolate_v', isolate), ('indicate_v', indicate), ('mitigate_v', mitigate), ('metabolism_term', metabolism),
    ('ecosystem_term', ecosystem), ('hazardous_adj', hazardous), ('exception_n', exception), ('potential_adj', potential), ('precaution_n', precaution),
]


# ---------------------------------------------------------------- 31 Ara 00:08: bağlaçlar ve sık kelimeler (sıklık sırasıyla)

def _termometre(x, y, dolu, renk=KIRMIZI):
    """(x, y) haznenin merkezi; dolu: 0..1"""
    s = dik(x - 6, y - 62, 12, 58, '#fff', OK_GRI, 2, 6)
    h = 54 * dolu
    s += dik(x - 3, y - 4 - h, 6, h + 4, renk, rx=3)
    return s + daire(x, y, 10, renk, OK_GRI, 2)


def _kup(x, y, a, dolgu=ACIK_MAVI, renk=MAVI):
    return dik(x - a / 2, y - a, a, a, dolgu, renk, 2, 3)


def _isaret(x, y, dogru, r=9):
    if dogru:
        return daire(x, y, r, ACIK_YESIL, YESIL, 2) + yol(f'M{x - 4} {y} L{x - 1} {y + 4} L{x + 5} {y - 4}', cizgi_=YESIL, k=2.5)
    return daire(x, y, r, ACIK_KIRMIZI, KIRMIZI, 2) + yol(f'M{x - 4} {y - 4} L{x + 4} {y + 4} M{x + 4} {y - 4} L{x - 4} {y + 4}', cizgi_=KIRMIZI, k=2.5)


def _yagmur(x, y, b=1.0):
    s = _bulut(x, y, b)
    for dx in (-14, 0, 14):
        s += cizgi(x + dx * b, y + 16 * b, x + dx * b - 3, y + 24 * b, MAVI, 2)
    return s


def _gunes(x, y, r=12):
    s = ''
    for i in range(8):
        a = i * math.pi / 4
        s += cizgi(x + (r + 3) * math.cos(a), y + (r + 3) * math.sin(a), x + (r + 8) * math.cos(a), y + (r + 8) * math.sin(a), SARI, 2)
    return s + daire(x, y, r, ACIK_SARI, SARI, 2)


def _kova(x, y, carpi=False):
    s = yol(f'M{x - 14} {y - 18} L{x - 10} {y} H{x + 10} L{x + 14} {y - 18} Z', ACIK_MAVI, MAVI, 2)
    s += yol(f'M{x + 12} {y - 12} L{x + 28} {y - 22}', cizgi_=MAVI, k=3) + yol(f'M{x - 12} {y - 16} Q{x - 24} {y - 10} {x - 14} {y - 2}', cizgi_=MAVI, k=2)
    if carpi:
        s += yol(f'M{x - 18} {y - 26} L{x + 22} {y + 4} M{x + 22} {y - 26} L{x - 18} {y + 4}', cizgi_=KIRMIZI, k=3)
    return s


def as_():
    s = _termometre(34, 84, 0.25) + ok(54, 74, 54, 36, KIRMIZI, 3)
    s += _termometre(84, 84, 0.85)
    s += yazi(120, 56, '↔', 16, OK_GRI)
    for x, a in ((156, 30), (190, 20), (216, 11)):
        s += _kup(x, 84, a)
    s += damla(216, 94, 3) + ok(146, 96, 210, 96, MAVI, 2)
    return s, '-dıkça; -iken; -dığı için'


def because():
    s = cizgi(14, 88, 120, 88, KAHVE, 2) + bitki(60, 88, SARI, solgun=True, boy=1.3)
    s += yazi(60, 102 - 2, 'sonuç', 9.5, OK_GRI)
    s += _gunes(184, 34, 16)
    s += ok(162, 50, 92, 66, SARI, 3)
    s += yazi(184, 76, 'neden', 10, SARI, kalin=True)
    return s, 'çünkü, -dığı için'


def unless():
    s = _kova(56, 70, carpi=True)
    s += yazi(56, 92, 'sulanmazsa', 9.5, KIRMIZI, kalin=True)
    s += ok(98, 56, 140, 56, KIRMIZI, 3)
    s += cizgi(150, 88, 226, 88, KAHVE, 2) + bitki(188, 88, SARI, solgun=True, boy=1.3)
    return s, '-medikçe, -mezse (olmazsa)'


def although():
    s = _yagmur(64, 30, 1.1)
    for x in (34, 50, 66, 82, 98):
        s += cizgi(x, 64, x - 3, 72, MAVI, 2)
    s += _cop_adam(150, 92, GRI, 1.2)
    s += ok(170, 70, 222, 70, YESIL, 3)
    s += yazi(196, 60, 'yine de gider', 9.5, YESIL, kalin=True)
    s += cizgi(14, 92, 226, 92, OK_GRI, 1.5)
    return s, '-e rağmen, -dığı hâlde'


def _kitap(x, y):
    return (yol(f'M{x} {y} Q{x - 16} {y - 6} {x - 30} {y} V{y + 26} Q{x - 16} {y + 20} {x} {y + 26} Z', '#fff', MAVI, 2)
            + yol(f'M{x} {y} Q{x + 16} {y - 6} {x + 30} {y} V{y + 26} Q{x + 16} {y + 20} {x} {y + 26} Z', '#fff', MAVI, 2))


def so_that():
    s = _cop_adam(34, 92, GRI, 1.2) + cizgi(45, 60, 64, 52, GRI, 2.5)
    s += _ampul(88, 40, True)
    s += yol('M112 56 Q140 30 166 52', cizgi_=YESIL, k=2.5, ek=f' stroke-dasharray="5 4" marker-end="url(#o{YESIL[1:]})"')
    s += _kitap(196, 58)
    s += yazi(196, 98, 'okuyabilsin diye', 9.5, YESIL, kalin=True)
    return s, '-sın diye, -mesi için (amaç)'


def since():
    s = cizgi(20, 64, 220, 64, OK_GRI, 2)
    s += dik(36, 52, 4, 24, KIRMIZI) + yazi(38, 44, '2020', 10, KIRMIZI, kalin=True)
    s += dik(40, 58, 168, 12, ACIK_YESIL, YESIL, 2, 3)
    s += ok(150, 64, 214, 64, YESIL, 3)
    s += yazi(212, 44, 'şimdi', 10, YESIL, kalin=True)
    s += yazi(120, 92, 'o zamandan beri sürüyor', 9.5, OK_GRI)
    return s, '-den beri; -dığı için'


def _kus(x, y, renk=KAHVE):
    return (f'<ellipse cx="{x}" cy="{y}" rx="11" ry="8" fill="#fed7aa" stroke="{renk}" stroke-width="2"/>'
            + daire(x + 10, y - 7, 5, '#fed7aa', renk, 2) + yol(f'M{x + 15} {y - 8} L{x + 21} {y - 6} L{x + 15} {y - 4} Z', SARI)
            + yol(f'M{x - 4} {y - 2} Q{x - 2} {y - 14} {x + 6} {y - 6}', cizgi_=renk, k=2))


def such_as():
    s = '<ellipse cx="44" cy="50" rx="34" ry="24" fill="#eff6ff" stroke="#1D4ED8" stroke-width="2" stroke-dasharray="5 4"/>'
    s += yazi(44, 54, 'hayvanlar', 10, MAVI, kalin=True)
    for y in (26, 50, 76):
        s += ok(82, 50, 128, y, OK_GRI, 2)
    s += _balik(156, 24, ACIK_MAVI, MAVI, 0.8) + _kus(156, 54) + daire(156, 80, 7, '#fde68a', SARI, 2) + daire(166, 80, 6, '#fde68a', SARI, 2) + daire(176, 80, 5, '#fde68a', SARI, 2)
    s += yazi(204, 54, 'örnekler', 9.5, OK_GRI, 'start' if False else 'middle')
    return s, 'gibi (örnek sayarken)'


def despite():
    s = dik(14, 70, 212, 26, ACIK_GRI, OK_GRI, 2, 2)
    s += yol('M110 70 L118 80 L112 88 L120 96', cizgi_=OK_GRI, k=2)
    s += bitki(116, 72, YESIL, boy=1.3)
    s += yazi(54, 60, 'beton', 9.5, OK_GRI) + yazi(178, 34, 'yine de büyür', 9.5, YESIL, kalin=True)
    return s, '-e rağmen (+ isim)'


def until():
    s = dik(40, 14, 40, 10, ACIK_GRI, OK_GRI, 2, 2) + dik(70, 14, 10, 22, ACIK_GRI, OK_GRI, 2, 2)
    s += cizgi(75, 40, 75, 52, MAVI, 3)
    s += _beher(52, 52, 46, 44, 32)
    s += cizgi(44, 62, 104, 62, KIRMIZI, 2, ' stroke-dasharray="5 3"')
    s += yol('M150 40 L162 28 H178 L190 40 V56 L178 68 H162 L150 56 Z', KIRMIZI, '#7f1d1d', 2)
    s += yazi(170, 52, 'DUR', 10, '#fff', kalin=True)
    s += ok(108, 62, 140, 52, KIRMIZI, 2)
    s += yazi(170, 90, 'çizgiye gelene kadar', 9.5, OK_GRI)
    return s, '-e kadar, -ene dek'


def once_():
    s = dik(20, 36, 34, 46, '#fff', OK_GRI, 2, 4) + dik(30, 46, 14, 24, ACIK_YESIL, YESIL, 2, 3)
    s += yazi(37, 96, 'basınca', 9.5, OK_GRI)
    s += ok(64, 58, 120, 58, SARI, 3)
    s += yazi(92, 48, 'hemen', 10, SARI, kalin=True)
    s += _ampul(170, 50, True)
    return s, '-ince, -ir -mez'


def _caydanlik(x, y):
    s = yol(f'M{x - 18} {y} Q{x - 22} {y - 26} {x} {y - 28} Q{x + 22} {y - 26} {x + 18} {y} Z', ACIK_GRI, OK_GRI, 2)
    s += yol(f'M{x + 18} {y - 14} L{x + 30} {y - 24}', cizgi_=OK_GRI, k=3)
    for dx in (0, 8):
        s += yol(f'M{x + 30 + dx} {y - 30} Q{x + 26 + dx} {y - 38} {x + 32 + dx} {y - 44}', cizgi_='#94a3b8', k=2)
    return s


def while_():
    # aynı anda: biri okurken öteki uyuyor
    s = _saat(120, 26, 14)
    s += _cop_adam(30, 92, GRI, 1.1) + _kitap(72, 58)
    s += dik(150, 70, 80, 12, ACIK_MAVI, MAVI, 2, 3) + dik(150, 60, 8, 32, KAHVE) + dik(222, 64, 8, 28, KAHVE)
    s += daire(170, 62, 7, '#fff', GRI, 2) + yol('M177 64 Q200 58 222 64', cizgi_=GRI, k=2)
    s += yazi(176, 50, 'z z z', 11, MAVI, kalin=True)
    s += yazi(50, 22, 'biri okurken', 9.5, MAVI, kalin=True) + yazi(196, 22, 'öteki uyuyor', 9.5, MAVI, kalin=True)
    return s, '-iken; oysa'


def emission():
    s = cizgi(14, 94, 226, 94, KAHVE, 2)
    s += dik(40, 60, 90, 34, ACIK_GRI, OK_GRI, 2) + dik(104, 30, 16, 30, ACIK_GRI, OK_GRI, 2)
    for i, (x, y, b) in enumerate(((118, 22, 0.5), (140, 14, 0.7), (172, 10, 0.9))):
        s += _bulut(x, y + 8, b, '#e2e8f0', '#94a3b8')
    s += ok(150, 40, 196, 28, OK_GRI, 2.5)
    s += yazi(204, 52, 'CO₂', 11, GRI, kalin=True)
    return s, 'salım, emisyon (havaya verilen)'


def _karinca(x, y):
    s = ''
    for i, dx in enumerate((-10, 0, 10)):
        s += cizgi(x + dx, y, x + dx - 4, y + 8, GRI, 1.5) + cizgi(x + dx, y, x + dx + 4, y + 8, GRI, 1.5)
    return s + daire(x - 12, y, 5, GRI) + daire(x, y, 4, GRI) + daire(x + 12, y - 2, 4.5, GRI)


def yet():
    s = cizgi(14, 92, 226, 92, OK_GRI, 1.5)
    s += _karinca(108, 82)
    s += yol('M80 66 Q118 4 176 40 Q140 64 80 66 Z', ACIK_YESIL, YESIL, 2.5) + cizgi(84, 64, 168, 42, YESIL, 1.5)
    s += cizgi(118, 78, 120, 62, GRI, 1.5)
    s += yazi(40, 40, 'küçük', 10, OK_GRI) + yazi(206, 72, 'ama güçlü', 10, YESIL, kalin=True)
    return s, 'ama, yine de; henüz'


def considerable():
    s = cizgi(14, 92, 226, 92, OK_GRI, 1.5)
    s += yol('M30 92 Q60 72 74 40 Q92 20 112 42 Q128 70 154 92 Z', ACIK_SARI, SARI, 2.5)
    for x, y in ((70, 60), (92, 48), (104, 70), (82, 80), (120, 82)):
        s += daire(x, y, 2, SARI)
    s += yol('M188 86 L206 86 M196 86 V76', cizgi_=OK_GRI, k=2) + daire(196, 74, 3, ACIK_SARI, SARI, 1.5)
    s += yazi(92, 14, 'epey büyük', 10, SARI, kalin=True) + yazi(198, 64, 'bir tutam', 9, OK_GRI)
    return s, 'hatırı sayılır, epey büyük'


def obtain():
    s = ''
    for x, y in ((24, 40), (36, 34), (30, 52), (44, 46), (20, 60)):
        s += f'<ellipse cx="{x}" cy="{y}" rx="6" ry="4" fill="#fde68a" stroke="{SARI}" stroke-width="1.5"/>'
    s += yazi(32, 80, 'tohum', 9.5, OK_GRI)
    s += ok(58, 48, 86, 48)
    s += dik(92, 30, 50, 36, ACIK_GRI, OK_GRI, 2, 4) + dik(108, 14, 18, 16, OK_GRI, rx=2) + ok(117, 14, 117, 34, KIRMIZI, 2)
    s += ok(148, 48, 176, 48)
    s += _beher(184, 36, 34, 40, 22, '#fde68a', SARI)
    s += yazi(201, 92, 'yağ', 10, SARI, kalin=True)
    return s, 'elde etmek, edinmek'


def whether():
    s = _cop_adam(40, 94, GRI, 1.2)
    s += yazi(40, 32, '?', 22, MAVI, kalin=True)
    s += ok(64, 60, 112, 34, OK_GRI, 2.5) + ok(64, 64, 112, 84, OK_GRI, 2.5)
    s += _isaret(128, 30, True, 11) + _isaret(128, 86, False, 11)
    s += yazi(184, 34, 'olur mu', 10, YESIL, kalin=True) + yazi(184, 90, 'olmaz mı', 10, KIRMIZI, kalin=True)
    return s, '-ip -mediği (olup olmadığı)'


def _araba(x, y, renk=MAVI, acik=ACIK_MAVI):
    return (yol(f'M{x - 30} {y} V{y - 12} L{x - 18} {y - 14} L{x - 8} {y - 26} H{x + 12} L{x + 22} {y - 14} H{x + 30} V{y} Z', acik, renk, 2)
            + daire(x - 16, y, 7, GRI) + daire(x + 18, y, 7, GRI))


def _bisiklet(x, y, renk=YESIL):
    return (daire(x - 18, y, 12, 'none', renk, 2.5) + daire(x + 18, y, 12, 'none', renk, 2.5)
            + yol(f'M{x - 18} {y} L{x - 4} {y - 20} H{x + 12} L{x + 18} {y} M{x - 4} {y - 20} L{x} {y} L{x + 12} {y - 20} M{x - 8} {y - 26} H{x + 2} M{x + 12} {y - 20} L{x + 10} {y - 28}', cizgi_=renk, k=2.5))


def rather_than():
    s = _araba(56, 72, OK_GRI, ACIK_GRI) + yol('M22 40 L90 84 M90 40 L22 84', cizgi_=KIRMIZI, k=3)
    s += ok(104, 62, 140, 62, YESIL, 3)
    s += _bisiklet(184, 76) + _isaret(212, 30, True)
    s += yazi(56, 100, 'arabaya binmektense', 9.5, OK_GRI) + yazi(184, 100, 'bisiklet', 9.5, YESIL, kalin=True)
    return s, '-mektense, yerine'


def rapidly():
    s = eksen(30, 92, 120, 14)
    s += yol('M30 90 Q80 88 90 60 Q98 30 110 16', cizgi_=KIRMIZI, k=3.5)
    s += yol('M176 20 Q196 26 196 50 L188 66 H164 L156 50 Q156 26 176 20 Z', ACIK_GRI, OK_GRI, 2)
    s += daire(176, 42, 6, ACIK_MAVI, MAVI, 2)
    s += yol('M164 66 L170 84 L176 70 L182 84 L188 66', '#fdba74', KIRMIZI, 2)
    for x in (148, 204):
        s += cizgi(x, 70, x, 96, '#94a3b8', 2)
    return s, 'hızla, çabucak'


def _ev(x, y, b=1.0):
    return (dik(x - 20 * b, y - 26 * b, 40 * b, 26 * b, '#fff', KAHVE, 2) + yol(f'M{x - 26 * b} {y - 24 * b} L{x} {y - 44 * b} L{x + 26 * b} {y - 24 * b} Z', ACIK_KIRMIZI, KIRMIZI, 2)
            + dik(x - 6 * b, y - 14 * b, 12 * b, 14 * b, ACIK_SARI, KAHVE, 1.5))


def as_a_result():
    s = _yagmur(48, 30, 1.1)
    for x in (24, 40, 56, 72):
        s += cizgi(x, 64, x - 3, 74, MAVI, 2)
    s += ok(92, 52, 134, 52, OK_GRI, 3)
    s += _ev(184, 84)
    s += dik(144, 70, 82, 24, '#93c5fd', MAVI, 2) + yol('M144 74 Q158 68 172 74 T200 74 T226 74', cizgi_=MAVI, k=2)
    s += yazi(184, 30, 'sel', 10.5, MAVI, kalin=True)
    return s, 'sonuç olarak, bunun sonucunda'


def otherwise():
    s = _yagmur(36, 22, 0.8)
    s += ok(62, 46, 104, 30, YESIL, 2.5) + ok(62, 54, 104, 78, KIRMIZI, 2.5)
    s += _cop_adam(140, 50, GRI, 0.8) + yol('M126 22 Q140 6 154 22 Z', ACIK_MAVI, MAVI, 2) + _isaret(176, 30, True)
    s += _cop_adam(140, 96, GRI, 0.8)
    for x in (128, 140, 152):
        s += damla(x, 60, 3)
    s += _isaret(176, 82, False)
    s += yazi(212, 34, 'şemsiye', 9, YESIL) + yazi(212, 86, 'ıslanır', 9, KIRMIZI)
    return s, 'aksi takdirde, yoksa'


def moreover():
    s = cizgi(40, 92, 200, 92, OK_GRI, 1.5)
    s += _kup(80, 92, 30, ACIK_MAVI, MAVI) + _kup(80, 62, 30, ACIK_MAVI, MAVI)
    s += _kup(170, 60, 30, ACIK_YESIL, YESIL)
    s += ok(150, 46, 102, 30, YESIL, 2.5)
    s += yazi(170, 82, '+ bir de bu', 10, YESIL, kalin=True)
    return s, 'üstelik, ayrıca'


def _kilit(x, y, acik):
    s = dik(x - 16, y - 20, 32, 26, ACIK_SARI if acik else ACIK_GRI, SARI if acik else OK_GRI, 2.5, 4)
    if acik:
        s += yol(f'M{x - 10} {y - 20} V{y - 32} Q{x - 10} {y - 44} {x} {y - 44} Q{x + 10} {y - 44} {x + 10} {y - 32} V{y - 30}', cizgi_=SARI, k=3.5)
    else:
        s += yol(f'M{x - 10} {y - 20} V{y - 30} Q{x - 10} {y - 40} {x} {y - 40} Q{x + 10} {y - 40} {x + 10} {y - 30} V{y - 20}', cizgi_=OK_GRI, k=3.5)
    return s + daire(x, y - 8, 3, GRI)


def _anahtar(x, y, renk=SARI):
    return daire(x, y, 9, ACIK_SARI, renk, 2.5) + yol(f'M{x + 9} {y} H{x + 40} M{x + 32} {y} V{y + 8} M{x + 24} {y} V{y + 6}', cizgi_=renk, k=3)


def provided_that():
    s = _anahtar(32, 40)
    s += yazi(48, 64, 'anahtar varsa', 9.5, SARI, kalin=True)
    s += ok(86, 40, 130, 46, SARI, 3)
    s += _kilit(170, 72, True)
    s += _kilit(212, 72, False) + yazi(212, 92, 'yoksa', 8.5, OK_GRI)
    return s, '-mek şartıyla, -dığı takdirde'


def even_though():
    s = dik(16, 66, 120, 14, ACIK_MAVI, MAVI, 2, 3) + dik(16, 54, 10, 34, KAHVE) + dik(126, 60, 10, 28, KAHVE)
    s += daire(40, 58, 8, '#fff', GRI, 2) + yol('M48 60 Q90 52 126 60', cizgi_=GRI, k=2)
    s += yazi(60, 36, 'z z z', 11, MAVI, kalin=True)
    s += _saat(188, 52, 20)
    for a in (-0.6, -0.3, 0.3, 0.6):
        s += cizgi(188 + 26 * math.sin(a) * 1, 52 - 26 * math.cos(a), 188 + 34 * math.sin(a), 52 - 34 * math.cos(a), KIRMIZI, 2.5)
    s += yazi(188, 92, 'çalıyor', 10, KIRMIZI, kalin=True)
    return s, '-dığı hâlde (vurgulu)'


def minute():
    s = daire(150, 50, 30, '#f8fafc', GRI, 4) + cizgi(171, 72, 196, 96, GRI, 7)
    s += daire(150, 50, 2.2, KIRMIZI) + daire(156, 46, 1.6, KIRMIZI)
    s += yol('M40 90 Q34 40 70 30 Q100 40 96 90 Z', ACIK_YESIL, YESIL, 2) + yazi(68, 100, 'yaprak', 9.5, OK_GRI)
    s += ok(98, 36, 126, 44, OK_GRI, 2)
    s += yazi(214, 30, 'ufacık', 10, KIRMIZI, kalin=True)
    return s, 'çok küçük, ufacık (dakika değil)'


def in_order_to():
    s = cizgi(14, 94, 226, 94, KAHVE, 2)
    s += dik(176, 40, 14, 54, KAHVE) + daire(184, 30, 30, ACIK_YESIL, YESIL, 2) + daire(160, 40, 7, KIRMIZI)
    s += yol('M90 94 L132 26 M110 94 L150 30', cizgi_=KAHVE, k=3)
    for i in range(5):
        s += cizgi(98 + i * 8.4, 81 - i * 13.6, 116 + i * 8, 84 - i * 13, KAHVE, 2)
    s += _cop_adam(60, 94, GRI, 1.2)
    s += yol('M70 46 Q110 0 152 34', cizgi_=YESIL, k=2, ek=f' stroke-dasharray="5 4" marker-end="url(#o{YESIL[1:]})"')
    return s, '-mek için (amaç)'


def instead():
    s = dik(20, 22, 50, 70, ACIK_GRI, OK_GRI, 2, 3) + cizgi(45, 22, 45, 92, OK_GRI, 2)
    s += yol('M22 26 L68 88 M68 26 L22 88', cizgi_=KIRMIZI, k=3) + yazi(45, 102 - 2, 'asansör', 9, OK_GRI)
    s += yol('M110 92 H134 V76 H158 V60 H182 V44 H206 V28 H226', cizgi_=YESIL, k=3)
    s += _cop_adam(150, 60, GRI, 1.0)
    s += ok(78, 56, 110, 70, YESIL, 2.5)
    return s, 'onun yerine, bunun yerine'


def because_of():
    s = _bulut(50, 28, 1.1, '#cbd5e1', OK_GRI) + yol('M50 42 L42 58 L52 58 L44 76', cizgi_=SARI, k=3)
    for x in (24, 70):
        s += yol(f'M{x} 50 Q{x + 10} 46 {x + 6} 60', cizgi_=MAVI, k=2)
    s += ok(84, 52, 120, 60, OK_GRI, 3)
    s += cizgi(124, 92, 226, 92, KAHVE, 2)
    s += dik(132, 80, 80, 10, KAHVE, rx=3) + daire(214, 74, 16, ACIK_YESIL, YESIL, 2) + dik(140, 78, 12, 14, '#d6a77a', KAHVE, 1.5)
    s += yazi(54, 98, 'fırtına', 9.5, OK_GRI)
    return s, '-den dolayı, yüzünden (+ isim)'


def according_to():
    s = dik(22, 10, 60, 74, '#fff', OK_GRI, 2, 4)
    for i in range(4):
        s += daire(32, 24 + i * 16, 2.5, MAVI) + cizgi(40, 24 + i * 16, 72, 24 + i * 16, ACIK_GRI, 3)
    s += yazi(52, 106 - 6, 'tarif', 9.5, OK_GRI)
    s += ok(90, 54, 128, 54, OK_GRI, 3)
    s += dik(146, 54, 70, 34, '#fed7aa', KAHVE, 2, 4) + dik(146, 46, 70, 10, '#fecdd3', KIRMIZI, 2, 4)
    s += dik(178, 30, 4, 16, ACIK_SARI, SARI) + yol('M180 22 Q176 28 180 30 Q184 28 180 22', SARI)
    s += yazi(181, 100, 'tarife göre', 9.5, KAHVE, kalin=True)
    return s, '-e göre'


def largely():
    s = dik(40, 20, 80, 72, '#f8fafc', OK_GRI, 2.5, 8)
    for i in range(20):
        x, y = 52 + (i % 5) * 14, 32 + (i // 5) * 14
        kirmizi = i in (3, 16)
        s += daire(x, y + 4, 6, ACIK_KIRMIZI if kirmizi else ACIK_MAVI, KIRMIZI if kirmizi else MAVI, 1.5)
    s += yazi(178, 46, 'çoğu mavi', 11, MAVI, kalin=True) + yazi(178, 64, '(18 / 20)', 9.5, OK_GRI)
    return s, 'büyük ölçüde, çoğunlukla'


def gradually():
    s = cizgi(14, 88, 226, 88, KAHVE, 2)
    for i, b in enumerate((0.45, 0.7, 0.95, 1.25)):
        s += bitki(36 + i * 52, 88, YESIL, boy=b)
    s += ok(26, 100, 214, 100, OK_GRI, 2)
    s += yazi(30, 20, '1. gün', 9, OK_GRI, 'start') + yazi(214, 20, '30. gün', 9, OK_GRI, 'end')
    return s, 'giderek, yavaş yavaş'


RESIMLER_31A = [
    ('as_conj', as_), ('because_conj', because), ('unless_conj', unless), ('although_conj', although), ('so-that_conj', so_that),
    ('since_conj', since), ('such-as_conj', such_as), ('despite_conj', despite), ('until_conj', until), ('once_conj', once_),
    ('while_conj', while_), ('emission_n', emission), ('yet_conj', yet), ('considerable_adj', considerable), ('obtain_v', obtain),
    ('whether_conj', whether), ('rather-than_conj', rather_than), ('rapidly_adv', rapidly), ('as-a-result_conj', as_a_result), ('otherwise_conj', otherwise),
    ('moreover_conj', moreover), ('provided-that_conj', provided_that), ('even-though_conj', even_though), ('minute_adj', minute), ('in-order-to_conj', in_order_to),
    ('instead_conj', instead), ('because-of_conj', because_of), ('according-to_prep', according_to), ('largely_adv', largely), ('gradually_adv', gradually),
]


# ---------------------------------------------------------------- 31 Ara 02:08: sık kelimeler (sıklık sırasıyla, "for example" ve sonrası)

def _elma(x, y, r=9, dolgu=ACIK_KIRMIZI, renk=KIRMIZI):
    return daire(x, y, r, dolgu, renk, 2) + cizgi(x, y - r, x + 2, y - r - 6, KAHVE, 2) + yol(f'M{x + 2} {y - r - 4} Q{x + 10} {y - r - 8} {x + 12} {y - r - 2} Q{x + 6} {y - r} {x + 2} {y - r - 4} Z', ACIK_YESIL, YESIL, 1.2)


def for_example():
    s = yol('M16 54 H112 L102 94 H26 Z', '#fde68a', KAHVE, 2.5)
    for x, y, d, r in ((36, 46, ACIK_SARI, SARI), (56, 42, '#fed7aa', '#c2410c'), (76, 46, ACIK_YESIL, YESIL), (96, 44, '#ddd6fe', '#6d28d9')):
        s += daire(x, y, 10, d, r, 2)
    s += yazi(64, 22, 'meyveler', 10, OK_GRI)
    s += ok(118, 54, 150, 54, KIRMIZI, 3)
    s += daire(184, 54, 26, 'none', KIRMIZI, 2, ' stroke-dasharray="4 3"') + _elma(184, 58, 13)
    s += yazi(184, 98, 'biri: elma', 10, KIRMIZI, kalin=True)
    return s, 'örneğin (bir örnek verir)'


def for_instance():
    s = ''
    for i, x in enumerate((26, 58, 90, 122)):
        s += _kus(x, 40 + (i % 2) * 14, OK_GRI)
    s += yazi(74, 90, 'kuşlar', 10, OK_GRI)
    s += ok(140, 54, 166, 54, MAVI, 3)
    s += dik(170, 22, 58, 62, ACIK_MAVI, MAVI, 2, 6) + _kus(200, 54, MAVI)
    s += yazi(199, 100, 'mesela biri', 9.5, MAVI, kalin=True)
    return s, 'örneğin, mesela'


def as_long_as():
    s = cizgi(14, 90, 226, 90, KAHVE, 2)
    s += dik(14, 12, 130, 74, '#f0fdf4', YESIL, 1.5, 4, ' stroke-dasharray="4 3"')
    for x in (34, 74, 114):
        s += damla(x, 26, 4) + damla(x + 10, 36, 3)
        s += bitki(x + 6, 90, YESIL, boy=0.9)
    s += yazi(79, 102 - 2, 'su verildikçe yaşar', 9, YESIL, kalin=True)
    s += bitki(190, 90, '#a8a29e', solgun=True, boy=1.1) + yazi(194, 30, 'su yok', 9.5, OK_GRI)
    return s, '-dığı sürece'


def steadily():
    s = eksen()
    s += yol('M30 92 H60 V78 H90 V64 H120 V50 H150 V36 H180 V22 H210', cizgi_=YESIL, k=3)
    for i, x in enumerate((75, 105, 135, 165, 195)):
        s += daire(x, 78 - i * 14 - 4, 2.5, YESIL)
    s += yazi(80, 30, 'her adım eşit', 10, YESIL, kalin=True)
    return s, 'istikrarlı biçimde, düzenli olarak'


def origin():
    s = cizgi(14, 70, 226, 70, KAHVE, 2.5)
    s += dik(110, 30, 12, 40, KAHVE) + daire(116, 26, 24, ACIK_YESIL, YESIL, 2)
    s += yol('M116 70 Q112 80 116 92 M116 74 Q100 80 96 88 M116 74 Q132 80 136 88', cizgi_=KAHVE, k=2)
    s += f'<ellipse cx="116" cy="96" rx="6" ry="4" fill="{ACIK_SARI}" stroke="{SARI}" stroke-width="2"/>'
    s += daire(116, 96, 10, 'none', KIRMIZI, 2)
    s += cizgi(126, 94, 160, 86, KIRMIZI, 1.5) + yazi(190, 84, 'buradan başladı', 9.5, KIRMIZI, kalin=True)
    return s, 'köken, kaynak (başladığı yer)'


def confirm():
    s = _cop_adam(30, 92, GRI, 1.1)
    s += daire(70, 30, 18, '#fff', OK_GRI, 1.5, ' stroke-dasharray="3 3"') + yazi(70, 36, '?', 16, OK_GRI, kalin=True)
    s += yol('M52 44 L40 52', cizgi_=OK_GRI, k=1.5)
    s += ok(96, 56, 130, 56, OK_GRI, 3)
    s += yol('M136 76 L170 50 L176 58 L142 84 Z', ACIK_GRI, OK_GRI, 2) + cizgi(152, 80, 146, 96, OK_GRI, 2.5) + cizgi(152, 80, 162, 96, OK_GRI, 2.5)
    s += daire(204, 32, 14, ACIK_MAVI, MAVI, 2) + _isaret(220, 60, True, 10)
    s += yazi(204, 88, 'gerçekten var', 9, YESIL, kalin=True)
    return s, 'doğrulamak, teyit etmek'


def _pusula(x, y, r=12):
    return (daire(x, y, r, '#fff', OK_GRI, 2) + yol(f'M{x} {y - r + 2} L{x + 4} {y} L{x - 4} {y} Z', KIRMIZI)
            + yol(f'M{x} {y + r - 2} L{x + 4} {y} L{x - 4} {y} Z', ACIK_GRI, OK_GRI, 1))


def similarly():
    s = cizgi(120, 12, 120, 96, ACIK_GRI, 2)
    s += _balik(54, 46, ACIK_MAVI, MAVI, 1.1)
    s += _pusula(56, 76)
    s += _kus(180, 42, KAHVE)
    s += _pusula(182, 76)
    s += yazi(57, 100, 'balık yön bulur', 9, OK_GRI) + yazi(183, 100, 'kuş da öyle', 9, KAHVE, kalin=True)
    return s, 'benzer şekilde'


def in_addition():
    s = dik(60, 10, 96, 88, '#fff', OK_GRI, 2, 4) + dik(92, 6, 32, 10, ACIK_GRI, OK_GRI, 1.5, 3)
    for i in range(2):
        s += _isaret(76, 32 + i * 22, True, 7) + cizgi(90, 32 + i * 22, 144, 32 + i * 22, ACIK_GRI, 4)
    s += daire(76, 76, 8, ACIK_YESIL, YESIL, 2) + yol('M72 76 H80 M76 72 V80', cizgi_=YESIL, k=2.5) + cizgi(90, 76, 144, 76, YESIL, 4)
    s += ok(196, 76, 152, 76, YESIL, 2.5) + yazi(200, 66, 'bir madde daha', 9.5, YESIL, kalin=True)
    return s, 'buna ek olarak, ayrıca'


def previously():
    s = ok(20, 70, 222, 70, OK_GRI, 2.5)
    s += cizgi(188, 62, 188, 78, GRI, 3) + yazi(188, 92, 'şimdi', 10, GRI, kalin=True)
    s += daire(70, 70, 7, ACIK_SARI, SARI, 2.5) + yazi(70, 92, 'daha önce', 10, SARI, kalin=True)
    s += yol('M180 52 Q130 14 80 52', cizgi_=SARI, k=2.5, ek=f' stroke-dasharray="5 4" marker-end="url(#o{SARI[1:]})"')
    return s, 'daha önce, önceden'


def examine():
    s = dik(40, 88, 70, 8, OK_GRI, rx=2) + yol('M60 88 V76 Q60 54 82 40', cizgi_=OK_GRI, k=6)
    s += yol('M74 18 L96 44 L88 50 L66 24 Z', ACIK_GRI, OK_GRI, 2) + dik(52, 66, 50, 5, OK_GRI, rx=2)
    s += daire(176, 52, 36, '#f0f9ff', MAVI, 3)
    for x, y in ((162, 40), (188, 38), (172, 62), (196, 64), (156, 66)):
        s += daire(x, y, 8, ACIK_YESIL, YESIL, 1.5) + daire(x + 1, y, 2.5, YESIL)
    s += ok(110, 52, 136, 52, OK_GRI, 2.5)
    return s, 'incelemek'


def even_if():
    s = yol('M12 96 L12 40 L54 40 L54 96 Z', '#93c5fd', MAVI, 2)
    s += dik(54, 30, 12, 66, ACIK_GRI, OK_GRI, 2) + yol('M58 34 L64 50 L56 62 L64 78', cizgi_=KIRMIZI, k=2.5)
    s += yol('M66 80 Q90 82 108 96', cizgi_=MAVI, k=4)
    s += yol('M100 96 Q150 96 172 52 Q190 32 228 34 V96 Z', '#d6d3d1', '#78716c', 2)
    s += _ev(200, 34, 0.7) + _isaret(216, 10, True, 8)
    s += yazi(36, 26 - 4, 'baraj yıkılsa', 9, KIRMIZI) + yazi(132, 50, 'kasaba güvende', 9, YESIL, kalin=True)
    return s, '-se bile'


def _cicek(x, y, renk=KIRMIZI, acik=ACIK_KIRMIZI):
    s = cizgi(x, y, x, y - 22, YESIL, 2.5)
    for a in range(5):
        t = a * 2 * math.pi / 5
        s += daire(x + 6 * math.cos(t), y - 28 + 6 * math.sin(t), 5, acik, renk, 1.5)
    return s + daire(x, y - 28, 3.5, ACIK_SARI, SARI, 1.5)


def delay():
    s = ok(24, 46, 222, 46, OK_GRI, 1.5) + ok(24, 94, 222, 94, OK_GRI, 1.5)
    s += _cicek(92, 44) + yazi(22, 30, 'normal', 9.5, OK_GRI, 'start')
    s += _cicek(196, 92) + yazi(22, 78, 'soğukta', 9.5, MAVI, 'start', True)
    s += cizgi(92, 50, 92, 96, ACIK_GRI, 1.5, ' stroke-dasharray="3 3"')
    s += ok(98, 70, 186, 70, MAVI, 2.5) + yazi(140, 64, 'geç kaldı', 9, MAVI, kalin=True)
    return s, 'geciktirmek, ertelemek'


def abruptly():
    s = cizgi(14, 54, 226, 54, ACIK_GRI, 1)
    d = 'M16 54'
    for i in range(10):
        x = 16 + i * 12
        d += f' Q{x + 3} {30 if i % 2 == 0 else 78} {x + 6} 54 T{x + 12} 54'
    s += yol(d, cizgi_=MAVI, k=2.5)
    s += cizgi(142, 20, 142, 88, KIRMIZI, 3) + cizgi(142, 54, 222, 54, MAVI, 2.5)
    s += yazi(184, 40, 'birden kesildi', 9.5, KIRMIZI, kalin=True)
    return s, 'aniden, birdenbire'


def throughout():
    s = _gunes(28, 30, 10)
    s += yol('M214 18 A14 14 0 1 0 226 40 A11 11 0 1 1 214 18 Z', '#e0e7ff', '#4338ca', 2)
    s += dik(20, 62, 200, 18, ACIK_YESIL, YESIL, 2, 4)
    for i in range(1, 6):
        s += cizgi(20 + i * 33.3, 62, 20 + i * 33.3, 80, YESIL, 1)
    s += ok(20, 92, 220, 92, OK_GRI, 2) + yazi(120, 54, 'baştan sona', 10, YESIL, kalin=True)
    return s, 'boyunca, her yerinde'


def _protein(x, y, bozuk=False, renk=MAVI):
    if bozuk:
        return yol(f'M{x - 20} {y - 8} L{x - 10} {y} M{x - 4} {y - 10} L{x + 4} {y + 4} M{x + 10} {y - 6} L{x + 20} {y + 6}', cizgi_=renk, k=3)
    return yol(f'M{x - 20} {y} Q{x - 16} {y - 16} {x - 6} {y - 6} Q{x} {y + 8} {x + 6} {y - 6} Q{x + 14} {y - 18} {x + 20} {y}', cizgi_=renk, k=3)


def likewise():
    s = ''
    for y, neden, renk in ((28, 'ısı', KIRMIZI), (76, 'asit', '#7c3aed')):
        s += yazi(30, y + 4, neden, 10.5, renk, kalin=True) + ok(50, y, 72, y, OK_GRI, 2.5)
        s += _protein(98, y) + ok(126, y, 150, y, OK_GRI, 2.5) + _protein(178, y, True)
    s += yazi(214, 56, '=', 22, GRI, kalin=True)
    return s, 'aynı şekilde, benzer biçimde'


def consequently():
    s = _gunes(28, 28, 12)
    s += ok(50, 50, 80, 62, OK_GRI, 2.5)
    s += dik(84, 66, 136, 26, '#e7d3b0', KAHVE, 2, 4)
    s += yol('M96 70 L106 80 L102 90 M130 68 L136 78 L148 82 M170 70 L164 82 L176 90 M200 68 L206 80', cizgi_=KAHVE, k=1.5)
    s += _balik(156, 76, ACIK_GRI, OK_GRI, 1.0) + yol('M160 70 L168 78 M168 70 L160 78', cizgi_=KIRMIZI, k=2)
    s += yazi(108, 30, 'kurudu', 9.5, KAHVE, kalin=True) + yazi(196, 56, 'balık öldü', 9.5, KIRMIZI, kalin=True)
    return s, 'sonuç olarak'


def break_down():
    s = ''
    for i in range(6):
        s += daire(22 + i * 14, 48, 6, ACIK_MAVI, MAVI, 2) + (cizgi(28 + i * 14, 48, 30 + i * 14, 48, MAVI, 2) if i < 5 else '')
    s += yazi(57, 76, 'uzun zincir', 9.5, OK_GRI)
    s += yol('M110 48 L130 36 A16 16 0 1 1 130 60 Z', ACIK_SARI, SARI, 2) + daire(128, 40, 2, GRI)
    s += ok(150, 48, 168, 48, OK_GRI, 2.5)
    for x, y in ((180, 30), (204, 40), (188, 58), (214, 64), (182, 82), (208, 88)):
        s += daire(x, y, 6, ACIK_MAVI, MAVI, 2)
    s += yazi(132, 86, 'enzim', 9.5, SARI, kalin=True)
    return s, 'ayrışmak, parçalanmak; bozulmak'


def transform():
    s = cizgi(14, 88, 100, 88, YESIL, 2)
    for i in range(5):
        s += daire(26 + i * 12, 80, 7, ACIK_YESIL, YESIL, 1.5)
    s += daire(88, 76, 8, ACIK_YESIL, YESIL, 1.5) + daire(91, 74, 1.5, GRI)
    s += ok(108, 64, 142, 64, OK_GRI, 3)
    s += yol('M190 60 Q160 20 156 40 Q152 62 190 64 Q164 76 170 92 Q182 96 190 66 Z', '#fed7aa', '#c2410c', 2)
    s += yol('M190 60 Q220 20 224 40 Q228 62 190 64 Q216 76 210 92 Q198 96 190 66 Z', '#fed7aa', '#c2410c', 2)
    s += cizgi(190, 52, 190, 84, GRI, 3) + yol('M190 52 Q184 40 180 38 M190 52 Q196 40 200 38', cizgi_=GRI, k=1.5)
    return s, 'dönüştürmek, biçimini değiştirmek'


def as_soon_as():
    s = _termometre(40, 90, 0.82)
    s += cizgi(28, 40, 52, 40, KIRMIZI, 2, ' stroke-dasharray="3 2"') + yazi(60, 38, 'sınır', 9, KIRMIZI, 'start')
    s += ok(92, 52, 128, 52, KIRMIZI, 3) + yazi(110, 76, 'hemen', 10, KIRMIZI, kalin=True)
    s += yol('M162 70 Q162 34 180 34 Q198 34 198 70 L204 76 H156 Z', ACIK_SARI, SARI, 2.5) + daire(180, 82, 5, SARI)
    for a in (-1, 1):
        s += yol(f'M{180 + a * 30} 40 Q{180 + a * 36} 54 {180 + a * 30} 68', cizgi_=KIRMIZI, k=2)
    return s, '-ir -mez'


def approach():
    s = daire(34, 56, 8, ACIK_GRI, OK_GRI, 2) + _hedef(206, 56, 18)
    s += yol('M42 56 Q70 4 100 40 Q130 96 160 30 Q176 10 188 50', cizgi_=ACIK_GRI, k=2.5, ek=' stroke-dasharray="5 4"')
    s += ok(44, 62, 184, 62, YESIL, 3)
    s += yazi(96, 82, 'yeni yol', 10, YESIL, kalin=True) + yazi(100, 16, 'eski yol', 9.5, OK_GRI)
    return s, 'yaklaşım (bir işe bakış ve yöntem)'


def accuracy():
    s = dik(20, 18, 86, 40, '#fff', OK_GRI, 2, 4) + yazi(63, 44, '25,0 °C', 13, GRI, kalin=True) + yazi(63, 70, 'gerçek', 9.5, OK_GRI)
    s += dik(134, 18, 86, 40, '#f0fdf4', YESIL, 2.5, 4) + yazi(177, 44, '25,0 °C', 13, YESIL, kalin=True) + yazi(177, 70, 'ölçülen', 9.5, YESIL)
    s += yazi(120, 44, '=', 18, YESIL, kalin=True) + _isaret(177, 88, True, 9)
    return s, 'doğruluk, isabet (gerçeğe yakınlık)'


def scarcely():
    s = _gunes(120, 14, 8)
    for i, d in enumerate(('#bfdbfe', '#60a5fa', '#2563eb', '#1e3a8a')):
        s += dik(14, 30 + i * 18, 212, 18, d)
    for dx in (-60, -30, 0, 30, 60):
        s += cizgi(120 + dx * 0.3, 30, 120 + dx, 48, ACIK_SARI, 2.5)
    for dx in (-30, 30):
        s += cizgi(120 + dx, 48, 120 + dx * 1.3, 66, ACIK_SARI, 2)
    s += cizgi(120, 66, 122, 102, ACIK_SARI, 1.2)
    s += yazi(178, 98, 'dipte çok az ışık', 9, '#fff', 'middle', True)
    return s, 'neredeyse hiç, ancak'


def prolong():
    s = dik(16, 20, 40, 70, '#f8fafc', MAVI, 2.5, 6) + cizgi(16, 44, 56, 44, MAVI, 2) + cizgi(50, 26, 50, 38, MAVI, 2.5) + cizgi(50, 50, 50, 62, MAVI, 2.5)
    s += _elma(36, 72, 7)
    s += dik(76, 30, 40, 14, ACIK_KIRMIZI, KIRMIZI, 2, 3) + yazi(120, 41, 'dışarıda', 9, KIRMIZI, 'start')
    s += dik(76, 64, 120, 14, ACIK_MAVI, MAVI, 2, 3) + yazi(76, 92, 'buzdolabında daha uzun', 9, MAVI, 'start', True)
    s += ok(118, 58, 214, 58, MAVI, 2)
    return s, 'uzatmak (süre)'


def monitor():
    s = dik(70, 14, 110, 70, '#0f172a', GRI, 3, 6) + dik(116, 84, 18, 8, GRI) + dik(100, 92, 50, 4, GRI, rx=2)
    s += yol('M78 54 H100 L106 40 L112 68 L118 30 L124 60 L130 54 H150 L156 44 L162 62 L166 54 H172', cizgi_='#4ade80', k=2)
    s += yazi(160, 30, '72', 11, '#4ade80', kalin=True)
    s += f'<ellipse cx="30" cy="50" rx="18" ry="11" fill="#fff" stroke="{GRI}" stroke-width="2"/>' + daire(30, 50, 6, MAVI)
    s += ok(50, 50, 66, 50, OK_GRI, 2)
    s += _saat(212, 48, 14) + yazi(212, 82, 'sürekli', 9, OK_GRI)
    return s, 'izlemek, takip etmek'


def in_spite_of():
    s = ''
    for i in range(5):
        s += dik(20, 82 - i * 12, 60, 10, ('#bfdbfe', '#fde68a', '#bbf7d0', '#fecaca', '#ddd6fe')[i], OK_GRI, 1.5, 2)
    s += yazi(50, 18, 'yıllarca araştırma', 9, OK_GRI)
    s += ok(92, 58, 126, 58, OK_GRI, 3)
    s += daire(176, 54, 30, '#fff', KIRMIZI, 2.5) + yazi(176, 66, '?', 34, KIRMIZI, kalin=True)
    s += yazi(176, 100, 'hâlâ bilinmiyor', 9, KIRMIZI, kalin=True)
    return s, '-e rağmen (+ isim)'


def virtually():
    s = _gunes(206, 24, 11)
    s += f'<ellipse cx="96" cy="64" rx="84" ry="28" fill="#93c5fd" stroke="{MAVI}" stroke-width="2.5"/>'
    s += yol('M150 58 L160 55 L163 62 L153 65 Z', '#fff', '#64748b', 1.5)
    s += cizgi(163, 64, 192, 80, OK_GRI, 1.2)
    s += yazi(70, 66, 'neredeyse hepsi', 10, '#fff', kalin=True) + yazi(70, 80, 'eridi', 10, '#fff', kalin=True)
    s += yazi(204, 92, 'tek parça buz', 9, OK_GRI)
    return s, 'neredeyse, hemen hemen'


def precise():
    s = dik(14, 56, 212, 26, ACIK_SARI, SARI, 2, 2)
    for i in range(43):
        x = 18 + i * 4.9
        s += cizgi(x, 56, x, 56 + (12 if i % 10 == 0 else 8 if i % 5 == 0 else 5), KAHVE, 1)
    s += dik(60, 36, 40, 20, ACIK_GRI, OK_GRI, 2, 2) + cizgi(100.1, 30, 100.1, 90, KIRMIZI, 2)
    s += dik(124, 14, 92, 26, '#fff', KIRMIZI, 2, 4) + yazi(170, 32, '12,37 mm', 12, KIRMIZI, kalin=True)
    s += yazi(60, 100, 'tam ölçü', 9.5, OK_GRI)
    return s, 'kesin, tam, hassas'


def on_the_other_hand():
    s = cizgi(120, 10, 120, 98, ACIK_GRI, 2)
    s += yol('M24 84 L40 62 L58 70 L72 58 L92 84 Z', GRI, '#0f172a', 2)
    s += yazi(58, 30, '+ ucuz', 11, YESIL, kalin=True)
    s += dik(150, 54, 50, 34, ACIK_GRI, OK_GRI, 2) + dik(186, 30, 10, 24, ACIK_GRI, OK_GRI, 2)
    s += _bulut(208, 20, 0.6, '#94a3b8', '#475569')
    s += yazi(162, 30, '− kirletir', 10.5, KIRMIZI, kalin=True)
    s += yazi(58, 100, 'bir yanda', 9, OK_GRI) + yazi(178, 100, 'öte yanda', 9, OK_GRI)
    return s, 'öte yandan, diğer taraftan'


def on_behalf_of():
    s = ''
    for i, x in enumerate((24, 44, 64, 84)):
        s += _cop_adam(x, 92, '#94a3b8', 0.75)
    s += dik(14, 14, 82, 86, 'none', OK_GRI, 1.5, 6, ' stroke-dasharray="4 3"') + yazi(55, 26, 'ekip', 9.5, OK_GRI)
    s += ok(100, 60, 128, 60, OK_GRI, 2.5)
    s += _cop_adam(160, 70, MAVI, 1.0) + dik(144, 70, 32, 26, ACIK_MAVI, MAVI, 2, 2)
    s += yol('M176 34 L202 26 L202 46 Z', ACIK_SARI, SARI, 2) + yazi(214, 62, 'hepimiz', 9, MAVI, kalin=True)
    return s, 'adına'


def due_to():
    s = dik(22, 46, 22, 44, ACIK_GRI, OK_GRI, 2, 4) + dik(28, 34, 10, 12, OK_GRI, rx=2) + cizgi(38, 38, 52, 38, OK_GRI, 3)
    for x, y in ((62, 32), (70, 40), (64, 46), (76, 30), (80, 44), (72, 52)):
        s += daire(x, y, 2.2, '#a3e635')
    s += ok(90, 44, 128, 52, OK_GRI, 3)
    s += f'<ellipse cx="172" cy="58" rx="20" ry="13" fill="{ACIK_SARI}" stroke="{GRI}" stroke-width="2"/>'
    for dx in (-8, 0, 8):
        s += cizgi(172 + dx, 46, 172 + dx, 70, GRI, 2.5)
    s += f'<ellipse cx="168" cy="40" rx="12" ry="7" fill="#e0f2fe" stroke="{OK_GRI}" stroke-width="1.5"/>'
    s += yol('M148 32 L198 84 M198 32 L148 84', cizgi_=KIRMIZI, k=3)
    s += yazi(36, 100, 'tarım ilacı', 9, OK_GRI) + yazi(174, 100, 'arı azalıyor', 9, KIRMIZI, kalin=True)
    return s, '-den dolayı, nedeniyle (+ isim)'


RESIMLER_31C = [
    ('for-example_conj', for_example), ('as-long-as_conj', as_long_as), ('steadily_adv', steadily), ('origin_n', origin), ('confirm_v', confirm),
    ('similarly_conj', similarly), ('in-addition_conj', in_addition), ('for-instance_conj', for_instance), ('previously_adv', previously), ('examine_v', examine),
    ('even-if_conj', even_if), ('delay_v', delay), ('abruptly_adv', abruptly), ('throughout_prep', throughout), ('likewise_conj', likewise),
    ('consequently_conj', consequently), ('break-down_phr', break_down), ('transform_v', transform), ('as-soon-as_conj', as_soon_as), ('approach_n', approach),
    ('accuracy_n', accuracy), ('scarcely_adv', scarcely), ('prolong_v', prolong), ('monitor_v', monitor), ('in-spite-of_conj', in_spite_of),
    ('virtually_adv', virtually), ('precise_adj', precise), ('on-the-other-hand_conj', on_the_other_hand), ('on-behalf-of_prep', on_behalf_of), ('due-to_conj', due_to),
]


# ---------------------------------------------------------------- 31 Ara 03:08: sık kelimeler (sıklık sırasıyla, "dramatically" ve sonrası)

def dramatically():
    s = eksen()
    s += yol('M30 86 L70 82 L110 78 L130 74 L150 60 L170 34 L188 14', cizgi_=KIRMIZI, k=3.5, ek=f' marker-end="url(#o{KIRMIZI[1:]})"')
    s += yazi(74, 66, 'yavaş', 9.5, OK_GRI) + yazi(206, 40, 'birden çok', 9.5, KIRMIZI, kalin=True)
    return s, 'çarpıcı biçimde, büyük ölçüde'


def by_the_time():
    s = ok(14, 82, 226, 82, OK_GRI, 2.5)
    s += cizgi(84, 74, 84, 90, SARI, 3) + yazi(84, 100, 'ateş geçti', 9, SARI, kalin=True)
    s += cizgi(176, 74, 176, 90, MAVI, 3) + yazi(176, 100, 'doktor geldi', 9, MAVI, kalin=True)
    s += _termometre(84, 68, 0.2, YESIL) + _isaret(108, 30, True, 8)
    s += _cop_adam(176, 66, MAVI, 1.0) + dik(186, 46, 14, 10, '#fff', MAVI, 1.5, 2)
    s += yazi(132, 20, 'zaten', 10, SARI, kalin=True)
    return s, '-dığında (zaten), -e kadar'


def prediction():
    s = eksen()
    s += yol('M30 80 L60 72 L90 66 L120 54', cizgi_=MAVI, k=3)
    for x, y in ((40, 78), (60, 72), (80, 68), (100, 62), (120, 54)):
        s += daire(x, y, 3, MAVI)
    s += yol('M120 54 L150 44 L180 32 L210 20', cizgi_=SARI, k=3, ek=' stroke-dasharray="6 4"')
    s += dik(120, 10, 98, 84, 'none', SARI, 1.5, 4, ' stroke-dasharray="3 3"')
    s += yazi(168, 74, 'gelecek?', 10, SARI, kalin=True) + yazi(74, 46, 'ölçülen', 9, MAVI)
    return s, 'öngörü, tahmin'


def neither_nor():
    s = ''
    for x, ad in ((60, '1. test'), (172, '2. test')):
        s += dik(x - 30, 16, 60, 56, '#fff', OK_GRI, 2, 4)
        s += yol(f'M{x - 24} 50 H{x + 24}', cizgi_=OK_GRI, k=2.5)
        s += _isaret(x + 20, 26, False, 8) + yazi(x, 88, ad, 10, OK_GRI, kalin=True)
    s += yazi(116, 104 - 6, 'değişim yok', 9, KIRMIZI, kalin=True)
    return s, 'ne ... ne ...'


def limitation():
    s = ''
    for x in (30, 50, 70):
        s += _cop_adam(x, 82, OK_GRI, 0.8)
    s += yazi(50, 98, 'yalnız 3 kişi', 9, KIRMIZI, kalin=True)
    s += dik(110, 18, 116, 74, 'none', ACIK_GRI, 1.5, 6, ' stroke-dasharray="4 3"')
    for i in range(12):
        s += _cop_adam(124 + (i % 6) * 18, 50 + (i // 6) * 34, ACIK_GRI, 0.6)
    s += yazi(168, 104 - 6, 'gereken', 9, OK_GRI)
    s += _isaret(92, 26, False, 8)
    return s, 'sınırlama, kısıt; eksiklik'


def in_contrast():
    s = cizgi(120, 10, 120, 98, ACIK_GRI, 2)
    s += daire(60, 50, 26, '#fdba74', '#c2410c', 2.5) + _termometre(100, 82, 0.95)
    s += yazi(60, 98, 'Venüs sıcak', 9.5, '#c2410c', kalin=True)
    s += daire(176, 50, 22, '#fca5a5', KIRMIZI, 2.5) + daire(168, 44, 4, '#f87171') + daire(184, 58, 3, '#f87171')
    s += _termometre(216, 82, 0.12, MAVI)
    s += yazi(176, 98, 'Mars soğuk', 9.5, MAVI, kalin=True)
    s += yazi(120, 56, '↔', 16, OK_GRI, kalin=True)
    return s, 'buna karşın, aksine'


def flexible():
    s = dik(14, 42, 40, 10, ACIK_GRI, OK_GRI, 2, 2, ' transform="rotate(14 54 52)"') + dik(58, 42, 40, 10, ACIK_GRI, OK_GRI, 2, 2, ' transform="rotate(-14 58 52)"')
    s += yol('M52 36 L56 44 L52 50 L58 60', cizgi_=KIRMIZI, k=2.5) + yazi(56, 26, 'sert', 9.5, OK_GRI)
    s += yazi(56, 86, 'kırılır', 9.5, KIRMIZI)
    s += yol('M124 74 Q170 10 216 74', cizgi_=MAVI, k=9)
    s += yol('M124 74 Q170 10 216 74', cizgi_='#93c5fd', k=4)
    s += yazi(170, 96, 'eğilir, kırılmaz', 9.5, YESIL, kalin=True)
    return s, 'esnek'


def equipment():
    s = dik(14, 76, 212, 8, KAHVE, rx=2)
    s += yol('M30 76 V60 Q30 40 50 30', cizgi_=OK_GRI, k=5) + yol('M42 22 L58 40 L52 44 L36 26 Z', ACIK_GRI, OK_GRI, 2) + dik(22, 70, 30, 6, OK_GRI, rx=2)
    s += _beher(76, 36, 24, 40, 22)
    s += dik(118, 44, 40, 32, '#fff', OK_GRI, 2, 4) + dik(124, 50, 28, 12, '#0f172a', rx=2) + yazi(138, 60, '8.2', 8, '#4ade80')
    s += dik(176, 50, 40, 26, ACIK_GRI, OK_GRI, 2, 4) + daire(196, 50, 12, '#fff', OK_GRI, 2)
    s += yazi(120, 100 - 2, 'laboratuvar araçları', 9.5, GRI, kalin=True)
    return s, 'ekipman, donanım (sayılamaz)'


def significantly():
    s = dik(40, 30, 50, 60, ACIK_KIRMIZI, KIRMIZI, 2, 3) + yazi(65, 22, 'eski', 9.5, KIRMIZI)
    s += dik(150, 64, 50, 26, ACIK_YESIL, YESIL, 2, 3) + yazi(175, 56, 'yeni', 9.5, YESIL)
    s += cizgi(20, 90, 220, 90, OK_GRI, 2)
    s += ok(98, 34, 140, 62, YESIL, 3)
    s += yazi(120, 104 - 4, 'yakıt: çok daha az', 9, YESIL, kalin=True)
    return s, 'önemli ölçüde, kayda değer biçimde'


def prior():
    s = dik(18, 20, 64, 70, '#f8fafc', OK_GRI, 2, 4)
    s += _kitap(50, 44)
    s += yazi(50, 82, 'önce', 10, SARI, kalin=True)
    s += ok(92, 56, 140, 56, OK_GRI, 3)
    s += dik(150, 20, 74, 70, '#fff', MAVI, 2, 4) + yazi(187, 50, 'ders', 11, MAVI, kalin=True)
    s += yazi(187, 82, 'sonra', 10, MAVI)
    return s, 'önceki'


def owing_to():
    s = _yagmur(52, 30, 1.2)
    for x in (30, 46, 62, 78):
        s += cizgi(x, 60, x - 4, 72, MAVI, 2) + cizgi(x + 6, 76, x + 2, 88, MAVI, 2)
    s += ok(96, 56, 132, 56, OK_GRI, 3)
    s += _beher(154, 36, 46, 50, 0, ACIK_MAVI, OK_GRI)
    s += yol('M146 30 L210 90 M210 30 L146 90', cizgi_=KIRMIZI, k=3)
    s += yazi(178, 104 - 4, 'deney iptal', 9.5, KIRMIZI, kalin=True)
    return s, 'nedeniyle, yüzünden (+ isim)'


def involve():
    s = dik(16, 24, 208, 56, 'none', OK_GRI, 1.5, 8, ' stroke-dasharray="4 3"')
    s += yazi(120, 16, 'süreç', 10, OK_GRI, kalin=True)
    s += dik(30, 40, 46, 26, ACIK_GRI, OK_GRI, 2, 3)
    s += ok(80, 53, 100, 53, OK_GRI, 2)
    s += dik(104, 40, 46, 26, '#fed7aa', KIRMIZI, 2.5, 3) + yol('M114 72 Q118 66 114 60 M126 72 Q130 66 126 60 M138 72 Q142 66 138 60', cizgi_=KIRMIZI, k=2)
    s += ok(154, 53, 174, 53, OK_GRI, 2)
    s += dik(178, 40, 36, 26, ACIK_GRI, OK_GRI, 2, 3)
    s += yazi(127, 98, 'ısıtma da içinde', 9.5, KIRMIZI, kalin=True)
    return s, 'içermek, gerektirmek; dahil etmek'


def interact():
    s = daire(70, 54, 24, ACIK_MAVI, MAVI, 2.5) + daire(170, 54, 24, ACIK_SARI, SARI, 2.5)
    s += yol('M98 44 Q120 30 142 44', cizgi_=OK_GRI, k=2.5, ek=f' marker-end="url(#o{OK_GRI[1:]})"')
    s += yol('M142 64 Q120 78 98 64', cizgi_=OK_GRI, k=2.5, ek=f' marker-end="url(#o{OK_GRI[1:]})"')
    s += dik(60, 48, 20, 12, '#fff', MAVI, 1.5, 6) + dik(160, 48, 20, 12, '#fff', SARI, 1.5, 6)
    s += yazi(70, 96, 'ilaç A', 9.5, MAVI, kalin=True) + yazi(170, 96, 'ilaç B', 9.5, SARI, kalin=True)
    return s, 'etkileşmek'


def hardly():
    s = ''
    for x in (64, 176):
        s += _beher(x - 24, 24, 48, 58, 40, '#fde68a', OK_GRI)
    s += yazi(120, 58, '≈', 22, OK_GRI, kalin=True)
    s += _cop_adam(120, 104 - 6, GRI, 0.6) + yazi(120, 30, 'farkı?', 9.5, KIRMIZI, kalin=True)
    s += yazi(64, 96, 'A', 10, OK_GRI, kalin=True) + yazi(176, 96, 'B', 10, OK_GRI, kalin=True)
    return s, 'neredeyse hiç, güçlükle'


def explore():
    s = dik(0, 20, 240, 80, '#1e3a8a')
    s += yol('M0 92 Q40 80 80 90 Q130 100 170 86 Q210 76 240 90 V100 H0 Z', '#a8a29e', '#78716c', 1.5)
    s += dik(100, 44, 40, 20, ACIK_SARI, SARI, 2, 6) + daire(114, 54, 5, '#fff', SARI, 1.5)
    s += yol('M140 50 L200 30 L200 80 Z', '#fef9c3', ek=' opacity="0.45"')
    s += _balik(190, 56, '#fed7aa', '#c2410c', 0.7)
    s += cizgi(120, 44, 120, 8, OK_GRI, 1.5)
    s += yazi(60, 40, 'okyanus tabanı', 9, '#fff', kalin=True)
    return s, 'keşfetmek, araştırmak'


def efficiency():
    s = dik(16, 30, 60, 40, ACIK_GRI, OK_GRI, 2, 4) + _disli(46, 50, 10, '#fff', OK_GRI)
    s += yazi(46, 20, '100 enerji', 9, OK_GRI)
    s += ok(80, 42, 150, 42, YESIL, 3.5) + yazi(114, 32, 'iş: 85', 9.5, YESIL, kalin=True)
    s += yol('M80 62 Q100 80 120 90', cizgi_=KIRMIZI, k=2, ek=f' marker-end="url(#o{KIRMIZI[1:]})"') + yazi(150, 92, 'ısı kaybı: 15', 9, KIRMIZI)
    s += daire(196, 56, 22, ACIK_YESIL, YESIL, 2.5) + yazi(196, 61, '%85', 12, YESIL, kalin=True)
    return s, 'verim, verimlilik'


def dimension():
    s = yol('M70 34 L130 34 L130 84 L70 84 Z', ACIK_MAVI, MAVI, 2.5)
    s += yol('M70 34 L94 16 L154 16 L130 34 Z', '#dbeafe', MAVI, 2.5) + yol('M130 34 L154 16 L154 66 L130 84 Z', '#93c5fd', MAVI, 2.5)
    s += cizgi(70, 89, 130, 89, KIRMIZI, 1.5) + yazi(100, 99, 'en', 9, KIRMIZI, kalin=True)
    s += cizgi(60, 34, 60, 84, YESIL, 1.5) + yazi(48, 62, 'boy', 9, YESIL, 'middle', True)
    s += cizgi(160, 72, 166, 18, SARI, 1.5) + yazi(190, 48, 'derinlik', 9, SARI, kalin=True)
    return s, 'boyut'


def depend_on():
    s = yol('M110 92 L170 30 L230 92 Z', '#e2e8f0', OK_GRI, 2)
    s += dik(10, 92, 100, 6, '#93c5fd') + cizgi(10, 92, 230, 92, OK_GRI, 1.5)
    s += _caydanlik(44, 88) + yazi(44, 50, '100 °C', 11, KIRMIZI, kalin=True) + yazi(44, 36, 'deniz kıyısı', 8.5, OK_GRI)
    s += _caydanlik(170, 58) + yazi(218, 56, '90 °C', 11, SARI, kalin=True) + yazi(120, 16, 'dağda', 8.5, OK_GRI)
    return s, '-e bağlı olmak'


def complex_():
    s = daire(56, 54, 30, '#fff', OK_GRI, 2) + daire(56, 54, 3, GRI)
    s += cizgi(56, 54, 80, 54, OK_GRI, 2) + yazi(56, 100 - 2, 'basit', 9.5, OK_GRI)
    pts = [(150, 30), (180, 20), (210, 36), (196, 64), (164, 76), (140, 58), (178, 46), (206, 84), (150, 88), (126, 34)]
    for i, (x, y) in enumerate(pts):
        for j in range(i + 1, len(pts)):
            if (i * 3 + j) % 4 == 0 or j == i + 1:
                s += cizgi(x, y, pts[j][0], pts[j][1], ACIK_GRI, 1.2)
    for x, y in pts:
        s += daire(x, y, 4, '#f9a8d4', '#be185d', 1.5)
    s += yazi(170, 100, 'karmaşık', 9.5, '#be185d', kalin=True)
    return s, 'karmaşık'


def collapse():
    s = dik(20, 20, 40, 70, '#e2e8f0', OK_GRI, 2)
    for y in (30, 46, 62):
        s += dik(28, y, 8, 8, ACIK_MAVI) + dik(44, y, 8, 8, ACIK_MAVI)
    s += cizgi(10, 90, 230, 90, KAHVE, 2.5)
    s += ok(72, 56, 108, 56, OK_GRI, 3)
    s += yol('M124 90 L136 70 L150 78 L160 62 L176 76 L190 66 L208 90 Z', '#cbd5e1', OK_GRI, 2)
    s += dik(140, 50, 10, 6, '#cbd5e1', OK_GRI, 1, ek=' transform="rotate(30 145 53)"') + dik(186, 46, 12, 6, '#cbd5e1', OK_GRI, 1, ek=' transform="rotate(-25 192 49)"')
    return s, 'çökmek, yıkılmak'


def artificial():
    s = cizgi(120, 10, 120, 98, ACIK_GRI, 2)
    s += _cicek(60, 86)
    s += yazi(60, 100, 'doğal', 9.5, YESIL, kalin=True)
    s += dik(160, 66, 36, 22, ACIK_GRI, OK_GRI, 2, 3) + _disli(178, 40, 12, ACIK_MAVI, MAVI)
    s += dik(196, 30, 20, 30, '#fff', OK_GRI, 1.5, 3) + yol('M202 38 H210 M202 46 H210', cizgi_=OK_GRI, k=1.5)
    s += yazi(180, 100, 'yapay (fabrikada)', 9, MAVI, kalin=True)
    return s, 'yapay'


def susceptible():
    s = cizgi(10, 90, 230, 90, KAHVE, 2.5)
    s += dik(52, 40, 12, 50, KAHVE) + daire(58, 34, 22, ACIK_YESIL, YESIL, 2) + yazi(58, 104 - 4, 'genç ağaç', 9, YESIL)
    s += dik(166, 34, 16, 56, '#78350f') + daire(174, 30, 26, '#d9f99d', '#65a30d', 2)
    for x, y in ((160, 24), (186, 34), (170, 44), (180, 18)):
        s += daire(x, y, 4, '#a3a3a3', '#525252', 1.2)
    s += mikrop(212, 60, 6) + mikrop(132, 54, 5)
    s += yazi(174, 104 - 4, 'yaşlı: kolay hastalanır', 9, KIRMIZI, kalin=True)
    return s, 'yatkın, duyarlı, kolay etkilenen'


def stem():
    s = dik(18, 40, 54, 30, ACIK_GRI, OK_GRI, 2, 4) + yazi(40, 59, 'sensör', 9.5, GRI, kalin=True)
    s += yol('M66 40 L58 48 L64 54 L56 62', cizgi_=KIRMIZI, k=2.5)
    s += ok(78, 55, 120, 55, KIRMIZI, 3)
    for i, y in enumerate((26, 48, 70)):
        s += dik(130, y, 90, 16, ACIK_KIRMIZI, KIRMIZI, 1.5, 3) + yazi(175, y + 12, 'hata', 9.5, KIRMIZI, kalin=True)
    s += yazi(45, 90, 'kaynak', 9.5, KIRMIZI)
    return s, 'kaynaklanmak, ileri gelmek'


def scarcity():
    s = yol('M14 88 Q60 82 120 88 Q180 94 226 86 V100 H14 Z', '#fde68a', SARI, 1.5)
    for x in (30, 70, 110, 150, 190):
        s += yol(f'M{x} 92 l6 -8 l6 6 l6 -10', cizgi_=KAHVE, k=1.5)
    s += _gunes(196, 26, 12)
    s += _kova(60, 70)
    s += damla(92, 60, 4)
    s += yazi(132, 44, 'tek damla', 10, MAVI, kalin=True)
    return s, 'kıtlık'


def originally():
    s = _harita(18, 26, 70, 54) + daire(52, 52, 4, KIRMIZI)
    s += yazi(52, 100 - 2, 'Güney Amerika', 9, YESIL, kalin=True)
    s += yol('M60 46 Q120 0 176 40', cizgi_=KAHVE, k=2.5, ek=f' stroke-dasharray="5 4" marker-end="url(#o{KAHVE[1:]})"')
    s += f'<ellipse cx="190" cy="66" rx="20" ry="14" fill="#d6b88d" stroke="{KAHVE}" stroke-width="2"/>'
    s += daire(182, 62, 1.8, KAHVE) + daire(196, 70, 1.8, KAHVE) + daire(194, 60, 1.5, KAHVE)
    s += yazi(190, 100 - 2, 'patates', 9.5, KAHVE)
    return s, 'aslen, başlangıçta'


def opaque():
    s = _gunes(24, 52, 9)
    s += cizgi(42, 40, 100, 40, SARI, 3) + cizgi(42, 64, 100, 64, SARI, 3)
    s += dik(104, 18, 40, 64, '#57534e', '#292524', 2.5, 4)
    s += dik(150, 18, 80, 64, '#e2e8f0')
    s += _isaret(190, 54, False, 10)
    s += yazi(124, 96, 'ışık geçmez', 9.5, '#292524', kalin=True) + yazi(190, 30, 'karanlık', 9, OK_GRI)
    return s, 'ışık geçirmez, opak'


def in_terms_of():
    s = _balik(76, 38, ACIK_GRI, OK_GRI, 2.2)
    s += yazi(70, 70, 'balina köpekbalığı', 8.5, OK_GRI, kalin=True)
    s += _balik(170, 46, '#fed7aa', '#c2410c', 0.8) + _balik(204, 30, ACIK_MAVI, MAVI, 0.6) + _balik(200, 62, ACIK_YESIL, YESIL, 0.5)
    s += cizgi(22, 80, 126, 80, KIRMIZI, 2) + yazi(120, 97, 'boyut açısından en büyük', 9, KIRMIZI, kalin=True)
    s += cizgi(22, 75, 22, 85, KIRMIZI, 2) + cizgi(126, 75, 126, 85, KIRMIZI, 2)
    return s, 'bakımından, açısından'


def in_favour_of():
    s = ''
    for i in range(5):
        x = 22 + i * 26
        s += _cop_adam(x, 92, YESIL, 0.8) + cizgi(x + 7, 70, x + 10, 54, YESIL, 2.5)
    s += _cop_adam(180, 92, OK_GRI, 0.8)
    s += dik(150, 14, 80, 28, '#fff', KIRMIZI, 2, 4) + yazi(190, 32, 'yasak', 11, KIRMIZI, kalin=True)
    s += yazi(80, 28, 'evet', 12, YESIL, kalin=True) + yazi(200, 62, 'hayır', 9, OK_GRI)
    return s, '-in lehine, -den yana'


def greenhouse_gas():
    s = yol('M10 40 Q120 4 230 40', cizgi_=OK_GRI, k=6, ek=' opacity="0.35"')
    s += _gunes(30, 22, 8)
    s += ok(44, 30, 104, 82, SARI, 2.5)
    s += yol('M110 84 Q130 40 150 30 Q160 50 156 84', cizgi_=KIRMIZI, k=2, ek=f' marker-end="url(#o{KIRMIZI[1:]})"')
    s += yol('M150 30 Q170 50 180 82', cizgi_=KIRMIZI, k=2, ek=f' marker-end="url(#o{KIRMIZI[1:]})"')
    for x in (70, 120, 170, 200):
        s += daire(x, 26 + (x % 3) * 2, 4, ACIK_GRI, OK_GRI, 1.2)
    s += f'<ellipse cx="120" cy="92" rx="110" ry="7" fill="{ACIK_YESIL}" stroke="{YESIL}" stroke-width="2"/>'
    s += yazi(208, 70, 'ısı kalır', 9, KIRMIZI, kalin=True)
    return s, 'sera gazı'


def fossil_fuel():
    s = dik(10, 40, 220, 60, '#e7e5e4') + dik(10, 70, 220, 30, '#d6d3d1') + cizgi(10, 40, 230, 40, KAHVE, 2)
    for i in range(5):
        s += cizgi(34 + i * 6, 62, 30 + i * 6, 54, '#78716c', 1.5)
    s += yol('M28 64 Q46 52 66 58', cizgi_='#78716c', k=2)
    s += yazi(46, 50, 'eski bitki', 8.5, '#57534e')
    s += ok(74, 64, 100, 80, OK_GRI, 2)
    s += dik(108, 76, 26, 16, '#1c1917', rx=2) + yazi(121, 70, 'kömür', 8.5, GRI, kalin=True)
    s += yol('M160 74 Q152 86 160 92 Q168 86 160 74 Z', '#1c1917') + yazi(176, 70, 'petrol', 8.5, GRI, kalin=True)
    s += cizgi(192, 88, 192, 40, OK_GRI, 3)
    s += yol('M192 34 Q182 22 188 12 Q192 20 196 14 Q204 24 192 34 Z', '#fdba74', '#c2410c', 2)
    s += yazi(160, 26, 'yakıt', 10, '#c2410c', kalin=True)
    return s, 'fosil yakıt'



RESIMLER_31D = [
    ('dramatically_adv', dramatically), ('by-the-time_conj', by_the_time), ('prediction_n', prediction), ('neither-x-nor_conj', neither_nor), ('limitation_n', limitation),
    ('in-contrast_conj', in_contrast), ('flexible_adj', flexible), ('equipment_n', equipment), ('significantly_adv', significantly), ('prior_adj', prior),
    ('owing-to_conj', owing_to), ('involve_v', involve), ('interact_v', interact), ('hardly_adv', hardly), ('explore_v', explore),
    ('efficiency_n', efficiency), ('dimension_n', dimension), ('depend-on_prep', depend_on), ('complex_adj', complex_), ('collapse_v', collapse),
    ('artificial_adj', artificial), ('susceptible_adj', susceptible), ('stem_v', stem), ('scarcity_n', scarcity), ('originally_adv', originally),
    ('opaque_adj', opaque), ('in-terms-of_prep', in_terms_of), ('in-favour-of_prep', in_favour_of), ('greenhouse-gas_term', greenhouse_gas), ('fossil-fuel_term', fossil_fuel),
]


def drought():
    s = _gunes(40, 26, 13)
    s += dik(10, 70, 220, 30, '#e7c9a0')
    for d in ('M30 74 L44 86 L40 98', 'M90 72 L80 84 L94 96', 'M150 74 L162 82 L156 98', 'M200 72 L190 86 L204 96'):
        s += yol(d, cizgi_=KAHVE, k=2)
    s += bitki(120, 70, solgun=True)
    s += _termometre(210, 54, 0.95)
    s += yazi(120, 20, 'aylarca yağmur yok', 9.5, KAHVE, kalin=True)
    return s, 'kuraklık'


def contribute_to():
    s = _beher(95, 44, 50, 48, 34)
    for x, r, hx, hy in ((26, KIRMIZI, 92, 40), (62, YESIL, 110, 32), (214, SARI, 148, 40)):
        s += _cop_adam(x, 94, r, 0.75)
        dx = 10 if x < 120 else -10
        s += daire(x + dx, 52, 5, ACIK_MAVI, MAVI, 1.5) + ok(x + dx * 1.6, 48, hx, hy, MAVI, 2)
    s += yazi(120, 20, 'hepsi biraz ekler', 9.5, MAVI, kalin=True)
    return s, '-e katkıda bulunmak'


def contaminate():
    s = yol('M10 60 Q60 50 120 60 T230 60 V100 H10 Z', ACIK_MAVI, MAVI, 2)
    s += dik(14, 22, 30, 38, ACIK_GRI, OK_GRI, 2) + dik(22, 10, 8, 12, OK_GRI)
    s += yol('M44 46 Q70 44 80 62', cizgi_='#4d7c0f', k=5)
    s += yol('M70 64 Q120 72 170 66 Q140 84 90 82 Z', '#a3a35c', ek=' opacity="0.85"')
    s += _balik(196, 80, ACIK_YESIL, YESIL, 0.8) + _balik(120, 74, '#e2e8f0', '#94a3b8', 0.7)
    s += yazi(150, 28, 'temiz su kirlendi', 9.5, '#4d7c0f', kalin=True)
    return s, 'kirletmek, bulaştırmak'


def by_means_of():
    s = dik(10, 70, 60, 26, '#fff', OK_GRI, 2) + yazi(40, 87, 'A', 12, GRI, kalin=True)
    s += dik(170, 70, 60, 26, '#fff', OK_GRI, 2) + yazi(200, 87, 'B', 12, GRI, kalin=True)
    s += yol('M70 74 Q120 10 170 74', cizgi_=KAHVE, k=3)
    s += yol('M80 74 H160', cizgi_=KAHVE, k=2, ek=' stroke-dasharray="4 4"')
    s += _araba(120, 66, MAVI, ACIK_MAVI)
    s += yazi(120, 20, 'köprü yoluyla', 9.5, KAHVE, kalin=True)
    return s, 'aracılığıyla, yoluyla'


def at_the_expense_of():
    s = cizgi(120, 28, 120, 96, OK_GRI, 3) + cizgi(40, 50, 200, 30, GRI, 3)
    s += yol('M110 96 L120 84 L130 96 Z', ACIK_GRI, OK_GRI, 2)
    s += _ev(60, 46, 0.8) + yazi(60, 64, 'kazanç', 9, YESIL, kalin=True)
    for x in (180, 196):
        s += cizgi(x, 30, x, 16, YESIL, 2) + daire(x, 12, 6, ACIK_YESIL, YESIL, 1.5)
    s += _isaret(212, 44, False, 7)
    s += yazi(184, 60, 'orman kaybı', 9, KIRMIZI, kalin=True)
    return s, '-in pahasına'


def arid():
    s = dik(10, 64, 220, 36, '#f5d9a8')
    s += yol('M10 64 Q50 44 90 64 Q140 40 190 64 Q215 54 230 60', '#f5d9a8', '#b45309', 2)
    s += cizgi(150, 64, 150, 30, YESIL, 6) + yol('M150 48 H138 V38 M150 42 H162 V30', cizgi_=YESIL, k=5)
    s += _gunes(50, 26, 11)
    s += yazi(100, 88, 'neredeyse hiç su yok', 9, '#b45309', kalin=True)
    s += _yagmur(200, 22, 0.55) + _isaret(222, 40, False, 7)
    return s, 'kurak, çorak'


def adverse():
    s = dik(20, 40, 34, 40, '#fff', MAVI, 2, 6) + yazi(37, 64, 'ilaç', 9.5, MAVI, kalin=True)
    s += ok(60, 60, 104, 60, OK_GRI, 2.5)
    s += _yuz(140, 58, 18, '#fde68a', KAHVE)
    s += yol('M132 70 Q140 64 148 70', cizgi_=GRI, k=2)
    s += yol('M162 40 l4 8 l-4 2 l4 8', cizgi_=KIRMIZI, k=2.5)
    for x, y in ((190, 40), (206, 56), (190, 70)):
        s += daire(x, y, 5, ACIK_KIRMIZI, KIRMIZI, 1.5)
    s += yazi(198, 92, 'yan etki', 9.5, KIRMIZI, kalin=True)
    return s, 'olumsuz, ters, zararlı'


def account_for():
    s = _pasta(60, 54, 36, 0.7, KIRMIZI, ACIK_KIRMIZI)
    s += yazi(70, 50, '%70', 11, KIRMIZI, kalin=True)
    s += ok(100, 40, 136, 40, KIRMIZI, 2.5)
    s += _araba(180, 50, KIRMIZI, ACIK_KIRMIZI)
    s += yazi(180, 78, 'arabalar', 9.5, KIRMIZI, kalin=True)
    s += yazi(180, 94, "kirliliğin %70'i", 9, OK_GRI)
    return s, 'açıklamak; (oranı) oluşturmak'


def yield_():
    s = dik(10, 80, 100, 20, '#d6b88d')
    for x in (30, 60, 90):
        s += bitki(x, 80)
    s += ok(116, 66, 150, 66, OK_GRI, 2.5)
    for i, (x, y) in enumerate(((172, 82), (196, 82), (220, 82), (184, 64), (208, 64), (196, 46))):
        s += _elma(x, y, 8)
    s += yazi(196, 26, 'ürün', 10, KIRMIZI, kalin=True)
    return s, 'vermek, sağlamak, üretmek'


def via():
    s = daire(30, 56, 16, ACIK_MAVI, MAVI, 2) + yazi(30, 60, 'A', 11, MAVI, kalin=True)
    s += daire(120, 56, 16, ACIK_SARI, SARI, 2.5) + yazi(120, 60, 'X', 11, SARI, kalin=True)
    s += daire(210, 56, 16, ACIK_YESIL, YESIL, 2) + yazi(210, 60, 'B', 11, YESIL, kalin=True)
    s += ok(48, 56, 100, 56, SARI, 2.5) + ok(138, 56, 190, 56, SARI, 2.5)
    s += yol('M30 38 Q120 0 210 38', cizgi_=ACIK_GRI, k=2, ek=' stroke-dasharray="4 4"') + _isaret(120, 18, False, 7)
    s += yazi(120, 90, 'X üzerinden', 10, SARI, kalin=True)
    return s, 'yoluyla, üzerinden'


def suppress():
    s = dik(70, 24, 100, 10, ACIK_GRI, OK_GRI, 2, 3)
    s += ok(120, 6, 120, 22, OK_GRI, 3)
    s += yol('M80 86 Q90 52 100 70 Q110 40 120 66 Q130 44 140 70 Q150 52 160 86 Z', ACIK_SARI, SARI, 2)
    s += yol('M80 34 V40 M160 34 V40', cizgi_=OK_GRI, k=2)
    s += dik(70, 86, 100, 8, '#d6d3d1', OK_GRI, 2, 2)
    s += yazi(204, 64, 'büyüyemez', 9.5, KIRMIZI, kalin=True) + yazi(36, 64, 'bastır', 9.5, OK_GRI, kalin=True)
    return s, 'bastırmak, baskılamak'


def rely_on():
    s = _cop_adam(88, 92, GRI, 1.0)
    s += yol('M90 60 L110 50', cizgi_=GRI, k=2.5)
    s += cizgi(116, 30, 116, 96, KAHVE, 5) + yol('M108 30 Q116 22 124 30', cizgi_=KAHVE, k=4)
    s += yazi(170, 50, 'baston olmadan', 9, OK_GRI) + yazi(170, 64, 'yürüyemez', 9, OK_GRI)
    s += yazi(170, 84, 'ona dayanır', 10, KAHVE, kalin=True)
    return s, '-e güvenmek, -e dayanmak'


def regardless_of():
    s = _yagmur(44, 26, 0.7) + _gunes(120, 24, 9) + yazi(196, 20, '−5 °C', 10, MAVI, kalin=True)
    for x in (44, 120, 196):
        s += _bisiklet(x, 82)
        s += _isaret(x + 26, 56, True, 7)
    return s, '-e bakılmaksızın'


def instrument():
    s = dik(20, 30, 70, 50, '#fff', OK_GRI, 2.5, 6)
    s += yol('M28 64 L40 50 L52 60 L64 40 L80 56', cizgi_=YESIL, k=2)
    s += dik(30, 84, 50, 6, OK_GRI, rx=2)
    s += _beher(110, 40, 30, 46, 24)
    s += cizgi(170, 90, 196, 30, OK_GRI, 4) + daire(198, 26, 8, ACIK_MAVI, MAVI, 2) + cizgi(160, 92, 210, 92, OK_GRI, 3)
    s += yazi(120, 20, 'laboratuvar aletleri', 9.5, GRI, kalin=True)
    return s, 'alet, araç; enstrüman'


def immune_system():
    s = _cop_adam(60, 94, GRI, 1.3)
    s += yol('M60 40 Q80 44 92 40 V64 Q92 84 60 96 Q28 84 28 64 V40 Q40 44 60 40 Z', 'none', MAVI, 2.5, ' opacity="0.8"')
    for x, y in ((160, 36), (196, 60), (150, 80)):
        s += mikrop(x, y, 9)
    s += ok(140, 40, 100, 50, MAVI, 2.5) + ok(178, 64, 104, 66, MAVI, 2.5)
    s += _isaret(112, 26, False, 7)
    s += yazi(190, 96, 'mikroplar', 9, KIRMIZI)
    return s, 'bağışıklık sistemi'


def ideal():
    s = ''
    for x, v in ((40, 0.3), (120, 0.6)):
        s += _termometre(x, 80, v, MAVI if v < 0.5 else SARI)
    s += _termometre(196, 80, 0.75, YESIL)
    s += _yildiz(160, 24, 9, ACIK_SARI, SARI)
    s += bitki(70, 96, solgun=True, boy=0.6) + bitki(150, 96, solgun=True, boy=0.7) + bitki(224, 96, boy=0.8)
    s += yazi(200, 14, 'tam uygun', 9.5, YESIL, kalin=True)
    return s, 'ideal, mükemmel'


def function():
    s = yol('M54 40 C54 22 26 22 26 44 C26 62 54 76 54 88 C54 76 82 62 82 44 C82 22 54 22 54 40 Z', ACIK_KIRMIZI, KIRMIZI, 2.5)
    s += cizgi(60, 32, 66, 14, KIRMIZI, 4)
    s += ok(80, 56, 120, 56, OK_GRI, 2.5)
    s += yol('M130 56 H230', cizgi_=KIRMIZI, k=6)
    for x in (150, 180, 210):
        s += yol(f'M{x - 4} 51 L{x + 2} 56 L{x - 4} 61', cizgi_='#fff', k=2)
    s += yazi(180, 36, 'görevi: kan pompalar', 9, KIRMIZI, kalin=True)
    return s, 'işlev, görev'


def emerge():
    s = yol('M10 70 Q120 60 230 70 V100 H10 Z', ACIK_MAVI, MAVI, 2)
    s += yol('M100 74 Q120 30 140 74', '#57534e', '#292524', 2)
    s += ok(172, 92, 172, 46, KAHVE, 2.5)
    s += _gunes(210, 24, 10)
    s += yazi(50, 30, 'yeni ada', 10, KAHVE, kalin=True)
    s += yazi(50, 46, 'görünür oldu', 9, OK_GRI)
    return s, 'ortaya çıkmak, belirmek'


def either_or():
    s = _cop_adam(120, 96, GRI, 1.0)
    s += yol('M120 60 L60 30', cizgi_=OK_GRI, k=2.5, ek=f' marker-end="url(#o{OK_GRI[1:]})"')
    s += yol('M120 60 L180 30', cizgi_=OK_GRI, k=2.5, ek=f' marker-end="url(#o{OK_GRI[1:]})"')
    s += _elma(40, 32, 11) + _bisiklet(206, 40)
    s += yazi(120, 20, 'tek biri', 9.5, GRI, kalin=True)
    s += yazi(40, 70, 'ya bu', 9.5, KIRMIZI, kalin=True) + yazi(206, 72, 'ya şu', 9.5, YESIL, kalin=True)
    return s, 'ya ... ya da ...'


def dispose():
    s = _kova(180, 92) + dik(160, 50, 40, 6, OK_GRI, rx=2)
    s += yol('M166 56 L170 92 H190 L194 56 Z', ACIK_GRI, OK_GRI, 2)
    s += dik(40, 40, 24, 30, ACIK_MAVI, MAVI, 2, 3) + yazi(52, 84, 'pil', 9.5, MAVI, kalin=True)
    s += yol('M70 50 Q120 10 168 46', cizgi_=OK_GRI, k=2.5, ek=f' stroke-dasharray="5 4" marker-end="url(#o{OK_GRI[1:]})"')
    s += yazi(180, 30, 'uygun yere at', 9, YESIL, kalin=True)
    return s, 'elden çıkarmak, atmak'


def discard():
    s = ''
    for i in range(4):
        x = 24 + i * 30
        s += dik(x, 30, 22, 30, ACIK_SARI, SARI, 2, 3)
    s += dik(144, 30, 22, 30, ACIK_KIRMIZI, KIRMIZI, 2, 3) + yazi(155, 50, '?', 12, KIRMIZI, kalin=True)
    s += ok(158, 64, 192, 78, KIRMIZI, 2.5)
    s += yol('M190 70 L194 100 H218 L222 70 Z', ACIK_GRI, OK_GRI, 2) + dik(186, 66, 40, 5, OK_GRI, rx=2)
    s += yazi(70, 80, 'iyi örnekler kalır', 9, YESIL, kalin=True)
    s += yazi(70, 94, 'kötüsü atılır', 9, KIRMIZI)
    return s, 'atmak, ıskartaya çıkarmak'


def characterise():
    s = ''
    for x in (30, 76, 122):
        s += _kus(x, 60, OK_GRI)
    s += daire(196, 56, 30, ACIK_SARI, SARI, 2) + _kus(196, 60, KIRMIZI)
    s += yol('M206 50 L230 44 L208 58 Z', ACIK_KIRMIZI, KIRMIZI, 1.5)
    s += yazi(196, 98, 'belirgin özellik', 9.5, KIRMIZI, kalin=True)
    return s, 'nitelendirmek, belirgin özelliği olmak'


def apart_from():
    s = ''
    for i in range(5):
        x = 30 + i * 34
        if i == 3:
            s += _elma(x, 56, 12, '#fed7aa', '#c2410c')
        else:
            s += _elma(x, 56, 12)
    s += daire(132, 52, 22, 'none', '#c2410c', 2.5, ' stroke-dasharray="4 3"')
    s += yazi(70, 92, 'hepsi elma', 9.5, KIRMIZI, kalin=True)
    s += yazi(180, 92, 'portakal dışında', 9.5, '#c2410c', kalin=True)
    return s, '-in dışında; -in yanı sıra'


def advantage():
    s = cizgi(10, 92, 230, 92, OK_GRI, 2) + cizgi(210, 92, 210, 20, OK_GRI, 2)
    s += yol('M210 20 H230 V32 H210', '#fecaca', KIRMIZI, 1.5)
    s += _cop_adam(150, 92, YESIL, 1.0) + _cop_adam(70, 92, OK_GRI, 1.0)
    s += yol('M80 30 H140', cizgi_=YESIL, k=2, ek=f' marker-end="url(#o{YESIL[1:]})"')
    s += yazi(110, 22, 'önde', 10, YESIL, kalin=True)
    return s, 'avantaj, üstünlük'


def synthesise():
    s = daire(28, 40, 9, ACIK_KIRMIZI, KIRMIZI, 2) + daire(28, 72, 9, ACIK_MAVI, MAVI, 2) + daire(60, 56, 9, ACIK_YESIL, YESIL, 2)
    s += ok(76, 56, 116, 56, OK_GRI, 2.5)
    s += _disli(140, 56, 16, ACIK_GRI, OK_GRI)
    s += ok(162, 56, 186, 56, OK_GRI, 2.5)
    s += cizgi(200, 56, 220, 40, GRI, 2.5) + cizgi(200, 56, 220, 72, GRI, 2.5)
    s += daire(200, 56, 9, ACIK_KIRMIZI, KIRMIZI, 2) + daire(220, 40, 7, ACIK_MAVI, MAVI, 2) + daire(220, 72, 7, ACIK_YESIL, YESIL, 2)
    s += yazi(120, 94, 'parçalardan yeni madde', 9, GRI, kalin=True)
    return s, 'sentezlemek, birleştirerek oluşturmak'


def refer_to():
    s = _kitap(60, 34)
    s += yazi(60, 76, 'makale', 9.5, MAVI, kalin=True)
    s += yol('M96 46 Q140 10 172 40', cizgi_=SARI, k=2.5, ek=f' marker-end="url(#o{SARI[1:]})"')
    s += dik(170, 34, 50, 56, '#fff', OK_GRI, 2, 3)
    for y in (46, 56, 66, 76):
        s += cizgi(178, y, 212, y, ACIK_GRI, 2)
    s += yazi(195, 30, 'kaynak [1]', 9, SARI, kalin=True)
    return s, '-e atıfta bulunmak, -i ifade etmek'


def prior_to():
    s = cizgi(14, 70, 226, 70, OK_GRI, 2.5) + ok(200, 70, 228, 70, OK_GRI, 2.5)
    s += daire(70, 70, 6, MAVI) + daire(170, 70, 6, KIRMIZI)
    s += yazi(70, 50, 'kontrol', 9.5, MAVI, kalin=True) + yazi(170, 50, 'ameliyat', 9.5, KIRMIZI, kalin=True)
    s += yol('M78 86 Q120 98 162 86', cizgi_=MAVI, k=2, ek=f' marker-end="url(#o{MAVI[1:]})"')
    s += yazi(120, 24, 'önce bu, sonra o', 9.5, GRI)
    return s, '-den önce'


def partially():
    s = daire(60, 54, 30, ACIK_GRI, OK_GRI, 2)
    s += yol('M60 24 A30 30 0 0 1 90 54 L60 54 Z', ACIK_SARI, SARI, 2)
    s += _beher(140, 24, 60, 64, 24)
    s += yazi(60, 100, 'biraz', 9.5, SARI, kalin=True) + yazi(170, 100, 'yarısı bile değil', 9, MAVI, kalin=True)
    return s, 'kısmen, bir ölçüde'


def obvious():
    s = dik(14, 20, 212, 72, '#f1f5f9', ACIK_GRI, 2, 6)
    for x, y in ((40, 40), (70, 70), (110, 36), (150, 72), (190, 44), (60, 54), (130, 56), (200, 76)):
        s += daire(x, y, 4, ACIK_GRI)
    s += daire(170, 56, 15, ACIK_KIRMIZI, KIRMIZI, 3)
    s += ok(112, 82, 154, 64, KIRMIZI, 2.5)
    s += yazi(70, 88, 'hemen görülür', 9.5, KIRMIZI, kalin=True)
    return s, 'apaçık, belli'


def not_only_but_also():
    s = _gunes(36, 40, 13) + _isaret(36, 76, True, 8)
    s += yazi(80, 50, '+', 18, GRI, kalin=True)
    s += yol('M124 18 Q142 42 136 54 Q124 66 112 54 Q106 42 124 18 Z', ACIK_MAVI, MAVI, 2) + _isaret(124, 76, True, 8)
    s += yazi(168, 50, '+', 18, GRI, kalin=True)
    s += bitki(206, 60, boy=0.9) + _isaret(206, 76, True, 8)
    s += yazi(120, 98, 'yalnız ışık değil, su da', 9.5, GRI, kalin=True)
    return s, 'yalnızca ... değil, aynı zamanda ...'


RESIMLER_31E = [
    ('drought_term', drought), ('contribute-to_prep', contribute_to), ('contaminate_v', contaminate), ('by-means-of_prep', by_means_of), ('at-the-expense-of_prep', at_the_expense_of),
    ('arid_adj', arid), ('adverse_adj', adverse), ('account-for_prep', account_for), ('yield_v', yield_), ('via_prep', via),
    ('suppress_v', suppress), ('rely-on_prep', rely_on), ('regardless-of_conj', regardless_of), ('instrument_n', instrument), ('immune-system_term', immune_system),
    ('ideal_adj', ideal), ('function_n', function), ('emerge_v', emerge), ('either-x-or_conj', either_or), ('dispose_v', dispose),
    ('discard_v', discard), ('characterise_v', characterise), ('apart-from_prep', apart_from), ('advantage_n', advantage), ('synthesise_v', synthesise),
    ('refer-to_phr', refer_to), ('prior-to_prep', prior_to), ('partially_adv', partially), ('obvious_adj', obvious), ('not-only-x-but-also_conj', not_only_but_also),
]


def mutation():
    # DNA merdiveni: bir basamak farklı renkte
    s = ''
    for i in range(7):
        x = 22 + i * 14
        r = KIRMIZI if i == 4 else MAVI
        s += cizgi(x, 30, x, 78, r, 3)
    s += yol('M16 30 H112', cizgi_=GRI, k=3) + yol('M16 78 H112', cizgi_=GRI, k=3)
    s += daire(78, 54, 13, 'none', KIRMIZI, 2.5, ' stroke-dasharray="4 3"')
    s += ok(122, 54, 150, 54, OK_GRI, 2.5)
    s += _kus(176, 60, OK_GRI) + yol('M188 50 L206 40 L196 56 Z', ACIK_KIRMIZI, KIRMIZI, 1.5)
    s += yazi(68, 20, 'DNA', 10, MAVI, kalin=True)
    s += yazi(186, 94, 'yeni özellik', 9.5, KIRMIZI, kalin=True)
    return s, 'mutasyon, değişinim (DNA değişir)'


def mild():
    s = _termometre(40, 88, 0.15, MAVI) + _termometre(120, 88, 0.5, YESIL) + _termometre(200, 88, 0.95, KIRMIZI)
    s += yazi(40, 16, 'çok soğuk', 9, MAVI) + yazi(200, 16, 'çok sıcak', 9, KIRMIZI)
    s += yazi(120, 16, 'ılık', 10, YESIL, kalin=True) + _isaret(146, 40, True, 8)
    return s, 'hafif, ılımlı, ılık'


def membrane():
    s = daire(120, 56, 42, ACIK_SARI, SARI, 4)
    s += daire(120, 56, 37, 'none', SARI, 1.5, ' stroke-dasharray="3 3"')
    s += daire(126, 60, 12, '#e9d5ff', '#7e22ce', 2)
    s += ok(20, 30, 80, 46, YESIL, 2.5)
    s += ok(20, 82, 74, 70, KIRMIZI, 2.5) + _isaret(30, 96, False, 6)
    s += yazi(196, 24, 'ince zar', 10, SARI, kalin=True) + cizgi(176, 28, 158, 40, SARI, 1.5)
    return s, 'zar (hücreyi saran ince katman)'


def intense():
    s = _gunes(56, 54, 10)
    s += yazi(56, 96, 'hafif', 9.5, OK_GRI)
    s += daire(176, 54, 20, ACIK_SARI, SARI, 3)
    for i in range(12):
        a = i * math.pi / 6
        s += cizgi(176 + 25 * math.cos(a), 54 + 25 * math.sin(a), 176 + 42 * math.cos(a), 54 + 42 * math.sin(a), KIRMIZI, 3.5)
    s += yazi(110, 58, '→', 16, GRI, kalin=True)
    return s, 'yoğun, şiddetli'


def inevitable():
    s = dik(10, 86, 150, 8, '#d6d3d1')
    s += yol('M160 86 L230 100', cizgi_='#d6d3d1', k=8)
    s += daire(60, 72, 13, ACIK_GRI, OK_GRI, 2)
    s += ok(80, 72, 130, 72, OK_GRI, 2.5)
    s += cizgi(160, 56, 160, 86, KIRMIZI, 2) + yazi(198, 52, 'düşecek', 10, KIRMIZI, kalin=True)
    s += yazi(198, 66, 'kaçışı yok', 9, OK_GRI)
    s += yol('M168 70 Q190 76 200 96', cizgi_=KIRMIZI, k=2, ek=' stroke-dasharray="4 3"')
    return s, 'kaçınılmaz'


def induce():
    s = dik(20, 34, 36, 40, '#fff', MAVI, 2, 6) + yazi(38, 58, 'ilaç', 9.5, MAVI, kalin=True)
    s += ok(62, 54, 98, 54, OK_GRI, 2.5)
    s += _cop_adam(124, 92, GRI, 1.1)
    for i, y in enumerate((30, 44, 58)):
        s += yazi(160 + i * 18, y, 'z', 13 - i, '#7e22ce', 'start', True)
    s += yazi(190, 92, 'uyku başlar', 9.5, '#7e22ce', kalin=True)
    return s, 'neden olmak, tetiklemek'


def in_the_absence_of():
    s = dik(14, 30, 90, 62, '#f1f5f9', OK_GRI, 2, 4) + _gunes(59, 48, 9) + bitki(59, 90, boy=0.7)
    s += dik(136, 30, 90, 62, '#e2e8f0', OK_GRI, 2, 4)
    s += daire(181, 48, 10, 'none', ACIK_GRI, 2, ' stroke-dasharray="3 3"')
    s += bitki(181, 90, solgun=True, boy=0.7)
    s += yazi(181, 22, 'ışık yokken', 9.5, KIRMIZI, kalin=True) + yazi(59, 22, 'ışık var', 9.5, YESIL)
    return s, '-in yokluğunda'


def in_response_to():
    s = _cop_adam(150, 94, GRI, 1.1)
    s += daire(72, 50, 7, ACIK_SARI, SARI, 2) + yazi(72, 30, 'sıcak', 9.5, KIRMIZI, kalin=True)
    for i in range(3):
        s += yol(f'M{60 + i * 10} 66 Q{64 + i * 10} 58 {60 + i * 10} 50', cizgi_=KIRMIZI, k=2)
    s += ok(92, 54, 124, 54, OK_GRI, 2.5)
    for x, y in ((166, 40), (172, 50), (162, 54)):
        s += yol(f'M{x} {y} q3 5 0 7 q-3 -2 0 -7 Z', ACIK_MAVI, MAVI, 1.2)
    s += yazi(198, 92, 'terler', 9.5, MAVI, kalin=True)
    return s, '-e tepki olarak, -e yanıt olarak'


def in_other_words():
    s = dik(14, 30, 86, 44, '#fff', OK_GRI, 2, 8) + yazi(57, 50, 'H₂O', 13, MAVI, kalin=True) + yazi(57, 66, '(zor söz)', 8.5, OK_GRI)
    s += yazi(120, 58, '=', 20, GRI, kalin=True)
    s += dik(140, 30, 86, 44, '#fff', YESIL, 2, 8)
    s += yol('M183 36 Q196 52 190 60 Q183 68 176 60 Q170 52 183 36 Z', ACIK_MAVI, MAVI, 2)
    s += yazi(120, 94, 'aynı şey, daha basit', 9.5, YESIL, kalin=True)
    return s, 'başka bir deyişle'


def in_case():
    s = _bulut(80, 30, 0.9) + _yagmur(80, 42, 0.5)
    s += yazi(80, 74, 'yağabilir', 9, OK_GRI)
    s += _cop_adam(170, 96, GRI, 1.0)
    s += yol('M186 74 V54', cizgi_=GRI, k=2) + yol('M160 54 Q186 30 212 54 Z', ACIK_MAVI, MAVI, 2)
    s += yazi(196, 22, 'yanına al', 9.5, MAVI, kalin=True)
    return s, 'ihtimaline karşı, belki diye'


def hazard():
    s = yol('M120 14 L170 96 H70 Z', ACIK_SARI, SARI, 3)
    s += cizgi(120, 40, 120, 70, GRI, 6) + daire(120, 84, 4, GRI)
    s += dik(186, 56, 24, 36, ACIK_YESIL, YESIL, 2, 3) + _isaret(198, 74, False, 7) + yazi(198, 50, 'zehir', 8.5, YESIL, kalin=True)
    s += cizgi(30, 92, 50, 60, KIRMIZI, 3) + yol('M44 60 L56 54 L54 66 Z', KIRMIZI)
    s += yazi(40, 50, 'risk', 9.5, KIRMIZI, kalin=True)
    return s, 'tehlike, risk'


def give_off():
    s = _ampul_kor(60, 60, True)
    for i in (0, 1, 3, 4, 5, 6, 7):
        a = i * math.pi / 4
        s += cizgi(60 + 26 * math.cos(a), 52 + 26 * math.sin(a), 60 + 36 * math.cos(a), 52 + 36 * math.sin(a), SARI, 2)
    s += dik(150, 60, 40, 34, ACIK_GRI, OK_GRI, 2, 4)
    for i in range(3):
        x = 160 + i * 10
        s += yol(f'M{x} 56 Q{x - 6} 46 {x} 36 Q{x + 6} 26 {x} 16', cizgi_=ACIK_GRI, k=3)
    s += yazi(60, 100, 'ışık ve ısı', 9, SARI, kalin=True) + yazi(210, 50, 'gaz', 9.5, OK_GRI, kalin=True)
    return s, 'yaymak, çıkarmak (ısı, koku, gaz)'


def diversity():
    s = cizgi(10, 92, 230, 92, YESIL, 3)
    s += _cicek(30, 92) + _cicek(58, 92, SARI, ACIK_SARI)
    s += _kus(100, 40) + _kus(130, 30, MAVI)
    s += _karinca(100, 86)
    s += _balik(160, 70, ACIK_MAVI, MAVI, 0.8)
    s += bitki(196, 92, boy=0.8) + _elma(218, 60, 8)
    s += yazi(196, 22, 'pek çok tür', 10, YESIL, kalin=True)
    return s, 'çeşitlilik'


def diverse():
    s = ''
    renk = ((KIRMIZI, ACIK_KIRMIZI), (MAVI, ACIK_MAVI), (YESIL, ACIK_YESIL), (SARI, ACIK_SARI))
    sek = ('d', 'k', 'u', 'y')
    for i, ((r, a), t) in enumerate(zip(renk, sek)):
        x = 36 + i * 56
        if t == 'd':
            s += daire(x, 54, 18, a, r, 2.5)
        elif t == 'k':
            s += dik(x - 17, 37, 34, 34, a, r, 2.5)
        elif t == 'u':
            s += yol(f'M{x} 34 L{x + 20} 72 H{x - 20} Z', a, r, 2.5)
        else:
            s += _yildiz(x, 54, 20, a, r)
    s += yazi(120, 96, 'hepsi farklı', 10, GRI, kalin=True)
    return s, 'çeşitli, farklı farklı'


def circuit():
    s = yol('M40 30 H200 V86 H40 Z', cizgi_=GRI, k=3)
    s += dik(30, 46, 20, 24, '#fff') + cizgi(32, 50, 48, 50, GRI, 3) + cizgi(36, 58, 44, 58, GRI, 5)
    s += yazi(20, 56, '+', 10, KIRMIZI, kalin=True)
    s += daire(200, 58, 14, ACIK_SARI, SARI, 2.5)
    s += dik(108, 22, 36, 16, '#fff', KAHVE, 2.5)
    s += ok(80, 22, 104, 22, KIRMIZI, 2) + ok(150, 94, 120, 94, KIRMIZI, 2)
    return s, 'devre (akımın döndüğü kapalı yol)'


def carry_out():
    s = yazi(56, 22, 'plan', 10, MAVI, kalin=True)
    s += dik(26, 28, 60, 58, '#fff', MAVI, 2, 4)
    for i, y in enumerate((42, 58, 74)):
        s += _isaret(38, y, True, 5) + cizgi(48, y, 78, y, ACIK_GRI, 2)
    s += ok(94, 56, 124, 56, OK_GRI, 2.5)
    s += _cop_adam(160, 94, GRI, 1.1)
    s += _beher(180, 54, 26, 36, 20) + yol('M160 66 L182 60', cizgi_=GRI, k=2.5)
    s += yazi(180, 28, 'deneyi yapar', 9.5, YESIL, kalin=True)
    return s, 'yürütmek, gerçekleştirmek'


def arise():
    s = cizgi(14, 80, 226, 80, OK_GRI, 2.5) + ok(200, 80, 228, 80, OK_GRI, 2.5)
    s += _araba(60, 80, MAVI, ACIK_MAVI)
    s += yol('M150 80 L160 62 L170 80', '#fde68a', SARI, 2)
    s += daire(160, 40, 13, ACIK_KIRMIZI, KIRMIZI, 2.5) + yazi(160, 45, '!', 14, KIRMIZI, kalin=True)
    s += ok(160, 74, 160, 58, KIRMIZI, 2)
    s += yazi(120, 22, 'birden bir sorun çıktı', 9.5, KIRMIZI, kalin=True)
    return s, 'ortaya çıkmak, doğmak (sorun)'


def appropriate():
    s = ''
    for x, w, d in ((40, 14, False), (120, 34, True), (200, 54, False)):
        s += dik(x - 22, 40, 44, 36, '#fff', OK_GRI, 2, 3)
        s += dik(x - w / 2, 28, w, 14, ACIK_MAVI if d else ACIK_GRI, MAVI if d else OK_GRI, 2, 3)
        s += _isaret(x, 92, d, 7)
    s += yazi(120, 20, 'tam oturan', 9.5, YESIL, kalin=True)
    return s, 'uygun, yerinde'


def adapt():
    s = dik(14, 24, 96, 70, '#e0f2fe', OK_GRI, 2, 4) + dik(130, 24, 96, 70, '#f8fafc', OK_GRI, 2, 4)
    s += _kus(62, 62, KAHVE)
    for x, y in ((150, 40), (196, 48), (176, 80)):
        s += cizgi(x - 6, y, x + 6, y, MAVI, 1.5) + cizgi(x, y - 6, x, y + 6, MAVI, 1.5) + cizgi(x - 4, y - 4, x + 4, y + 4, MAVI, 1.5) + cizgi(x - 4, y + 4, x + 4, y - 4, MAVI, 1.5)
    s += _kus(178, 64, '#cbd5e1') + yol('M164 60 Q178 44 192 60', cizgi_='#94a3b8', k=2)
    s += ok(112, 56, 128, 56, OK_GRI, 2.5)
    s += yazi(178, 18, 'kışta beyaz tüy', 9, MAVI, kalin=True)
    return s, 'uyum sağlamak'


def acquire():
    s = _kitap(60, 40) + yazi(60, 80, 'kurs', 9.5, MAVI, kalin=True)
    s += ok(96, 52, 136, 52, OK_GRI, 2.5)
    s += _cop_adam(170, 94, GRI, 1.1)
    s += _yildiz(196, 36, 11, ACIK_SARI, SARI)
    s += yazi(196, 16, 'yeni beceri', 9.5, SARI, kalin=True)
    return s, 'edinmek, kazanmak'


def achieve():
    s = yol('M20 96 L70 40 L100 66 L150 20 L220 96 Z', '#e7e5e4', '#78716c', 2)
    s += cizgi(150, 20, 150, 2, GRI, 2) + yol('M150 2 H170 L164 8 L170 14 H150', ACIK_KIRMIZI, KIRMIZI, 1.5)
    s += _cop_adam(138, 22, YESIL, 0.45)
    s += yol('M40 90 Q70 70 90 70 Q110 60 130 30', cizgi_=YESIL, k=2, ek=' stroke-dasharray="4 4"')
    s += yazi(200, 40, 'hedefe vardı', 9.5, YESIL, kalin=True)
    return s, 'başarmak, ulaşmak'


def with_regard_to():
    s = ''
    for i, (r, a) in enumerate(((ACIK_GRI, '#e2e8f0'), (KIRMIZI, ACIK_KIRMIZI), (ACIK_GRI, '#e2e8f0'))):
        y = 20 + i * 24
        s += dik(20, y, 120, 18, a, r if i == 1 else OK_GRI, 2, 3)
    s += yazi(80, 57, 'konu: enerji', 9.5, KIRMIZI, kalin=True)
    s += ok(146, 56, 176, 56, KIRMIZI, 2.5)
    s += _ampul_kor(204, 60, True)
    s += yazi(120, 99, 'bu konuyla ilgili', 9.5, GRI, kalin=True)
    return s, 'ile ilgili olarak, bakımından'


def volatile():
    s = _beher(26, 36, 50, 42, 10)
    for i in range(3):
        x = 40 + i * 12
        s += yol(f'M{x} 44 Q{x - 6} 34 {x} 24 Q{x + 6} 14 {x} 4', cizgi_=ACIK_GRI, k=2.5)
    s += yazi(52, 94, 'hızla uçar', 9, OK_GRI, kalin=True)
    s += eksen(116, 80, 226, 10)
    s += yol('M120 50 L134 18 L146 72 L158 24 L170 64 L184 14 L198 74 L212 32 L224 60', cizgi_=KIRMIZI, k=2)
    s += yazi(172, 96, 'çok değişken', 9, KIRMIZI, kalin=True)
    return s, 'uçucu; değişken, istikrarsız'


def transient():
    s = cizgi(14, 80, 226, 80, OK_GRI, 2.5) + ok(200, 80, 228, 80, OK_GRI, 2.5)
    s += yol('M20 76 H100 L110 30 L124 76 H220', cizgi_=KIRMIZI, k=2.5)
    s += _saat(56, 40, 14)
    s += yazi(116, 22, 'kısa an', 10, KIRMIZI, kalin=True)
    s += yazi(180, 64, 'sonra geçer', 9, OK_GRI)
    return s, 'geçici, kısa süreli'


def sufficient():
    s = dik(30, 30, 40, 60, '#fff', OK_GRI, 2, 3) + dik(32, 70, 36, 18, ACIK_YESIL)
    s += yazi(50, 22, 'az', 9.5, KIRMIZI)
    s += dik(100, 30, 40, 60, '#fff', OK_GRI, 2, 3) + dik(102, 40, 36, 48, ACIK_YESIL)
    s += cizgi(94, 46, 146, 46, YESIL, 2, ' stroke-dasharray="4 3"')
    s += yazi(120, 22, 'yeterli', 10, YESIL, kalin=True)
    s += _isaret(166, 60, True, 10) + _isaret(66, 66, False, 7)
    s += yazi(200, 50, 'gereken', 9, YESIL) + yazi(200, 62, 'kadar', 9, YESIL)
    return s, 'yeterli'


def stimulate():
    s = _yildiz(40, 54, 14, ACIK_SARI, SARI)
    s += yol('M56 54 L72 46 L70 58 L90 50', cizgi_=SARI, k=2.5)
    s += ok(92, 54, 118, 54, OK_GRI, 2.5)
    s += bitki(170, 92, boy=0.6)
    s += bitki(210, 92, boy=1.4)
    s += ok(188, 80, 196, 40, YESIL, 2)
    s += yazi(190, 16, 'harekete geçti', 9.5, YESIL, kalin=True)
    return s, 'uyarmak, teşvik etmek'


def so_x_that():
    s = _gunes(40, 40, 14)
    s += _termometre(100, 88, 1.0, KIRMIZI)
    s += yazi(42, 84, 'o kadar sıcak', 9, KIRMIZI, kalin=True)
    s += ok(118, 56, 146, 56, OK_GRI, 2.5)
    s += dik(160, 66, 60, 26, ACIK_MAVI, MAVI, 2, 3)
    for x in (174, 190, 206):
        s += yol(f'M{x} 60 Q{x - 4} 50 {x} 42', cizgi_=ACIK_GRI, k=2.5)
    s += yazi(190, 28, 'ki su buharlaştı', 9, MAVI, kalin=True)
    return s, 'o kadar ... ki'


def shortage():
    s = ''
    for i in range(6):
        x = 40 + i * 32
        s += _cop_adam(x, 96, GRI, 0.7)
    for i, x in enumerate((40, 72)):
        s += yol(f'M{x} 42 Q{x + 6} 54 {x + 3} 58 Q{x} 62 {x - 3} 58 Q{x - 6} 54 {x} 42 Z', ACIK_MAVI, MAVI, 1.5)
    for x in (104, 136, 168, 200):
        s += _isaret(x, 52, False, 7)
    s += yazi(120, 22, 'kişi çok, su az', 10, KIRMIZI, kalin=True)
    return s, 'eksiklik, kıtlık'


def reluctant():
    s = _cop_adam(80, 96, GRI, 1.1)
    s += yol('M80 66 L60 54', cizgi_=GRI, k=2.5) + cizgi(80, 66, 100, 70, GRI, 2.5)
    s += yol('M74 50 Q80 46 86 50', cizgi_=GRI, k=1.5)
    s += cizgi(100, 70, 176, 70, KAHVE, 2) + ok(176, 70, 206, 70, OK_GRI, 2.5) + yazi(190, 88, 'çekilir', 9, OK_GRI)
    s += yazi(150, 30, 'gitmek istemiyor', 9.5, KIRMIZI, kalin=True)
    s += _isaret(76, 18, False, 7)
    return s, 'isteksiz, gönülsüz'


def purify():
    s = _beher(20, 36, 46, 52, 40, '#a3a35c', '#78716c')
    s += ok(72, 60, 96, 60, OK_GRI, 2.5)
    s += yol('M100 32 H150 L132 66 V84 H118 V66 Z', ACIK_GRI, OK_GRI, 2)
    for x in (112, 122, 132):
        s += daire(x, 42, 2, '#78716c')
    s += ok(156, 60, 176, 60, OK_GRI, 2.5)
    s += _beher(180, 36, 46, 52, 40)
    s += yazi(203, 28, 'temiz', 9.5, MAVI, kalin=True) + yazi(43, 28, 'kirli', 9.5, '#78716c', kalin=True)
    return s, 'arıtmak, saflaştırmak'


RESIMLER_31F = [
    ('mutation_term', mutation), ('mild_adj', mild), ('membrane_term', membrane), ('intense_adj', intense), ('inevitable_adj', inevitable),
    ('induce_v', induce), ('in-the-absence-of_prep', in_the_absence_of), ('in-response-to_prep', in_response_to), ('in-other-words_conj', in_other_words), ('in-case_conj', in_case),
    ('hazard_n', hazard), ('give-off_phr', give_off), ('diversity_n', diversity), ('diverse_adj', diverse), ('circuit_term', circuit),
    ('carry-out_phr', carry_out), ('arise_v', arise), ('appropriate_adj', appropriate), ('adapt_v', adapt), ('acquire_v', acquire),
    ('achieve_v', achieve), ('with-regard-to_prep', with_regard_to), ('volatile_adj', volatile), ('transient_adj', transient), ('sufficient_adj', sufficient),
    ('stimulate_v', stimulate), ('so-x-that_conj', so_x_that), ('shortage_n', shortage), ('reluctant_adj', reluctant), ('purify_v', purify),
]


def principal():
    s = _disli(72, 48, 30, ACIK_MAVI, MAVI, 10)
    s += _disli(150, 34, 14, '#e2e8f0', OK_GRI, 7) + _disli(152, 78, 12, '#e2e8f0', OK_GRI, 7) + _disli(188, 56, 10, '#e2e8f0', OK_GRI, 6)
    s += daire(72, 48, 8, '#fff', MAVI, 2)
    s += yazi(72, 99, 'asıl çark', 9.5, MAVI, kalin=True)
    s += yazi(186, 96, 'yan çarklar', 9, OK_GRI)
    return s, 'başlıca, temel, asıl'


def preliminary():
    s = _beher(24, 50, 26, 30, 16)
    s += yazi(37, 30, 'ön deneme', 9.5, SARI, kalin=True)
    s += ok(60, 64, 90, 64, OK_GRI, 2.5)
    for i in range(4):
        s += _beher(100 + i * 32, 40, 26, 44, 30)
    s += yazi(162, 26, 'asıl çalışma', 9.5, MAVI, kalin=True)
    s += yazi(37, 98, 'önce küçük', 9, OK_GRI)
    return s, 'ön, hazırlık niteliğinde'


def occasionally():
    s = ''
    for i in range(7):
        x = 24 + i * 32
        if i in (2, 5):
            s += _bulut(x, 46, 0.55) + _yagmur(x - 8, 60, 0.5)
        else:
            s += _gunes(x, 46, 9)
    s += yazi(120, 22, 'günlerin çoğu güneşli', 9, OK_GRI)
    s += yazi(120, 100, 'ara sıra yağmur', 9.5, MAVI, kalin=True)
    return s, 'ara sıra, zaman zaman'


def namely():
    s = dik(18, 36, 70, 40, ACIK_GRI, OK_GRI, 2, 5)
    s += yazi(53, 61, 'iki gaz', 11, GRI, kalin=True)
    s += cizgi(100, 50, 120, 50, GRI, 3) + cizgi(100, 62, 120, 62, GRI, 3)
    s += daire(156, 56, 20, ACIK_SARI, SARI, 2) + yazi(156, 60, 'CO₂', 10, GRI, kalin=True)
    s += daire(206, 56, 20, ACIK_YESIL, YESIL, 2) + yazi(206, 60, 'CH₄', 10, GRI, kalin=True)
    s += yazi(110, 30, 'yani', 10, MAVI, kalin=True)
    return s, 'yani, şöyle ki'


def minuscule():
    s = daire(56, 56, 34, ACIK_MAVI, MAVI, 2)
    s += yazi(56, 104 - 4, 'top', 9, OK_GRI)
    s += daire(124, 66, 1.6, KIRMIZI)
    s += daire(176, 52, 30, '#fff', GRI, 3) + cizgi(198, 74, 220, 96, GRI, 6)
    s += daire(176, 52, 6, KIRMIZI)
    s += cizgi(128, 64, 150, 56, OK_GRI, 1, ' stroke-dasharray="2 2"')
    s += yazi(124, 92, 'minicik', 9.5, KIRMIZI, kalin=True)
    return s, 'minicik, son derece küçük'


def markedly():
    s = cizgi(10, 92, 230, 92, KAHVE, 3)
    for x in (30, 60, 90):
        s += bitki(x, 92, boy=0.5)
    s += yazi(60, 30, 'gübresiz', 9.5, OK_GRI)
    s += cizgi(118, 20, 118, 92, ACIK_GRI, 2, ' stroke-dasharray="4 3"')
    for x in (140, 168, 196):
        s += bitki(x, 92, boy=1.5)
    s += yazi(180, 14, 'gübreli: çok farklı', 9.5, YESIL, kalin=True)
    return s, 'belirgin biçimde'


def initially():
    s = cizgi(14, 86, 226, 86, OK_GRI, 2.5) + ok(204, 86, 230, 86, OK_GRI, 2.5)
    s += dik(26, 48, 36, 30, '#e0f2fe', '#0369a1', 2, 3)
    s += yazi(44, 40, 'başta: buz', 9.5, '#0369a1', kalin=True)
    s += dik(28, 82, 32, 8, '#0369a1')
    s += ok(74, 62, 112, 62, OK_GRI, 2.5)
    s += _beher(130, 40, 40, 42, 26)
    s += yazi(150, 30, 'sonra: su', 9.5, MAVI)
    s += yazi(44, 100, 'başlangıç', 9, '#0369a1')
    return s, 'başlangıçta'


def initial():
    s = ''
    for i in range(4):
        x = 28 + i * 48
        h = 18 + i * 16
        renk, acik = (YESIL, ACIK_YESIL) if i == 0 else (OK_GRI, '#e2e8f0')
        s += dik(x, 92 - h, 40, h, acik, renk, 2.5 if i == 0 else 1.5)
        s += yazi(x + 20, 92 - h + 14, str(i + 1), 11, renk, kalin=True)
    s += _cop_adam(48, 74, YESIL, 0.6)
    s += yazi(48, 22, 'ilk adım', 10, YESIL, kalin=True)
    return s, 'ilk, başlangıçtaki'


def inhibit():
    s = cizgi(10, 92, 110, 92, KAHVE, 3) + bitki(40, 92, boy=1.1)
    s += yazi(40, 26, 'normal', 9.5, YESIL)
    s += cizgi(130, 92, 230, 92, KAHVE, 3) + bitki(180, 92, boy=0.45)
    s += ok(180, 66, 180, 36, YESIL, 2.5)
    s += cizgi(164, 54, 196, 54, KIRMIZI, 5)
    s += yazi(180, 26, 'büyüme engellendi', 9.5, KIRMIZI, kalin=True)
    return s, 'engellemek, baskılamak, ketlemek'


def inherit():
    s = daire(60, 50, 26, '#fde68a', KAHVE, 2)
    s += daire(50, 46, 4, MAVI) + daire(70, 46, 4, MAVI) + yol('M50 62 Q60 68 70 62', cizgi_=KAHVE, k=2)
    s += yazi(60, 94, 'anne', 9.5, OK_GRI)
    s += ok(96, 52, 138, 52, MAVI, 3)
    s += yazi(117, 40, 'gen', 9, MAVI)
    s += daire(176, 58, 18, '#fde68a', KAHVE, 2)
    s += daire(169, 55, 3, MAVI) + daire(183, 55, 3, MAVI) + yol('M169 65 Q176 70 183 65', cizgi_=KAHVE, k=1.8)
    s += yazi(176, 94, 'çocuk: aynı göz', 9.5, MAVI, kalin=True)
    return s, 'kalıtımla almak, miras almak'


def influence():
    s = daire(48, 34, 18, '#e2e8f0', OK_GRI, 2) + daire(42, 30, 3, ACIK_GRI) + daire(54, 40, 4, ACIK_GRI)
    s += yazi(48, 66, 'Ay', 10, GRI, kalin=True)
    for y in (30, 40):
        s += ok(72, y, 150, y + 26, OK_GRI, 1.8)
    s += yol('M90 92 Q130 92 150 70 Q170 92 230 92 V100 H90 Z', ACIK_MAVI, MAVI, 2)
    s += cizgi(90, 92, 230, 92, MAVI, 1.5, ' stroke-dasharray="3 3"')
    s += yazi(196, 64, 'deniz yükselir', 9.5, MAVI, kalin=True)
    return s, 'etkilemek'


def inadvertently():
    s = _cop_adam(80, 96, GRI, 1.1)
    s += cizgi(80, 66, 62, 76, GRI, 2.5) + cizgi(80, 66, 100, 56, GRI, 2.5)
    s += dik(98, 44, 10, 16, '#e2e8f0', OK_GRI, 1.5, 2)
    s += yazi(118, 34, 'telefona bakıyor', 9, OK_GRI)
    s += yol('M40 88 L54 72 L62 80 L48 96 Z', ACIK_MAVI, MAVI, 2)
    s += yol('M36 96 Q24 98 14 96', cizgi_=MAVI, k=3)
    s += yazi(40, 22, 'fark etmeden', 9.5, KIRMIZI, kalin=True)
    s += yazi(40, 34, 'devirdi', 9.5, KIRMIZI, kalin=True)
    return s, 'istemeden, farkında olmadan'


def illustrate():
    s = dik(70, 14, 150, 76, '#fff', GRI, 2.5, 3)
    s += cizgi(84, 80, 206, 80, OK_GRI, 1.5) + cizgi(84, 80, 84, 24, OK_GRI, 1.5)
    for i, h in enumerate((14, 26, 40, 50)):
        s += dik(96 + i * 28, 80 - h, 18, h, ACIK_MAVI, MAVI, 1.5)
    s += _cop_adam(36, 96, GRI, 1.0)
    s += cizgi(36, 70, 98, 46, KAHVE, 2)
    s += yazi(145, 102 - 2, 'grafikle gösterir', 9, MAVI, kalin=True)
    return s, 'örneklemek, göstermek, açıklamak'


def give_rise_to():
    s = _bulut(50, 30, 1.1, '#94a3b8', GRI) + _yagmur(36, 46, 1.0) + _yagmur(56, 50, 1.0)
    s += yazi(50, 96, 'şiddetli yağmur', 9, OK_GRI)
    s += ok(92, 56, 124, 56, OK_GRI, 3)
    s += _ev(180, 92, 0.9)
    s += dik(130, 76, 100, 18, ACIK_MAVI) + yol("M130 76 Q142 70 154 76 Q166 82 178 76 Q190 70 202 76 Q214 82 230 76", cizgi_=MAVI, k=2)
    s += yazi(180, 30, 'sele yol açtı', 9.5, KIRMIZI, kalin=True)
    return s, '-e yol açmak, -e neden olmak'


def furthermore():
    s = ''
    for i in range(3):
        y = 20 + i * 26
        yeni = i == 2
        s += dik(40, y, 120, 20, ACIK_YESIL if yeni else '#fff', YESIL if yeni else OK_GRI, 2.5 if yeni else 1.5, 3)
        s += _isaret(56, y + 10, True, 7)
        s += cizgi(70, y + 10, 140 if not yeni else 150, y + 10, ACIK_GRI if not yeni else YESIL, 3)
    s += yazi(22, 76, '+', 18, YESIL, kalin=True)
    s += yazi(200, 76, 'bir neden', 9.5, YESIL, kalin=True) + yazi(200, 88, 'daha', 9.5, YESIL, kalin=True)
    return s, 'ayrıca, bunun yanı sıra'


def flourish():
    s = cizgi(10, 92, 230, 92, KAHVE, 3)
    s += bitki(46, 92, solgun=True, boy=0.6, renk='#a3a35c')
    s += yazi(46, 58, 'önce', 9.5, OK_GRI)
    s += ok(84, 62, 116, 62, OK_GRI, 2.5)
    for x, b in ((146, 1.0), (176, 1.15), (206, 0.95)):
        s += bitki(x, 92, boy=b)
        s += _cicek(x, 92 - 36 * b)
    s += _gunes(224, 18, 9)
    s += yazi(70, 22, 'gelişip serpildi', 9.5, YESIL, kalin=True)
    return s, 'gelişmek, serpilmek'


def extent():
    s = cizgi(10, 92, 230, 92, KAHVE, 2)
    s += yol('M34 66 Q30 40 64 36 Q90 22 128 34 Q170 30 196 50 Q214 70 182 80 Q140 92 96 82 Q46 86 34 66 Z', ACIK_MAVI, MAVI, 2)
    s += ok(118, 58, 38, 58, KIRMIZI, 2) + ok(118, 58, 204, 58, KIRMIZI, 2)
    s += yazi(118, 52, '? km', 10, KIRMIZI, kalin=True)
    s += yazi(120, 16, 'sel ne kadar geniş?', 9.5, GRI, kalin=True)
    return s, 'ölçü, kapsam, derece'


def erode():
    s = yol('M20 92 L20 46 L34 30 L48 46 L62 28 L76 46 L76 92 Z', '#d6d3d1', '#78716c', 2)
    s += yazi(48, 22, 'önce sivri', 9, OK_GRI)
    for x in (98, 108, 118):
        s += yol(f'M{x} 40 Q{x - 4} 48 {x} 52 Q{x + 4} 48 {x} 40 Z', ACIK_MAVI, MAVI, 1.5)
    s += ok(96, 70, 128, 70, OK_GRI, 2.5)
    s += yol('M146 92 L146 70 Q148 58 166 58 Q184 58 196 64 Q206 70 206 92 Z', '#d6d3d1', '#78716c', 2)
    s += yazi(178, 40, 'su aşındırdı', 9.5, MAVI, kalin=True)
    s += yazi(108, 100, 'yıllarca', 9, OK_GRI)
    return s, 'aşınmak; aşındırmak'


def distinct():
    s = ''
    for x, y in ((36, 40), (52, 30), (44, 58), (64, 50), (30, 66), (60, 70)):
        s += daire(x, y, 6, ACIK_MAVI, MAVI, 2)
    for x, y in ((166, 36), (186, 46), (172, 62), (196, 30), (200, 66), (180, 76)):
        s += dik(x - 6, y - 6, 12, 12, ACIK_KIRMIZI, KIRMIZI, 2)
    s += cizgi(118, 16, 118, 90, OK_GRI, 2, ' stroke-dasharray="5 4"')
    s += yazi(118, 102 - 2, 'iki ayrı grup', 9.5, GRI, kalin=True)
    return s, 'belirgin, ayrı, farklı'


def deficiency():
    s = dik(40, 30, 120, 30, '#fff', OK_GRI, 2.5, 5)
    s += dik(43, 33, 26, 24, ACIK_KIRMIZI, rx=3)
    s += cizgi(40, 64, 40, 70, OK_GRI, 1.5) + cizgi(160, 64, 160, 70, OK_GRI, 1.5)
    s += yazi(100, 84, 'vücutta D vitamini', 9.5, OK_GRI)
    s += yazi(56, 22, 'az', 10, KIRMIZI, kalin=True)
    s += yazi(150, 22, 'gereken', 9, OK_GRI)
    s += _yuz(204, 46, 16, '#fde68a', KAHVE) + yol('M197 56 Q204 51 211 56', cizgi_=GRI, k=1.8)
    s += yazi(204, 84, 'yorgun', 9, KIRMIZI)
    return s, 'eksiklik, yetersizlik'


def continuously():
    s = _saat(30, 34, 14)
    s += cizgi(56, 34, 226, 34, YESIL, 4)
    s += yazi(140, 22, 'hiç durmadan', 9.5, YESIL, kalin=True)
    s += cizgi(56, 74, 226, 74, OK_GRI, 4, ' stroke-dasharray="18 14"')
    s += _isaret(30, 74, False, 8)
    s += yazi(140, 96, 'aralıklı (değil)', 9, OK_GRI)
    s = _isaret(226, 22, True, 7) + s
    return s, 'kesintisiz, sürekli'


def build_up():
    s = cizgi(10, 92, 230, 92, OK_GRI, 2)
    for i, (h, w) in enumerate(((8, 40), (20, 52), (40, 64))):
        x = 44 + i * 74
        s += yol(f'M{x - w / 2} 92 Q{x} {92 - h * 2} {x + w / 2} 92 Z', '#f1f5f9', '#64748b', 2)
        s += yazi(x, 102 - 2, f'{i + 1}. gün', 9, OK_GRI)
    for x, y in ((40, 20), (100, 28), (160, 18), (210, 30), (70, 40), (190, 46)):
        s += daire(x, y, 2.5, '#94a3b8')
    s += yazi(120, 14, 'kar birikiyor', 9.5, MAVI, kalin=True)
    return s, 'birikmek; artırmak'


def besides():
    s = cizgi(70, 92, 170, 92, KAHVE, 3) + bitki(120, 92, boy=1.3)
    s += yol('M40 30 Q48 42 45 46 Q40 50 35 46 Q32 42 40 30 Z', ACIK_MAVI, MAVI, 2)
    s += yazi(40, 64, 'su', 9.5, MAVI, kalin=True)
    s += ok(54, 46, 96, 60, MAVI, 2)
    s += _gunes(200, 34, 13)
    s += ok(186, 46, 144, 60, SARI, 2)
    s += yazi(200, 66, '+ ışık da', 9.5, SARI, kalin=True)
    s += yazi(120, 16, 'suyun yanı sıra', 9.5, GRI)
    return s, 'ayrıca; -in yanı sıra'


def beneficial():
    s = yol('M30 30 Q20 60 40 84 Q80 100 120 84 Q150 70 140 40 Q120 20 80 30 Q50 20 30 30 Z', '#fde68a', KAHVE, 2)
    s += mikrop(62, 54, 8, ACIK_YESIL, YESIL) + mikrop(96, 66, 8, ACIK_YESIL, YESIL) + mikrop(110, 42, 7, ACIK_YESIL, YESIL)
    s += yazi(86, 100, 'bağırsak', 9, OK_GRI)
    s += _isaret(190, 42, True, 14)
    s += yazi(190, 76, 'yararlı', 10, YESIL, kalin=True) + yazi(190, 90, 'bakteri', 10, YESIL, kalin=True)
    return s, 'yararlı, faydalı'


def assume():
    s = _cop_adam(46, 96, GRI, 1.1)
    for x, y, r in ((66, 46, 3), (76, 36, 4.5)):
        s += daire(x, y, r, '#fff', OK_GRI, 1.5)
    s += _bulut(150, 34, 1.6, '#fff', OK_GRI)
    s += yazi(150, 32, 'x = 5 olsun', 10, MAVI, kalin=True)
    s += yazi(150, 46, '(kesin değil)', 9, OK_GRI)
    s += yazi(150, 84, 'varsayıyor', 10, MAVI, kalin=True)
    return s, 'varsaymak; üstlenmek'


def as_well_as():
    s = yol('M60 60 H180 L168 96 H72 Z', '#fde68a', KAHVE, 2.5)
    s += yol('M72 60 Q120 20 168 60', cizgi_=KAHVE, k=2.5)
    s += _elma(96, 52, 12)
    s += yol('M140 64 Q128 60 130 48 Q132 38 138 36 Q144 38 146 48 Q148 60 140 64 Z', ACIK_YESIL, YESIL, 2)
    s += cizgi(138, 36, 140, 30, KAHVE, 2)
    s += yazi(120, 82, 'elma ve de armut', 9.5, GRI, kalin=True)
    return s, '-in yanı sıra, ve de'


def ambiguous():
    s = cizgi(120, 40, 120, 96, KAHVE, 4)
    s += yol('M60 24 H170 L186 36 L170 48 H60 L44 36 Z', ACIK_SARI, SARI, 2)
    s += yazi(115, 40, '?', 13, GRI, kalin=True)
    s += _cop_adam(196, 96, GRI, 0.9)
    s += yazi(196, 46, '?', 14, KIRMIZI, kalin=True)
    s += yazi(54, 80, 'iki yöne de', 9, OK_GRI) + yazi(54, 92, 'gösteriyor', 9, OK_GRI)
    return s, 'belirsiz, iki anlamlı'


def alleviate():
    s = dik(26, 20, 26, 70, '#fff', OK_GRI, 2, 4) + dik(28, 30, 22, 58, ACIK_KIRMIZI)
    s += yazi(39, 102 - 2, 'ağrı çok', 9, KIRMIZI)
    s += ok(62, 56, 88, 56, OK_GRI, 2.5)
    s += yol('M96 48 H130 A8 8 0 0 1 130 64 H96 A8 8 0 0 1 96 48 Z', '#fff', MAVI, 2) + yol('M113 48 V64 H130 A8 8 0 0 0 130 48 Z', ACIK_MAVI)
    s += yazi(113, 40, 'ilaç', 9.5, MAVI)
    s += ok(146, 56, 172, 56, OK_GRI, 2.5)
    s += dik(186, 20, 26, 70, '#fff', OK_GRI, 2, 4) + dik(188, 72, 22, 16, ACIK_YESIL)
    s += yazi(199, 102 - 2, 'hafifledi', 9, YESIL, kalin=True)
    return s, 'hafifletmek, dindirmek'


def aggravate():
    s = dik(20, 24, 70, 64, '#e7e5e4', '#78716c', 2)
    s += yol('M48 30 L54 42 L50 50', cizgi_=GRI, k=1.5)
    s += yazi(55, 18, 'küçük çatlak', 9, OK_GRI)
    s += _yagmur(102, 30, 0.8)
    s += ok(98, 60, 134, 60, OK_GRI, 2.5)
    s += dik(146, 24, 76, 64, '#e7e5e4', '#78716c', 2)
    s += yol('M176 26 L190 44 L178 56 L196 72 L186 86', cizgi_=KIRMIZI, k=3)
    s += yol('M190 44 L208 50', cizgi_=KIRMIZI, k=2)
    s += yazi(184, 100, 'daha kötü oldu', 9.5, KIRMIZI, kalin=True)
    return s, 'ağırlaştırmak, kötüleştirmek'


def viable():
    s = cizgi(10, 82, 50, 82, KAHVE, 4) + cizgi(70, 82, 110, 82, KAHVE, 4)
    s += yol('M48 82 L58 96', cizgi_=KAHVE, k=4) + yol('M72 82 L64 98', cizgi_=KAHVE, k=4)
    s += _isaret(60, 40, False, 12)
    s += yazi(60, 22, 'olmaz', 9.5, KIRMIZI)
    s += cizgi(130, 70, 230, 70, KAHVE, 4) + yol('M140 96 Q180 52 220 96', cizgi_=KAHVE, k=3)
    s += cizgi(160, 70, 160, 80, KAHVE, 2) + cizgi(180, 70, 180, 74, KAHVE, 2) + cizgi(200, 70, 200, 80, KAHVE, 2)
    s += _isaret(180, 40, True, 12)
    s += yazi(180, 22, 'uygulanabilir plan', 9.5, YESIL, kalin=True)
    return s, 'uygulanabilir; yaşayabilir'


RESIMLER_31G = [
    ('principal_adj', principal), ('preliminary_adj', preliminary), ('occasionally_adv', occasionally), ('namely_conj', namely), ('minuscule_adj', minuscule),
    ('markedly_adv', markedly), ('initially_adv', initially), ('initial_adj', initial), ('inhibit_v', inhibit), ('inherit_term', inherit),
    ('influence_v', influence), ('inadvertently_adv', inadvertently), ('illustrate_v', illustrate), ('give-rise-to_phr', give_rise_to), ('furthermore_conj', furthermore),
    ('flourish_v', flourish), ('extent_n', extent), ('erode_v', erode), ('distinct_adj', distinct), ('deficiency_n', deficiency),
    ('continuously_adv', continuously), ('build-up_phr', build_up), ('besides_conj', besides), ('beneficial_adj', beneficial), ('assume_v', assume),
    ('as-well-as_conj', as_well_as), ('ambiguous_adj', ambiguous), ('alleviate_v', alleviate), ('aggravate_v', aggravate), ('viable_adj', viable),
]


def vast():
    s = dik(10, 70, 220, 26, '#bbf7d0')
    s += cizgi(10, 70, 230, 70, YESIL, 2)
    s += _cop_adam(30, 96, GRI, 0.55)
    s += ok(44, 56, 224, 56, OK_GRI, 2) + ok(44, 56, 14, 56, OK_GRI, 2)
    s += yazi(130, 46, 'göz alabildiğine', 9.5, YESIL, kalin=True)
    s += _gunes(200, 22, 9)
    return s, 'çok geniş, uçsuz bucaksız'


def valid():
    s = dik(30, 22, 74, 52, '#fff', OK_GRI, 2, 4) + dik(30, 22, 74, 12, ACIK_YESIL, YESIL, 2, 4)
    s += cizgi(40, 46, 94, 46, ACIK_GRI, 2) + cizgi(40, 56, 80, 56, ACIK_GRI, 2)
    s += yazi(67, 92, '2027', 10, YESIL, kalin=True) + _isaret(92, 66, True, 9)
    s += dik(136, 22, 74, 52, '#fff', OK_GRI, 2, 4) + dik(136, 22, 74, 12, ACIK_GRI, OK_GRI, 2, 4)
    s += cizgi(146, 46, 200, 46, ACIK_GRI, 2) + cizgi(146, 56, 186, 56, ACIK_GRI, 2)
    s += yazi(173, 92, '2019', 10, KIRMIZI) + _isaret(198, 66, False, 9)
    return s, 'geçerli'


def trait():
    s = _kus(54, 50, KAHVE) + yol('M62 40 L64 28 L68 38', ACIK_KIRMIZI, KIRMIZI, 1.5)
    s += yazi(54, 78, 'ebeveyn', 9, OK_GRI)
    s += ok(84, 50, 120, 50, OK_GRI, 2.5)
    s += _kus(150, 44, KAHVE) + yol('M158 34 L160 22 L164 32', ACIK_KIRMIZI, KIRMIZI, 1.5)
    s += _kus(196, 66, KAHVE) + yol('M204 56 L206 44 L210 54', ACIK_KIRMIZI, KIRMIZI, 1.5)
    s += yazi(176, 92, 'kırmızı tepe geçer', 9, KIRMIZI, kalin=True)
    return s, 'özellik (kalıtsal), nitelik'


def thorough():
    s = dik(20, 14, 120, 70, '#fff', OK_GRI, 2, 3)
    for i in range(6):
        y = 24 + i * 10.5
        s += cizgi(30, y, 100, y, ACIK_GRI, 2) + _isaret(118, y, True, 4.5)
    s += daire(176, 52, 20, '#eff6ff', MAVI, 3) + cizgi(190, 66, 210, 88, MAVI, 5)
    s += yazi(176, 56, '✓', 12, YESIL, kalin=True)
    s += yazi(80, 98, 'her satır kontrol', 9, YESIL, kalin=True)
    return s, 'titiz, ayrıntılı, eksiksiz'


def technique():
    s = _beher(30, 30, 34, 50, 30) + ok(70, 56, 98, 56, OK_GRI, 2)
    s += dik(104, 40, 34, 34, '#fff', OK_GRI, 2, 3) + yazi(121, 62, '1', 12, MAVI, kalin=True)
    s += ok(142, 56, 166, 56, OK_GRI, 2)
    s += dik(172, 40, 34, 34, '#fff', OK_GRI, 2, 3) + yazi(189, 62, '2', 12, MAVI, kalin=True)
    s += yazi(120, 24, 'belirli bir yol', 9.5, MAVI, kalin=True)
    s += yazi(120, 96, 'adım adım yöntem', 9, OK_GRI)
    return s, 'teknik, yöntem'


def sustain():
    s = cizgi(20, 90, 220, 90, OK_GRI, 2)
    for i in range(5):
        x = 34 + i * 44
        s += _ampul_kor(x, 54, True)
    s += ok(20, 22, 222, 22, YESIL, 2)
    s += yazi(120, 16, 'devam ettiriliyor', 9.5, YESIL, kalin=True)
    return s, 'sürdürmek, devam ettirmek'


def suspension():
    s = _beher(40, 24, 64, 66, 58, '#fde68a', SARI)
    for x, y in ((56, 48), (74, 60), (88, 44), (62, 74), (84, 78), (70, 38)):
        s += daire(x, y, 3, KAHVE)
    s += yazi(72, 102 - 2, 'tanecikler asılı', 9, KAHVE)
    s += _beher(140, 24, 64, 66, 58, ACIK_MAVI, MAVI)
    s += yazi(172, 102 - 2, 'çözelti: görünmez', 9, MAVI)
    return s, 'süspansiyon; askıya alma'


def substantially():
    s = _cubuk_cift(22, 68, MAVI, ACIK_MAVI, 74, 'büyük ölçüde arttı')
    return s, 'büyük ölçüde'


def specimen():
    s = dik(30, 50, 110, 22, '#eff6ff', MAVI, 2, 2)
    s += yol('M70 61 Q80 54 90 61 Q80 68 70 61 Z', ACIK_YESIL, YESIL, 1.5)
    s += yazi(85, 90, 'lam üstünde doku', 9, OK_GRI)
    s += dik(160, 30, 50, 46, '#fff', OK_GRI, 2, 3) + dik(160, 30, 50, 12, ACIK_SARI, SARI, 2, 3)
    s += yazi(185, 64, 'No. 7', 10, GRI, kalin=True)
    return s, 'numune, örnek (canlı/doku)'


def so_as_to():
    s = _cop_adam(40, 94, GRI, 1.0)
    s += yol('M50 66 L60 58', cizgi_=GRI, k=2.5) + dik(56, 44, 14, 16, ACIK_MAVI, MAVI, 1.5, 2)
    s += ok(80, 56, 120, 56, OK_GRI, 2.5)
    s += bitki(170, 92, boy=1.2) + cizgi(140, 92, 200, 92, KAHVE, 3)
    s += yazi(170, 22, 'bitki büyüsün diye', 9.5, YESIL, kalin=True)
    return s, '-mek amacıyla, -mek için'


def simultaneously():
    s = _saat(120, 26, 16)
    s += _ampul_kor(50, 70, True) + _ampul_kor(120, 74, True) + _ampul_kor(190, 70, True)
    s += yazi(36, 26, 'aynı', 10, MAVI, kalin=True) + yazi(36, 40, 'anda', 10, MAVI, kalin=True)
    return s, 'aynı anda, eşzamanlı olarak'


def simultaneous():
    s = ok(20, 90, 222, 90, OK_GRI, 1.5)
    s += cizgi(120, 20, 120, 90, MAVI, 2, ' stroke-dasharray="4 4"')
    s += cizgi(80, 52, 120, 52, KIRMIZI, 3) + cizgi(160, 66, 120, 66, YESIL, 3)
    s += yazi(76, 56, 'olay A', 9, KIRMIZI, 'end', True) + yazi(164, 70, 'olay B', 9, YESIL, 'start', True)
    s += daire(120, 52, 4, KIRMIZI) + daire(120, 66, 4, YESIL)
    s += yazi(120, 14, 'aynı zamanda', 9.5, MAVI, kalin=True)
    return s, 'eşzamanlı'


def rule_out():
    s = ''
    for i, (lab, dogru) in enumerate((('A', False), ('B', True), ('C', False))):
        x = 50 + i * 70
        s += daire(x, 50, 20, ACIK_YESIL if dogru else '#f1f5f9', YESIL if dogru else OK_GRI, 2)
        s += yazi(x, 56, lab, 14, YESIL if dogru else OK_GRI, kalin=True)
        if not dogru:
            s += cizgi(x - 24, 26, x + 24, 74, KIRMIZI, 4)
    s += yazi(120, 96, 'A ve C dışlandı', 9.5, KIRMIZI, kalin=True)
    return s, 'olasılık dışı bırakmak'


def rudimentary():
    s = cizgi(20, 84, 100, 84, KAHVE, 2) + yol('M40 84 L60 54 L80 84', cizgi_=KAHVE, k=3)
    s += daire(60, 50, 5, ACIK_SARI, SARI)
    s += yazi(60, 100, 'basit, ilkel', 9, KAHVE, kalin=True)
    s += ok(108, 64, 136, 64, OK_GRI, 2)
    s += _disli(170, 48, 12, ACIK_MAVI, MAVI) + _disli(200, 70, 9, ACIK_MAVI, MAVI) + _disli(190, 34, 7, ACIK_MAVI, MAVI)
    s += yazi(186, 100, 'gelişmiş', 9, OK_GRI)
    return s, 'temel, ilkel, gelişmemiş'


def result_from():
    s = _araba(76, 82) + cizgi(46, 78, 38, 78, GRI, 3)
    s += _bulut(28, 50, 0.7, '#94a3b8', OK_GRI) + _bulut(56, 34, 0.6, '#94a3b8', OK_GRI)
    s += yazi(50, 100, 'duman', 9, OK_GRI)
    s += ok(116, 56, 152, 56, OK_GRI, 2.5)
    s += _cop_adam(190, 94, GRI) + yazi(190, 40, 'öksürük', 9.5, KIRMIZI, kalin=True)
    return s, '-den kaynaklanmak'


def restrict():
    s = dik(40, 14, 160, 72, '#f8fafc', OK_GRI, 1.5)
    s += dik(80, 28, 80, 46, 'none', KIRMIZI, 3, 0, ' stroke-dasharray="6 4"')
    for x, y in ((96, 40), (118, 58), (140, 44), (106, 64), (146, 64)):
        s += daire(x, y, 4, MAVI)
    s += yazi(120, 100, 'yalnız bu alanda', 9.5, KIRMIZI, kalin=True)
    return s, 'kısıtlamak, sınırlamak'


def respiration():
    s = yol('M100 30 Q70 30 66 60 Q64 86 92 88 Q108 86 112 70 V30 Z', ACIK_KIRMIZI, KIRMIZI, 2)
    s += yol('M140 30 Q170 30 174 60 Q176 86 148 88 Q132 86 128 70 V30 Z', ACIK_KIRMIZI, KIRMIZI, 2)
    s += cizgi(120, 10, 120, 40, KIRMIZI, 4) + cizgi(120, 40, 108, 48, KIRMIZI, 3) + cizgi(120, 40, 132, 48, KIRMIZI, 3)
    s += ok(22, 40, 54, 50, MAVI, 2) + yazi(30, 34, 'O₂', 10, MAVI, kalin=True)
    s += ok(186, 50, 220, 40, OK_GRI, 2) + yazi(210, 30, 'CO₂', 10, OK_GRI, kalin=True)
    return s, 'solunum'


def quantity():
    s = _beher(40, 30, 40, 60, 14) + yazi(60, 22, 'az', 10, OK_GRI)
    s += _beher(100, 30, 40, 60, 34) + yazi(120, 22, 'orta', 10, OK_GRI)
    s += _beher(160, 30, 40, 60, 54) + yazi(180, 22, 'çok', 10, MAVI, kalin=True)
    return s, 'miktar, nicelik'


def precisely():
    s = cizgi(20, 70, 220, 70, GRI, 2)
    for i in range(11):
        x = 30 + i * 18
        s += cizgi(x, 70, x, 62 if i % 5 else 56, GRI, 1.5)
    s += cizgi(120, 26, 120, 70, KIRMIZI, 2.5) + yol('M114 26 L126 26 L120 36 Z', KIRMIZI)
    s += yazi(120, 90, '5,00 cm', 11, KIRMIZI, kalin=True)
    s += yazi(120, 18, 'tam burası', 9, OK_GRI)
    return s, 'tam olarak, kesin olarak'


def phase_out():
    s = ''
    for i, h in enumerate((60, 45, 30, 15, 4)):
        x = 30 + i * 40
        s += dik(x, 88 - h, 24, h, '#94a3b8', OK_GRI, 1.5)
        s += yazi(x + 12, 100, str(2025 + i), 8.5, OK_GRI)
    s += ok(30, 18, 210, 74, KIRMIZI, 2)
    s += yazi(150, 22, 'kömür adım adım', 9, KIRMIZI, kalin=True)
    return s, 'aşamalı olarak kaldırmak'


def modify():
    s = _ev(60, 90)
    s += ok(104, 60, 136, 60, OK_GRI, 2.5)
    s += _ev(184, 90) + dik(164, 68, 10, 10, ACIK_SARI, SARI, 1.5) + dik(194, 68, 10, 10, ACIK_SARI, SARI, 1.5)
    s += yazi(184, 102 - 2, 'pencere eklendi', 9, SARI, kalin=True)
    return s, 'değiştirmek, uyarlamak'


def look_into():
    s = dik(30, 30, 90, 60, '#fde68a', KAHVE, 2, 3) + yazi(75, 66, 'dosya', 10, KAHVE)
    s += daire(140, 50, 22, '#eff6ff', MAVI, 3) + cizgi(156, 66, 180, 90, MAVI, 6)
    s += yazi(140, 56, '?', 16, MAVI, kalin=True)
    s += yazi(200, 30, 'inceliyor', 9.5, MAVI, kalin=True)
    return s, 'araştırmak, incelemek'


def intensive():
    s = ''
    for j in range(8):
        s += bitki(18 + j * 12, 92, boy=0.5)
    s += cizgi(10, 92, 116, 92, KAHVE, 3)
    s += yazi(64, 28, 'sık ekim', 9.5, YESIL, kalin=True) + yazi(64, 42, '+ çok gübre, su', 9, OK_GRI)
    s += cizgi(130, 92, 230, 92, KAHVE, 3) + bitki(156, 92, boy=0.5) + bitki(206, 92, boy=0.5)
    s += yazi(180, 36, 'seyrek', 9, OK_GRI)
    return s, 'yoğun, kapsamlı'


def integrate():
    s = dik(20, 30, 26, 26, ACIK_MAVI, MAVI, 2) + dik(54, 30, 26, 26, ACIK_YESIL, YESIL, 2) + dik(36, 64, 26, 26, ACIK_SARI, SARI, 2)
    s += ok(92, 60, 128, 60, OK_GRI, 2.5)
    s += dik(144, 34, 70, 56, '#fff', GRI, 2, 4)
    s += dik(150, 40, 26, 22, ACIK_MAVI, MAVI, 1.5) + dik(182, 40, 26, 22, ACIK_YESIL, YESIL, 1.5) + dik(150, 66, 58, 18, ACIK_SARI, SARI, 1.5)
    s += yazi(179, 26, 'tek bütün', 9.5, GRI, kalin=True)
    return s, 'bütünleştirmek'


def in_the_form_of():
    s = _gunes(60, 50, 16) + ok(90, 50, 140, 50, OK_GRI, 2.5)
    s += _ampul_kor(176, 54, True)
    s += yazi(120, 96, 'enerji ışık biçiminde', 9, SARI, kalin=True)
    return s, 'biçiminde, şeklinde'


def in_contrast_to():
    s = _bulut(60, 40, 1.1, ACIK_GRI, OK_GRI) + _yagmur(60, 40, 1.1)
    s += yazi(60, 90, 'kuzey: yağışlı', 9, MAVI, kalin=True)
    s += cizgi(120, 18, 120, 96, OK_GRI, 2, ' stroke-dasharray="4 4"')
    s += _gunes(180, 44, 14) + yazi(180, 90, 'güney: kurak', 9, SARI, kalin=True)
    return s, '-in aksine, -e karşın'


def in_addition_to():
    s = _elma(50, 56, 14) + yazi(94, 62, '+', 20, GRI, kalin=True)
    s += yol('M140 76 Q128 72 130 60 Q132 50 138 48 Q144 50 146 60 Q148 72 140 76 Z', ACIK_YESIL, YESIL, 2) + cizgi(138, 48, 140, 42, KAHVE, 2)
    s += yazi(178, 62, '+', 20, GRI, kalin=True)
    for x, y in ((204, 46), (216, 46), (198, 56), (210, 56), (222, 56), (204, 66), (216, 66), (210, 76)):
        s += daire(x, y, 5.5, '#e9d5ff', '#7e22ce', 1.5)
    s += yazi(120, 98, 'elmaya ek olarak', 9.5, GRI, kalin=True)
    return s, '-e ek olarak'


def imply():
    s = _bulut(60, 46, 1.3, ACIK_GRI, OK_GRI)
    s += yazi(60, 90, 'kara bulut', 9, OK_GRI)
    s += ok(100, 52, 136, 52, OK_GRI, 2.5)
    s += yol('M186 30 Q170 30 162 46 H210 Q202 30 186 30 Z', ACIK_MAVI, MAVI, 2) + cizgi(186, 46, 186, 70, MAVI, 2)
    s += yazi(186, 90, 'yağmur demek', 9, MAVI, kalin=True)
    return s, 'ima etmek, anlamına gelmek'


def frequently():
    s = _takvim(20, 24, -1)
    for i in (0, 1, 3, 4, 5, 6, 8, 9):
        s += daire(29 + (i % 5) * 13, 48 + (i // 5) * 16, 4.5, ACIK_YESIL, YESIL, 1.5)
    s += yazi(55, 98, '10 günde 8', 9, YESIL, kalin=True)
    s += _bisiklet(176, 80)
    s += yazi(176, 30, 'sık sık', 10, YESIL, kalin=True)
    return s, 'sık sık'


def find_out():
    s = dik(40, 44, 60, 44, '#fde68a', KAHVE, 2)
    s += yol('M36 44 L70 28 L104 44', '#fde68a', KAHVE, 2)
    s += yazi(70, 72, '?', 16, KAHVE, kalin=True)
    s += ok(112, 64, 140, 64, OK_GRI, 2.5)
    s += _cop_adam(170, 94, GRI) + _ampul_kor(208, 34, True)
    s += yazi(150, 36, 'aa!', 10, SARI, kalin=True)
    return s, 'öğrenmek, ortaya çıkarmak'


RESIMLER_31H = [
    ('vast_adj', vast), ('valid_adj', valid), ('trait_n', trait), ('thorough_adj', thorough), ('technique_n', technique),
    ('sustain_v', sustain), ('suspension_n', suspension), ('substantially_adv', substantially), ('specimen_n', specimen), ('so-as-to_conj', so_as_to),
    ('simultaneously_adv', simultaneously), ('simultaneous_adj', simultaneous), ('rule-out_phr', rule_out), ('rudimentary_adj', rudimentary), ('result-from_prep', result_from),
    ('restrict_v', restrict), ('respiration_term', respiration), ('quantity_n', quantity), ('precisely_adv', precisely), ('phase-out_phr', phase_out),
    ('modify_v', modify), ('look-into_phr', look_into), ('intensive_adj', intensive), ('integrate_v', integrate), ('in-the-form-of_prep', in_the_form_of),
    ('in-contrast-to_prep', in_contrast_to), ('in-addition-to_prep', in_addition_to), ('imply_v', imply), ('frequently_adv', frequently), ('find-out_phr', find_out),
]


def feature():
    s = ''
    for x in (40, 90, 140):
        s += _kus(x, 70)
    s += _kus(196, 70) + yol('M200 60 L203 48 L206 60 L209 48 L212 60', ACIK_KIRMIZI, KIRMIZI, 1.5)
    s += daire(206, 56, 14, 'none', KIRMIZI, 2, ' stroke-dasharray="4 3"')
    s += yazi(120, 100, 'onu ayıran özellik', 9, KIRMIZI, kalin=True)
    return s, 'özellik, nitelik'


def establish():
    s = cizgi(20, 92, 220, 92, OK_GRI, 2)
    s += dik(40, 76, 40, 16, ACIK_GRI, OK_GRI, 2)
    s += yazi(60, 70, 'temel', 9, OK_GRI)
    s += ok(92, 70, 124, 70, OK_GRI, 2.5)
    s += dik(150, 76, 60, 16, ACIK_GRI, OK_GRI, 2) + dik(156, 46, 48, 30, '#fff', KAHVE, 2)
    s += yol('M150 48 L180 26 L210 48 Z', ACIK_KIRMIZI, KIRMIZI, 2) + dik(174, 58, 12, 18, ACIK_SARI, KAHVE, 1.5)
    s += yazi(180, 20, 'kuruldu', 9.5, YESIL, kalin=True)
    return s, 'kurmak; saptamak, kanıtlamak'


def encounter():
    s = cizgi(20, 90, 220, 90, ACIK_GRI, 3)
    s += _cop_adam(70, 90) + ok(84, 60, 104, 60, OK_GRI, 2)
    s += _cop_adam(170, 90, KAHVE) + ok(156, 60, 136, 60, KAHVE, 2)
    s += yazi(120, 40, '!', 18, KIRMIZI, kalin=True)
    return s, 'karşılaşmak'


def deviation():
    s = cizgi(20, 60, 220, 60, YESIL, 2.5, ' stroke-dasharray="6 4"')
    s += yazi(40, 52, 'beklenen', 9, YESIL, 'start')
    s += yol('M20 60 L110 60 Q140 60 170 30 L200 18', cizgi_=KIRMIZI, k=3)
    s += ok(180, 58, 180, 30, SARI, 2) + yazi(196, 80, 'sapma', 10, SARI, kalin=True)
    return s, 'sapma'


def derive():
    s = bitki(50, 90, YESIL, False, 1.3) + yazi(50, 100, 'bitki', 9, YESIL)
    s += ok(84, 60, 122, 60, OK_GRI, 2.5)
    s += dik(144, 34, 32, 52, '#fff', MAVI, 2, 4) + dik(146, 58, 28, 26, ACIK_YESIL, rx=2) + dik(150, 26, 20, 8, ACIK_GRI, OK_GRI, 2)
    s += yazi(160, 100, 'ilaç', 9, MAVI)
    return s, 'elde etmek, türetmek; kaynaklanmak'


def cope_with():
    s = _yagmur(70, 34, 1.0)
    s += _cop_adam(150, 94)
    s += yol('M150 38 Q130 34 128 52 H172 Q170 34 150 38 Z', ACIK_MAVI, MAVI, 2)
    s += cizgi(150, 52, 150, 66, MAVI, 2)
    s += _isaret(196, 40, True)
    return s, 'başa çıkmak'


def consistent():
    s = ''
    for i, x in enumerate((40, 80, 120, 160, 200)):
        s += dik(x - 10, 84 - 46, 20, 46, ACIK_YESIL, YESIL, 2)
    s += cizgi(24, 84, 216, 84, OK_GRI, 2)
    s += cizgi(24, 38, 216, 38, YESIL, 1.5, ' stroke-dasharray="4 3"')
    s += yazi(120, 98, 'her seferinde aynı', 9.5, YESIL, kalin=True)
    return s, 'tutarlı, uyumlu; istikrarlı'


def challenge():
    s = yol('M20 92 L120 22 L220 92 Z', '#e7e5e4', KAHVE, 2)
    s += yol('M102 34 L120 22 L138 34 L128 30 L120 36 L112 30 Z', '#fff', KAHVE, 1.5)
    s += _cop_adam(58, 66, GRI, 0.8)
    s += yazi(180, 40, 'zor!', 11, KIRMIZI, kalin=True)
    return s, 'zorluk, güçlük; meydan okuma'


def biodiversity():
    s = cizgi(14, 90, 226, 90, KAHVE, 2)
    s += bitki(26, 90) + _cicek(60, 90) + _kus(100, 40) + _karinca(96, 86)
    s += _balik(160, 62, ACIK_MAVI, MAVI) + _cicek(196, 90, SARI, ACIK_SARI) + bitki(220, 90, YESIL, False, 0.8)
    s += _kelebek(150, 26)
    return s, 'biyolojik çeşitlilik'


def _kelebek(x, y):
    return (yol(f'M{x} {y} Q{x - 14} {y - 12} {x - 12} {y + 2} Q{x - 10} {y + 10} {x} {y} Z', ACIK_SARI, SARI, 1.5)
            + yol(f'M{x} {y} Q{x + 14} {y - 12} {x + 12} {y + 2} Q{x + 10} {y + 10} {x} {y} Z', ACIK_SARI, SARI, 1.5)
            + cizgi(x, y - 6, x, y + 6, GRI, 2))


def associate():
    s = yol('M60 70 Q48 60 50 42 Q52 28 62 22 Q72 28 74 42 Q76 60 64 70 Z', ACIK_SARI, SARI, 2)  # limon
    s += yazi(62, 96, 'limon', 9, SARI)
    s += yol('M84 50 Q120 20 156 50', cizgi_=OK_GRI, k=2, ek=' stroke-dasharray="5 4"') + ok(150, 46, 156, 50, OK_GRI, 2)
    s += _yuz(180, 54, 20, '#fef3c7', SARI) + yol('M170 66 Q180 60 190 66', cizgi_=GRI, k=2)
    s += yazi(180, 96, 'ekşi', 9, KIRMIZI, kalin=True)
    return s, 'ilişkilendirmek, bağdaştırmak'


def assemble():
    s = dik(24, 34, 16, 16, ACIK_MAVI, MAVI, 2) + dik(48, 56, 16, 16, ACIK_KIRMIZI, KIRMIZI, 2) + dik(30, 74, 16, 16, ACIK_YESIL, YESIL, 2)
    s += dik(64, 30, 16, 16, ACIK_SARI, SARI, 2)
    s += ok(96, 60, 128, 60, OK_GRI, 2.5)
    s += dik(150, 74, 32, 16, ACIK_YESIL, YESIL, 2) + dik(182, 74, 32, 16, ACIK_KIRMIZI, KIRMIZI, 2)
    s += dik(158, 50, 48, 24, ACIK_MAVI, MAVI, 2) + yol('M158 50 L182 30 L206 50 Z', ACIK_SARI, SARI, 2)
    return s, 'monte etmek, birleştirmek; toplanmak'


def approximately():
    s = cizgi(24, 70, 216, 70, OK_GRI, 2)
    for i in range(9):
        x = 30 + i * 22.5
        s += cizgi(x, 64, x, 76, OK_GRI, 1.5)
    s += yazi(30, 90, '0', 9, OK_GRI) + yazi(210, 90, '100', 9, OK_GRI)
    s += dik(108, 54, 40, 32, '#fef3c7', ek=' opacity="0.8"', rx=4)
    s += yol('M128 30 L122 48 H134 Z', SARI) + yazi(128, 24, '≈ 55', 11, SARI, kalin=True)
    return s, 'yaklaşık olarak'


def apparent():
    s = dik(30, 24, 70, 60, '#fff', OK_GRI, 2)
    s += yazi(65, 62, '?', 20, ACIK_GRI, kalin=True)
    s += ok(110, 54, 132, 54, OK_GRI, 2.5)
    s += dik(140, 24, 70, 60, '#fff', OK_GRI, 2)
    s += daire(175, 54, 18, ACIK_KIRMIZI, KIRMIZI, 3)
    s += yazi(175, 98, 'açıkça görünür', 9, KIRMIZI)
    return s, 'belirgin, açık; görünürdeki'


def along_with():
    s = _cop_adam(80, 90) + _kopek(140, 90)
    s += cizgi(89, 70, 128, 72, KAHVE, 1.5)
    s += ok(60, 100, 180, 100, OK_GRI, 2)
    return s, 'ile birlikte'


def _kopek(x, y):
    return (f'<ellipse cx="{x}" cy="{y - 18}" rx="16" ry="8" fill="#fed7aa" stroke="{KAHVE}" stroke-width="2"/>'
            + cizgi(x - 10, y - 12, x - 10, y, KAHVE, 2.5) + cizgi(x + 10, y - 12, x + 10, y, KAHVE, 2.5)
            + daire(x + 18, y - 26, 7, '#fed7aa', KAHVE, 2) + yol(f'M{x + 14} {y - 32} L{x + 12} {y - 22}', cizgi_=KAHVE, k=2)
            + yol(f'M{x - 16} {y - 20} Q{x - 24} {y - 28} {x - 22} {y - 32}', cizgi_=KAHVE, k=2))


def adequate():
    s = bitki(60, 90, YESIL, False, 1.2) + _beher(30, 40, 24, 30, 14) + yazi(42, 32, 'yeterli su', 8.5, MAVI)
    s += _isaret(88, 62, True)
    s += bitki(160, 90, YESIL, True, 1.2) + _beher(186, 40, 24, 30, 3) + yazi(198, 32, 'az su', 8.5, MAVI)
    s += _isaret(132, 62, False)
    return s, 'yeterli, uygun'


def with_the_exception_of():
    s = ''
    for i, x in enumerate((30, 66, 102, 138, 174, 210)):
        if i == 3:
            s += daire(x, 56, 13, ACIK_GRI, OK_GRI, 2) + _isaret(x, 86, False, 7)
        else:
            s += daire(x, 56, 13, ACIK_YESIL, YESIL, 2) + _isaret(x, 86, True, 7)
    return s, 'dışında, hariç'


def voltage():
    s = dik(40, 40, 30, 50, ACIK_GRI, OK_GRI, 2, 3) + dik(48, 32, 14, 8, OK_GRI)
    s += yazi(55, 58, '+', 14, KIRMIZI, kalin=True) + yazi(55, 84, '−', 14, MAVI, kalin=True)
    s += yol('M70 50 H150 V40', cizgi_=KIRMIZI, k=2.5) + yol('M70 80 H150 V90', cizgi_=MAVI, k=2.5)
    s += daire(150, 65, 24, '#fff', OK_GRI, 2.5) + yazi(150, 70, 'V', 16, GRI, kalin=True)
    s += yazi(200, 70, '9 V', 12, SARI, kalin=True)
    return s, 'gerilim, voltaj'


def trend():
    s = eksen(30, 92, 214, 14)
    pts = ((40, 82), (60, 74), (80, 78), (100, 64), (120, 66), (140, 52), (160, 54), (180, 40), (200, 36))
    for x, y in pts:
        s += daire(x, y, 3.5, ACIK_MAVI, MAVI, 1.5)
    s += ok(40, 86, 206, 30, KIRMIZI, 2.5)
    return s, 'eğilim, gidiş'


def take_up():
    s = dik(30, 26, 180, 64, '#fff', OK_GRI, 2)
    s += dik(33, 29, 122, 58, ACIK_MAVI, MAVI, 1.5) + yazi(94, 64, '%70', 14, MAVI, kalin=True)
    s += yazi(184, 64, 'boş', 9, OK_GRI)
    return s, '(yer) kaplamak; (su) almak; başlamak'


def take_place():
    s = _takvim(14, 26, 7) + yazi(49, 96, 'yarış günü', 9.5, OK_GRI)
    s += ok(92, 54, 118, 54, OK_GRI, 2.5)
    s += cizgi(132, 92, 230, 92, KAHVE, 2)
    s += yol('M210 92 V40', cizgi_=GRI, k=2) + yol('M210 40 H228 V50 H210 Z', '#fff', GRI, 1.5)
    s += _cop_adam(150, 92, MAVI) + _cop_adam(176, 92, KIRMIZI) + _cop_adam(196, 92, YESIL)
    s += _yildiz(150, 26, 10, ACIK_SARI, SARI) + yazi(188, 28, 'oldu!', 11, KIRMIZI, kalin=True)
    return s, 'gerçekleşmek, meydana gelmek'



def run_out_of():
    s = ''
    for i, d in enumerate((1.0, 0.6, 0.25, 0.0)):
        x = 30 + i * 52
        s += dik(x, 32, 30, 54, '#fff', OK_GRI, 2, 3) + dik(x + 10, 26, 10, 6, OK_GRI)
        if d:
            s += dik(x + 3, 35 + 48 * (1 - d), 24, 48 * d, YESIL if d > 0.3 else KIRMIZI, rx=2)
        if i < 3:
            s += ok(x + 34, 60, x + 48, 60, OK_GRI, 1.5)
    s += yazi(201, 100, 'bitti', 9.5, KIRMIZI, kalin=True)
    return s, 'tükenmek, -i bitmek'


def result_in():
    s = _yagmur(54, 34)
    s += ok(90, 56, 126, 56, OK_GRI, 2.5)
    s += dik(140, 70, 80, 22, ACIK_MAVI, MAVI, 1.5) + _ev(180, 82, 0.8)
    s += yazi(152, 86, 'sel', 9, MAVI, kalin=True)
    return s, '-e yol açmak, ile sonuçlanmak'


def robust():
    s = _cop_adam(80, 92, GRI)
    s += dik(110, 34, 60, 58, ACIK_GRI, OK_GRI, 2.5, 3)
    for y in (48, 62, 76):
        s += cizgi(112, y, 168, y, OK_GRI, 1.5)
    s += ok(92, 60, 108, 60, KIRMIZI, 2.5)
    s += _isaret(200, 50, True) + yazi(200, 80, 'dayanır', 9, YESIL, kalin=True)
    return s, 'sağlam, güçlü, dayanıklı'


def resilient():
    s = cizgi(14, 92, 226, 92, KAHVE, 2)
    s += yol('M50 92 Q52 60 44 40', cizgi_=YESIL, k=3) + yol('M44 40 Q34 34 30 40 M44 40 Q54 32 58 40', cizgi_=YESIL, k=2)
    s += yol('M80 30 L60 40 M84 40 L64 50', cizgi_=OK_GRI, k=1.5)
    s += yazi(50, 26, 'rüzgâr', 8.5, OK_GRI)
    s += ok(104, 60, 136, 60, OK_GRI, 2.5)
    s += yol('M180 92 Q180 64 180 36', cizgi_=YESIL, k=3) + yol('M180 36 Q170 28 166 36 M180 36 Q190 28 194 36', cizgi_=YESIL, k=2)
    s += yazi(180, 26, 'yine dik', 9, YESIL, kalin=True)
    return s, 'esnek ve dayanıklı, çabuk toparlanan'


def profound():
    s = _cubuk_cift(14, 70, KIRMIZI, ACIK_KIRMIZI, 64, 'derin, büyük etki')
    return s, 'derin, köklü, büyük (etki)'


def point_out():
    s = dik(110, 26, 104, 64, '#fff', OK_GRI, 2)
    s += yol('M118 80 L140 60 L160 70 L180 40 L206 48', cizgi_=MAVI, k=2)
    s += daire(180, 40, 7, 'none', KIRMIZI, 2.5)
    s += _cop_adam(60, 94)
    s += cizgi(69, 66, 172, 44, KIRMIZI, 2)
    return s, 'belirtmek, dikkat çekmek'


def numerous():
    s = ''
    import random
    r = random.Random(7)
    for i in range(34):
        s += daire(24 + r.random() * 192, 24 + r.random() * 70, 4, ACIK_MAVI, MAVI, 1.5)
    return s, 'çok sayıda'


def moderate():
    s = _termometre(50, 84, 0.15, MAVI) + _termometre(120, 84, 0.5, SARI) + _termometre(190, 84, 0.92, KIRMIZI)
    s += _isaret(146, 30, True)
    return s, 'ılımlı, orta (düzey)'


def maintain():
    s = eksen(30, 92, 214, 14)
    s += cizgi(40, 48, 206, 48, YESIL, 3)
    s += yazi(60, 40, '37 °C', 10, YESIL, kalin=True, hiza='start')
    s += yazi(150, 76, 'hep aynı kalır', 9, OK_GRI)
    return s, 'korumak, sürdürmek; ileri sürmek'


def lethal():
    s = dik(40, 40, 36, 50, '#fff', OK_GRI, 2, 4) + dik(46, 30, 24, 10, ACIK_GRI, OK_GRI, 2)
    s += daire(58, 60, 9, '#fff', KIRMIZI, 2) + daire(55, 59, 1.8, KIRMIZI) + daire(61, 59, 1.8, KIRMIZI) + cizgi(52, 74, 64, 82, KIRMIZI, 2) + cizgi(64, 74, 52, 82, KIRMIZI, 2)
    s += ok(92, 60, 124, 60, OK_GRI, 2.5)
    s += _balik(176, 60, ACIK_GRI, OK_GRI, 1.2, yon=-1)
    s += yol('M162 54 L170 62 M170 54 L162 62', cizgi_=KIRMIZI, k=2)
    s += yazi(176, 96, 'öldürür', 9.5, KIRMIZI, kalin=True)
    return s, 'öldürücü'


RESIMLER_31I = [
    ('feature_n', feature), ('establish_v', establish), ('encounter_v', encounter), ('deviation_n', deviation), ('derive_v', derive),
    ('cope-with_phr', cope_with), ('consistent_adj', consistent), ('challenge_n', challenge), ('biodiversity_term', biodiversity), ('associate_v', associate),
    ('assemble_v', assemble), ('approximately_adv', approximately), ('apparent_adj', apparent), ('along-with_prep', along_with), ('adequate_adj', adequate),
    ('with-the-exception-of_prep', with_the_exception_of), ('voltage_term', voltage), ('trend_n', trend), ('take-up_phr', take_up), ('take-place_phr', take_place),
    ('run-out-of_phr', run_out_of), ('robust_adj', robust), ('result-in_prep', result_in), ('resilient_adj', resilient), ('profound_adj', profound),
    ('point-out_phr', point_out), ('numerous_adj', numerous), ('moderate_adj', moderate), ('maintain_v', maintain), ('lethal_adj', lethal),
]


# ---------------------------------------------------------------- 31 Ara 09:08

def in_the_vicinity_of():
    s = cizgi(14, 86, 226, 86, KAHVE, 2)
    s += daire(120, 54, 44, 'none', MAVI, 2, ' stroke-dasharray="5 4"')
    s += _ev(120, 86, 0.9)
    s += _cop_adam(90, 86, YESIL, 0.8) + _cicek(150, 86, KIRMIZI, ACIK_KIRMIZI)
    s += _cop_adam(212, 86, ACIK_GRI, 0.8)
    return s, '-in yakınında, civarında'


def immense():
    s = cizgi(10, 92, 230, 92, KAHVE, 2)
    s += yol('M40 92 L110 12 L150 50 L170 34 L226 92 Z', ACIK_GRI, OK_GRI, 2.5)
    s += yol('M96 28 L110 12 L124 28 L116 26 L110 32 L104 26 Z', '#fff', OK_GRI, 1.5)
    s += _cop_adam(24, 92, GRI, 0.35)
    s += yazi(24, 70, 'insan', 8, OK_GRI)
    return s, 'engin, muazzam (çok büyük)'


def hence():
    s = _gunes(40, 40, 14)
    s += ok(66, 48, 96, 48, OK_GRI, 2.5)
    s += dik(108, 30, 30, 30, '#e0f2fe', '#0369a1', 2, 3)
    s += ok(150, 48, 180, 48, OK_GRI, 2.5)
    s += f'<ellipse cx="206" cy="66" rx="24" ry="7" fill="{ACIK_MAVI}" stroke="{MAVI}" stroke-width="2"/>'
    s += dik(198, 50, 14, 12, '#e0f2fe', '#0369a1', 1.5, 2)
    s += yazi(123, 84, 'buz', 9, '#0369a1') + yazi(206, 90, 'erir', 9, MAVI, kalin=True)
    return s, 'bu nedenle, bundan dolayı'


def govern():
    s = dik(44, 14, 30, 76, GRI, rx=5)
    s += daire(59, 30, 9, KIRMIZI) + daire(59, 52, 9, '#475569') + daire(59, 74, 9, '#475569')
    s += cizgi(59, 90, 59, 98, GRI, 4)
    s += cizgi(96, 92, 230, 92, OK_GRI, 2) + cizgi(118, 70, 118, 92, KIRMIZI, 3)
    s += _araba(160, 86)
    s += yazi(160, 40, 'durur', 10, KIRMIZI, kalin=True)
    return s, 'yönetmek, belirlemek'


def forecast():
    s = eksen(30, 92, 214, 14)
    s += yol('M36 70 L56 62 L76 68 L96 54 L116 58', cizgi_=MAVI, k=2.5)
    s += yol('M116 58 L136 46 L156 50 L176 38 L200 34', cizgi_=SARI, k=2.5, ek=' stroke-dasharray="5 4"')
    s += cizgi(116, 18, 116, 92, OK_GRI, 1.5, ' stroke-dasharray="2 3"')
    s += yazi(116, 100, 'bugün', 8.5, OK_GRI)
    s += yazi(170, 70, 'tahmin', 9, SARI, kalin=True)
    s += _yagmur(188, 16, 0.5)
    return s, 'tahmin etmek (hava, eğilim)'


def dominant():
    s = cizgi(10, 92, 230, 92, KAHVE, 2)
    s += dik(114, 50, 12, 42, KAHVE)
    s += daire(120, 34, 30, ACIK_YESIL, YESIL, 2.5) + daire(98, 44, 16, ACIK_YESIL, YESIL, 2.5) + daire(142, 44, 16, ACIK_YESIL, YESIL, 2.5)
    for x in (40, 66, 176, 202):
        s += bitki(x, 92, YESIL, True, 0.5)
    return s, 'baskın, egemen'


def crucial():
    s = _anahtar(40, 56)
    s += ok(92, 56, 126, 56, OK_GRI, 2.5)
    s += _kilit(166, 76, True)
    s += yazi(208, 50, '!', 30, KIRMIZI, kalin=True)
    return s, 'çok önemli, kritik, belirleyici'


def consecutive():
    s = ''
    for i in range(7):
        x = 16 + i * 31
        on = 2 <= i <= 5
        s += dik(x, 40, 26, 30, ACIK_YESIL if on else '#fff', YESIL if on else OK_GRI, 2, 3)
        s += yazi(x + 13, 60, str(i + 1), 11, KOYU_YESIL if on else OK_GRI, kalin=on)
    s += yol('M80 34 Q95 22 111 34 M111 34 Q126 22 142 34 M142 34 Q157 22 173 34', cizgi_=YESIL, k=2)
    s += yazi(127, 90, '4 gün arka arkaya', 9.5, YESIL)
    return s, 'art arda, ardışık'


def compose():
    s = daire(30, 40, 9, '#fff', OK_GRI, 2) + yazi(30, 44, 'H', 10, GRI, kalin=True)
    s += daire(30, 74, 9, '#fff', OK_GRI, 2) + yazi(30, 78, 'H', 10, GRI, kalin=True)
    s += daire(62, 57, 13, ACIK_KIRMIZI, KIRMIZI, 2) + yazi(62, 61, 'O', 11, KIRMIZI, kalin=True)
    s += ok(88, 57, 124, 57, OK_GRI, 2.5)
    s += cizgi(176, 54, 152, 76, OK_GRI, 3) + cizgi(176, 54, 200, 76, OK_GRI, 3)
    s += daire(176, 54, 15, ACIK_KIRMIZI, KIRMIZI, 2) + yazi(176, 58, 'O', 11, KIRMIZI, kalin=True)
    s += daire(152, 76, 10, '#fff', OK_GRI, 2) + yazi(152, 80, 'H', 10, GRI, kalin=True)
    s += daire(200, 76, 10, '#fff', OK_GRI, 2) + yazi(200, 80, 'H', 10, GRI, kalin=True)
    s += yazi(176, 30, 'su', 10, MAVI, kalin=True)
    return s, 'oluşturmak; bestelemek'


def comparatively():
    s = cizgi(116, 14, 116, 96, ACIK_GRI, 1.5)
    s += daire(42, 70, 16, ACIK_MAVI, MAVI, 2) + daire(78, 80, 6, ACIK_GRI, OK_GRI, 2)
    s += yazi(42, 40, 'büyük', 9.5, MAVI, kalin=True)
    s += daire(150, 70, 16, ACIK_MAVI, MAVI, 2) + daire(198, 56, 32, ACIK_GRI, OK_GRI, 2)
    s += yazi(150, 40, 'küçük', 9.5, MAVI, kalin=True)
    return s, 'nispeten, görece (-e göre)'


def be_exposed_to():
    s = _gunes(46, 30, 14)
    for x, y in ((64, 44), (70, 56), (60, 60)):
        s += ok(x, y, x + 72, y + 22, KIRMIZI, 2)
    s += _cop_adam(156, 94)
    s += cizgi(10, 94, 230, 94, KAHVE, 2)
    s += yazi(204, 50, 'gölge yok', 8.5, OK_GRI)
    return s, '-e maruz kalmak'


def adjust():
    s = ''
    for y, x, renk, acik in ((36, 60, KIRMIZI, ACIK_KIRMIZI), (78, 150, YESIL, ACIK_YESIL)):
        s += dik(30, y - 3, 180, 6, ACIK_GRI, rx=3) + cizgi(150, y - 12, 150, y + 12, YESIL, 2, ' stroke-dasharray="3 2"')
        s += daire(x, y, 10, acik, renk, 2.5)
    s += ok(76, 46, 136, 68, OK_GRI, 2)
    s += _isaret(222, 78, True, 8)
    return s, 'ayarlamak, uyarlamak'


def wipe_out():
    s = cizgi(10, 92, 230, 92, KAHVE, 2)
    for x in (24, 50, 76):
        s += dik(x - 3, 66, 6, 26, KAHVE) + daire(x, 56, 13, ACIK_YESIL, YESIL, 2)
    s += ok(100, 64, 136, 64, KIRMIZI, 3)
    for x in (156, 182, 208):
        s += dik(x - 4, 84, 8, 8, KAHVE)
    s += yazi(182, 60, 'hiç kalmadı', 9, KIRMIZI, kalin=True)
    return s, 'yok etmek, silip süpürmek'


def whereby():
    s = ''
    for x, y in ((22, 44), (36, 60), (22, 72), (40, 38)):
        s += daire(x, y, 6, ACIK_SARI, SARI, 1.5)
    s += ok(54, 56, 82, 56)
    s += _disli(120, 50, 22, ACIK_MAVI, MAVI, 10)
    s += daire(120, 50, 8, '#fff', MAVI, 2)
    s += yazi(120, 94, 'yöntem', 9.5, MAVI, kalin=True)
    s += ok(156, 56, 184, 56)
    s += dik(194, 46, 22, 22, ACIK_YESIL, YESIL, 2, 3)
    return s, 'ki onunla, -dığı (yöntem, süreç)'


def vital():
    s = yol('M60 80 C20 54 26 22 50 26 C58 28 60 34 60 38 C60 34 62 28 70 26 C94 22 100 54 60 80 Z', ACIK_KIRMIZI, KIRMIZI, 2.5)
    s += yol('M110 56 H140 L148 36 L158 80 L166 48 L172 56 H226', cizgi_=KIRMIZI, k=2.5)
    s += yazi(168, 96, 'yaşam için şart', 9, KIRMIZI)
    return s, 'hayati, çok önemli'


def validate():
    s = dik(18, 34, 56, 40, ACIK_SARI, SARI, 2, 4) + yazi(46, 60, 'fikir ?', 10, SARI, kalin=True)
    s += ok(80, 54, 104, 54, OK_GRI, 2.5)
    s += _beher(114, 30, 30, 40, 22)
    s += yazi(129, 90, 'deney', 9, MAVI)
    s += ok(152, 54, 176, 54, OK_GRI, 2.5)
    s += _isaret(204, 54, True, 16)
    return s, 'geçerliliğini doğrulamak'


def vague():
    s = ''
    for i, (dx, op) in enumerate(((-6, 0.25), (5, 0.25), (0, 0.35), (-2, 0.3))):
        s += daire(66 + dx, 54 + dx / 2, 26 - i * 2, OK_GRI, ek=f' opacity="{op}"')
    s += yazi(66, 62, '?', 22, '#fff', kalin=True)
    s += yazi(66, 98, 'bulanık', 9, OK_GRI)
    s += cizgi(120, 18, 120, 96, ACIK_GRI, 1.5)
    s += _kup(174, 80, 40, ACIK_MAVI, MAVI)
    s += yazi(174, 98, 'net', 9, MAVI, kalin=True)
    return s, 'belirsiz, bulanık, muğlak'


def utilise():
    s = _gunes(30, 30, 12)
    s += ok(46, 44, 64, 58, SARI, 2)
    s += yol('M66 84 L80 52 H130 L116 84 Z', ACIK_MAVI, MAVI, 2)
    s += cizgi(73, 68, 123, 68, MAVI, 1.2) + cizgi(98, 52, 91, 84, MAVI, 1.2)
    s += cizgi(98, 84, 98, 94, OK_GRI, 2)
    s += ok(132, 66, 160, 66, OK_GRI, 2.5)
    s += _ampul_kor(196, 60, True)
    return s, 'kullanmak, yararlanmak'


def unprecedented():
    s = eksen(30, 92, 214, 14)
    for i, h in enumerate((14, 18, 12, 16, 15, 17)):
        x = 40 + i * 24
        s += dik(x, 92 - h, 16, h, ACIK_GRI, OK_GRI, 1.5)
    s += dik(186, 22, 18, 70, ACIK_KIRMIZI, KIRMIZI, 2)
    s += yazi(150, 34, 'ilk kez!', 10, KIRMIZI, kalin=True)
    return s, 'benzeri görülmemiş, emsalsiz'


def unique():
    s = ''
    for x in (30, 70, 110, 190):
        s += daire(x, 56, 15, ACIK_GRI, OK_GRI, 2)
    s += _yildiz(150, 56, 20, ACIK_SARI, SARI)
    s += yazi(150, 96, 'tek', 9.5, SARI, kalin=True)
    return s, 'benzersiz, eşsiz; -e özgü'


def uniform():
    s = ''
    for r in range(3):
        for c in range(6):
            s += dik(44 + c * 26, 20 + r * 22, 16, 16, ACIK_MAVI, MAVI, 1.5, 2)
    s += cizgi(52, 92, 78, 92, OK_GRI, 1.5) + cizgi(78, 92, 104, 92, OK_GRI, 1.5) + cizgi(104, 92, 130, 92, OK_GRI, 1.5)
    for x in (52, 78, 104, 130):
        s += cizgi(x, 88, x, 96, OK_GRI, 1.5)
    s += yazi(170, 96, 'hepsi aynı', 9, MAVI)
    return s, 'tekdüze, her yerde aynı'


def undergo():
    s = yol('M14 70 q6 -10 12 0 q6 -10 12 0 q6 -10 12 0 q6 -10 12 0', ACIK_YESIL, YESIL, 2.5) + daire(66, 64, 6, ACIK_YESIL, YESIL, 2)
    s += ok(80, 64, 100, 64, OK_GRI, 2)
    s += cizgi(124, 30, 124, 42, KAHVE, 2)
    s += f'<ellipse cx="124" cy="62" rx="10" ry="20" fill="#fed7aa" stroke="{KAHVE}" stroke-width="2"/>'
    s += ok(144, 64, 164, 64, OK_GRI, 2)
    s += f'<g transform="translate(196 60) scale(1.8) translate(-196 -60)">{_kelebek(196, 60)}</g>'
    s += yazi(124, 100, 'değişim geçirir', 9, OK_GRI)
    return s, 'geçirmek (değişim, işlem)'


def ultimately():
    s = yol('M20 86 L60 86 L60 66 L100 66 L100 46 L140 46 L140 30 L180 30', cizgi_=OK_GRI, k=2.5, ek=' stroke-dasharray="5 4"')
    for x, y in ((40, 86), (80, 66), (120, 46)):
        s += daire(x, y, 5, ACIK_GRI, OK_GRI, 2)
    s += cizgi(196, 30, 196, 6, GRI, 2.5) + yol('M196 6 L222 12 L196 20 Z', ACIK_YESIL, YESIL, 2)
    s += daire(196, 32, 7, ACIK_YESIL, YESIL, 2.5)
    s += yazi(196, 52, 'sonunda', 9.5, YESIL, kalin=True)
    return s, 'nihayetinde, sonuçta'


def ultimate():
    s = ''
    for i, h in enumerate((20, 40, 60)):
        x = 40 + i * 54
        son = i == 2
        s += dik(x, 92 - h, 50, h, ACIK_SARI if son else ACIK_GRI, SARI if son else OK_GRI, 2)
    s += _yildiz(173, 18, 12, ACIK_SARI, SARI)
    s += yazi(173, 50, 'en son', 9.5, SARI, kalin=True)
    s += yazi(65, 66, '1', 10, OK_GRI) + yazi(119, 46, '2', 10, OK_GRI)
    return s, 'nihai, en son; temel'


def turn_into():
    s = yol('M54 30 Q38 56 42 66 Q46 80 54 80 Q62 80 66 66 Q70 56 54 30 Z', ACIK_MAVI, MAVI, 2.5)
    s += yazi(54, 98, 'su', 9, MAVI)
    s += ok(88, 58, 138, 58, OK_GRI, 3)
    s += dik(160, 34, 44, 44, '#e0f2fe', '#0369a1', 2.5, 5) + cizgi(168, 42, 180, 42, '#fff', 3)
    s += yazi(182, 98, 'buz', 9, '#0369a1')
    return s, '-e dönüşmek'


def tremendous():
    s = yol('M10 92 Q40 92 70 60 Q110 6 170 12 Q210 18 206 46 Q190 30 174 40 Q200 46 196 62 Q170 80 150 92 Z', ACIK_MAVI, MAVI, 2.5)
    s += dik(10, 92, 220, 4, MAVI)
    s += yol('M196 86 H222 L216 92 H200 Z', '#fed7aa', KAHVE, 1.5) + cizgi(209, 86, 209, 76, KAHVE, 1.5)
    return s, 'muazzam, çok büyük'


def thrive():
    s = _gunes(36, 26, 12)
    s += cizgi(60, 92, 200, 92, KAHVE, 2)
    s += bitki(130, 92, YESIL, False, 1.6)
    s += _cicek(100, 92, KIRMIZI, ACIK_KIRMIZI) + _cicek(164, 92, SARI, ACIK_SARI)
    s += yol('M196 30 Q190 42 196 46 Q202 42 196 30 Z', ACIK_MAVI, MAVI, 1.5)
    s += _isaret(214, 64, True, 8)
    return s, 'gelişmek, serpilmek, iyi yetişmek'


def take_into_account():
    s = dik(60, 14, 120, 84, '#fff', OK_GRI, 2, 4)
    s += _gunes(82, 32, 7) + cizgi(100, 32, 150, 32, ACIK_GRI, 3) + _isaret(164, 32, True, 7)
    s += _saat(84, 56, 9) + cizgi(100, 56, 150, 56, ACIK_GRI, 3) + _isaret(164, 56, True, 7)
    s += _yagmur(84, 74, 0.4) + cizgi(100, 80, 150, 80, ACIK_GRI, 3) + _isaret(164, 80, True, 7)
    s += dik(70, 68, 104, 24, 'none', YESIL, 2, 4)
    s += yazi(206, 84, 'bu da', 9, YESIL, kalin=True)
    return s, 'hesaba katmak, göz önüne almak'


def sustainable():
    s = yol('M120 22 A34 34 0 0 1 154 56', cizgi_=YESIL, k=2.5)
    s += yol('M154 56 A34 34 0 0 1 86 56', cizgi_=YESIL, k=2.5)
    s += ok(150, 50, 154, 58, YESIL, 2.5) + ok(90, 50, 86, 40, YESIL, 2.5)
    s += yol('M86 56 A34 34 0 0 1 120 22', cizgi_=YESIL, k=2.5)
    s += dik(117, 50, 6, 20, KAHVE) + daire(120, 44, 12, ACIK_YESIL, YESIL, 2)
    s += cizgi(30, 96, 210, 96, KAHVE, 2)
    s += dik(36, 80, 6, 16, KAHVE) + daire(39, 72, 10, ACIK_YESIL, YESIL, 2) + yazi(39, 58, 'kes 1', 8.5, KIRMIZI)
    s += bitki(196, 96, YESIL, False, 0.5) + yazi(196, 66, 'dik 1', 8.5, YESIL)
    return s, 'sürdürülebilir'


def surpass():
    s = eksen(30, 92, 214, 14)
    s += cizgi(36, 54, 206, 54, OK_GRI, 2.5)
    s += yol('M36 86 Q100 80 130 54 Q160 30 206 22', cizgi_=YESIL, k=3)
    s += daire(130, 54, 6, 'none', KIRMIZI, 2.5)
    s += yazi(200, 70, 'eski rekor', 8.5, OK_GRI, hiza='end')
    s += yazi(184, 16, 'geçti', 9, YESIL, kalin=True)
    return s, 'geçmek, aşmak, üstün gelmek'


RESIMLER_31J = [
    ('in-the-vicinity-of_prep', in_the_vicinity_of), ('immense_adj', immense), ('hence_conj', hence), ('govern_v', govern), ('forecast_v', forecast),
    ('dominant_adj', dominant), ('crucial_adj', crucial), ('consecutive_adj', consecutive), ('compose_v', compose), ('comparatively_adv', comparatively),
    ('be-exposed-to_prep', be_exposed_to), ('adjust_v', adjust), ('wipe-out_phr', wipe_out), ('whereby_conj', whereby), ('vital_adj', vital),
    ('validate_v', validate), ('vague_adj', vague), ('utilise_v', utilise), ('unprecedented_adj', unprecedented), ('unique_adj', unique),
    ('uniform_adj', uniform), ('undergo_v', undergo), ('ultimately_adv', ultimately), ('ultimate_adj', ultimate), ('turn-into_phr', turn_into),
    ('tremendous_adj', tremendous), ('thrive_v', thrive), ('take-into-account_phr', take_into_account), ('sustainable_adj', sustainable), ('surpass_v', surpass),
]


# ---------------------------------------------------------------- 31 Ara 10:08

def substitute():
    s = yol('M150 66 Q150 92 180 92 Q210 92 210 66 Z', '#fff', OK_GRI, 2.5)
    s += dik(26, 30, 26, 26, '#fff', OK_GRI, 2, 3) + yazi(39, 70, 'şeker', 9, OK_GRI)
    s += cizgi(20, 24, 58, 62, KIRMIZI, 3) + cizgi(58, 24, 20, 62, KIRMIZI, 3)
    s += dik(84, 30, 30, 34, ACIK_SARI, SARI, 2, 4) + dik(80, 24, 38, 8, SARI, rx=2)
    s += yazi(99, 78, 'bal', 9, SARI, kalin=True)
    s += ok(122, 50, 154, 62, SARI, 2.5)
    return s, 'yerine koymak, ikame etmek'


def subsequently():
    s = yazi(36, 22, '1', 12, MAVI, kalin=True) + yazi(186, 22, '2', 12, MAVI, kalin=True)
    s += _beher(16, 36, 40, 50, 30, '#e0f2fe', '#0369a1')
    for x in (26, 38):
        s += dik(x, 62, 9, 9, '#fff', '#0369a1', 1.5, 2)
    s += yazi(36, 100, 'dondur', 8.5, '#0369a1')
    s += ok(76, 60, 140, 60, OK_GRI, 2.5) + yazi(108, 50, 'sonra', 9, OK_GRI)
    s += daire(180, 54, 18, '#fff', OK_GRI, 3) + cizgi(193, 67, 212, 86, OK_GRI, 5)
    s += daire(180, 54, 4, ACIK_MAVI, MAVI, 1.5)
    s += yazi(186, 100, 'incele', 8.5, OK_GRI)
    return s, 'daha sonra, ardından'


def _belge(x, y, w=30, h=40, renk=OK_GRI):
    s = dik(x, y, w, h, '#fff', renk, 2, 3)
    for i in range(3):
        s += cizgi(x + 6, y + 10 + i * 8, x + w - 6, y + 10 + i * 8, ACIK_GRI, 2)
    return s


def subsequent():
    s = _belge(20, 30, 40, 52, MAVI) + yazi(40, 96, 'ilk', 9, MAVI, kalin=True)
    s += ok(70, 56, 96, 56, OK_GRI, 2.5)
    for i, x in enumerate((108, 150, 192)):
        s += _belge(x, 36, 30, 40) + _isaret(x + 26, 74, True, 7)
    s += yazi(165, 96, 'sonrakiler', 9, YESIL, kalin=True)
    return s, 'sonraki, ardından gelen'


def stand_for():
    s = dik(14, 34, 70, 42, ACIK_SARI, SARI, 2.5, 6) + yazi(49, 64, 'DNA', 20, GRI, kalin=True)
    s += ok(92, 55, 120, 55, OK_GRI, 2.5)
    for i, (h, w) in enumerate((('D', 'eoksiribo'), ('N', 'ükleik'), ('A', 'sit'))):
        y = 34 + i * 22
        s += yazi(134, y, h, 13, KIRMIZI, kalin=True) + yazi(143, y, w, 11, GRI, hiza='start')
    return s, '-in kısaltması olmak, temsil etmek'


def sophisticated():
    s = _disli(50, 56, 16, ACIK_GRI, OK_GRI) + yazi(50, 96, 'basit', 9, OK_GRI)
    s += cizgi(100, 14, 100, 96, ACIK_GRI, 1.5)
    s += dik(140, 30, 56, 50, '#1e293b', GRI, 2, 4)
    for i in range(5):
        y = 36 + i * 10
        s += cizgi(130, y, 140, y, OK_GRI, 2) + cizgi(196, y, 206, y, OK_GRI, 2)
    s += _disli(156, 46, 7, ACIK_SARI, SARI, 6) + _disli(178, 60, 9, ACIK_MAVI, MAVI, 7) + _disli(158, 68, 5, ACIK_YESIL, YESIL, 6)
    s += yol('M150 36 H188 V48 M186 72 H170', cizgi_=ACIK_YESIL, k=1.5)
    s += yazi(168, 96, 'gelişmiş', 9, MAVI, kalin=True)
    return s, 'gelişmiş, karmaşık, ileri düzey'


def set_up():
    s = cizgi(10, 92, 230, 92, KAHVE, 2)
    s += cizgi(20, 88, 56, 80, KAHVE, 3) + cizgi(30, 90, 64, 90, KAHVE, 3) + cizgi(24, 84, 46, 70, KAHVE, 3)
    s += dik(58, 66, 26, 12, ACIK_GRI, OK_GRI, 2, 3)
    s += ok(98, 60, 136, 60, OK_GRI, 2.5)
    s += cizgi(180, 58, 160, 92, KAHVE, 3) + cizgi(180, 58, 200, 92, KAHVE, 3) + cizgi(180, 58, 180, 92, KAHVE, 3)
    s += f'<g transform="rotate(-25 182 50)">' + dik(158, 42, 52, 14, ACIK_GRI, OK_GRI, 2, 3) + dik(208, 40, 8, 18, ACIK_MAVI, MAVI, 2, 2) + '</g>'
    s += _yildiz(220, 18, 6, ACIK_SARI, SARI)
    return s, 'kurmak'


def seldom():
    s = ''
    for i in range(10):
        x, y = 16 + (i % 5) * 44, 14 + (i // 5) * 44
        kar = i == 7
        s += dik(x, y, 38, 38, '#e0f2fe' if kar else '#fff', '#0369a1' if kar else ACIK_GRI, 2, 4)
        if kar:
            for a in range(3):
                t = a * math.pi / 3
                s += cizgi(x + 19 - 11 * math.cos(t), y + 19 - 11 * math.sin(t), x + 19 + 11 * math.cos(t), y + 19 + 11 * math.sin(t), '#0369a1', 2.5)
        else:
            s += _gunes(x + 19, y + 19, 6)
    return s, 'nadiren, seyrek olarak'


def scope():
    s = _harita(14, 22, 210, 66)
    s += dik(30, 24, 80, 64, 'none', MAVI, 2.5, 6, ' stroke-dasharray="6 4"')
    for x, y in ((46, 44), (64, 62), (84, 40), (94, 70), (54, 76)):
        s += daire(x, y, 5, MAVI)
    for x, y in ((140, 44), (170, 66), (196, 48), (150, 74)):
        s += daire(x, y, 5, ACIK_GRI, OK_GRI, 1.5)
    s += yazi(70, 18, 'çalışma alanı', 9, MAVI, kalin=True)
    return s, 'kapsam, alan'


def relevant():
    s = dik(12, 34, 54, 44, ACIK_YESIL, YESIL, 2.5, 6) + bitki(39, 72, YESIL, False, 0.8)
    s += yazi(39, 26, 'konu', 9, YESIL, kalin=True)
    s += dik(150, 6, 46, 26, '#fff', YESIL, 2, 4) + bitki(173, 30, YESIL, False, 0.5) + _isaret(212, 19, True, 8)
    s += cizgi(66, 46, 150, 20, YESIL, 2.5)
    s += dik(150, 38, 46, 26, '#fff', ACIK_GRI, 2, 4) + daire(166, 57, 4, OK_GRI) + daire(182, 57, 4, OK_GRI) + dik(160, 44, 28, 10, ACIK_GRI, OK_GRI, 1.5, 3) + _isaret(212, 51, False, 8)
    s += dik(150, 70, 46, 26, '#fff', ACIK_GRI, 2, 4) + _balik(173, 83, ACIK_GRI, OK_GRI, 0.6) + _isaret(212, 83, False, 8)
    return s, 'ilgili, konuyla bağlantılı'


def recession():
    s = yol('M10 96 L10 40 Q60 30 120 46 L230 70 L230 96 Z', ACIK_GRI, OK_GRI, 2)
    s += yol('M10 40 Q60 30 120 46 L160 56 Q150 66 120 62 Q70 56 10 60 Z', '#e0f2fe', '#0369a1', 2)
    s += yol('M120 46 L200 64 Q190 76 160 72', cizgi_='#0369a1', k=2, ek=' stroke-dasharray="4 3"')
    s += ok(196, 84, 146, 74, '#0369a1', 2.5)
    s += yazi(196, 54, 'eskiden', 8.5, '#0369a1')
    return s, 'durgunluk; geri çekilme (buzul)'


def ratio():
    s = _cop_adam(30, 90, MAVI) + _cop_adam(64, 90, MAVI)
    s += yazi(120, 64, ':', 30, GRI, kalin=True)
    s += _cop_adam(176, 90, KIRMIZI)
    s += yazi(47, 30, '2', 14, MAVI, kalin=True) + yazi(176, 30, '1', 14, KIRMIZI, kalin=True)
    return s, 'oran'


def quantify():
    s = _bulut(50, 44, 1.2, '#94a3b8', OK_GRI) + _bulut(66, 62, 0.8, ACIK_GRI, OK_GRI)
    s += yazi(56, 96, 'kirlilik', 9, OK_GRI)
    s += ok(102, 54, 136, 54, OK_GRI, 2.5)
    s += dik(146, 30, 78, 48, '#1e293b', GRI, 2, 6)
    s += yazi(185, 64, '42', 24, ACIK_YESIL, kalin=True)
    s += yazi(185, 96, 'sayıyla', 9, YESIL, kalin=True)
    return s, 'nicelleştirmek, sayıyla ifade etmek'


def put_forward():
    s = _cop_adam(46, 94, MAVI) + cizgi(46, 66, 62, 44, MAVI, 2.5)
    s += dik(56, 14, 62, 36, ACIK_SARI, SARI, 2.5, 4) + yazi(87, 37, 'kuram', 10, GRI, kalin=True)
    for x in (156, 184, 212):
        s += _cop_adam(x, 94, OK_GRI, 0.75)
    s += yazi(184, 40, '?', 14, OK_GRI, kalin=True)
    return s, 'ileri sürmek, önermek'


def provoke():
    s = f'<ellipse cx="40" cy="48" rx="13" ry="10" fill="#fed7aa" stroke="{KAHVE}" stroke-width="2"/>'
    s += f'<ellipse cx="40" cy="68" rx="13" ry="10" fill="#fed7aa" stroke="{KAHVE}" stroke-width="2"/>'
    s += yazi(40, 96, 'fıstık', 9, KAHVE)
    s += ok(68, 58, 118, 58, OK_GRI, 2.5)
    s += _yuz(168, 58, 28, '#ffedd5', KAHVE)
    for x, y in ((152, 66), (160, 74), (178, 70), (186, 64), (170, 80), (148, 58)):
        s += daire(x, y, 3, KIRMIZI)
    s += yol('M160 78 Q168 72 176 78', cizgi_=GRI, k=2)
    return s, 'kışkırtmak, yol açmak'


def procedure():
    s = ''
    for i, x in enumerate((14, 90, 166)):
        s += dik(x, 26, 60, 58, '#fff', MAVI, 2, 6) + daire(x + 10, 26, 9, MAVI) + yazi(x + 10, 30, str(i + 1), 10, '#fff', kalin=True)
    s += _beher(30, 40, 28, 36, 20)
    s += yol('M120 72 Q108 60 116 46 Q118 56 124 52 Q122 40 130 34 Q132 48 138 52 Q144 62 132 72 Z', ACIK_SARI, SARI, 2)
    s += _termometre(196, 76, 0.6)
    s += ok(76, 55, 88, 55, OK_GRI, 2) + ok(152, 55, 164, 55, OK_GRI, 2)
    return s, 'prosedür, işlem, yöntem'


def primitive():
    s = ok(14, 80, 228, 80, OK_GRI, 2)
    s += mikrop(36, 54, 14)
    s += yazi(36, 98, 'ilk canlılar', 9, KIRMIZI, kalin=True)
    s += _balik(102, 60, '#e2e8f0', '#94a3b8', 0.9) + _kus(150, 60, '#94a3b8') + _cop_adam(200, 76, '#94a3b8', 0.8)
    return s, 'ilkel'


def primarily():
    s = dik(22, 42, 34, 44, ACIK_GRI, OK_GRI, 2, 5) + dik(18, 34, 42, 10, KIRMIZI, rx=3)
    s += yol('M30 58 H48 M39 50 V66', cizgi_=KIRMIZI, k=3)
    s += ok(66, 52, 136, 42, KIRMIZI, 4.5)
    s += yol('M170 70 C150 56 146 32 162 30 C170 30 172 36 172 40 C172 36 176 30 184 30 C200 32 194 56 172 70 Z', ACIK_KIRMIZI, KIRMIZI, 2.5)
    s += _isaret(204, 30, True, 8)
    s += yol('M66 74 L136 86', cizgi_=ACIK_GRI, k=1.5, ek=' stroke-dasharray="3 3"')
    s += daire(150, 88, 7, '#f1f5f9', ACIK_GRI, 1.5)
    s += yazi(196, 92, 'az', 9, OK_GRI)
    return s, 'başlıca, öncelikle'


def prevalent():
    s = cizgi(10, 96, 230, 96, KAHVE, 2)
    renk = (KIRMIZI, KIRMIZI, GRI, KIRMIZI, KIRMIZI, KIRMIZI, GRI, KIRMIZI, KIRMIZI, GRI)
    for i, r in enumerate(renk):
        x = 22 + i * 20
        s += _cop_adam(x, 94, r, 0.8)
        if r == KIRMIZI:
            s += daire(x, 62, 3.2, ACIK_KIRMIZI, KIRMIZI, 1.2)
    s += yazi(120, 18, '10 kişiden 7\'sinde var', 10.5, KIRMIZI, kalin=True)
    return s, 'yaygın (çoğunda görülen)'



def presume():
    s = daire(60, 66, 26, '#fed7aa', KAHVE, 2.5)
    s += yol('M60 66 m0 -4 a4 4 0 1 1 -4 4 a9 9 0 1 1 9 9 a15 15 0 1 1 -15 -15 a21 21 0 0 1 21 -20', cizgi_=KAHVE, k=2)
    s += cizgi(10, 98, 110, 98, KAHVE, 2)
    s += _cop_adam(180, 96, GRI, 0.9)
    s += yol('M120 10 H230 V44 H190 L182 54 L178 44 H120 Z', '#fff', OK_GRI, 2)
    s += yazi(175, 32, '≈ 2 milyon yıl', 10, GRI, kalin=True)
    return s, 'varsaymak, tahmin etmek'


def presumably():
    s = cizgi(10, 92, 230, 92, KAHVE, 2)
    s += _ev(188, 92, 1.4)
    for i, x in enumerate(range(20, 160, 22)):
        y = 86 if i % 2 else 80
        s += f'<ellipse cx="{x}" cy="{y}" rx="6" ry="3.5" fill="{OK_GRI}"/>'
    s += yazi(188, 18, 'içeride biri var?', 9, OK_GRI)
    return s, 'muhtemelen, tahminen'


def predominantly():
    s = _pasta(70, 56, 40, 0.8, MAVI, ACIK_MAVI)
    s += dik(140, 30, 14, 14, ACIK_MAVI, MAVI, 2, 2) + yazi(160, 42, 'şehir %80', 10, MAVI, hiza='start', kalin=True)
    s += dik(140, 66, 14, 14, '#e2e8f0', '#94a3b8', 2, 2) + yazi(160, 78, 'köy %20', 10, OK_GRI, hiza='start')
    return s, 'ağırlıklı olarak, çoğunlukla'


def predominant():
    s = cizgi(10, 94, 230, 94, KAHVE, 2)
    for i, x in enumerate(range(22, 230, 26)):
        if i == 5:
            s += dik(x - 3, 70, 6, 24, KAHVE) + daire(x, 60, 13, ACIK_YESIL, YESIL, 2)
            continue
        h = 46 + (i % 3) * 8
        s += dik(x - 3, 82, 6, 12, KAHVE) + yol(f'M{x - 13} 82 L{x} {82 - h} L{x + 13} 82 Z', KOYU_YESIL, KOYU_YESIL, 1.5)
    return s, 'baskın, ağır basan'


def potentially():
    s = dik(34, 26, 34, 66, ACIK_KIRMIZI, KIRMIZI, 2.5, 12) + dik(44, 14, 14, 12, OK_GRI, rx=2)
    s += yazi(51, 64, 'gaz', 10, KIRMIZI, kalin=True)
    s += cizgi(96, 92, 112, 70, KAHVE, 3) + yol('M112 70 Q104 60 112 50 Q122 60 112 70 Z', ACIK_SARI, SARI, 2)
    s += ok(126, 56, 150, 56, OK_GRI, 2)
    s += _yildiz(190, 54, 30, 'none', KIRMIZI).replace('stroke-width="2"', 'stroke-width="2" stroke-dasharray="4 3"')
    s += yazi(190, 60, '?', 18, KIRMIZI, kalin=True)
    return s, 'potansiyel olarak, olası biçimde'


def plausible():
    s = cizgi(10, 94, 230, 94, KAHVE, 2)
    s += yol('M100 94 L92 86 L104 80 L110 88 Z', ACIK_MAVI, MAVI, 2) + yol('M118 94 L114 84 L126 82 L128 92 Z', ACIK_MAVI, MAVI, 2)
    s += f'<ellipse cx="44" cy="80" rx="18" ry="11" fill="#fed7aa" stroke="{KAHVE}" stroke-width="2"/>'
    s += daire(62, 66, 9, '#fed7aa', KAHVE, 2) + yol('M56 60 L58 52 L62 58 M64 58 L68 52 L68 60', '#fed7aa', KAHVE, 2)
    s += yol('M26 78 Q14 70 18 58', cizgi_=KAHVE, k=2.5)
    s += _isaret(44, 46, True, 9)
    s += yol('M176 92 V54 Q176 34 194 34 Q212 34 212 54 V92 L206 86 L200 92 L194 86 L188 92 L182 86 Z', '#f8fafc', ACIK_GRI, 2)
    s += daire(188, 54, 2.5, ACIK_GRI) + daire(200, 54, 2.5, ACIK_GRI)
    s += _isaret(222, 30, False, 9)
    return s, 'akla yatkın, makul'


def permit():
    s = cizgi(10, 94, 230, 94, OK_GRI, 2)
    s += dik(50, 50, 10, 44, OK_GRI, rx=2)
    s += cizgi(56, 54, 96, 12, KIRMIZI, 6) + cizgi(68, 41, 76, 32, '#fff', 6)
    s += dik(24, 30, 18, 30, GRI, rx=4) + daire(33, 45, 6, '#22c55e')
    s += _araba(150, 88, YESIL, ACIK_YESIL)
    s += ok(186, 76, 222, 76, YESIL, 2.5)
    s += _isaret(150, 38, True, 10)
    return s, 'izin vermek'


def parameter():
    s = dik(14, 20, 92, 70, '#fff', OK_GRI, 2, 6)
    for i, (h, a) in enumerate((('a', -0.8), ('b', 0.3), ('c', 1.1))):
        x = 32 + i * 28
        s += daire(x, 50, 10, ACIK_SARI, SARI, 2) + cizgi(x, 50, x + 9 * math.sin(a), 50 - 9 * math.cos(a), GRI, 2.5)
        s += yazi(x, 80, h, 11, GRI, kalin=True)
    s += ok(112, 55, 136, 55, OK_GRI, 2.5)
    s += eksen(146, 90, 230, 16)
    s += yol('M150 80 Q176 20 196 44 Q212 62 226 30', cizgi_=MAVI, k=2.5)
    return s, 'parametre, değişken, sınır'


def outcome():
    s = cizgi(10, 92, 230, 92, KAHVE, 2)
    s += f'<ellipse cx="30" cy="86" rx="7" ry="5" fill="#fed7aa" stroke="{KAHVE}" stroke-width="2"/>'
    s += ok(46, 74, 70, 74, OK_GRI, 2) + bitki(94, 92, YESIL, False, 0.6)
    s += ok(118, 74, 142, 74, OK_GRI, 2)
    s += dik(150, 10, 76, 82, 'none', YESIL, 2.5, 8)
    s += dik(185, 60, 6, 32, KAHVE) + daire(188, 46, 22, ACIK_YESIL, YESIL, 2)
    for x, y in ((178, 40), (196, 50), (186, 58), (198, 36)):
        s += _elma(x, y, 4.5)
    return s, 'sonuç, netice'


def optimal():
    s = eksen(30, 92, 220, 12)
    s += yol('M36 88 Q90 86 116 30 Q130 14 144 30 Q168 70 212 88', cizgi_=MAVI, k=3)
    s += cizgi(130, 22, 130, 92, SARI, 1.5, ' stroke-dasharray="3 3"')
    s += _yildiz(130, 20, 8, ACIK_SARI, SARI)
    s += yazi(126, 88, '37 °C', 9.5, SARI, kalin=True, hiza='end')
    return s, 'en uygun, en iyi'


def on_the_contrary():
    s = mikrop(46, 40, 12) + ok(46, 58, 46, 88, OK_GRI, 2.5) + mikrop(46, 92, 6)
    s += cizgi(24, 52, 68, 96, KIRMIZI, 3) + cizgi(68, 52, 24, 96, KIRMIZI, 3)
    s += yazi(46, 16, 'beklenen', 9, OK_GRI)
    s += cizgi(110, 14, 110, 100, ACIK_GRI, 1.5)
    s += mikrop(160, 84, 8) + ok(176, 76, 194, 50, KIRMIZI, 3) + mikrop(206, 34, 18)
    s += yazi(160, 30, 'olan', 9, KIRMIZI, kalin=True)
    return s, 'tam tersine, aksine'


def objective():
    s = cizgi(10, 94, 230, 94, KAHVE, 2)
    s += _cop_adam(30, 94, MAVI)
    s += yol('M44 70 Q120 10 180 52', cizgi_=MAVI, k=2, ek=' stroke-dasharray="5 4"')
    s += _hedef(196, 58, 24)
    s += cizgi(196, 58, 196, 94, OK_GRI, 2)
    return s, 'amaç, hedef'


RESIMLER_31K = [
    ('substitute_v', substitute), ('subsequently_adv', subsequently), ('subsequent_adj', subsequent), ('stand-for_phr', stand_for), ('sophisticated_adj', sophisticated),
    ('set-up_phr', set_up), ('seldom_adv', seldom), ('scope_n', scope), ('relevant_adj', relevant), ('recession_n', recession),
    ('ratio_n', ratio), ('quantify_v', quantify), ('put-forward_phr', put_forward), ('provoke_v', provoke), ('procedure_n', procedure),
    ('primitive_adj', primitive), ('primarily_adv', primarily), ('prevalent_adj', prevalent), ('presume_v', presume), ('presumably_adv', presumably),
    ('predominantly_adv', predominantly), ('predominant_adj', predominant), ('potentially_adv', potentially), ('plausible_adj', plausible), ('permit_v', permit),
    ('parameter_n', parameter), ('outcome_n', outcome), ('optimal_adj', optimal), ('on-the-contrary_conj', on_the_contrary), ('objective_n', objective),
]


# ---------------------------------------------------------------- 31 Ara 11:08

def novel():
    s = ''
    for x in (26, 62, 98):
        s += yol(f'M{x} 74 Q{x - 14} 56 {x} 36 Q{x + 14} 56 {x} 74 Z', '#e2e8f0', '#94a3b8', 2) + cizgi(x, 74, x, 86, '#94a3b8', 2)
    s += yazi(62, 100, 'bilinenler', 9, OK_GRI)
    s += cizgi(124, 14, 124, 96, ACIK_GRI, 1.5)
    s += _yildiz(178, 54, 26, '#e9d5ff', '#7e22ce') + daire(178, 56, 6, ACIK_SARI, SARI, 1.5)
    s += cizgi(178, 80, 178, 92, YESIL, 2.5)
    s += dik(198, 14, 36, 16, ACIK_SARI, SARI, 2, 8) + yazi(216, 26, 'yeni', 9, SARI, kalin=True)
    return s, 'yeni, özgün, alışılmamış'


def nonetheless():
    s = _yagmur(52, 34, 1.1)
    s += cizgi(10, 92, 230, 92, YESIL, 3)
    s += ok(92, 50, 128, 50, OK_GRI, 2.5) + yazi(110, 40, 'yine de', 9, OK_GRI, kalin=True)
    s += f'<g transform="rotate(10 170 92)">' + _cop_adam(170, 92, MAVI) + '</g>'
    s += daire(196, 84, 7, '#fff', GRI, 2) + _isaret(214, 30, True, 10)
    for x in (150, 186, 214):
        s += cizgi(x, 54, x - 3, 62, MAVI, 2)
    return s, 'yine de, buna karşın'


def necessitate():
    s = cizgi(10, 92, 100, 92, KAHVE, 2) + bitki(50, 92, '#a16207', True, 1.2)
    s += yazi(26, 30, '!', 22, KIRMIZI, kalin=True)
    s += ok(104, 58, 140, 58, OK_GRI, 2.5)
    s += daire(184, 54, 30, '#e0f2fe', '#0369a1', 2.5) + damla(184, 56, 12)
    s += yazi(184, 100, 'gerekli', 9, '#0369a1', kalin=True)
    return s, 'zorunlu kılmak, gerektirmek'


def marginal():
    s = eksen(30, 94, 220, 14)
    s += dik(64, 34, 40, 60, ACIK_MAVI, MAVI, 2) + dik(140, 31, 40, 63, ACIK_MAVI, MAVI, 2)
    s += cizgi(56, 34, 196, 34, KIRMIZI, 1.5, ' stroke-dasharray="3 3"')
    s += yol('M200 31 H206 V34 H200', cizgi_=KIRMIZI, k=2)
    s += yazi(204, 24, 'çok az', 9, KIRMIZI, kalin=True)
    return s, 'çok küçük, marjinal, sınırda'


def malignant():
    s = daire(56, 54, 26, '#fce7f3', '#be185d', 2) + daire(56, 54, 14, '#fbcfe8', '#be185d', 2.5)
    s += yazi(56, 98, 'iyi huylu', 9, OK_GRI) + _isaret(82, 26, True, 8)
    s += cizgi(120, 14, 120, 96, ACIK_GRI, 1.5)
    s += yol('M170 34 Q186 26 192 40 Q210 42 202 58 Q212 74 192 72 Q186 88 170 76 Q152 84 152 66 Q138 54 154 46 Q152 30 170 34 Z', ACIK_KIRMIZI, KIRMIZI, 2.5)
    for x1, y1, x2, y2 in ((204, 46, 226, 36), (204, 70, 226, 82), (150, 76, 136, 90), (156, 40, 140, 26)):
        s += ok(x1, y1, x2, y2, KIRMIZI, 2)
    s += yazi(178, 100, 'kötü huylu', 9, KIRMIZI, kalin=True)
    return s, 'kötü huylu (tümör)'


def make_up():
    renk = ((ACIK_MAVI, MAVI), (ACIK_YESIL, YESIL), (ACIK_SARI, SARI), (ACIK_KIRMIZI, KIRMIZI))
    s = ''
    for i, (a, k) in enumerate(renk):
        s += dik(14 + i * 22, 44 + (i % 2) * 18, 18, 18, a, k, 2, 2)
    s += ok(108, 58, 140, 58, OK_GRI, 2.5)
    for i, (a, k) in enumerate(renk):
        s += dik(156 + (i % 2) * 28, 30 + (i // 2) * 28, 28, 28, a, k, 2)
    s += dik(156, 30, 56, 56, 'none', GRI, 3)
    s += yazi(184, 100, 'bütün', 9, GRI, kalin=True)
    return s, 'oluşturmak, meydana getirmek'


def lead_to():
    s = cizgi(10, 92, 230, 92, OK_GRI, 2)
    s += yol('M14 50 Q20 40 30 44', cizgi_=MAVI, k=2) + ok(18, 52, 34, 56, MAVI, 2.5)
    for i in range(4):
        x = 40 + i * 30
        s += f'<g transform="rotate(55 {x + 10} 92)">' + dik(x, 52, 10, 40, ACIK_SARI, SARI, 2, 2) + '</g>'
    s += f'<g transform="rotate(90 170 92)">' + dik(160, 52, 10, 40, ACIK_KIRMIZI, KIRMIZI, 2, 2) + '</g>'
    s += yol('M60 30 Q130 6 186 70', cizgi_=KIRMIZI, k=2, ek=' stroke-dasharray="5 4"') + ok(182, 62, 188, 76, KIRMIZI, 2)
    s += yazi(214, 70, '!', 20, KIRMIZI, kalin=True)
    return s, '-e yol açmak'


def lay_out():
    s = ''
    import random
    r = random.Random(7)
    renk = ((ACIK_MAVI, MAVI), (ACIK_YESIL, YESIL), (ACIK_SARI, SARI), (ACIK_KIRMIZI, KIRMIZI))
    for i in range(8):
        a, k = renk[i % 4]
        x, y = 18 + r.randint(0, 60), 30 + r.randint(0, 46)
        s += f'<g transform="rotate({r.randint(-40, 40)} {x + 8} {y + 8})">' + dik(x, y, 16, 16, a, k, 2, 2) + '</g>'
    s += ok(104, 58, 136, 58, OK_GRI, 2.5)
    s += dik(146, 22, 86, 66, '#fff', OK_GRI, 2, 4)
    for i in range(8):
        a, k = renk[i % 4]
        s += dik(154 + (i % 4) * 19, 34 + (i // 4) * 26, 14, 14, a, k, 2, 2)
    return s, 'düzenlemek, yerleştirmek'


def keep_up_with():
    s = cizgi(10, 94, 230, 94, KAHVE, 2)
    s += f'<g transform="rotate(14 170 94)">' + _cop_adam(170, 94, KIRMIZI) + '</g>'
    s += f'<g transform="rotate(14 120 94)">' + _cop_adam(120, 94, MAVI) + '</g>'
    for y in (52, 62, 72):
        s += cizgi(76, y, 98, y, ACIK_GRI, 2) + cizgi(138, y, 152, y, ACIK_GRI, 2)
    s += yol('M126 30 Q148 18 168 30', cizgi_=YESIL, k=2) + yazi(147, 16, 'yan yana', 9, YESIL, kalin=True)
    return s, 'ayak uydurmak, yetişmek'


def intrinsic():
    s = dik(22, 40, 60, 44, '#d6d3d1', '#78716c', 2.5, 3)
    s += yazi(52, 98, 'dışı sade', 9, OK_GRI)
    s += ok(92, 62, 124, 62, OK_GRI, 2.5)
    s += dik(140, 50, 60, 34, '#d6d3d1', '#78716c', 2.5, 3)
    s += yol('M140 50 L156 30 H216 L200 50', '#e7e5e4', '#78716c', 2)
    s += yol('M152 64 H188 L182 76 H158 Z', ACIK_SARI, SARI, 2)
    for a in range(5):
        t = -math.pi + a * math.pi / 4
        if a in (1, 2, 3):
            s += cizgi(170 + 26 * math.cos(t), 66 + 26 * math.sin(t) * 0.6, 170 + 32 * math.cos(t), 66 + 32 * math.sin(t) * 0.6, SARI, 2)
    s += yazi(170, 98, 'içi değerli', 9, SARI, kalin=True)
    return s, 'içsel, özünde olan'


def insufficient():
    s = _beher(80, 20, 80, 72, 18)
    s += cizgi(74, 34, 166, 34, YESIL, 2, ' stroke-dasharray="5 4"') + yazi(196, 38, 'gereken', 9, YESIL, kalin=True)
    s += yazi(196, 84, 'olan', 9, MAVI, kalin=True) + cizgi(166, 78, 176, 78, MAVI, 1.5)
    s += _isaret(40, 56, False, 12)
    return s, 'yetersiz'


def innovative():
    s = _cop_adam(40, 94, MAVI) + _ampul(40, 22, True)
    s += ok(68, 60, 100, 60, OK_GRI, 2.5)
    s += _disli(130, 60, 12, ACIK_GRI, OK_GRI)
    s += ok(156, 60, 176, 60, OK_GRI, 2.5)
    s += yol('M204 26 Q216 44 214 74 H194 Q192 44 204 26 Z', '#e0f2fe', '#0369a1', 2) + daire(204, 50, 4, '#fff', '#0369a1', 1.5)
    s += yol('M194 74 L186 86 L196 80 Z M214 74 L222 86 L212 80 Z', ACIK_KIRMIZI, KIRMIZI, 1.5)
    s += yol('M200 76 L204 94 L208 76 Z', ACIK_SARI, SARI, 1.5)
    return s, 'yenilikçi'


def initiate():
    s = dik(18, 50, 54, 30, ACIK_GRI, OK_GRI, 2, 6) + daire(45, 56, 14, ACIK_YESIL, YESIL, 2.5) + yol('M41 49 L52 56 L41 63 Z', YESIL)
    s += ok(45, 10, 45, 38, OK_GRI, 3) + yazi(64, 20, 'bas', 9, OK_GRI)
    s += ok(84, 56, 124, 56, OK_GRI, 2.5) + yazi(104, 46, 'başla', 9, YESIL, kalin=True)
    s += _disli(170, 56, 18, ACIK_YESIL, YESIL)
    s += yol('M146 30 A34 34 0 0 1 196 30', cizgi_=YESIL, k=2) + ok(190, 26, 198, 34, YESIL, 2)
    s += yol('M194 84 A34 34 0 0 1 144 84', cizgi_=YESIL, k=2) + ok(150, 88, 142, 80, YESIL, 2)
    return s, 'başlatmak'


def inherent():
    s = ''
    for x in (60, 176):
        s += yol(f'M{x - 24} 30 V58 Q{x - 24} 82 {x} 82 Q{x + 24} 82 {x + 24} 58 V30 H{x + 10} V58 Q{x + 10} 68 {x} 68 Q{x - 10} 68 {x - 10} 58 V30 Z', ACIK_KIRMIZI, KIRMIZI, 2)
        s += dik(x - 24, 22, 14, 10, ACIK_GRI, OK_GRI, 2) + dik(x + 10, 22, 14, 10, ACIK_GRI, OK_GRI, 2)
        for dx, aci in ((-20, -15), (-14, 10), (14, -10), (20, 15)):
            s += f'<g transform="rotate({aci} {x + dx} 22)">' + dik(x + dx - 1.5, 6, 3, 16, '#94a3b8', OK_GRI, 1) + '</g>'
    s += cizgi(118, 14, 118, 96, ACIK_GRI, 1.5)
    s += yazi(60, 98, 'burada', 9, OK_GRI) + yazi(176, 98, 'orada', 9, OK_GRI)
    s += yazi(118, 60, '=', 18, GRI, kalin=True)
    return s, 'doğasında olan, yapısal, içkin'


def inevitably():
    s = yol('M10 30 L200 92 H10 Z', ACIK_GRI, OK_GRI, 2) + cizgi(10, 92, 230, 92, OK_GRI, 2)
    s += daire(26, 22, 9, ACIK_KIRMIZI, KIRMIZI, 2)
    s += yol('M36 30 Q120 50 206 84', cizgi_=KIRMIZI, k=2, ek=' stroke-dasharray="5 4"')
    s += daire(214, 83, 9, ACIK_KIRMIZI, KIRMIZI, 2)
    s += yazi(120, 30, 'mutlaka aşağı', 9, KIRMIZI, kalin=True)
    return s, 'kaçınılmaz olarak'


def indispensable():
    s = _araba(56, 70) + _isaret(56, 26, True, 10)
    s += daire(40, 70, 10, 'none', YESIL, 2.5) + daire(74, 70, 10, 'none', YESIL, 2.5)
    s += cizgi(120, 14, 120, 96, ACIK_GRI, 1.5)
    s += f'<g transform="rotate(-10 180 78)">' + yol('M150 78 V66 L162 64 L172 52 H192 L202 64 H210 V78 Z', ACIK_MAVI, MAVI, 2) + daire(164, 78, 7, GRI) + '</g>'
    s += daire(198, 90, 7, 'none', KIRMIZI, 2, ' stroke-dasharray="3 3"') + _isaret(180, 26, False, 10)
    s += yazi(56, 100, 'tekerleksiz olmaz', 9, YESIL, kalin=True)
    return s, 'vazgeçilmez'


def indeed():
    s = yol('M14 14 H96 V54 H44 L32 66 V54 H14 Z', '#fff', OK_GRI, 2) + _gunes(42, 34, 9) + yazi(76, 39, 'sıcak', 10, KIRMIZI, kalin=True)
    s += _cop_adam(30, 96, OK_GRI, 0.6)
    s += ok(108, 52, 140, 52, OK_GRI, 2.5)
    s += _termometre(176, 92, 0.95)
    s += yazi(208, 50, '42°', 13, KIRMIZI, kalin=True) + _isaret(208, 76, True, 10)
    return s, 'gerçekten, hatta'


def incorporate():
    s = daire(54, 56, 30, ACIK_MAVI, MAVI, 2.5) + _kup(102, 66, 16, ACIK_SARI, SARI)
    s += ok(120, 56, 148, 56, OK_GRI, 2.5)
    s += daire(190, 56, 30, ACIK_MAVI, MAVI, 2.5) + _kup(190, 64, 16, ACIK_SARI, SARI)
    s += yazi(190, 100, 'içine katıldı', 9, MAVI, kalin=True)
    return s, 'katmak, içermek, bünyesine almak'


def in_fact():
    s = dik(0, 40, 240, 62, '#e0f2fe') + cizgi(0, 40, 240, 40, '#0369a1', 2)
    s += yol('M100 40 L114 18 L124 26 L136 16 L148 40 Z', '#fff', '#0369a1', 2)
    s += yol('M100 40 L70 64 L82 92 L150 100 L190 76 L170 50 L148 40 Z', '#fff', '#0369a1', 2, ' stroke-dasharray="5 3"')
    s += yazi(40, 30, 'görünen', 9, OK_GRI) + yazi(196, 98, 'aslında', 9, '#0369a1', kalin=True)
    return s, 'aslında, gerçekte'


def in_accordance_with():
    s = dik(14, 20, 70, 72, '#e0f2fe', '#0369a1', 2, 3)
    s += yol('M30 76 V56 L49 42 L68 56 V76 Z', 'none', '#0369a1', 2) + dik(44, 62, 10, 14, 'none', '#0369a1', 1.5)
    s += yazi(49, 34, 'plan', 9, '#0369a1', kalin=True)
    s += yazi(118, 62, '=', 22, GRI, kalin=True)
    s += _ev(184, 90, 1.4) + _isaret(222, 30, True, 9)
    return s, '-e uygun olarak, uyarınca'


def implicit():
    s = _yuz(46, 54, 24, '#ffedd5', KAHVE)
    s += f'<ellipse cx="46" cy="66" rx="7" ry="9" fill="{GRI}"/>'
    s += cizgi(34, 54, 42, 54, GRI, 2.5) + cizgi(50, 54, 58, 54, GRI, 2.5)
    s += yazi(80, 28, 'z z', 12, OK_GRI, kalin=True)
    s += yol('M80 58 Q110 40 140 56', cizgi_=OK_GRI, k=2, ek=' stroke-dasharray="4 4"')
    s += _cop_adam(158, 96, MAVI, 0.8)
    for x, y, r in ((170, 50, 3), (178, 42, 4)):
        s += daire(x, y, r, '#fff', OK_GRI, 1.5)
    s += _bulut(204, 24, 0.9, '#fff', OK_GRI) + yazi(204, 28, 'yorgun', 8.5, MAVI, kalin=True)
    return s, 'örtük, üstü kapalı, dolaylı'


def implementation():
    s = dik(14, 26, 70, 56, '#e0f2fe', '#0369a1', 2, 3)
    s += yol('M22 64 Q49 36 76 64', cizgi_='#0369a1', k=2) + cizgi(22, 64, 76, 64, '#0369a1', 2)
    s += yazi(49, 96, 'plan', 9, '#0369a1')
    s += ok(92, 54, 122, 54, OK_GRI, 2.5)
    s += dik(130, 76, 104, 18, '#e0f2fe') + cizgi(130, 76, 234, 76, '#0369a1', 1.5)
    s += yol('M136 70 Q182 22 228 70', 'none', KAHVE, 4) + dik(132, 64, 100, 7, '#d6d3d1', '#78716c', 2)
    s += cizgi(160, 64, 160, 76, '#78716c', 3) + cizgi(204, 64, 204, 76, '#78716c', 3)
    s += f'<g transform="translate(0 0) scale(0.5)">' + _araba(360, 126) + '</g>'
    s += _isaret(222, 22, True, 9)
    return s, 'uygulama, hayata geçirme'


def implement():
    s = _belge(14, 26, 54, 62, MAVI)
    for i in range(3):
        s += _isaret(56, 42 + i * 16, True, 5)
    s += yazi(41, 100, 'plan', 9, MAVI)
    s += ok(78, 56, 106, 56, OK_GRI, 2.5)
    s += _cop_adam(132, 94, MAVI)
    s += cizgi(141, 66, 156, 52, KAHVE, 3) + dik(150, 44, 16, 9, ACIK_GRI, OK_GRI, 2, 2)
    for i in range(3):
        for j in range(4 - i % 2):
            s += dik(168 + j * 16 + (8 if i % 2 else 0), 78 - i * 12, 16, 12, ACIK_KIRMIZI, KIRMIZI, 1.5)
    return s, 'uygulamak, hayata geçirmek'


def impede():
    s = dik(0, 70, 240, 26, ACIK_GRI) + cizgi(0, 83, 240, 83, '#fff', 2, ' stroke-dasharray="10 8"')
    s += _araba(56, 84)
    s += yol('M120 92 Q112 70 128 62 Q140 50 158 60 Q172 66 166 92 Z', '#a8a29e', '#57534e', 2.5)
    s += _isaret(140, 30, False, 11)
    s += ok(94, 66, 108, 66, OK_GRI, 2)
    return s, 'engellemek, yavaşlatmak'


def homogeneous():
    s = _beher(26, 26, 64, 64, 54, '#e9d5ff', '#7e22ce')
    for i in range(12):
        s += daire(36 + (i % 4) * 14, 44 + (i // 4) * 14, 2.5, '#7e22ce')
    s += _isaret(98, 22, True, 9) + yazi(58, 100, 'her yeri aynı', 8.5, '#7e22ce', kalin=True)
    s += _beher(160, 46, 44, 44, 38, ACIK_GRI, OK_GRI)
    s += dik(162, 52, 40, 14, '#e2e8f0') + daire(172, 76, 4, '#94a3b8') + dik(184, 72, 8, 8, '#94a3b8', rx=1)
    return s, 'türdeş, homojen'


def heterogeneous():
    s = _beher(26, 50, 44, 40, 34, ACIK_GRI, OK_GRI)
    for i in range(6):
        s += daire(34 + (i % 3) * 12, 66 + (i // 3) * 10, 2, '#94a3b8')
    s += _beher(140, 22, 68, 68, 60, ACIK_SARI, SARI)
    s += dik(142, 32, 64, 16, '#e0f2fe') + dik(142, 66, 64, 20, '#d6d3d1')
    s += daire(158, 58, 5, ACIK_KIRMIZI, KIRMIZI, 1.5) + dik(180, 54, 10, 10, ACIK_YESIL, YESIL, 1.5, 2) + daire(196, 76, 4, KAHVE) + daire(152, 78, 3, KAHVE)
    s += _isaret(220, 22, True, 9) + yazi(174, 100, 'ayrı ayrı', 8.5, KAHVE, kalin=True)
    return s, 'heterojen, ayrışık, karışık'


def hasten():
    s = dik(0, 84, 240, 16, '#e0f2fe') + cizgi(0, 84, 240, 84, '#0369a1', 2)
    for y in (30, 44, 58):
        s += yol(f'M14 {y} Q34 {y - 6} 54 {y} T94 {y}', cizgi_='#94a3b8', k=2) + ok(84, y, 100, y, OK_GRI, 2)
    s += yol('M136 76 H196 L186 88 H146 Z', ACIK_SARI, KAHVE, 2) + cizgi(166, 76, 166, 20, KAHVE, 2.5)
    s += yol('M168 22 Q200 44 168 72 Z', '#fff', OK_GRI, 2)
    s += ok(200, 66, 230, 66, MAVI, 3)
    return s, 'hızlandırmak, çabuklaştırmak'


def harness():
    s = ''
    for y in (34, 48, 62):
        s += yol(f'M10 {y} Q28 {y - 6} 46 {y} T82 {y}', cizgi_='#94a3b8', k=2)
    s += dik(113, 46, 6, 48, '#e2e8f0', OK_GRI, 1.5)
    for a in (-90, 30, 150):
        t = math.radians(a)
        s += yol(f'M116 46 L{116 + 34 * math.cos(t - 0.12):.1f} {46 + 34 * math.sin(t - 0.12):.1f} L{116 + 34 * math.cos(t + 0.12):.1f} {46 + 34 * math.sin(t + 0.12):.1f} Z', '#fff', OK_GRI, 2)
    s += daire(116, 46, 4, OK_GRI)
    s += cizgi(116, 94, 230, 94, OK_GRI, 2) + yol('M120 94 H180 V84', cizgi_=SARI, k=2.5)
    s += _ampul(196, 50, True)
    return s, '(doğal güçten) yararlanmak'


def hamper():
    s = dik(0, 82, 240, 20, '#a8a29e') + cizgi(0, 82, 240, 82, '#57534e', 2)
    s += _cop_adam(100, 92, MAVI)
    s += dik(70, 54, 22, 28, KAHVE, '#78350f', 2, 3)
    for x, y in ((116, 46), (122, 56)):
        s += damla(x, y, 3)
    s += yazi(184, 54, 'zor', 12, KIRMIZI, kalin=True) + ok(154, 70, 216, 70, KIRMIZI, 1.5)
    return s, 'engellemek, zorlaştırmak'


def go_through():
    s = ''
    for i, x in enumerate((20, 74, 128, 182)):
        s += _belge(x, 34, 36, 48)
        if i < 3:
            s += _isaret(x + 32, 80, True, 7)
    s += daire(198, 54, 14, '#e0f2fe', GRI, 3) + cizgi(208, 64, 222, 80, GRI, 5)
    s += ok(20, 24, 170, 24, OK_GRI, 2) + yazi(95, 16, 'tek tek', 9, OK_GRI)
    return s, 'incelemek, gözden geçirmek; geçirmek'


RESIMLER_31L = [
    ('novel_adj', novel), ('nonetheless_conj', nonetheless), ('necessitate_v', necessitate), ('marginal_adj', marginal), ('malignant_adj', malignant),
    ('make-up_phr', make_up), ('lead-to_prep', lead_to), ('lay-out_phr', lay_out), ('keep-up-with_phr', keep_up_with), ('intrinsic_adj', intrinsic),
    ('insufficient_adj', insufficient), ('innovative_adj', innovative), ('initiate_v', initiate), ('inherent_adj', inherent), ('inevitably_adv', inevitably),
    ('indispensable_adj', indispensable), ('indeed_conj', indeed), ('incorporate_v', incorporate), ('in-fact_conj', in_fact), ('in-accordance-with_prep', in_accordance_with),
    ('implicit_adj', implicit), ('implementation_n', implementation), ('implement_v', implement), ('impede_v', impede), ('homogeneous_adj', homogeneous),
    ('heterogeneous_adj', heterogeneous), ('hasten_v', hasten), ('harness_v', harness), ('hamper_v', hamper), ('go-through_phr', go_through),
]


# ---------------------------------------------------------------- 31 Ara 12:08

def given_that():
    s = _gunes(40, 40, 14)
    s += yazi(40, 82, '40 °C', 11, KIRMIZI, kalin=True)
    s += ok(76, 56, 112, 56, OK_GRI, 2.5) + yazi(94, 44, 'öyleyse', 9, OK_GRI)
    s += _cop_adam(150, 94, MAVI) + _beher(170, 52, 22, 40, 30)
    s += cizgi(160, 66, 170, 62, MAVI, 2.5)
    s += _isaret(214, 36, True, 10)
    return s, '-dığı düşünülürse, -dığına göre'


def fundamental():
    s = _ev(120, 78, 1.0)
    s += dik(70, 78, 100, 16, '#a8a29e', '#57534e', 3)
    for x in (80, 100, 120, 140, 160):
        s += cizgi(x, 78, x, 94, '#57534e', 1.5)
    s += ok(200, 70, 176, 86, KIRMIZI, 2.5) + yazi(212, 62, 'temel', 10, KIRMIZI, kalin=True)
    return s, 'temel, esaslı'


def figure_out():
    s = dik(18, 30, 70, 50, '#fff', OK_GRI, 2, 4)
    for i, (a, k) in enumerate(((ACIK_MAVI, MAVI), (ACIK_YESIL, YESIL), (ACIK_SARI, SARI))):
        s += dik(24 + i * 22, 38, 16, 16, a, k, 2, 2)
    s += dik(46, 58, 16, 16, '#fff', KIRMIZI, 2, 2, ' stroke-dasharray="3 2"') + yazi(54, 71, '?', 12, KIRMIZI, kalin=True)
    s += ok(98, 56, 126, 56, OK_GRI, 2.5)
    s += _cop_adam(150, 94, MAVI) + _ampul(196, 34, True)
    s += cizgi(160, 60, 178, 50, MAVI, 2)
    return s, 'anlamak, çözmek, bulmak'


def feasible():
    s = dik(14, 20, 92, 66, '#e0f2fe', '#0369a1', 2, 4)
    for i in range(3):
        s += cizgi(22, 36 + i * 14, 98, 36 + i * 14, '#7dd3fc', 1.5)
    s += dik(36, 44, 40, 30, 'none', '#0369a1', 2) + yol('M36 44 L56 30 L76 44', cizgi_='#0369a1', k=2)
    s += ok(114, 54, 140, 54, OK_GRI, 2.5)
    s += dik(150, 20, 34, 52, ACIK_SARI, SARI, 2, 2) + dik(186, 40, 34, 32, ACIK_SARI, SARI, 2, 2)
    s += yazi(184, 90, 'para, zaman: var', 9, YESIL, kalin=True) + _isaret(220, 20, True, 9)
    return s, 'uygulanabilir, yapılabilir'


def fatal():
    s = cizgi(10, 92, 230, 92, KAHVE, 2)
    s += cizgi(50, 92, 50, 70, '#e7e5e4', 8) + yol('M24 72 Q24 44 50 44 Q76 44 76 72 Z', ACIK_KIRMIZI, KIRMIZI, 2.5)
    for x, y in ((40, 58), (56, 54), (64, 66), (46, 68)):
        s += daire(x, y, 3, '#fff')
    s += ok(92, 60, 126, 60, KIRMIZI, 2.5)
    s += cizgi(158, 86, 196, 86, MAVI, 2.5) + daire(203, 84, 7, '#fff', MAVI, 2)
    s += cizgi(158, 86, 140, 82, MAVI, 2.5) + cizgi(158, 86, 140, 90, MAVI, 2.5) + cizgi(184, 86, 176, 78, MAVI, 2.5)
    s += yol('M199 80 l3 3 M202 80 l-3 3 M204 80 l3 3 M207 80 l-3 3', cizgi_=KIRMIZI, k=1.2)
    s += _isaret(176, 40, False, 12)
    return s, 'ölümcül; çok vahim'


def facilitate():
    s = cizgi(10, 92, 110, 92, KAHVE, 2) + yol('M20 92 L60 40 L100 92', '#e7e5e4', '#78716c', 2)
    s += _cop_adam(40, 66, MAVI, 0.65)
    s += yazi(86, 40, 'zor', 10, KIRMIZI, kalin=True)
    s += cizgi(120, 14, 120, 96, ACIK_GRI, 1.5)
    s += cizgi(130, 92, 230, 92, KAHVE, 2)
    for i in range(5):
        s += dik(140 + i * 16, 82 - i * 10, 16, 10 + i * 10, '#e7e5e4', '#78716c', 1.5)
    s += _cop_adam(196, 42, MAVI, 0.65)
    s += yazi(152, 40, 'kolay', 10, YESIL, kalin=True)
    return s, 'kolaylaştırmak'


def explicit():
    s = _cop_adam(40, 94, MAVI)
    s += yol('M70 24 H222 Q230 24 230 32 V70 Q230 78 222 78 H90 L72 90 L80 78 H70 Q62 78 62 70 V32 Q62 24 70 24 Z', '#fff', GRI, 2)
    s += yazi(146, 52, 'Saat 9\'da gel.', 15, MAVI, kalin=True)
    s += _isaret(214, 64, True, 8)
    return s, 'açık, net, açıkça ifade edilmiş'


def exclusively():
    s = ''
    for i in range(5):
        x = 30 + i * 40
        s += _balik(x, 56, ACIK_MAVI, MAVI, 0.8)
    s += dik(10, 34, 220, 46, 'none', YESIL, 2, 6, ' stroke-dasharray="5 4"')
    s += yazi(120, 96, 'yalnız balık', 9, YESIL, kalin=True)
    s += _elma(214, 22, 7) + _isaret(228, 18, False, 6)
    return s, 'yalnızca, sadece'


def exacerbate():
    s = _termometre(40, 80, 0.4)
    s += ok(62, 54, 88, 54, OK_GRI, 2.5)
    s += _yagmur(118, 34, 0.8) + yazi(118, 76, 'soğuk', 9, MAVI)
    s += ok(146, 54, 172, 54, OK_GRI, 2.5)
    s += _termometre(196, 80, 0.95)
    s += yazi(220, 30, '+', 18, KIRMIZI, kalin=True)
    s += yazi(40, 100, 'ateş', 9, OK_GRI) + yazi(196, 100, 'daha kötü', 9, KIRMIZI, kalin=True)
    return s, 'kötüleştirmek, şiddetlendirmek'


def evaluate():
    s = _belge(30, 22, 64, 70)
    for i in range(3):
        s += _isaret(84, 36 + i * 18, i != 1, 6)
    s += ok(104, 56, 136, 56, OK_GRI, 2.5)
    s += dik(150, 26, 60, 50, '#fff', GRI, 2, 6) + yazi(180, 62, '7/10', 16, MAVI, kalin=True)
    s += yazi(180, 92, 'not', 9, OK_GRI)
    return s, 'değerlendirmek'


def eradicate():
    s = ''
    for x, y in ((24, 40), (44, 70), (66, 46), (84, 74), (52, 28)):
        s += daire(x, y, 8, ACIK_KIRMIZI, KIRMIZI, 2)
        for a in range(4):
            t = a * math.pi / 2 + 0.5
            s += cizgi(x + 8 * math.cos(t), y + 8 * math.sin(t), x + 12 * math.cos(t), y + 12 * math.sin(t), KIRMIZI, 1.5)
    s += ok(104, 56, 136, 56, OK_GRI, 2.5) + yazi(120, 44, 'aşı', 9, OK_GRI)
    s += dik(150, 22, 76, 66, '#fff', GRI, 2, 6) + yazi(188, 62, '0', 26, YESIL, kalin=True)
    return s, 'kökünü kazımak, tamamen yok etmek'


def equivalent():
    s = dik(40, 30, 50, 50, ACIK_MAVI, MAVI, 2) + yazi(65, 96, '1 L', 10, MAVI, kalin=True)
    s += yazi(120, 64, '=', 28, GRI, kalin=True)
    for i in range(2):
        for j in range(2):
            s += dik(152 + i * 26, 30 + j * 26, 24, 24, ACIK_YESIL, YESIL, 2)
    s += yazi(178, 96, '1000 mL', 10, YESIL, kalin=True)
    return s, 'eşdeğer, denk'


def entail():
    s = _kopek(50, 70)
    s += ok(92, 54, 124, 54, OK_GRI, 2.5) + yazi(108, 42, 'demek', 9, OK_GRI)
    s += _saat(156, 50, 16)
    s += yol('M184 50 H226 Q224 70 205 70 Q186 70 184 50 Z', ACIK_SARI, SARI, 2) + daire(198, 48, 3, KAHVE) + daire(208, 47, 3, KAHVE) + daire(216, 49, 3, KAHVE)
    s += yazi(184, 92, 'yürüyüş, mama', 9, OK_GRI)
    return s, 'gerektirmek, beraberinde getirmek'


def ensure():
    s = _ev(70, 90, 1.0) + _kilit(124, 70, False)
    s += yol('M190 24 L220 34 V60 Q220 84 190 96 Q160 84 160 60 V34 Z', ACIK_YESIL, YESIL, 2.5)
    s += yol('M178 60 L187 70 L204 50', cizgi_=YESIL, k=3.5)
    return s, 'sağlamak, garanti etmek'


def enhance():
    s = _bisiklet(60, 78, OK_GRI)
    s += ok(108, 60, 136, 60, OK_GRI, 2.5)
    s += _bisiklet(186, 78, YESIL)
    s += yol('M166 26 H190 V16 L208 32 L190 48 V38 H166 Z', ACIK_SARI, SARI, 2)
    s += yazi(60, 100, 'yavaş', 9, OK_GRI) + yazi(186, 100, 'daha iyi', 9, YESIL, kalin=True)
    return s, 'artırmak, geliştirmek, iyileştirmek'


def endure():
    s = cizgi(10, 96, 230, 96, KAHVE, 2)
    s += _yagmur(92, 20, 1.0)
    for y in (40, 56, 72):
        s += cizgi(14, y, 54, y + 4, ACIK_GRI, 2.5)
    s += cizgi(88, 46, 85, 54, MAVI, 2) + cizgi(102, 50, 99, 58, MAVI, 2) + cizgi(76, 60, 73, 68, MAVI, 2)
    s += _cop_adam(92, 96, MAVI)
    s += _isaret(122, 54, True, 8)
    s += _saat(188, 50, 20)
    s += yazi(188, 88, 'saatlerce', 10, OK_GRI, kalin=True)
    return s, 'dayanmak, katlanmak; sürmek'



def employ():
    s = dik(14, 26, 74, 60, ACIK_GRI, OK_GRI, 2, 3)
    for i in range(3):
        s += dik(22 + i * 22, 34, 14, 14, '#fff', OK_GRI, 1.5)
    s += dik(42, 62, 14, 24, '#fff', OK_GRI, 1.5)
    s += ok(98, 56, 128, 56, OK_GRI, 2.5)
    for x in (148, 176, 204):
        s += _cop_adam(x, 94, MAVI)
    s += dik(140, 22, 72, 12, ACIK_SARI, SARI, 1.5, 3) + yazi(176, 31, 'işçi', 8.5, SARI, kalin=True)
    return s, 'kullanmak, yararlanmak; istihdam etmek'


def dynamic():
    s = eksen(20, 90, 220, 14)
    s += yol('M24 56 Q40 20 56 56 T88 56 Q100 84 112 40 T140 70 Q154 26 170 60 T204 40', cizgi_=MAVI, k=3)
    for x, y in ((56, 56), (112, 40), (170, 60)):
        s += ok(x - 6, y - 14, x + 6, y - 22, KIRMIZI, 1.5)
    s += yazi(196, 100, 'zaman', 9, OK_GRI)
    return s, 'dinamik, sürekli değişen'


def distinctive():
    s = ''
    for i, x in enumerate((26, 64, 102, 140, 178, 216)):
        if i == 3:
            s += _cicek(x, 78, MAVI, ACIK_MAVI)
            s += yazi(x, 24, '!', 16, MAVI, kalin=True)
        else:
            s += _cicek(x, 78, '#a8a29e', '#e7e5e4')
    s += cizgi(10, 92, 230, 92, KAHVE, 2)
    return s, 'ayırt edici, kendine özgü'


def differentiate():
    s = ''
    for i, (x, y) in enumerate(((20, 36), (40, 62), (60, 34), (34, 82), (66, 74))):
        s += daire(x, y, 8, ACIK_KIRMIZI if i % 2 else ACIK_MAVI, KIRMIZI if i % 2 else MAVI, 2)
    s += ok(86, 56, 116, 56, OK_GRI, 2.5)
    s += dik(126, 20, 46, 70, 'none', MAVI, 2, 6) + dik(180, 20, 46, 70, 'none', KIRMIZI, 2, 6)
    for i in range(3):
        s += daire(149, 36 + i * 18, 7, ACIK_MAVI, MAVI, 2)
    for i in range(2):
        s += daire(203, 44 + i * 18, 7, ACIK_KIRMIZI, KIRMIZI, 2)
    return s, 'ayırt etmek; farklılaşmak'


def differ_from():
    s = _elma(66, 58, 24)
    s += yazi(120, 66, '≠', 30, KIRMIZI, kalin=True)
    s += _kup(176, 82, 46)
    return s, '-den farklı olmak'


def die_out():
    s = ''
    for i, n in enumerate((5, 3, 1, 0)):
        x0 = 14 + i * 58
        s += dik(x0, 26, 48, 58, '#fff', ACIK_GRI, 1.5, 4)
        for j in range(n):
            bx, by = x0 + 12 + (j % 2) * 22, 40 + (j // 2) * 18
            s += f'<g transform="translate({bx} {by}) scale(0.6) translate({-bx} {-by})">' + _kus(bx, by, KAHVE) + '</g>'
        if n == 0:
            s += yazi(x0 + 24, 62, '0', 20, KIRMIZI, kalin=True)
        if i < 3:
            s += ok(x0 + 48, 96, x0 + 58, 96, OK_GRI, 1.5)
    s += yazi(36, 100, '1900', 8.5, OK_GRI) + yazi(210, 100, '2000', 8.5, OK_GRI)
    return s, 'soyu tükenmek, yok olmak'


def diagnose():
    s = _cop_adam(46, 94, MAVI) + _termometre(84, 86, 0.8)
    s += _cop_adam(150, 94, '#0369a1') + dik(141, 58, 18, 22, '#fff', '#0369a1', 1.5, 2) + cizgi(150, 62, 150, 70, KIRMIZI, 2) + cizgi(146, 66, 154, 66, KIRMIZI, 2)
    s += dik(170, 18, 62, 26, '#fff', GRI, 2, 8) + yazi(201, 36, 'grip', 11, KIRMIZI, kalin=True)
    s += yol('M176 44 L168 54 L184 44', '#fff', GRI, 2)
    return s, 'teşhis etmek, tanı koymak'


def devise():
    s = _cop_adam(30, 94, MAVI) + _ampul(54, 30, True)
    s += dik(80, 24, 64, 62, '#e0f2fe', '#0369a1', 2, 3)
    s += _disli(100, 48, 9, '#fff', '#0369a1') + _disli(124, 64, 7, '#fff', '#0369a1')
    s += cizgi(86, 32, 138, 32, '#7dd3fc', 1)
    s += ok(152, 56, 174, 56, OK_GRI, 2.5)
    s += _disli(202, 54, 14, ACIK_SARI, SARI)
    return s, 'tasarlamak, geliştirmek, bulmak'


def detrimental():
    s = dik(12, 58, 60, 10, '#fff', OK_GRI, 1.5, 2) + dik(56, 58, 16, 10, '#fdba74', '#c2410c', 1.5, 2) + daire(74, 63, 3, KIRMIZI)
    s += yol('M74 54 Q68 46 76 40 Q84 34 78 26', cizgi_=ACIK_GRI, k=2)
    s += ok(84, 63, 112, 63, KIRMIZI, 2.5)
    s += yol('M150 32 Q130 32 130 52 Q130 72 150 84 Q170 72 170 52 Q170 32 150 32 Z', '#fda4af', KIRMIZI, 2)
    for x, y in ((142, 50), (156, 62), (148, 70)):
        s += daire(x, y, 3, '#57534e')
    s += _isaret(196, 44, False, 12) + yazi(196, 80, 'zarar', 10, KIRMIZI, kalin=True)
    return s, 'zararlı, olumsuz etkili'


def demonstrate():
    s = _cop_adam(34, 94, MAVI)
    s += cizgi(42, 64, 64, 50, MAVI, 2.5)
    s += dik(70, 18, 150, 72, '#fff', GRI, 2, 4)
    s += eksen(84, 80, 206, 26)
    for i, h in enumerate((10, 22, 34, 46)):
        s += dik(96 + i * 26, 80 - h, 16, h, ACIK_YESIL, YESIL, 1.5)
    s += _isaret(204, 30, True, 8)
    return s, 'kanıtlamak, göstermek'


def define():
    s = _kitap(56, 56)
    s += ok(98, 56, 124, 56, OK_GRI, 2.5)
    s += dik(132, 22, 98, 66, '#fff', GRI, 2, 4)
    s += yazi(181, 40, 'cell', 12, MAVI, kalin=True) + cizgi(144, 48, 218, 48, ACIK_GRI, 1.5)
    s += yazi(181, 64, '= hücre', 11, GRI) + cizgi(144, 76, 200, 76, ACIK_GRI, 2)
    return s, 'tanımlamak'


def deduce():
    s = cizgi(10, 92, 230, 92, KAHVE, 2)
    for i, x in enumerate((20, 44, 68, 92)):
        y = 84 if i % 2 else 76
        s += daire(x, y, 4, '#78716c') + daire(x - 4, y - 6, 1.8, '#78716c') + daire(x, y - 8, 1.8, '#78716c') + daire(x + 4, y - 6, 1.8, '#78716c')
    s += ok(104, 60, 126, 60, OK_GRI, 2.5)
    s += _cop_adam(146, 92, MAVI)
    s += daire(160, 40, 3, '#fff', OK_GRI, 1.5) + daire(168, 32, 4, '#fff', OK_GRI, 1.5)
    s += f'<ellipse cx="200" cy="34" rx="34" ry="22" fill="#fff" stroke="{OK_GRI}" stroke-width="2"/>'
    s += '<g transform="translate(46 12) scale(0.8)">' + _kopek(195, 52) + '</g>'
    return s, 'sonucuna varmak, çıkarsamak'


def deal_with():
    s = dik(14, 22, 40, 70, '#fff', OK_GRI, 2, 3)
    for i in range(5):
        s += dik(18, 26 + i * 12, 32, 10, ACIK_SARI, SARI, 1.5, 2)
    s += ok(62, 56, 90, 56, OK_GRI, 2.5)
    s += _cop_adam(118, 94, MAVI) + dik(132, 62, 20, 12, ACIK_SARI, SARI, 1.5, 2)
    s += ok(160, 56, 186, 56, OK_GRI, 2.5)
    s += dik(194, 22, 40, 70, '#fff', OK_GRI, 2, 3) + _isaret(214, 58, True, 12)
    return s, 'ele almak, uğraşmak, başa çıkmak'


def cut_down_on():
    s = ''
    for i in range(6):
        s += dik(16 + (i % 3) * 22, 26 + (i // 3) * 34, 16, 26, '#fff', '#78350f', 2, 3) + dik(16 + (i % 3) * 22, 26 + (i // 3) * 34, 16, 6, '#78350f')
    s += ok(92, 56, 122, 56, OK_GRI, 2.5)
    s += dik(140, 40, 16, 26, '#fff', '#78350f', 2, 3) + dik(140, 40, 16, 6, '#78350f')
    s += yazi(208, 50, '6 → 1', 12, YESIL, kalin=True)
    s += yazi(208, 70, 'günde', 9, OK_GRI)
    return s, 'azaltmak (tüketim)'


RESIMLER_31M = [
    ('given-that_conj', given_that), ('fundamental_adj', fundamental), ('figure-out_phr', figure_out), ('feasible_adj', feasible), ('fatal_adj', fatal),
    ('facilitate_v', facilitate), ('explicit_adj', explicit), ('exclusively_adv', exclusively), ('exacerbate_v', exacerbate), ('evaluate_v', evaluate),
    ('eradicate_v', eradicate), ('equivalent_adj', equivalent), ('entail_v', entail), ('ensure_v', ensure), ('enhance_v', enhance),
    ('endure_v', endure), ('employ_v', employ), ('dynamic_adj', dynamic), ('distinctive_adj', distinctive), ('differentiate_v', differentiate),
    ('differ-from_prep', differ_from), ('die-out_phr', die_out), ('diagnose_term', diagnose), ('devise_v', devise), ('detrimental_adj', detrimental),
    ('demonstrate_v', demonstrate), ('define_v', define), ('deduce_v', deduce), ('deal-with_phr', deal_with), ('cut-down-on_phr', cut_down_on),
]


# ---------------------------------------------------------------- 31 Ara 13:08

def crude():
    s = yol('M20 70 Q16 50 34 44 Q44 30 60 40 Q78 38 76 58 Q84 74 64 80 Q44 88 30 80 Q20 78 20 70 Z', '#78716c', '#44403c', 2)
    s += yazi(50, 98, 'ham', 9, OK_GRI)
    s += ok(92, 60, 124, 60, OK_GRI, 2.5) + yazi(108, 48, 'işle', 9, OK_GRI)
    s += yol('M150 50 L166 36 L186 36 L202 50 L176 82 Z', '#e0f2fe', '#0369a1', 2)
    s += cizgi(150, 50, 202, 50, '#0369a1', 1.5) + cizgi(166, 36, 176, 50, '#0369a1', 1.2) + cizgi(186, 36, 176, 50, '#0369a1', 1.2)
    s += yazi(176, 98, 'işlenmiş', 9, '#0369a1')
    return s, 'ham, işlenmemiş; kaba'


def criterion():
    s = cizgi(20, 46, 220, 46, KIRMIZI, 2, ' stroke-dasharray="6 4"') + yazi(220, 40, 'ölçüt', 9, KIRMIZI, 'end', True)
    for i, (h, ok_) in enumerate(((60, True), (30, False), (52, True), (22, False))):
        x = 40 + i * 46
        s += dik(x, 92 - h, 24, h, ACIK_YESIL if ok_ else '#e2e8f0', YESIL if ok_ else '#94a3b8', 2)
        s += _isaret(x + 12, 100 - h - 30 if ok_ else 92 - h - 12, ok_, 7)
    s += cizgi(20, 92, 220, 92, OK_GRI, 2)
    return s, 'ölçüt (çoğ. criteria)'


def correlate():
    s = eksen(30, 92, 210, 12)
    for x, y in ((48, 82), (66, 76), (80, 70), (98, 64), (112, 56), (130, 52), (148, 42), (162, 36), (180, 28), (196, 22)):
        s += daire(x, y, 4, ACIK_MAVI, MAVI, 1.5)
    s += cizgi(40, 88, 204, 18, KIRMIZI, 2, ' stroke-dasharray="5 3"')
    s += yazi(42, 22, 'biri artınca öteki de artar', 9, OK_GRI, 'start')
    return s, 'ilişkili olmak, bağıntılı olmak'


def controversial():
    s = _cop_adam(50, 94, MAVI) + _cop_adam(190, 94, KIRMIZI)
    s += yol('M14 14 H74 Q80 14 80 20 V40 Q80 46 74 46 H56 L48 54 L50 46 H14 Q8 46 8 40 V20 Q8 14 14 14 Z', '#fff', MAVI, 2)
    s += yazi(44, 36, 'iyi!', 12, MAVI, kalin=True)
    s += yol('M166 14 H226 Q232 14 232 20 V40 Q232 46 226 46 H192 L190 54 L184 46 H166 Q160 46 160 40 V20 Q160 14 166 14 Z', '#fff', KIRMIZI, 2)
    s += yazi(196, 36, 'kötü!', 12, KIRMIZI, kalin=True)
    s += dik(104, 52, 32, 40, ACIK_SARI, SARI, 2, 3) + yazi(120, 78, '?', 18, SARI, kalin=True)
    return s, 'tartışmalı'


def contrary():
    s = ok(40, 40, 110, 40, MAVI, 4) + ok(200, 72, 130, 72, KIRMIZI, 4)
    s += yazi(75, 30, 'bu yön', 9, MAVI) + yazi(165, 92, 'aksi yön', 9, KIRMIZI)
    return s, 'aksi, zıt'


def contradict():
    s = _cop_adam(40, 94, MAVI)
    s += yol('M62 18 H122 Q128 18 128 24 V44 Q128 50 122 50 H74 L64 60 L68 50 H62 Q56 50 56 44 V24 Q56 18 62 18 Z', '#fff', MAVI, 2)
    s += _gunes(78, 34, 8) + yazi(104, 39, 'var', 10, MAVI, kalin=True)
    s += yazi(120, 82, '≠', 22, KIRMIZI, kalin=True)
    s += dik(150, 24, 76, 56, '#fff', GRI, 2, 4) + _yagmur(188, 44, 0.8)
    s += yazi(188, 96, 'fotoğraf', 9, OK_GRI)
    return s, 'çelişmek, yalanlamak'


def contamination():
    s = _beher(30, 26, 50, 62, 44)
    s += _beher(160, 26, 50, 62, 44, '#d9f99d', '#4d7c0f')
    for x, y in ((172, 60), (186, 72), (196, 56), (178, 80)):
        s += mikrop(x, y, 3.5)
    s += ok(92, 56, 146, 56, OK_GRI, 2.5)
    s += mikrop(118, 40, 5)
    s += _isaret(55, 18, True, 7) + _isaret(185, 18, False, 7)
    return s, 'kirlenme, bulaşma'


def constrain():
    s = dik(40, 24, 160, 64, '#fff', OK_GRI, 2, 4)
    for x in range(56, 200, 18):
        s += cizgi(x, 24, x, 88, '#78716c', 3)
    s += _kus(120, 60)
    s += _isaret(214, 20, False, 8)
    return s, 'kısıtlamak, sınırlamak'


def constitute():
    s = ''
    for i, (a, k) in enumerate(((ACIK_MAVI, MAVI), (ACIK_YESIL, YESIL), (ACIK_SARI, SARI), (ACIK_KIRMIZI, KIRMIZI))):
        s += dik(16 + (i % 2) * 26, 28 + (i // 2) * 26, 22, 22, a, k, 2, 2)
    s += ok(80, 54, 112, 54, OK_GRI, 2.5)
    s += _ev(170, 82, 1.3)
    s += yazi(42, 94, 'parçalar', 9, OK_GRI) + yazi(170, 98, 'bütün', 9, OK_GRI)
    return s, 'oluşturmak, teşkil etmek'


def constituent():
    s = _ev(52, 82, 1.3)
    s += ok(92, 54, 122, 54, OK_GRI, 2.5)
    s += dik(136, 64, 34, 22, '#fff', KAHVE, 2) + yol('M180 66 L200 48 L220 66 Z', ACIK_KIRMIZI, KIRMIZI, 2) + dik(150, 34, 12, 16, ACIK_SARI, KAHVE, 1.5)
    s += f'<ellipse cx="180" cy="57" rx="56" ry="38" fill="none" stroke="{YESIL}" stroke-width="2" stroke-dasharray="5 4"/>'
    s += yazi(52, 98, 'bütün', 9, OK_GRI)
    return s, 'bileşen, öğe'


def constantly():
    s = eksen(30, 92, 220, 14)
    for i in range(9):
        x = 40 + i * 20
        s += yol(f'M{x} 56 Q{x + 5} 40 {x + 10} 56 Q{x + 15} 72 {x + 20} 56', cizgi_=MAVI, k=2.5)
    s += _saat(200, 28, 12)
    return s, 'sürekli, devamlı'


def consist_of():
    s = daire(44, 56, 12, ACIK_KIRMIZI, KIRMIZI, 2) + daire(28, 40, 8, '#fff', OK_GRI, 2) + daire(60, 40, 8, '#fff', OK_GRI, 2)
    s += cizgi(34, 46, 38, 50, OK_GRI, 2) + cizgi(54, 46, 50, 50, OK_GRI, 2)
    s += yazi(44, 60, 'O', 10, KIRMIZI, kalin=True) + yazi(28, 43, 'H', 9, OK_GRI, kalin=True) + yazi(60, 43, 'H', 9, OK_GRI, kalin=True)
    s += yazi(44, 88, 'su', 10, MAVI, kalin=True)
    s += yazi(98, 60, '=', 24, GRI, kalin=True)
    s += daire(138, 52, 10, '#fff', OK_GRI, 2) + yazi(138, 56, 'H', 10, OK_GRI, kalin=True) + yazi(156, 58, '+', 14, GRI, kalin=True)
    s += daire(174, 52, 10, '#fff', OK_GRI, 2) + yazi(174, 56, 'H', 10, OK_GRI, kalin=True) + yazi(192, 58, '+', 14, GRI, kalin=True)
    s += daire(212, 52, 12, ACIK_KIRMIZI, KIRMIZI, 2) + yazi(212, 56, 'O', 11, KIRMIZI, kalin=True)
    return s, '-den oluşmak'


def conducive():
    s = cizgi(10, 92, 230, 92, KAHVE, 2)
    s += _gunes(40, 30, 12) + _yagmur(110, 28, 0.7)
    s += ok(140, 40, 166, 60, OK_GRI, 2.5)
    s += bitki(196, 92, YESIL, False, 1.4) + _isaret(224, 30, True, 8)
    s += yazi(70, 82, 'güneş + su', 9, OK_GRI)
    return s, 'elverişli, yol açan'


def comprise():
    s = dik(30, 20, 180, 72, '#fff', GRI, 2, 8)
    s += _elma(70, 60, 12) + _balik(120, 58, ACIK_MAVI, MAVI, 1) + _kup(170, 72, 24, ACIK_SARI, SARI)
    s += yazi(120, 34, 'kutu', 9, OK_GRI)
    return s, 'içermek, -den oluşmak'


def comprehensive():
    s = _harita(30, 20, 180, 72)
    s += dik(30, 20, 180, 72, 'none', YESIL, 3, 4, ' stroke-dasharray="6 4"')
    for x, y in ((56, 40), (90, 70), (124, 44), (156, 74), (190, 36), (70, 80), (182, 62)):
        s += _isaret(x, y, True, 6)
    return s, 'kapsamlı, ayrıntılı'


def compatible():
    s = yol('M20 40 H60 V50 Q68 50 68 58 Q68 66 60 66 V76 H20 Z', ACIK_MAVI, MAVI, 2)
    s += yol('M62 40 H102 V76 H62 V66 Q70 66 70 58 Q70 50 62 50 Z', ACIK_YESIL, YESIL, 2)
    s += _isaret(62, 22, True, 8)
    s += cizgi(122, 14, 122, 96, ACIK_GRI, 1.5)
    s += yol('M140 40 H180 V50 Q188 50 188 58 Q188 66 180 66 V76 H140 Z', ACIK_MAVI, MAVI, 2)
    s += dik(196, 40, 36, 36, ACIK_KIRMIZI, KIRMIZI, 2)
    s += _isaret(188, 22, False, 8)
    return s, 'uyumlu, bağdaşır'


def compared_to():
    s = cizgi(30, 92, 210, 92, OK_GRI, 2)
    s += dik(60, 62, 36, 30, '#e2e8f0', '#94a3b8', 2) + yazi(78, 56, 'geçen yıl', 9, OK_GRI)
    s += dik(144, 32, 36, 60, ACIK_YESIL, YESIL, 2) + yazi(162, 26, 'bu yıl', 9, YESIL)
    s += cizgi(96, 62, 144, 62, OK_GRI, 1.5, ' stroke-dasharray="4 3"')
    s += ok(120, 60, 120, 36, YESIL, 2.5) + yazi(206, 66, '×2', 13, YESIL, kalin=True)
    return s, '-e kıyasla, -e oranla'


def come_up_with():
    s = _cop_adam(80, 94, MAVI) + _ampul(124, 34, True)
    for a in (-1.2, -0.6, 0, 0.6, 1.2):
        s += cizgi(124 + 20 * math.sin(a), 34 - 20 * math.cos(a), 124 + 28 * math.sin(a), 34 - 28 * math.cos(a), SARI, 2)
    s += ok(150, 50, 178, 50, OK_GRI, 2.5)
    s += _belge(186, 28, 36, 46, YESIL)
    return s, '(fikir, çözüm) bulmak, ortaya atmak'


def classify():
    s = ''
    for i, (x, y) in enumerate(((20, 30), (40, 50), (26, 70), (52, 30), (58, 72), (34, 88))):
        s += daire(x, y, 6, ACIK_MAVI, MAVI, 1.5) if i % 2 == 0 else _kup(x, y + 6, 12, ACIK_SARI, SARI)
    s += ok(76, 56, 104, 56, OK_GRI, 2.5)
    s += dik(114, 22, 54, 70, '#fff', MAVI, 2, 4) + dik(176, 22, 54, 70, '#fff', SARI, 2, 4)
    for i in range(3):
        s += daire(130 + (i % 2) * 22, 40 + i * 18, 6, ACIK_MAVI, MAVI, 1.5)
        s += _kup(192 + (i % 2) * 22, 46 + i * 18, 12, ACIK_SARI, SARI)
    return s, 'sınıflandırmak'


def chronic():
    s = cizgi(16, 70, 224, 70, OK_GRI, 2)
    for i in range(12):
        x = 22 + i * 18
        s += cizgi(x, 66, x, 74, OK_GRI, 1.5)
    s += dik(22, 54, 198, 8, ACIK_KIRMIZI, KIRMIZI, 1.5, 4)
    s += yazi(22, 90, 'Oca', 9, OK_GRI) + yazi(220, 90, 'Ara', 9, OK_GRI)
    s += daire(60, 30, 14, '#fde68a', SARI, 2) + daire(55, 26, 1.6, GRI) + daire(65, 26, 1.6, GRI)
    s += yol('M52 38 Q60 31 68 38', cizgi_=KIRMIZI, k=2)
    s += yazi(150, 36, 'aylarca sürer', 10, KIRMIZI, kalin=True)
    return s, 'kronik, süreğen'


def cease():
    s = eksen(30, 92, 220, 14)
    s += yol('M30 56 Q38 40 46 56 Q54 72 62 56 Q70 40 78 56 Q86 72 94 56 Q102 40 110 56', cizgi_=MAVI, k=2.5)
    s += cizgi(110, 56, 210, 56, KIRMIZI, 2.5)
    s += cizgi(110, 24, 110, 90, OK_GRI, 1.5, ' stroke-dasharray="4 3"')
    s += dik(150, 24, 30, 22, ACIK_KIRMIZI, KIRMIZI, 2, 3) + dik(158, 30, 4, 10, KIRMIZI) + dik(168, 30, 4, 10, KIRMIZI)
    return s, 'sona ermek, durmak'


def bring_down():
    s = _termometre(40, 80, 0.9)
    s += ok(64, 50, 96, 50, OK_GRI, 2.5)
    s += dik(102, 38, 28, 18, '#fff', MAVI, 2, 6) + cizgi(116, 38, 116, 56, MAVI, 1.5)
    s += ok(140, 50, 172, 50, OK_GRI, 2.5)
    s += _termometre(196, 80, 0.4)
    s += ok(222, 24, 222, 70, YESIL, 3)
    return s, 'düşürmek, azaltmak'


def bring_about():
    s = dik(20, 40, 50, 36, '#e7e5e4', '#57534e', 2, 2)
    s += dik(30, 24, 8, 16, '#57534e') + dik(50, 18, 8, 22, '#57534e')
    s += ok(82, 56, 114, 56, OK_GRI, 2.5)
    s += _bulut(150, 40, 1.0, '#a8a29e', '#57534e')
    s += _cop_adam(196, 94, MAVI, 0.8) + yazi(214, 52, 'öhö', 9, KIRMIZI, kalin=True)
    return s, 'neden olmak, yol açmak'


def benign():
    s = daire(70, 56, 24, ACIK_YESIL, YESIL, 2.5)
    s += daire(64, 50, 4, YESIL) + daire(78, 60, 3, YESIL)
    s += _isaret(106, 24, True, 8)
    s += cizgi(124, 14, 124, 96, ACIK_GRI, 1.5)
    s += yol('M170 32 Q186 26 196 38 Q214 34 206 54 Q222 66 202 72 Q196 90 178 80 Q158 88 160 68 Q144 56 160 46 Q156 32 170 32 Z', ACIK_KIRMIZI, KIRMIZI, 2.5)
    s += _isaret(226, 20, False, 8)
    return s, 'iyi huylu, zararsız (≠ malignant)'


def be_susceptible_to():
    s = _yagmur(120, 22, 0.8)
    s += _cop_adam(70, 94, MAVI) + _isaret(40, 50, True, 7)
    s += _cop_adam(170, 94, OK_GRI)
    for x, y in ((150, 44), (190, 40), (186, 64)):
        s += mikrop(x, y, 3)
    s += yazi(206, 54, 'hapşu!', 9, KIRMIZI, kalin=True)
    return s, '-e yatkın/duyarlı olmak'


def be_subject_to():
    s = dik(20, 24, 70, 64, '#fff', GRI, 2, 4) + yazi(55, 46, 'KURAL', 11, KIRMIZI, kalin=True)
    for i in range(3):
        s += cizgi(30, 58 + i * 9, 80, 58 + i * 9, ACIK_GRI, 2)
    s += ok(98, 56, 130, 56, OK_GRI, 2.5)
    for i, x in enumerate((152, 180, 208)):
        s += _cop_adam(x, 94, MAVI, 0.8)
    return s, '-e tabi olmak, -e maruz kalmak'


def be_similar_to():
    s = _kus(60, 60) + _kus(170, 60, '#b45309')
    s += yazi(115, 66, '≈', 26, YESIL, kalin=True)
    s += yazi(115, 94, 'çok benzer', 9, YESIL)
    return s, '-e benzer olmak'


def be_responsible_for():
    s = _cop_adam(50, 94, MAVI)
    s += ok(70, 56, 110, 56, OK_GRI, 2.5)
    s += cizgi(124, 92, 224, 92, KAHVE, 2)
    for i in range(3):
        s += bitki(144 + i * 30, 92, YESIL, False, 0.8)
    s += f'<ellipse cx="174" cy="68" rx="56" ry="32" fill="none" stroke="{SARI}" stroke-width="2" stroke-dasharray="5 4"/>'
    s += yazi(174, 28, 'onun işi', 9, SARI, kalin=True)
    return s, '-den sorumlu olmak, -e neden olmak'


def be_related_to():
    s = _cop_adam(60, 94, MAVI) + _cop_adam(180, 94, YESIL)
    s += yol('M72 54 Q120 20 168 54', cizgi_=KIRMIZI, k=2.5)
    s += yol('M120 30 C114 22 106 30 120 42 C134 30 126 22 120 30 Z', ACIK_KIRMIZI, KIRMIZI, 1.5)
    s += yazi(120, 70, 'akraba', 9, OK_GRI)
    return s, 'ile ilgili/ilişkili olmak'


def be_prone_to():
    s = cizgi(10, 92, 230, 92, KAHVE, 2)
    s += '<g transform="rotate(-12 120 92)">'
    for i, (a, k) in enumerate(((ACIK_MAVI, MAVI), (ACIK_YESIL, YESIL), (ACIK_SARI, SARI), (ACIK_KIRMIZI, KIRMIZI))):
        s += dik(106, 72 - i * 20, 28, 20, a, k, 2, 2)
    s += '</g>'
    s += yol('M96 18 Q70 30 62 64', cizgi_=KIRMIZI, k=2, ek=' stroke-dasharray="4 3"') + ok(64, 58, 60, 72, KIRMIZI, 2)
    s += yazi(190, 50, 'düşmeye', 10, KIRMIZI, kalin=True) + yazi(190, 64, 'hazır', 10, KIRMIZI, kalin=True)
    return s, '-e yatkın olmak'


RESIMLER_31N = [
    ('crude_adj', crude),
    ('criterion_n', criterion),
    ('correlate_v', correlate),
    ('controversial_adj', controversial),
    ('contrary_adj', contrary),
    ('contradict_v', contradict),
    ('contamination_n', contamination),
    ('constrain_v', constrain),
    ('constitute_v', constitute),
    ('constituent_n', constituent),
    ('constantly_adv', constantly),
    ('consist-of_prep', consist_of),
    ('conducive_adj', conducive),
    ('comprise_v', comprise),
    ('comprehensive_adj', comprehensive),
    ('compatible_adj', compatible),
    ('compared-to_prep', compared_to),
    ('come-up-with_phr', come_up_with),
    ('classify_v', classify),
    ('chronic_adj', chronic),
    ('cease_v', cease),
    ('bring-down_phr', bring_down),
    ('bring-about_phr', bring_about),
    ('benign_adj', benign),
    ('be-susceptible-to_prep', be_susceptible_to),
    ('be-subject-to_prep', be_subject_to),
    ('be-similar-to_prep', be_similar_to),
    ('be-responsible-for_prep', be_responsible_for),
    ('be-related-to_prep', be_related_to),
    ('be-prone-to_prep', be_prone_to),
]


# ---------------------------------------------------------------- 31 Ara 14:08: son 16 resimsiz kelime

def be_composed_of():
    s = daire(48, 52, 30, ACIK_MAVI, MAVI, 2) + yazi(48, 56, 'hava', 11, KOYU_MAVI, kalin=True)
    s += ok(84, 52, 110, 52)
    s += _pasta(146, 52, 32, 0.78, MAVI, ACIK_MAVI)
    s += yol('M146 52 L146 20 A32 32 0 0 0 115 44 Z', ACIK_YESIL, YESIL, 2)
    s += dik(186, 26, 10, 10, ACIK_MAVI, MAVI, 1.5) + yazi(200, 35, 'N₂ %78', 9, KOYU_MAVI, 'start')
    s += dik(186, 46, 10, 10, ACIK_YESIL, YESIL, 1.5) + yazi(200, 55, 'O₂ %21', 9, KOYU_YESIL, 'start')
    s += dik(186, 66, 10, 10, '#e2e8f0', '#94a3b8', 1.5) + yazi(200, 75, 'diğer', 9, OK_GRI, 'start')
    return s, '-den oluşmak'


def be_capable_of():
    s = cizgi(20, 92, 220, 92, KAHVE, 2)
    x = 120
    s += daire(x, 46, 7, '#fff', MAVI, 2) + cizgi(x, 53, x, 72, MAVI, 3)
    s += cizgi(x, 72, x - 9, 92, MAVI, 3) + cizgi(x, 72, x + 9, 92, MAVI, 3)
    s += cizgi(x, 58, x - 22, 32, MAVI, 3) + cizgi(x, 58, x + 22, 32, MAVI, 3)
    s += cizgi(x - 48, 30, x + 48, 30, GRI, 4)
    s += dik(x - 58, 14, 12, 32, GRI, rx=2) + dik(x + 46, 14, 12, 32, GRI, rx=2)
    s += yazi(x, 22, '100 kg', 9.5, GRI, kalin=True)
    s += _isaret(200, 60, True, 11)
    return s, '-ebilmek, -ebilecek güçte olmak'


def be_associated_with():
    s = yol('M34 40 Q34 28 46 28 H58 Q70 28 70 40 V84 Q70 90 64 90 H40 Q34 90 34 84 Z', '#fff', OK_GRI, 2.5)
    for x, y in ((44, 36), (52, 34), (60, 36), (48, 40), (56, 40)):
        s += daire(x, y, 1.6, OK_GRI)
    s += yazi(52, 66, 'TUZ', 10, OK_GRI, kalin=True)
    s += yol('M84 56 H150', cizgi_=SARI, k=3) + ok(140, 56, 152, 56, SARI, 3) + ok(94, 56, 82, 56, SARI, 3)
    s += yazi(117, 48, 'birlikte', 9, SARI)
    s += _gosterge(190, 70, 30, 0.88)
    s += yazi(190, 30, 'tansiyon', 9, KIRMIZI)
    return s, 'ile ilişkili olmak'


def attain():
    s = yol('M14 94 L120 14 L226 94 Z', '#e2e8f0', OK_GRI, 2)
    s += yol('M104 26 L120 14 L136 26 L128 24 L120 30 L112 24 Z', '#fff', '#94a3b8', 1.5)
    s += yol('M40 90 Q70 80 72 66 Q76 52 98 44 Q108 40 112 30', cizgi_=SARI, k=2, ek=' stroke-dasharray="4 3"')
    s += cizgi(124, 14, 124, -0.5, KAHVE, 2) + yol('M124 0 L140 4 L124 9 Z', KIRMIZI)
    s += _cop_adam(114, 26, MAVI, 0.5)
    s += _isaret(170, 30, True, 9)
    return s, 'ulaşmak, erişmek, elde etmek'


def assumption():
    s = dik(40, 72, 160, 22, '#fff', SARI, 2, 3, ' stroke-dasharray="5 4"')
    s += yazi(120, 87, 'kabul: sürtünme yok', 9.5, SARI)
    s += yazi(214, 88, '?', 14, SARI, kalin=True)
    s += dik(96, 22, 48, 44, '#fff', MAVI, 2, 3)
    s += yazi(120, 44, 'F = m·a', 9, KOYU_MAVI) + yazi(120, 58, 'hesap', 9, KOYU_MAVI)
    s += ok(170, 46, 170, 66, OK_GRI, 2) + yazi(176, 40, 'bunun', 8.5, OK_GRI, 'start') + yazi(176, 50, 'üstüne', 8.5, OK_GRI, 'start')
    return s, 'varsayım'


def _goz(x, y):
    return (yol(f'M{x - 10} {y} Q{x} {y - 8} {x + 10} {y} Q{x} {y + 8} {x - 10} {y} Z', '#fff', GRI, 1.8)
            + daire(x, y, 3, GRI))


def aspect():
    s = f'<ellipse cx="80" cy="34" rx="22" ry="7" fill="{ACIK_MAVI}" stroke="{MAVI}" stroke-width="2"/>'
    s += yol('M58 34 V78 A22 7 0 0 0 102 78 V34', ACIK_MAVI, MAVI, 2)
    s += _goz(80, 10) + ok(80, 17, 80, 24, OK_GRI, 2)
    s += _goz(22, 58) + ok(32, 58, 52, 58, OK_GRI, 2)
    s += yazi(140, 30, 'üstten:', 9, OK_GRI, 'start') + daire(204, 26, 12, ACIK_MAVI, MAVI, 2)
    s += yazi(140, 72, 'yandan:', 9, OK_GRI, 'start') + dik(190, 56, 28, 34, ACIK_MAVI, MAVI, 2)
    return s, 'yön, boyut, görünüş'


def ascribe():
    s = yol('M14 94 L46 40 H62 L94 94 Z', '#d6d3d1', KAHVE, 2)
    s += yol('M48 40 Q44 22 56 26 Q58 8 70 16 Q82 6 84 22', cizgi_=OK_GRI, k=4)
    s += yol('M50 40 L54 52 L58 44 L60 40', ACIK_KIRMIZI, KIRMIZI, 1.5)
    s += _termometre(196, 92, 0.85)
    s += yazi(196, 18, 'ısınma', 9, KIRMIZI)
    s += yol('M176 54 Q130 26 92 42', cizgi_=KIRMIZI, k=2.5, ek=' stroke-dasharray="5 3"') + ok(100, 38, 90, 43, KIRMIZI, 2.5)
    s += yazi(134, 66, 'sebebi bu', 9.5, KIRMIZI, kalin=True)
    return s, 'atfetmek, -e bağlamak'


def ascertain():
    s = yazi(30, 66, '?', 34, '#94a3b8', kalin=True)
    s += ok(50, 54, 70, 54)
    for i, h in enumerate((22, 28, 18)):
        x = 80 + i * 22
        s += yol(f'M{x} 28 V78 Q{x} 86 {x + 7} 86 Q{x + 14} 86 {x + 14} 78 V28', cizgi_=MAVI, k=2)
        s += yol(f'M{x + 2} {84 - h} H{x + 12} V78 Q{x + 12} 84 {x + 7} 84 Q{x + 2} 84 {x + 2} 78 Z', ACIK_MAVI)
    s += ok(150, 54, 170, 54)
    s += _isaret(196, 50, True, 16) + yazi(196, 86, 'kesin', 10, YESIL, kalin=True)
    return s, 'kesin olarak belirlemek, tespit etmek'


def apparently():
    s = cizgi(14, 92, 120, 92, KAHVE, 2)
    s += yol('M30 92 L36 86 L42 92 M54 92 L60 85 L66 92 M80 92 L86 87 L92 92', cizgi_=KAHVE, k=1.5)
    s += bitki(66, 92, '#a16207', True, 1.1)
    s += yazi(44, 30, 'kuru toprak', 8.5, KAHVE)
    s += _cop_adam(178, 94, MAVI)
    s += yol('M196 46 Q232 46 232 30 Q232 12 200 12 Q166 12 166 30 Q166 42 182 46 L178 54 Z', '#fff', OK_GRI, 1.5)
    s += yazi(199, 26, 'susuz', 9, OK_GRI) + yazi(199, 38, 'kalmış galiba', 8.5, OK_GRI)
    s += ok(160, 70, 124, 70, OK_GRI, 2)
    return s, 'görünüşe göre, anlaşılan'


def apparatus():
    s = cizgi(14, 94, 226, 94, OK_GRI, 2)
    s += dik(30, 90, 36, 4, GRI) + cizgi(36, 90, 36, 14, GRI, 3) + cizgi(36, 30, 62, 30, GRI, 2.5)
    s += yol('M58 34 Q54 40 54 50 Q54 62 70 62 Q86 62 86 50 Q86 40 82 34 V22 H74 V34', ACIK_MAVI, MAVI, 2)
    s += yol('M62 82 Q70 66 78 82 Z', ACIK_SARI, SARI, 1.5) + dik(64, 82, 12, 8, ACIK_GRI, OK_GRI, 1.5)
    s += yol('M78 22 V12 H150 V40', cizgi_=OK_GRI, k=3)
    s += daire(150, 58, 20, '#fff', GRI, 2.5)
    s += cizgi(150, 58, 162, 46, KIRMIZI, 2.5) + daire(150, 58, 2.5, GRI)
    for a in range(5):
        r = math.pi * (0.9 - a * 0.2)
        s += cizgi(150 + 15 * math.cos(r), 58 - 15 * math.sin(r), 150 + 19 * math.cos(r), 58 - 19 * math.sin(r), GRI, 1.5)
    s += dik(142, 80, 16, 14, ACIK_GRI, OK_GRI, 1.5)
    s += yazi(200, 62, 'basınç', 9, OK_GRI)
    return s, 'düzenek, aparat, aygıt'


def anticipate():
    s = cizgi(10, 94, 230, 94, KAHVE, 2)
    s += _yagmur(46, 28, 1.0)
    s += ok(80, 34, 120, 34, OK_GRI, 2.5)
    s += _cop_adam(176, 94, MAVI)
    s += yol('M146 46 Q176 14 206 46 Z', ACIK_KIRMIZI, KIRMIZI, 2) + cizgi(176, 46, 176, 62, GRI, 2) + cizgi(176, 30, 176, 46, GRI, 1.5)
    s += yazi(176, 10, 'daha yağmadan', 9, OK_GRI)
    return s, 'öngörmek, beklemek'


def _kalp(x, y, b=1.0, dolgu=ACIK_KIRMIZI, renk=KIRMIZI):
    return yol(f'M{x} {y + 22 * b} C{x - 30 * b} {y + 2 * b} {x - 26 * b} {y - 22 * b} {x - 12 * b} {y - 20 * b} '
               f'C{x - 4 * b} {y - 19 * b} {x} {y - 12 * b} {x} {y - 10 * b} C{x} {y - 12 * b} {x + 4 * b} {y - 19 * b} {x + 12 * b} {y - 20 * b} '
               f'C{x + 26 * b} {y - 22 * b} {x + 30 * b} {y + 2 * b} {x} {y + 22 * b} Z', dolgu, renk, 2)


def analogous():
    s = _kalp(56, 50, 1.3)
    s += ok(46, 84, 20, 84, KIRMIZI, 2) + yazi(62, 88, 'kan', 8.5, KIRMIZI, 'start')
    s += yazi(116, 62, '≈', 30, YESIL, kalin=True)
    s += dik(160, 40, 34, 44, ACIK_MAVI, MAVI, 2, 3)
    s += cizgi(177, 40, 177, 20, GRI, 3) + cizgi(162, 20, 192, 20, GRI, 4)
    s += yol('M194 74 H214', cizgi_=MAVI, k=4) + ok(208, 74, 224, 74, MAVI, 2)
    s += yazi(177, 96, 'pompa', 9, KOYU_MAVI)
    return s, 'benzer, karşılık gelen, analog'


def acute():
    s = eksen(30, 92, 220, 12)
    s += yazi(24, 20, 'ağrı', 8.5, OK_GRI, 'end')
    s += yol('M30 90 H64 L72 18 L82 18 L90 90 H218', ACIK_KIRMIZI, KIRMIZI, 2.5)
    s += yazi(118, 34, 'ani, şiddetli,', 9.5, KIRMIZI, 'start') + yazi(118, 48, 'kısa sürer', 9.5, KIRMIZI, 'start')
    s += cizgi(100, 40, 88, 30, KIRMIZI, 1.5)
    s += yazi(200, 104 - 4, 'zaman', 8.5, OK_GRI)
    return s, 'akut, ani ve şiddetli'


def activate():
    s = yol('M30 88 Q14 64 28 46 Q30 60 38 58 Q34 40 48 28 Q46 50 56 56 Q62 70 50 88 Z', ACIK_SARI, SARI, 2)
    s += yazi(40, 100 - 2, 'ısı', 9, SARI)
    s += ok(66, 58, 90, 58)
    s += _disli(112, 58, 16, '#e2e8f0', '#94a3b8') + yazi(112, 92, 'durgun', 8.5, '#64748b')
    s += ok(136, 58, 160, 58)
    s += _disli(190, 58, 16, ACIK_YESIL, YESIL)
    s += yol('M168 30 A28 28 0 0 1 212 30', cizgi_=YESIL, k=2) + ok(206, 26, 214, 34, YESIL, 2)
    s += yazi(190, 92, 'çalışıyor', 8.5, YESIL)
    return s, 'etkinleştirmek, harekete geçirmek'


def accomplish():
    s = dik(30, 10, 110, 86, '#fff', OK_GRI, 2, 3)
    for i, t in enumerate(('motor', 'yakıt', 'iniş')):
        y = 30 + i * 24
        s += _isaret(48, y, True, 8) + yazi(62, y + 4, t, 10, GRI, 'start')
    s += cizgi(168, 92, 168, 20, KAHVE, 3) + yol('M168 20 L204 30 L168 40 Z', ACIK_YESIL, YESIL, 2)
    s += cizgi(150, 92, 190, 92, KAHVE, 2)
    s += yazi(176, 66, 'tamam', 10, YESIL, 'start', kalin=True)
    return s, 'başarmak, tamamlamak'


def abundance():
    s = dik(0, 46, 240, 52, ACIK_MAVI) + yol('M0 46 Q30 40 60 46 T120 46 T180 46 T240 46', cizgi_=MAVI, k=2)
    yer = ((20, 60, 1), (50, 72, -1), (84, 58, 1), (116, 80, 1), (146, 62, -1), (178, 76, 1), (210, 60, -1),
           (34, 86, 1), (70, 88, -1), (100, 66, -1), (160, 88, 1), (196, 90, -1), (226, 80, 1), (130, 92, -1))
    for x, y, d in yer:
        s += _balik(x, y, ACIK_SARI, SARI, 0.55, d)
    for x, y in ((70, 20), (130, 14), (186, 24)):
        s += yol(f'M{x - 12} {y} Q{x - 6} {y - 7} {x} {y} Q{x + 6} {y - 7} {x + 12} {y}', cizgi_=GRI, k=2)
    return s, 'bolluk'


RESIMLER_31O = [
    ('be-composed-of_prep', be_composed_of),
    ('be-capable-of_prep', be_capable_of),
    ('be-associated-with_prep', be_associated_with),
    ('attain_v', attain),
    ('assumption_n', assumption),
    ('aspect_n', aspect),
    ('ascribe_v', ascribe),
    ('ascertain_v', ascertain),
    ('apparently_adv', apparently),
    ('apparatus_n', apparatus),
    ('anticipate_v', anticipate),
    ('analogous_adj', analogous),
    ('acute_adj', acute),
    ('activate_v', activate),
    ('accomplish_v', accomplish),
    ('abundance_n', abundance),
]


# 31 Ara 16:08: aynı yazılışın ikinci anlamları; dosya adı cause-n.svg gibi (app.js IKINCI_ANLAM ile aynı)
IKINCI_ANLAM = {'cause_n', 'measure_n', 'estimate_n', 'range_v'}


def cause_n():
    # fiil hâlinde (cause_v) domino devrilir; ad hâlinde: hastalığın arkasındaki şey bulunur
    s = cizgi(150, 92, 226, 92, KAHVE, 2)
    s += _cop_adam(176, 92, GRI, 1.15)
    s += _termometre(212, 78, 0.85)
    s += yazi(170, 28, 'hasta', 9.5, KIRMIZI, kalin=True)
    # büyüteç altında bakteri
    s += daire(62, 50, 30, '#fff', OK_GRI, 3) + cizgi(84, 72, 100, 90, OK_GRI, 5)
    s += yol('M48 50 Q36 40 30 46 M48 50 Q38 58 32 62', cizgi_=YESIL, k=1.5)
    s += dik(46, 42, 34, 16, ACIK_YESIL, YESIL, 2, 8)
    s += daire(56, 50, 2, YESIL) + daire(70, 48, 2, YESIL)
    s += ok(146, 50, 102, 50, KIRMIZI, 3)
    s += yazi(124, 40, 'sebebi', 9.5, KIRMIZI, kalin=True)
    return s, 'neden, sebep (bir sonucun kaynağı)'


def measure_n():
    # ölçmek (measure_v) cetvel; ad hâlinde: sorunu azaltmak için alınan önlem
    s = dik(18, 44, 28, 40, ACIK_GRI, OK_GRI, 2) + dik(26, 30, 12, 16, ACIK_GRI, OK_GRI, 2)
    for x, y in ((34, 22), (46, 15), (60, 12)):
        s += daire(x, y, 6, '#64748b')
    s += yazi(32, 97, 'önce', 9.5, OK_GRI)
    s += ok(70, 60, 108, 60, MAVI, 3)
    s += yazi(89, 50, 'önlem', 10, MAVI, kalin=True)
    s += dik(132, 44, 28, 40, ACIK_GRI, OK_GRI, 2) + dik(140, 30, 12, 16, ACIK_GRI, OK_GRI, 2)
    s += dik(136, 22, 20, 10, ACIK_MAVI, MAVI, 2, 2)
    for i in range(3):
        s += cizgi(140 + i * 6, 23, 140 + i * 6, 31, MAVI, 1.2)
    s += yazi(146, 18, 'filtre', 8.5, MAVI, kalin=True)
    s += _isaret(206, 40, True, 11)
    s += yazi(146, 97, 'sonra', 9.5, MAVI)
    s += yazi(206, 66, 'temiz', 9.5, YESIL, kalin=True)
    return s, 'önlem, tedbir (çoğu kez: measures)'


def estimate_n():
    # fiil (estimate_v) kavanozdaki tanelerin kestirilmesi; ad hâlinde: elde edilen yaklaşık sayı
    s = eksen(30, 88, 220, 14)
    s += dik(62, 74, 40, 14, ACIK_YESIL, YESIL, 2)
    s += yazi(82, 68, '1,2 mn', 9.5, YESIL, kalin=True)
    s += yazi(82, 100, 'bilinen', 9.5, YESIL)
    s += dik(140, 22, 40, 66, ACIK_MAVI, MAVI, 2, ek=' stroke-dasharray="5 3"')
    s += yazi(160, 16, '≈ 8 mn?', 10, MAVI, kalin=True)
    s += yazi(160, 100, 'tahmin', 9.5, MAVI, kalin=True)
    return s, 'tahmin (yaklaşık sayı)'


def range_v():
    # ad (range_n) sayı doğrusundaki aralık; fiil: değer iki uç arasında değişir
    s = _termometre(40, 74, 0.12, MAVI)
    for i in range(3):
        a = i * math.pi / 3
        s += cizgi(68 - 8 * math.cos(a), 34 - 8 * math.sin(a), 68 + 8 * math.cos(a), 34 + 8 * math.sin(a), MAVI, 2)
    s += yazi(40, 98, '−5 °C', 10, MAVI, kalin=True)
    s += _termometre(200, 74, 0.92, KIRMIZI)
    s += _gunes(170, 26, 8)
    s += yazi(200, 98, '40 °C', 10, KIRMIZI, kalin=True)
    s += yol('M76 62 Q120 40 164 62', cizgi_=OK_GRI, k=2.5, ek=f' marker-end="url(#o{OK_GRI[1:]})" marker-start="url(#o{OK_GRI[1:]})"')
    s += yazi(120, 76, 'arasında', 10, GRI, kalin=True)
    s += yazi(120, 90, 'değişir', 10, GRI, kalin=True)
    return s, 'değişmek, arasında olmak'


RESIMLER_31Q = [
    ('cause_n', cause_n), ('measure_n', measure_n), ('estimate_n', estimate_n), ('range_v', range_v),
]

# id → (dosya adı, çizen fonksiyon); app.js'teki RESIMLI ile aynı sırada
RESIMLER = [
    ('produce_v', produce), ('store_v', store), ('reduce_v', reduce), ('atmosphere_term', atmosphere), ('resist_v', resist),
    ('protect_v', protect), ('cell_term', cell), ('convert_v', convert), ('gradual_adj', gradual), ('harmful_adj', harmful),
    ('detect_v', detect), ('expose_v', expose), ('survive_v', survive), ('virus_term', virus), ('measure_v', measure),
    ('increase_v', increase), ('replace_v', replace), ('molecule_term', molecule), ('gene_term', gene), ('scarce_adj', scarce),
    ('source_n', source), ('sample_n', sample), ('particle_term', particle), ('pressure_term', pressure), ('remove_v', remove),
    ('steady_adj', steady), ('react_v', react), ('limit_v', limit), ('prevent_v', prevent), ('spread_v', spread),
    ('consume_v', consume), ('glacier_term', glacier), ('abrupt_adj', abrupt), ('compound_term', compound), ('habitat_term', habitat),
    ('eliminate_v', eliminate), ('separate_v', separate), ('bacterium_term', bacterium), ('vaccine_term', vaccine), ('combine_v', combine),
    ('fragment_term', fragment), ('extinct_term', extinct), ('exceed_v', exceed),
] + RESIMLER_30A + RESIMLER_30B + RESIMLER_30C + RESIMLER_30D + RESIMLER_30E + RESIMLER_30F + RESIMLER_31A + RESIMLER_31C + RESIMLER_31D + RESIMLER_31E + RESIMLER_31F + RESIMLER_31G + RESIMLER_31H + RESIMLER_31I + RESIMLER_31J + RESIMLER_31K + RESIMLER_31L + RESIMLER_31M + RESIMLER_31N + RESIMLER_31O + RESIMLER_31Q

OK_RENKLERI = (OK_GRI, KIRMIZI, SARI, MAVI, YESIL, '#0369a1', KAHVE)


def isaretler(govde):
    return ''.join(
        f'<marker id="o{r[1:]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
        f'<path d="M0 0L10 5L0 10z" fill="{r}"/></marker>'
        for r in OK_RENKLERI if f'url(#o{r[1:]})' in govde)


def svg(kelime, govde, etiket):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 120" role="img" aria-label="{esc(kelime)}: {esc(etiket)}">'
            f'<title>{esc(kelime)}</title><defs>{isaretler(govde)}</defs>{govde}'
            f'<text x="120" y="114" font-size="{etiket_boyu(etiket)}" text-anchor="middle" fill="#334155" font-family="sans-serif">{esc(etiket)}</text></svg>\n')


def etiket_boyu(etiket):
    # 240 birimlik genişliğe sığsın: 12,5 boyda yaklaşık 36 harf sığar
    return 12.5 if len(etiket) <= 36 else round(max(10.5, 12.5 * 36 / len(etiket)), 1)


def main():
    HEDEF.mkdir(parents=True, exist_ok=True)
    yazilis = {x['id']: x['w'] for x in json.loads((HEDEF.parent.parent / 'data' / 'kelimeler.json').read_text(encoding='utf-8'))}
    for kimlik, f in RESIMLER:
        sonuc = f()
        govde, etiket = sonuc[0], sonuc[-1]
        dosya = kimlik.rsplit('_', 1)[0]  # so-that_conj → so-that.svg (app.js resimAd ile aynı)
        if kimlik in IKINCI_ANLAM:
            dosya += '-' + kimlik.rsplit('_', 1)[1]  # cause_n → cause-n.svg
        (HEDEF / f'{dosya}.svg').write_text(svg(yazilis.get(kimlik, dosya), govde, etiket), encoding='utf-8')
    print(len(RESIMLER), 'resim yazıldı:', HEDEF)


if __name__ == '__main__':
    main()
