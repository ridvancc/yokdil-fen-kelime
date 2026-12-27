"""Kelime veri dosyalarını denetler ve kelimeler.json üretir.

Satır biçimi (| ile ayrılmış 10 alan, 11. alan isteğe bağlı):
kelime | tür | Türkçe anlam | eş anlamlılar(;) | örnek | örnek çevirisi |
aile(;) | kök notu | kalıp | karıştırılan(;) [| Türkçe benzeri]
Türkçe benzeri '!' ile başlarsa yanlış dosttur: '!fragman: Türkçede film tanıtımı'.
Kimlik kelimeden ve türden üretilir, böylece liste büyüse de ilerleme kaybolmaz.
"""
import json, sys, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent / 'veri'
POS = {'v','adj','adv','n','conj','prep','phr','term'}
FILES = ['fiil','sifat','isim','zarf','baglac','edat','phrasal','terim']
IRREG = {'arise': ['arose', 'arisen'], 'go': ['went', 'gone'], 'bring': ['brought'],
         'run': ['ran'], 'come': ['came'], 'give': ['gave', 'given'], 'take': ['took', 'taken'],
         'make': ['made'], 'cut': ['cut'], 'set': ['set'], 'put': ['put'], 'find': ['found'],
         'lay': ['laid'], 'build': ['built'], 'keep': ['kept'], 'stand': ['stood'],
         'break': ['broke', 'broken'], 'lead': ['led'], 'spread': ['spread'], 'shrink': ['shrank', 'shrunk'],
         'withstand': ['withstood'], 'undergo': ['underwent', 'undergone'], 'die': ['died', 'dying']}
PREPS = ['of', 'on', 'in', 'to', 'for', 'with', 'from', 'by', 'at', 'into', 'upon', 'about']
PARTICLES = ['out', 'up', 'off', 'down', 'about', 'into', 'with', 'for', 'to', 'through', 'forward', 'place', 'on']
FN = [  # bağlaç işlevi: anahtar sözcük -> test etiketi
    ('zıtlık', 'zıtlık'), ('karşıtlık', 'karşıtlık'), ('tersi', 'karşıtlık'), ('düzeltme', 'düzeltme'),
    ('sonuç', 'sonuç'), ('neden', 'neden'), ('gerekçe', 'neden'), ('ekleme', 'ekleme'),
    ('benzerlik', 'benzerlik'), ('örnekleme', 'örnekleme'), ('açıklama', 'açıklama'),
    ('vurgu', 'vurgu'), ('olumsuz koşul', 'koşul'), ('koşul', 'koşul'), ('önlem', 'koşul'),
    ('amaç', 'amaç'), ('zaman', 'zaman'), ('tercih', 'yerine geçme'), ('yerine geçme', 'yerine geçme'),
    ('seçenek', 'seçenek'), ('koşulsuzluk', 'koşulsuzluk'), ('varsayımsal zıtlık', 'zıtlık'),
    ('belirsizlik', 'belirsizlik'), ('ilgi', 'ilgi'), ('çifte olumsuz', 'olumsuzluk'),
]
def slug(w, pos):
    s = re.sub(r'[^a-z0-9]+', '-', w.lower().replace('...', ' x ')).strip('-')
    return f'{s}_{pos}'
def forms(word):
    """Bir sözcüğün cümlede görülebilecek kabaca biçimleri (yalnız bulmak için)."""
    w = word.lower()
    out = {w, w + 's', w + 'es', w + 'd', w + 'ed', w + 'ing', w + 'ly', w + 'r', w + 'er', w + 'st', w + 'est'}
    if w.endswith('e'): out |= {w[:-1] + 'ing', w[:-1] + 'ion', w[:-1] + 'ation'}
    if w.endswith('y'): out |= {w[:-1] + 'ies', w[:-1] + 'ied', w[:-1] + 'ily'}
    if re.search(r'[^aeiou][aeiou][bdgmnprt]$', w): out |= {w + w[-1] + 'ed', w + w[-1] + 'ing'}
    if w.endswith('um'): out.add(w[:-2] + 'a')        # bacterium -> bacteria
    if w.endswith('is'): out.add(w[:-2] + 'es')       # hypothesis -> hypotheses
    if w.endswith('on'): out.add(w[:-2] + 'a')        # phenomenon -> phenomena, criterion
    out |= set(IRREG.get(w, []))
    return out
TOK = re.compile(r"[A-Za-z]+(?:'[a-z]+)?")
def find_span(w, ex):
    """Hedef kelimenin (veya kalıbın) örnek cümledeki yerini [başlangıç, bitiş] döndürür."""
    parts = [p for p in w.lower().replace('...', ' ').split() if p not in ('sth', 'sb')]
    if '...' in w: return None                      # iki parçalı bağlaçlar boşluğa uymaz
    toks = [(m.start(), m.end(), m.group().lower()) for m in TOK.finditer(ex)]
    if parts and parts[0] == 'be':                   # be capable of -> is capable of
        parts = parts[1:]
    n = len(parts)
    for i in range(len(toks) - n + 1):
        ok = True
        for j, p in enumerate(parts):
            t = toks[i + j][2]
            if j == 0 or j == n - 1:
                if t not in forms(p) and t != p: ok = False; break
            elif t != p:
                ok = False; break
        if ok:
            return [toks[i][0], toks[i + n - 1][1]]
    # take sth into account: araya giren sözcüğe izin ver
    if n >= 2:
        for i, (s, e, t) in enumerate(toks):
            if t in forms(parts[0]):
                rest = [x[2] for x in toks[i + 1:i + 1 + n + 2]]
                if all(p in rest for p in parts[1:]):
                    last = max(k for k in range(i + 1, min(len(toks), i + 1 + n + 2)) if toks[k][2] == parts[-1])
                    return [s, toks[last][1]]
    return None
def prep_span(w, ex, span, cat):
    """Kalıptaki son edatın/parçacığın cümledeki yeri (edat testi için)."""
    if not span or cat != 'edat': return None  # deyimsel fiillerde parçacık sorusu çok anlamlı olabilir
    parts = w.lower().split()
    allowed = PREPS if cat == 'edat' else PARTICLES + PREPS
    last = parts[-1]
    if last not in allowed or len(parts) < 2: return None
    seg = ex[span[0]:span[1]]
    m = None
    for m2 in re.finditer(r'\b' + re.escape(last) + r'\b', seg, re.I):
        m = m2
    if not m: return None
    return [span[0] + m.start(), span[0] + m.end()]
def functions(col):
    m = re.search(r'işlev:\s*([^;]+)', col)
    if not m: return []
    txt = m.group(1).lower()
    out = []
    hits = []
    for key, lab in FN:
        if re.search(r'(?<!\w)' + re.escape(key) + r'(?!\w)', txt) and lab not in out:
            if key == 'koşul' and 'koşulsuzluk' in txt and 'olumsuz koşul' not in txt and txt.count('koşul') == 1:
                continue
            if key == 'zıtlık' and 'varsayımsal zıtlık' in txt and lab in out: continue
            hits.append((txt.find(key), lab))
            out.append(lab)
    return [lab for _, lab in sorted(hits)]
def parse():
    out, errs, seen, ids = [], [], {}, set()
    for name in FILES:
        p = ROOT / f'{name}.txt'
        if not p.exists():
            continue
        prio = 2
        for i, line in enumerate(p.read_text(encoding='utf-8').splitlines(), 1):
            s = line.strip()
            if not s or s.startswith('#'):
                continue
            if s.startswith('@oncelik'):
                prio = int(s.split()[1]); continue
            f = [x.strip() for x in s.split('|')]
            if len(f) not in (10, 11):
                errs.append(f'{name}:{i} alan sayısı {len(f)}: {s[:60]}'); continue
            if len(f) == 10: f.append('')
            w,pos,tr,syn,ex,extr,fam,root,col,conf,tk = f
            if pos not in POS: errs.append(f'{name}:{i} tür {pos}')
            if not (w and tr and ex and extr): errs.append(f'{name}:{i} boş zorunlu alan ({w})')
            key = (w.lower(), pos)
            if key in seen: errs.append(f'{name}:{i} tekrar: {w} ({seen[key]})')
            seen[key] = f'{name}:{i}'
            wid = slug(w, pos)
            if wid in ids: errs.append(f'{name}:{i} kimlik çakışması {wid}')
            ids.add(wid)
            if ex and not re.search(r'[.?!]$', ex): errs.append(f'{name}:{i} örnek noktalama ({w})')
            if re.search(r'[<>]', s): errs.append(f'{name}:{i} < veya > işareti kullanma ({w})')
            span = find_span(w, ex)
            if span is None and '...' not in w:
                print(f'UYARI {name}:{i} örnekte kelime bulunamadı, boşluk testi olmayacak ({w})')
            ff = tk.startswith('!')
            rec = dict(id=wid, w=w, pos=pos, tr=tr,
                syn=[x.strip() for x in syn.split(';') if x.strip()], ex=ex, extr=extr,
                fam=[x.strip() for x in fam.split(';') if x.strip()], root=root, col=col,
                conf=[x.strip() for x in conf.split(';') if x.strip()], cat=name, p=prio)
            if tk: rec['tk'] = tk[1:].strip() if ff else tk
            if ff: rec['ff'] = 1
            if span: rec['gap'] = span
            ps = prep_span(w, ex, span, name)
            if ps:
                rec['pg'] = ps
                alt = sorted(set(re.findall(r'/\s*([a-z]+)', col)) & set(PREPS + PARTICLES))
                if alt: rec['pa'] = alt
            if name == 'baglac':
                fn = functions(col)
                if fn: rec['fn'] = fn
                else: print(f'UYARI {name}:{i} bağlaç işlevi yok ({w})')
            out.append(rec)
    return out, errs
def parse_roots():
    out, errs = [], []
    p = ROOT / 'kokler.txt'
    for i, line in enumerate(p.read_text(encoding='utf-8').splitlines(), 1):
        s = line.strip()
        if not s or s.startswith('#'): continue
        f = [x.strip() for x in s.split('|')]
        if len(f) != 4 or f[1] not in ('önek', 'sonek', 'kök') or not f[0] or not f[2]:
            errs.append(f'kokler:{i} biçim hatası: {s[:60]}'); continue
        if re.search(r'[<>]', s): errs.append(f'kokler:{i} < veya > işareti')
        out.append(dict(a=f[0], t=f[1], m=f[2], ex=[x.strip() for x in f[3].split(';') if x.strip()]))
    return out, errs
def add_distractors(words):
    """celdirici.txt: cümleli testlerde şık olabilecek, o cümleye kesin uymayan kelimeler."""
    errs, lists = [], {}
    by_key = {(w['w'].lower(), w['pos']): w for w in words}
    for i, line in enumerate((ROOT / 'celdirici.txt').read_text(encoding='utf-8').splitlines(), 1):
        s = line.strip()
        if not s or s.startswith('#'): continue
        f = [x.strip() for x in s.split('|')]
        if len(f) != 3: errs.append(f'celdirici:{i} biçim hatası: {s[:60]}'); continue
        key = (f[0].lower(), f[1])
        if key not in by_key: errs.append(f'celdirici:{i} listede yok: {f[0]}'); continue
        if key in lists: errs.append(f'celdirici:{i} tekrar: {f[0]}')
        others = [x.strip() for x in f[2].split(';') if x.strip()]
        for x in others:
            if (x.lower(), f[1]) not in by_key or x.lower() == f[0].lower():
                errs.append(f'celdirici:{i} geçersiz şık: {x} ({f[0]})')
        if len(set(others)) < 4: errs.append(f'celdirici:{i} en az 4 farklı şık gerekli ({f[0]})')
        lists[key] = list(dict.fromkeys(others))
    for key, w in by_key.items():
        if 'gap' in w and w['cat'] != 'baglac':
            if key in lists: w['yanlis'] = lists[key]
            else: errs.append(f"celdirici: satır eksik: {w['w']}|{w['pos']}")
    return errs
if __name__ == '__main__':
    words, errs = parse()
    roots, rerrs = parse_roots()
    errs += rerrs
    errs += add_distractors(words)
    print(len(roots), 'ek/kök')
    for e in errs: print('HATA', e)
    from collections import Counter
    print(len(words), 'kelime', dict(Counter(w['cat'] for w in words)))
    print('boşluk testi:', sum('gap' in w for w in words), ' edat/parçacık testi:', sum('pg' in w for w in words),
          ' Türkçe benzeri:', sum('tk' in w for w in words), ' yanlış dost:', sum('ff' in w for w in words))
    if '--yaz' in sys.argv and not errs:
        dest = pathlib.Path(sys.argv[sys.argv.index('--yaz')+1])
        dest.write_text(json.dumps(words, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
        (dest.parent / 'kokler.json').write_text(json.dumps(roots, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
        print('yazıldı', dest, 've kokler.json')
    sys.exit(1 if errs else 0)
