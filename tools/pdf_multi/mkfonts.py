# -*- coding: utf-8 -*-
"""대체 글꼴 만들기 — 중문은 Noto Sans SC, 베트남어는 Noto Sans KR 에서 굵기별로 뽑는다."""
import os, sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'fonts')
SRC = {'cn': r'C:\hwptmp\multi\nsc.ttf',          # NotoSansSC[wght].ttf (google/fonts, OFL)
       'vi': r'C:\Windows\Fonts\NotoSansKR-VF.ttf'}
WEIGHTS = (300, 400, 500, 600, 700, 800, 900)

os.makedirs(OUT, exist_ok=True)
for lang in (sys.argv[1:] or ['cn', 'vi']):
    for w in WEIGHTS:
        p = os.path.join(OUT, 'Noto-%s-%d.ttf' % (lang, w))
        if os.path.exists(p):
            continue
        f = TTFont(SRC[lang])
        instancer.instantiateVariableFont(f, {'wght': w}, inplace=True, updateFontNames=False)
        f.save(p)
        print(p, os.path.getsize(p))
