# -*- coding: utf-8 -*-
"""만든 번역본을 바탕화면 '다국어 버전' 폴더에 옮긴다. 산출물은 PDF 만 낸다."""
import os, shutil
import cfg

os.makedirs(cfg.OUTDIR, exist_ok=True)
for (tag, lang), name in cfg.OUTNAME.items():
    src = 'out_%s_%s.pdf' % (tag, lang)
    if not os.path.exists(src):
        print('SKIP', src)
        continue
    dst = os.path.join(cfg.OUTDIR, name)
    try:
        shutil.copy2(src, dst)
    except PermissionError:
        print('LOCKED    %s  (뷰어에서 열려 있어 못 덮었다)' % name)
        continue
    print('%8.1f MB  %s' % (os.path.getsize(dst) / 1048576.0, name))
