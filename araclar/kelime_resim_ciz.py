# Sık çıkan kelimelerin kart resimlerini çizer: site/resimler/kelime/*.svg
# Çalıştırma:  python3 -I araclar/kelime_resim_ciz.py
# Bütün çizimler bu projede kodla yapıldı; dış kaynaktan resim yok.
# Üslup: resim denemesindeki 20 çizimle aynı (240x120, düz renkler, altta tek satır Türkçe etiket).
# Her resim tek bir fikri gösterir; resmin içindeki yazılar birkaç kelimeyi geçmez.
# Liste site/app.js içindeki RESIMLI dizisiyle aynı olmalı (testler denetler).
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
    s += yazi(70, 104 - 8, 'buldu!', 0.1, '#fff')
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
    s += yazi(180, 102, 'yeni madde', 9.5, YESIL)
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
]

OK_RENKLERI = (OK_GRI, KIRMIZI, SARI, MAVI, YESIL, '#0369a1')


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
    for kimlik, f in RESIMLER:
        sonuc = f()
        govde, etiket = sonuc[0], sonuc[-1]
        kelime = kimlik.rsplit('_', 1)[0]
        (HEDEF / f'{kelime}.svg').write_text(svg(kelime, govde, etiket), encoding='utf-8')
    print(len(RESIMLER), 'resim yazıldı:', HEDEF)


if __name__ == '__main__':
    main()
