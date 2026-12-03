# -*- coding: utf-8 -*-
"""학부 모집요강 — 영문 대역 모음.

en_ug_base.py  : 11월 영문본에서 그대로 가져온 것 (mkbase.py 가 만든다)
en_ug2~4.py    : 이번 판에서 새로 생긴 쪽(표지·연혁·캠퍼스·학과소개)
fix_ug.py      : 표시 삭제·교수 연락처·설립자 이름 (중문·베트남어판과 같은 규칙)
kname.py       : 값에 남은 한글 사람이름을 로마자로
"""
import importlib
import en_ug_base, fix_ug, kname

T = dict(en_ug_base.T)
for _m in ('en_ug2', 'en_ug3', 'en_ug4', 'en_ug5', 'en_ug6', 'en_ug7'):
    try:
        T.update(importlib.import_module(_m).T)
    except ImportError:
        pass
T.update(fix_ug.table('en'))
T = {k: kname.fix(v) for k, v in T.items()}
# 광주은행의 영문 이름은 Kwangju Bank 다 (Gwangju 가 아니다)
T = {k: v.replace('Gwangju Bank', 'Kwangju Bank') for k, v in T.items()}

import en_ug7
OVER = en_ug7.OVER
