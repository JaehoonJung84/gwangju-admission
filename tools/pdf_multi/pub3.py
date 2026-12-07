# -*- coding: utf-8 -*-
"""이번에 고친 베트남어 3종만 '다국어 버전' 폴더에 옮긴다.

publish.py 는 out_*.pdf 를 모두 복사한다 — 중문·영문은 이미 넘긴 판을 그대로 두어야
하므로 여기서는 베트남어만 골라 옮긴다.
"""
import os, shutil, time
import cfg

for tag in ('ug', 'gr', 'kl'):
    name = cfg.OUTNAME[(tag, 'vi')]
    src = 'out_%s_vi.pdf' % tag
    dst = os.path.join(cfg.OUTDIR, name)
    try:
        shutil.copy2(src, dst)
    except PermissionError:
        print('LOCKED    %s  (뷰어에서 열려 있어 못 덮었다)' % name)
        continue
    print('%8.1f MB  %s  %s' % (os.path.getsize(dst) / 1048576.0,
                                time.strftime('%H:%M:%S'), name))
