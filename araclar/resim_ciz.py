"""Hikâye kapak resimleri (SVG). Çalıştır: python -I araclar/resim_ciz.py
Aynı adla .jpg konursa (ör. site/resimler/hikaye/h01.jpg) uygulama onu gösterir."""
import pathlib
import random

HEDEF = pathlib.Path(__file__).resolve().parent.parent / 'site' / 'resimler' / 'hikaye'


def rect(x, y, w, h, f, ek=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"{ek}/>'


def daire(x, y, r, f, ek=''):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"{ek}/>'


def elips(x, y, rx, ry, f, ek=''):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}"{ek}/>'


def yol(d, f='none', s=None, k=0, ek=''):
    c = f' stroke="{s}" stroke-width="{k}" stroke-linecap="round" stroke-linejoin="round"' if s else ''
    return f'<path d="{d}" fill="{f}"{c}{ek}/>'


def gok(ust, alt, kimlik='g'):
    return (f'<defs><linearGradient id="{kimlik}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ust}"/>'
            f'<stop offset="1" stop-color="{alt}"/></linearGradient></defs>' + rect(0, 0, 640, 360, f'url(#{kimlik})'))


def isik(x, y, r, renk, kimlik, guc=0.9):
    return (f'<radialGradient id="{kimlik}"><stop offset="0" stop-color="{renk}" stop-opacity="{guc}"/>'
            f'<stop offset="1" stop-color="{renk}" stop-opacity="0"/></radialGradient>' + daire(x, y, r, f'url(#{kimlik})'))


def yildizlar(n, tohum, alt=200):
    r = random.Random(tohum)
    return ''.join(daire(r.randint(8, 632), r.randint(8, alt), r.choice([1, 1, 1.6, 2]), '#fff', f' opacity="{r.uniform(.35, .9):.2f}"') for _ in range(n))


def kisi(x, y, boy, renk):
    """Ayakta duran insan silueti; (x, y) ayakların ortası."""
    b = boy / 100
    return (f'<g transform="translate({x} {y}) scale({b})" fill="{renk}"><circle cx="0" cy="-86" r="13"/>'
            '<path d="M-17 -68 Q0 -76 17 -68 L20 -30 L11 -30 L12 0 L3 0 L0 -26 L-3 0 L-12 0 L-11 -30 L-20 -30 Z"/></g>')


def h01():  # üç vuruş: gece, eski ev, kapı
    s = gok('#0b1026', '#2b2a5e') + yildizlar(60, 1) + isik(540, 70, 80, '#fef3c7', 'ay', .5) + daire(540, 70, 30, '#fef3c7')
    s += rect(0, 300, 640, 60, '#0d0f1f')
    s += yol('M150 170 L300 70 L450 170 Z', '#1c1533') + rect(178, 168, 244, 134, '#2a2147')
    s += rect(372, 92, 26, 50, '#1c1533')
    s += isik(225, 215, 70, '#fbbf24', 'pen', .45) + rect(202, 196, 48, 44, '#fbbf24') + yol('M226 196 V240 M202 218 H250', s='#2a2147', k=4)
    s += rect(350, 196, 48, 44, '#0f0c22') + rect(276, 210, 50, 92, '#120e24') + daire(315, 258, 3.5, '#b45309')
    for i, r in enumerate((18, 34, 50)):
        s += yol(f'M{338 + r * .5} {256 - r} Q{338 + r} 256 {338 + r * .5} {256 + r * .7}', s='#f87171', k=4, ek=f' opacity="{1 - i * .25}"')
    s += yol('M40 302 Q30 230 62 200 M62 200 Q70 170 58 140 M62 205 Q90 190 98 165', s='#0d0f1f', k=9)
    return s


def h02():  # uyan: karanlık odada kırmızı ışıklı robot
    s = gok('#111827', '#1f2937') + rect(0, 278, 640, 82, '#0b0f17')
    s += rect(430, 50, 140, 120, '#1e3a5f') + yol('M500 50 V170 M430 110 H570', s='#111827', k=6) + daire(538, 80, 13, '#e2e8f0')
    s += rect(40, 210, 250, 70, '#374151') + rect(30, 150, 20, 130, '#4b5563') + rect(52, 188, 70, 28, '#d1d5db', ' rx="12"')
    s += yol('M100 214 Q190 180 290 210 L290 250 L100 250 Z', '#334e68') + daire(92, 186, 20, '#8d6e63') + yol('M72 184 Q78 158 108 170', '#2d1b12')
    s += isik(390, 150, 130, '#ef4444', 'k', .55)
    s += rect(352, 176, 80, 96, '#cbd5e1', ' rx="22"') + rect(356, 110, 72, 58, '#e2e8f0', ' rx="20"')
    s += rect(368, 126, 48, 26, '#0f172a', ' rx="10"') + daire(382, 139, 6, '#f87171') + daire(402, 139, 6, '#f87171')
    s += yol('M392 110 V92', s='#94a3b8', k=4) + daire(392, 87, 7, '#ef4444') + daire(392, 212, 10, '#ef4444')
    s += yol('M352 200 Q326 220 322 248 M432 200 Q458 218 460 248', s='#cbd5e1', k=11) + daire(372, 280, 13, '#475569') + daire(412, 280, 13, '#475569')
    return s


def h03():  # yeşil ışık: köy, dere, ateş böcekleri
    s = gok('#04121f', '#12343b') + yildizlar(50, 3, 150)
    s += yol('M0 210 Q120 150 250 200 T640 180 V360 H0 Z', '#0b2a26') + yol('M0 260 Q180 220 330 265 T640 250 V360 H0 Z', '#08201c')
    s += yol('M400 250 Q330 300 420 360 L520 360 Q420 300 440 250 Z', '#1d4e63')
    for x, y, w in ((70, 190, 58), (150, 178, 46)):
        s += rect(x, y, w, 34, '#06150f') + yol(f'M{x - 6} {y} L{x + w / 2} {y - 26} L{x + w + 6} {y} Z', '#06150f')
    s += kisi(230, 332, 92, '#020806') + kisi(274, 334, 74, '#020806')
    r = random.Random(33)
    for i in range(22):
        x, y = r.randint(300, 610), r.randint(120, 300)
        s += isik(x, y, r.randint(11, 20), '#a3e635', f'b{i}', .7) + daire(x, y, 3, '#ecfccb')
    return s


def h04():  # sessiz gölet: yeşil su, kurbağa, numune şişesi
    s = gok('#fde68a', '#a7d8c9') + daire(530, 66, 34, '#fbbf24')
    s += yol('M0 170 Q160 120 320 165 T640 150 V360 H0 Z', '#5b8c3e') + elips(320, 265, 300, 90, '#3f6212') + elips(320, 258, 270, 74, '#65a30d')
    r = random.Random(4)
    for _ in range(70):
        s += daire(r.randint(80, 560), r.randint(205, 310), r.randint(2, 6), '#84cc16', ' opacity=".7"')
    s += elips(230, 270, 78, 24, '#14532d')
    s += elips(230, 244, 44, 28, '#22c55e') + daire(212, 216, 13, '#22c55e') + daire(248, 216, 13, '#22c55e')
    s += daire(212, 214, 7, '#fff') + daire(248, 214, 7, '#fff') + daire(212, 215, 3.5, '#052e16') + daire(248, 215, 3.5, '#052e16')
    s += yol('M212 250 Q230 262 248 250', s='#052e16', k=4)
    s += yol('M430 150 H466 V176 L482 196 V286 Q482 298 470 298 H426 Q414 298 414 286 V196 L430 176 Z', '#e0f2fe', ek=' opacity=".85"')
    s += yol('M418 220 H478 V284 Q478 294 468 294 H428 Q418 294 418 284 Z', '#84cc16') + rect(428, 138, 40, 16, '#0f766e', ' rx="4"')
    for x in (60, 82, 104, 560, 584):
        s += yol(f'M{x} 300 Q{x - 6} 240 {x + 4} 200', s='#365314', k=5) + elips(x + 4, 196, 6, 18, '#7c2d12')
    return s


def h05():  # telefondaki ses: telefon ve iki ses dalgası
    s = gok('#1e1b4b', '#4c1d95') + yildizlar(25, 5, 120)
    s += rect(255, 40, 130, 280, '#0f172a', ' rx="24"') + rect(265, 62, 110, 236, '#1e293b', ' rx="10"') + rect(298, 48, 44, 7, '#334155', ' rx="3"')
    s += daire(320, 130, 34, '#f9a8d4') + daire(308, 124, 4, '#1e293b') + daire(332, 124, 4, '#1e293b') + yol('M306 148 Q320 138 334 148', s='#1e293b', k=4)
    s += daire(294, 262, 17, '#22c55e') + daire(346, 262, 17, '#ef4444')
    r = random.Random(55)
    for i in range(18):
        h = r.randint(14, 92)
        s += rect(24 + i * 12, 180 - h / 2, 6, h, '#f0abfc', ' rx="3"')
        s += rect(404 + i * 12, 180 - h / 2, 6, h, '#67e8f9', ' rx="3"')
    s += yol('M292 196 h56 M300 210 h40', s='#64748b', k=6)
    return s


def h06():  # çıkış yolu: mağara, yarasalar, turuncu gökyüzü
    s = rect(0, 0, 640, 360, '#1c1410') + isik(470, 130, 190, '#fb923c', 'c', .8)
    s += yol('M425 70 L515 62 L540 140 L505 215 L435 200 L408 130 Z', '#fdba74') + daire(474, 172, 22, '#fde68a')
    s += yol('M0 0 H640 V40 L600 90 L575 35 L530 70 L505 30 L440 65 L380 25 L350 110 L320 30 L250 60 L220 130 L190 40 L120 70 L90 150 L60 60 L0 90 Z', '#2c1f18')
    s += yol('M0 360 V250 L70 290 L130 240 L190 310 L300 280 L380 330 L460 260 L540 300 L640 240 V360 Z', '#2c1f18')
    r = random.Random(6)
    for i in range(14):
        x, y, b = 130 + i * 23 + r.randint(-10, 10), 235 - i * 7 + r.randint(-24, 24), 1.25 - i * .05
        s += (f'<g transform="translate({x} {y}) scale({b:.2f})" fill="#0a0705"><path d="M0 0 Q-10 -14 -28 -6 Q-20 -4 -20 3 Q-13 -2 -10 5 Q-5 0 0 7 '
              'Q5 0 10 5 Q13 -2 20 3 Q20 -4 28 -6 Q10 -14 0 0 Z"/><path d="M-4 -3 L-3 -10 L0 -5 L3 -10 L4 -3 Z"/></g>')
    s += kisi(88, 322, 96, '#050302') + daire(88, 228, 6, '#fef9c3') + yol('M92 228 L190 196 L190 250 Z', '#fef9c3', ek=' opacity=".18"')
    return s


def h07():  # buzun altındaki ses: buzul, matkap, gizli göl, telsiz dalgaları
    s = gok('#0c4a6e', '#bae6fd') + yildizlar(20, 7, 80)
    s += yol('M0 150 L90 70 L170 140 L260 60 L370 150 L470 80 L560 140 L640 90 V200 H0 Z', '#e0f2fe')
    s += rect(0, 172, 640, 110, '#7dd3fc') + rect(0, 172, 640, 16, '#f0f9ff') + rect(0, 282, 640, 78, '#475569')
    s += yol('M110 282 Q200 236 330 250 Q470 236 540 282 Z', '#0369a1')
    s += yol('M196 172 L226 70 L256 172 M207 134 H245 M214 108 H238', s='#334155', k=7) + yol('M226 70 V240', s='#1f2937', k=4) + yol('M218 240 L234 240 L226 256 Z', '#1f2937')
    s += yol('M330 172 l20 24 l-12 18 l22 30 M350 196 l26 8', s='#0c4a6e', k=3)
    s += rect(420, 150, 42, 24, '#b91c1c', ' rx="4"') + yol('M452 150 L468 118', s='#1f2937', k=3)
    for r in (16, 30, 44):
        s += yol(f'M{470 + r * .4} {118 - r} Q{470 + r * 1.3} 118 {470 + r * .4} {118 + r * .6}', s='#f43f5e', k=4)
    s += kisi(172, 176, 46, '#1e293b') + kisi(288, 176, 46, '#1e293b')
    return s


def h08():  # gece nöbeti: mor ışık, petri kapları
    s = gok('#0f0a1f', '#27154a') + isik(320, 90, 250, '#a855f7', 'm', .55)
    s += rect(240, 30, 160, 26, '#4c1d95', ' rx="10"') + rect(254, 50, 132, 10, '#e9d5ff') + yol('M254 60 L150 270 H490 L386 60 Z', '#c084fc', ek=' opacity=".16"')
    s += rect(0, 270, 640, 90, '#1f1433') + rect(0, 266, 640, 10, '#3b2a5c')
    for i, x in enumerate((130, 225, 320, 415, 510)):
        bos = i == 3
        s += elips(x, 250, 42, 17, '#ddd6fe', ' opacity=".9"') + elips(x, 247, 34, 12, '#fde68a' if not bos else '#94a3b8')
        for dx, dy, r in ((-12, -2, 5), (6, 3, 4), (15, -3, 3), (-1, -4, 3)):
            if not bos:
                s += daire(x + dx, 247 + dy, r, '#b45309')
        if not bos:
            s += isik(x, 286, 16, '#f0abfc', f'n{i}', 1) + daire(x, 286, 4, '#fdf4ff')
    s += yol('M560 150 H604 M560 150 Q556 200 582 200 Q608 200 604 150', s='#e2e8f0', k=4) + yol('M572 136 q-8 -12 2 -22 M590 136 q-8 -12 2 -22', s='#cbd5e1', k=3)
    s += rect(30, 90, 80, 160, '#312e81', ' rx="6"') + rect(40, 100, 60, 90, '#1e1b4b') + daire(96, 210, 5, '#c4b5fd')
    return s


def h09():  # şehir karardı: kuzey ışıkları ve karanlık binalar
    s = gok('#020617', '#0f2942') + yildizlar(70, 9, 190)
    s += ('<defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22c55e" stop-opacity="0"/>'
          '<stop offset=".7" stop-color="#4ade80" stop-opacity=".75"/><stop offset="1" stop-color="#a7f3d0" stop-opacity="0"/></linearGradient></defs>')
    s += yol('M20 30 Q140 90 250 40 T470 60 T630 20 L630 150 Q520 210 420 170 T230 190 T20 160 Z', 'url(#a)')
    s += yol('M80 10 Q200 60 330 20 T600 40 L600 90 Q480 140 360 100 T80 110 Z', 'url(#a)', ek=' opacity=".6"')
    r = random.Random(99)
    x = 0
    while x < 640:
        w, h = r.randint(34, 66), r.randint(70, 165)
        s += rect(x, 330 - h, w, h, '#030712')
        for yy in range(330 - h + 12, 310, 18):
            for xx in range(x + 7, x + w - 10, 14):
                s += rect(xx, yy, 6, 8, '#1e293b')
        x += w + 4
    s += rect(0, 328, 640, 32, '#030712')
    s += rect(286, 214, 74, 116, '#0b1220') + rect(316, 228, 14, 38, '#ef4444') + rect(304, 240, 38, 14, '#ef4444') + isik(323, 247, 62, '#f87171', 'h', .5)
    return s


def h10():  # altıncı kişi: kutup istasyonu, ışıklı pencereler, ayak izleri
    s = gok('#0b1220', '#1e3a5f') + yildizlar(60, 10)
    s += yol('M0 250 Q150 210 300 250 T640 235 V360 H0 Z', '#cbd5e1')
    s += rect(150, 150, 270, 92, '#b45309', ' rx="14"') + rect(150, 144, 270, 16, '#e2e8f0', ' rx="8"')
    for x in (174, 224, 274, 324):
        s += isik(x + 16, 196, 34, '#fde68a', f'w{x}', .55) + rect(x, 182, 32, 28, '#fde68a', ' rx="6"')
    s += rect(374, 180, 30, 62, '#3f1d0b', ' rx="5"') + yol('M180 242 V268 M390 242 V268', s='#475569', k=9)
    s += yol('M420 120 V60 M404 74 H436 M410 90 H430', s='#94a3b8', k=4) + daire(420, 56, 5, '#ef4444')
    for i in range(7):
        s += elips(420 + i * 26, 278 + i * 9 + (6 if i % 2 else -6), 8, 5, '#64748b')
    s += kisi(598, 342, 84, '#111827')
    r = random.Random(100)
    for _ in range(90):
        s += daire(r.randint(0, 640), r.randint(0, 360), r.choice([1.5, 2, 2.5]), '#f8fafc', ' opacity=".75"')
    return s


if __name__ == '__main__':
    HEDEF.mkdir(parents=True, exist_ok=True)
    for f in (h01, h02, h03, h04, h05, h06, h07, h08, h09, h10):
        (HEDEF / f'{f.__name__}.svg').write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 360" width="640" height="360">' + f() + '</svg>\n', encoding='utf-8')
    print('10 resim yazıldı:', HEDEF)
