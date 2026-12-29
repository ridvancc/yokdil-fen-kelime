# veri/dersler.txt, okuma.txt, hikaye*.txt, haberler.txt ve sozluk.txt dosyalarını denetler, site/data/ altına JSON üretir.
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


ALISTIRMA_BOLUM = {'baglac', 'baglac_zitlik', 'baglac_sebep', 'baglac_amac', 'baglac_kosul', 'baglac_zaman', 'baglac_ekleme', 'baglac_benzer', 'kelime', 'edat', 'dilbilgisi', 'cloze', 'tamamlama', 'ceviri_it', 'ceviri_ti', 'paragraf', 'bozan', 'okuma'}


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
        elif s.startswith('= '):
            yol, _, alt = [x.strip() for x in s[2:].partition('|')]
            if not re.fullmatch(r'[a-z0-9_-]+(/[a-z0-9_-]+)*\.svg', yol) or not (KOK / 'site' / 'resimler' / yol).is_file():
                hatalar.append(f'{yer}: resim yok ya da adı geçersiz: {yol}')
            elif not alt:
                hatalar.append(f'{yer}: resmin açıklaması (alt metni) yok')
            else:
                d['bloklar'].append(['r', yol, alt])
        elif s.startswith('& '):
            # Alıştırma düğmesi: "& bölüm | soru sayısı | düğme yazısı"
            parca = [x.strip() for x in s[2:].split('|')]
            if len(parca) != 3 or parca[0] not in ALISTIRMA_BOLUM or not parca[1].isdigit() or not 3 <= int(parca[1]) <= 10 or not parca[2]:
                hatalar.append(f'{yer}: alıştırma satırı "& bölüm | 3-10 | yazı" biçiminde olmalı')
            else:
                d['bloklar'].append(['a', parca[0], int(parca[1]), parca[2]])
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


def metin_blogu(dosya, no, s, hedef, durum, cevrili):
    """Hikâye bölümü ve haber için ortak satır okuyucu: paragraf, [n] kanıt işareti, soru."""
    yer = f'{dosya}:{no}'
    if not s:
        durum['yeni'] = True
    elif s.startswith('? '):
        p = soru_coz(s, yer)
        if p:
            if len(set(p[1:])) != 3:
                hatalar.append(f'{yer}: üç farklı şık olmalı')
            sira = len(hedef['sorular']) + 1
            if sira not in durum['kanit']:
                hatalar.append(f'{yer}: [{sira}] işaretli kanıt cümlesi yok')
            hedef['sorular'].append({'s': p[0], 'd': p[1], 'y': p[2:], 'k': durum['kanit'].get(sira, 1)})
    elif '||' in s:
        isaretler = []
        while re.match(r'\[\d\]', s):
            isaretler.append(int(s[1]))
            s = s[3:].strip()
        if durum['yeni']:
            hedef['paragraflar'].append([])
            durum['yeni'] = False
        hedef['paragraflar'][-1].append([x.strip() for x in s.split('||', 1)])
        sayi = sum(len(x) for x in hedef['paragraflar'])
        for i in isaretler:
            durum['kanit'][i] = sayi
    else:
        hatalar.append(f'{yer}: çevirisi olmayan satır')


def hikayeler():
    liste = []
    for yol in sorted((KOK / 'veri').glob('hikaye*.txt')):
        h = b = None
        durum = {'yeni': True, 'kanit': {}}
        for no, s in enumerate(satirlar(yol.name), 1):
            s = s.strip()
            if s.startswith('@hikaye '):
                kimlik, seviye, simge, tur, ad, baslik, merak = [x.strip() for x in s[8:].split('|', 6)]
                h = {'id': kimlik, 'seviye': seviye, 'simge': simge, 'tur': tur, 'ad': ad, 'baslik': baslik, 'merak': merak, 'bolumler': []}
                liste.append(h)
                b = None
            elif s.startswith('@bolum '):
                ad, baslik = [x.strip() for x in s[7:].split('|', 1)]
                b = {'id': f"{h['id']}-{len(h['bolumler']) + 1}", 'ad': ad, 'baslik': baslik, 'paragraflar': [], 'sorular': []}
                h['bolumler'].append(b)
                durum = {'yeni': True, 'kanit': {}}
            elif s.startswith('#') or b is None:
                continue
            else:
                metin_blogu(yol.name, no, s, b, durum, True)
    seviyeler = ['A1', 'A2', 'B1', 'B2']
    hikaye_sorulari(liste)
    for h in liste:
        if h['seviye'] not in seviyeler or not h['bolumler'] or len(h['bolumler']) > 9:
            hatalar.append(f"{h['id']}: seviye ya da bölüm sayısı hatalı")
        for b in h['bolumler']:
            if not b['paragraflar']:
                hatalar.append(f"{b['id']}: metin eksik")
    if len({h['id'] for h in liste}) != len(liste):
        hatalar.append('yinelenen hikâye kimliği')
    liste.sort(key=lambda h: (seviyeler.index(h['seviye']) if h['seviye'] in seviyeler else 9, h['id']))
    return liste


def hikaye_sorulari(liste):
    """hikaye_sorular.txt: her bölüme ara (3) + bölüm sonu (3) soru, her hikâyeye 3 son soru. Sorular İngilizce."""
    bolum = {b['id']: b for h in liste for b in h['bolumler']}
    hk = {h['id']: h for h in liste}
    for h in liste:
        h['son'] = []
        for b in h['bolumler']:
            b['sorular'], b['ara'] = [], 0
    hedef = None
    for no, s in enumerate(satirlar('hikaye_sorular.txt'), 1):
        yer = f'hikaye_sorular.txt:{no}'
        s = s.strip()
        if s.startswith('@b '):
            kimlik, ara = s[3:].split()
            hedef = bolum.get(kimlik)
            if hedef:
                hedef['ara'] = int(ara)
            else:
                hatalar.append(f'{yer}: bölüm yok: {kimlik}')
        elif s.startswith('@son '):
            h = hk.get(s[5:].strip())
            hedef = {'sorular': h['son']} if h else None
        elif s.startswith('? ') and hedef is not None:
            p = [x.strip() for x in s[2:].split('|')]
            k = int(p.pop()) if p[-1].isdigit() else None
            if len(p) != 4 or len(set(p[1:])) != 3:
                hatalar.append(f'{yer}: soru ve 3 farklı şık olmalı')
                continue
            q = {'s': p[0], 'd': p[1], 'y': p[2:]}
            if k:
                q['k'] = k
            hedef['sorular'].append(q)
    for h in liste:
        if len(h['son']) != 3:
            hatalar.append(f"{h['id']}: 3 son soru olmalı")
        for b in h['bolumler']:
            n, ara = sum(len(p) for p in b['paragraflar']), b['ara']
            q = b['sorular']
            if len(q) != 6 or not 0 < ara < n:
                hatalar.append(f"{b['id']}: 6 soru ve geçerli bir ara noktası olmalı")
            elif not all(1 <= x.get('k', 0) <= ara for x in q[:3]) or not all(ara < x.get('k', 0) <= n for x in q[3:]):
                hatalar.append(f"{b['id']}: ara sorular ilk yarıdan, son sorular ikinci yarıdan olmalı")
        for x in [h] + h['bolumler']:  # resim varsa uygulama gösterir
            for uzanti in ('jpg', 'svg'):  # aynı adla jpg varsa o kullanılır
                yol = f"resimler/hikaye/{x['id']}.{uzanti}"
                if (KOK / 'site' / yol).exists():
                    x['resim'] = yol
                    break


def haberler():
    liste, n, durum = [], None, None
    for no, s in enumerate(satirlar('haberler.txt'), 1):
        s = s.strip()
        if s.startswith('@haber '):
            kimlik, tarih, seviye, konu, ad, baslik = [x.strip() for x in s[7:].split('|', 5)]
            n = {'id': kimlik, 'tarih': tarih, 'seviye': seviye, 'konu': konu, 'ad': ad, 'baslik': baslik, 'kaynaklar': [], 'paragraflar': [], 'sorular': []}
            liste.append(n)
            durum = {'yeni': True, 'kanit': {}}
        elif s.startswith('@kaynak '):
            ad, adres = [x.strip() for x in s[8:].split('|', 1)]
            if not adres.startswith('https://'):
                hatalar.append(f'haberler.txt:{no}: kaynak https olmalı')
            n['kaynaklar'].append([ad, adres])
        elif s.startswith('#') or n is None:
            continue
        else:
            metin_blogu('haberler.txt', no, s, n, durum, True)
    for n in liste:
        if not n['kaynaklar'] or len(n['sorular']) < 2 or not re.match(r'\d{4}-\d\d-\d\d$', n['tarih']):
            hatalar.append(f"{n['id']}: kaynak, tarih ya da soru eksik")
    liste.sort(key=lambda n: n['tarih'], reverse=True)
    return liste


def kokler(k):
    """Çekimli biçimden listedeki kök adayları: expands→expand, stopped→stop, studies→study."""
    for ek, yerine in (('ies', 'y'), ('es', ''), ('s', ''), ('ied', 'y'), ('ed', ''), ('d', ''), ('ing', ''), ('ing', 'e')):
        if k.endswith(ek) and len(k) - len(ek) >= 3:
            g = k[:-len(ek)] + yerine
            yield g
            if ek in ('ed', 'ing') and yerine == '' and len(g) > 3 and g[-1] == g[-2]:
                yield g[:-1]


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
    hk, hb = hikayeler(), haberler()
    liste = json.loads((KOK / 'site' / 'data' / 'kelimeler.json').read_text(encoding='utf-8'))
    ana = {}
    for w in liste:
        ana.setdefault(w['w'].lower(), []).append(w)
    sozluk, eksik = {}, set()
    metinler = []
    for parca in m:
        metinler += [c[0] for p in parca['paragraflar'] for c in p]
        if parca['seviye'] == 3:  # 1. ve 2. seviyede sorular Türkçe, 3'te sınavdaki gibi İngilizce
            for q in parca['sorular']:
                metinler += [q['s'], q['d']] + q['y']
    for x in [b for h in hk for b in h['bolumler']] + hb:
        metinler += [c[0] for p in x['paragraflar'] for c in p]
    metinler += [h['ad'] for h in hk] + [n['ad'] for n in hb]
    # Hikâye ve haber soruları İngilizce; kelimeleri sözlükte olmalı
    for x in [b for h in hk for b in h['bolumler']] + hb + [{'sorular': h['son']} for h in hk]:
        for q in x['sorular']:
            metinler += [q['s'], q['d']] + q['y']
    for cumle in metinler:
        for t in SOZCUK.findall(cumle):
            k = t.lower().replace('’', "'")
            kayit = ana.get(k)
            if k in ('minute', 'minutes'):  # listedeki "minute" sıfat (minicik); metinlerde dakika
                sozluk[k] = ['dakika']
                continue
            if not kayit:
                kayit = next((ana[g] for g in kokler(k) if g in ana), None)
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
    for sv in ('A1', 'A2', 'B1', 'B2'):
        boy = [sum(len(SOZCUK.findall(c[0])) for p in b['paragraflar'] for c in p) for h in hk if h['seviye'] == sv for b in h['bolumler']]
        if boy:
            print(f'{sv}: {sum(1 for h in hk if h["seviye"] == sv)} hikâye, {len(boy)} bölüm, bölüm başı {min(boy)}-{max(boy)}, toplam {sum(boy)} kelime')
    boy = [sum(len(SOZCUK.findall(c[0])) for p in n['paragraflar'] for c in p) for n in hb]
    print(f'{len(hb)} haber, {min(boy)}-{max(boy)} kelime; hikâyelerde listeden {len({v[1] for v in sozluk.values() if len(v) > 1})} ayrı kelime (tüm metinler)')
    print(f'{len(d)} ders, {sum(len(x["sorular"]) for x in d)} ders sorusu, sözlükte {len(sozluk)} biçim')
    if '--yaz' in sys.argv:
        for ad, veri in (('dersler.json', d), ('okuma.json', {'parcalar': m, 'hikayeler': hk, 'haberler': hb, 'sozluk': sozluk})):
            (KOK / 'site' / 'data' / ad).write_text(json.dumps(veri, ensure_ascii=False, separators=(',', ':')), encoding='utf-8', newline='\n')
        print('yazıldı: site/data/dersler.json, site/data/okuma.json')
    return 0


sys.exit(main())
