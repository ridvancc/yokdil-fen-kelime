# veri/dersler.txt, veri/okuma.txt ve veri/sozluk.txt dosyalarını denetler, site/data/ altına JSON üretir.
# Çalıştırma:  python -I -X utf8 araclar/okuma_uret.py          (yalnız denetim)
#              python -I -X utf8 araclar/okuma_uret.py --yaz    (denetim + yazma)
import json
import pathlib
import re
import sys

KOK = pathlib.Path(__file__).resolve().parent.parent
SOZCUK = re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)?")
hatalar = []


def satirlar(ad):
    return (KOK / 'veri' / ad).read_text(encoding='utf-8').splitlines()


def soru_coz(satir, yer):
    p = [x.strip() for x in satir[2:].split('|')]
    return p if len(p) >= 4 else hatalar.append(f'{yer}: soru eksik: {satir[:60]}')


def dersler():
    liste, d = [], None
    for no, s in enumerate(satirlar('dersler.txt'), 1):
        yer = f'dersler.txt:{no}'
        s = s.strip()
        if s.startswith('@ders '):
            kimlik, baslik, ozet = [x.strip() for x in s[6:].split('|', 2)]
            d = {'id': kimlik, 'baslik': baslik, 'ozet': ozet, 'bloklar': [], 'sorular': []}
            liste.append(d)
        elif not s or d is None:
            continue
        elif s.startswith('# '):
            d['bloklar'].append(['b', s[2:]])
        elif s.startswith('> '):
            if '||' not in s:
                hatalar.append(f'{yer}: örnekte çeviri yok')
                continue
            en, tr = [x.strip() for x in s[2:].split('||', 1)]
            d['bloklar'].append(['o', en, tr])
        elif s.startswith('! '):
            d['bloklar'].append(['u', s[2:]])
        elif s.startswith('? '):
            p = soru_coz(s, yer)
            if p:
                secenekler = p[1:-1]
                if len(set(secenekler)) != 3:
                    hatalar.append(f'{yer}: üç farklı şık olmalı')
                d['sorular'].append({'s': p[0], 'd': secenekler[0], 'y': secenekler[1:], 'a': p[-1]})
        else:
            d['bloklar'].append(['p', s])
    for d in liste:
        if len(d['sorular']) < 3 or not d['bloklar']:
            hatalar.append(f"{d['id']}: anlatım ya da en az 3 soru eksik")
    return liste


def parcalar():
    liste, m, yeni = [], None, True
    for no, s in enumerate(satirlar('okuma.txt'), 1):
        yer = f'okuma.txt:{no}'
        s = s.strip()
        if s.startswith('@parca '):
            kimlik, seviye, baslik = [x.strip() for x in s[7:].split('|', 2)]
            m = {'id': kimlik, 'seviye': int(seviye), 'baslik': baslik, 'paragraflar': [], 'sorular': []}
            liste.append(m)
            yeni = True
        elif not s:
            yeni = True
        elif m is None or s.startswith('#'):
            continue
        elif s.startswith('? '):
            p = soru_coz(s, yer)
            if p:
                cumle = sum(len(x) for x in m['paragraflar'])
                kanit = int(p[-1])
                if not 1 <= kanit <= cumle:
                    hatalar.append(f'{yer}: kanıt cümlesi {kanit} yok')
                m['sorular'].append({'s': p[0], 'd': p[1], 'y': p[2:-1], 'k': kanit})
        elif '||' in s:
            if yeni:
                m['paragraflar'].append([])
                yeni = False
            m['paragraflar'][-1].append([x.strip() for x in s.split('||', 1)])
        else:
            hatalar.append(f'{yer}: çevirisi olmayan satır')
    for m in liste:
        if len(m['sorular']) < 2:
            hatalar.append(f"{m['id']}: en az 2 soru olmalı")
    return liste


def sozluk_oku():
    d = {}
    for no, s in enumerate(satirlar('sozluk.txt'), 1):
        if not s.strip() or s.startswith('#'):
            continue
        for parca in s.split('|'):
            if not parca.strip():
                continue
            if '=' not in parca:
                hatalar.append(f'sozluk.txt:{no}: "=" yok: {parca[:40]}')
                continue
            k, v = [x.strip() for x in parca.split('=', 1)]
            d.setdefault(k.lower().replace('’', "'"), v)
    return d


def main():
    d, m, ek = dersler(), parcalar(), sozluk_oku()
    liste = json.loads((KOK / 'site' / 'data' / 'kelimeler.json').read_text(encoding='utf-8'))
    ana = {}
    for w in liste:
        ana.setdefault(w['w'].lower(), []).append(w)
    sozluk, eksik = {}, set()
    for parca in m:
        metin = [c[0] for p in parca['paragraflar'] for c in p]
        if parca['seviye'] == 3:  # 1. ve 2. seviyede sorular Türkçe, 3'te sınavdaki gibi İngilizce
            for q in parca['sorular']:
                metin += [q['s'], q['d']] + q['y']
        for cumle in metin:
            for t in SOZCUK.findall(cumle):
                k = t.lower().replace('’', "'")
                kayit = ana.get(k)
                if k in ek:
                    sozluk[k] = [ek[k]]
                    if kayit:
                        sozluk[k].append(kayit[0]['id'])
                elif kayit:
                    sozluk[k] = [kayit[0]['tr'], kayit[0]['id']]
                else:
                    eksik.add(k)
    if eksik:
        hatalar.append('sözlükte anlamı olmayan: ' + ' '.join(sorted(eksik)))
    if hatalar:
        print('\n'.join(hatalar))
        return 1
    for s in (1, 2, 3):
        boy = [sum(len(SOZCUK.findall(c[0])) for p in x['paragraflar'] for c in p) for x in m if x['seviye'] == s]
        print(f'Seviye {s}: {len(boy)} parça, {min(boy)}-{max(boy)} kelime')
    print(f'{len(d)} ders, {sum(len(x["sorular"]) for x in d)} ders sorusu, sözlükte {len(sozluk)} biçim')
    if '--yaz' in sys.argv:
        for ad, veri in (('dersler.json', d), ('okuma.json', {'parcalar': m, 'sozluk': sozluk})):
            (KOK / 'site' / 'data' / ad).write_text(json.dumps(veri, ensure_ascii=False, separators=(',', ':')), encoding='utf-8', newline='\n')
        print('yazıldı: site/data/dersler.json, site/data/okuma.json')
    return 0


sys.exit(main())
