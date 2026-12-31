# Kelime resimlerinin Türkçe etiketlerini (SVG'deki aria-label) site/app.js içindeki RESIM_ETIKET
# nesnesine yazar. Bu etiket resmin altında zaten görünen yazıdır; img alt metni olarak kullanılır
# (ekran okuyucu resmin ne gösterdiğini duysun). Resim çizildikten sonra çalıştır:
#   python3 -I araclar/kelime_resim_ciz.py && python3 -I araclar/resim_etiket.py
import html
import json
import pathlib
import re

KOK = pathlib.Path(__file__).resolve().parent.parent
RESIM = KOK / 'site' / 'resimler' / 'kelime'
APP = KOK / 'site' / 'app.js'
BAS, SON = '  // RESIM_ETIKET başı (araclar/resim_etiket.py yazar, elle değiştirme)\n', '  // RESIM_ETIKET sonu\n'


def etiketler():
    sonuc = {}
    for f in sorted(RESIM.glob('*.svg')):
        m = re.search(r'aria-label="([^"]*)"', f.read_text(encoding='utf-8'))
        if not m or ': ' not in m.group(1):
            raise SystemExit(f'{f.name}: aria-label yok ya da "kelime: etiket" biçiminde değil')
        sonuc[f.stem] = html.unescape(m.group(1).split(': ', 1)[1])
    return sonuc


def blok(e):
    satirlar = [f'    {json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}' for k, v in e.items()]
    return BAS + '  var RESIM_ETIKET = {\n' + ',\n'.join(satirlar) + '\n  };\n' + SON


def main():
    metin = APP.read_text(encoding='utf-8')
    if BAS not in metin or SON not in metin:
        raise SystemExit('app.js içinde RESIM_ETIKET işaretleri bulunamadı')
    once, kalan = metin.split(BAS, 1)
    _, sonra = kalan.split(SON, 1)
    e = etiketler()
    APP.write_text(once + blok(e) + sonra, encoding='utf-8')
    print(len(e), 'etiket yazıldı')


if __name__ == '__main__':
    main()
