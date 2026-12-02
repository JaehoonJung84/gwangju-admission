# -*- coding: utf-8 -*-
"""대역 빠진 열쇠 확인.  python chk.py gr vi"""
import io, sys, importlib
tag, lang = sys.argv[1], sys.argv[2]
keys = []
for blk in io.open('keys_%s.txt' % tag, encoding='utf-8').read().split('\n\n'):
    ls = blk.strip().split('\n')
    if len(ls) >= 2:
        keys.append(ls[-1])
T = importlib.import_module('%s_%s' % (lang, tag)).T
miss = [k for k in keys if k not in T]
extra = [k for k in T if k not in keys]
print(tag, lang, 'keys', len(keys), 'T', len(T), 'MISS', len(miss), 'EXTRA', len(extra))
for k in miss[:40]:
    print('  M:', k[:80])
for k in extra[:40]:
    print('  E:', k[:80])
