# -*- coding: utf-8 -*-
"""열려 있어 못 덮은 파일을 잠금이 풀리면 바로 복사한다."""
import os, shutil, time, cfg
dst = os.path.join(cfg.OUTDIR, cfg.OUTNAME[('ug', 'vi')])
for _ in range(600):
    try:
        shutil.copy2('out_ug_vi.pdf', dst)
        print('COPIED %.1f MB' % (os.path.getsize(dst) / 1048576.0))
        break
    except PermissionError:
        time.sleep(3)
else:
    print('STILL LOCKED')
