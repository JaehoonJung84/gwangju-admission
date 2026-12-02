# -*- coding: utf-8 -*-
"""뷰어에 열려 있어 못 덮은 PDF 를 닫힐 때까지 기다렸다 옮긴다."""
import os, shutil, time, sys
import cfg

left = []
for (tag, lang), name in cfg.OUTNAME.items():
    src = 'out_%s_%s.pdf' % (tag, lang)
    dst = os.path.join(cfg.OUTDIR, name)
    if os.path.exists(src) and (not os.path.exists(dst)
                                or os.path.getmtime(dst) < os.path.getmtime(src) - 1):
        left.append((src, dst, name))
end = time.time() + 1500
while left and time.time() < end:
    still = []
    for src, dst, name in left:
        try:
            shutil.copy2(src, dst)
            print('OK  %s' % name, flush=True)
        except PermissionError:
            still.append((src, dst, name))
    left = still
    if left:
        time.sleep(15)
for src, dst, name in left:
    print('STILL LOCKED  %s' % name, flush=True)
