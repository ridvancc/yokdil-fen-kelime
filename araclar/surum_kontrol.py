"""site/ altında değişiklik varsa sw.js içindeki SURUM da değişmiş olmalı.

Kullanım: python3 -I araclar/surum_kontrol.py <taban-commit>
Taban commit ile HEAD arasında site/ değiştiyse ve SURUM aynıysa çıkış kodu 1 olur.
Böylece kullanıcıların telefonundaki eski app.js yeni veriyle açılmaz.
"""
import re, subprocess, sys

def git(*a):
    return subprocess.run(['git', *a], capture_output=True, text=True, check=True).stdout

def surum(rev):
    m = re.search(r"var SURUM = '([^']+)'", git('show', f'{rev}:site/sw.js'))
    return m.group(1) if m else None

def main():
    taban = sys.argv[1]
    degisen = [f for f in git('diff', '--name-only', taban, 'HEAD', '--', 'site').split() if f]
    if not degisen:
        print('site/ değişmedi.')
        return 0
    eski, yeni = surum(taban), surum('HEAD')
    if eski == yeni:
        print(f'HATA: site/ altında {len(degisen)} dosya değişti ama SURUM aynı ({yeni}).')
        for f in degisen[:20]:
            print('  ' + f)
        return 1
    print(f'Tamam: SURUM {eski} -> {yeni}')
    return 0

if __name__ == '__main__':
    sys.exit(main())
