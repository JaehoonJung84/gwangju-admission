# -*- coding: utf-8 -*-
"""BORDER_FILL 레코드를 읽어 네 변의 선 종류·굵기를 본다."""
import struct, sys, io
import hwpread as H
doc, secs, comp = H.sections(sys.argv[1])
out = io.StringIO()
n = 0
for tag, lvl, p, ho, po in H.records(doc):
    if tag != H.TAG + 4:
        continue
    n += 1
    prop = struct.unpack_from('<H', p, 0)[0]
    sides = []
    for k in range(4):   # 왼 오 위 아래
        t, w, c = struct.unpack_from('<BBI', p, 2 + k * 6)
        sides.append('%d/%d' % (t, w))
    out.write('bf=%-3d prop=%04x 왼오위아래 %s len=%d\n' % (n, prop, ' '.join(sides), len(p)))
sys.stdout.buffer.write(out.getvalue().encode('utf-8'))
