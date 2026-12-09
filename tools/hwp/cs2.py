# -*- coding: utf-8 -*-
import struct, sys, io
import hwpread as H
doc, secs, comp = H.sections(sys.argv[1])
out = io.StringIO()
ci = -1
for tag, lvl, p, ho, po in H.records(doc):
    if tag != H.T_CHAR_SHAPE: continue
    ci += 1
    faces = struct.unpack_from('<7H', p, 0)
    ratio = struct.unpack_from('<7B', p, 14)
    spc = struct.unpack_from('<7b', p, 21)
    size = struct.unpack_from('<i', p, 49)[0]
    prop = struct.unpack_from('<I', p, 53)[0]
    col = struct.unpack_from('<I', p, 59)[0]
    out.write('cs=%-3d pt=%-5.1f 장평%d 자간%d bold=%d ital=%d 밑줄=%d color=%06x face=%s len=%d\n'
              % (ci, size/100.0, ratio[0], spc[0], (prop>>1)&1, prop&1, (prop>>2)&3,
                 col & 0xffffff, faces[0], len(p)))
sys.stdout.buffer.write(out.getvalue().encode('utf-8'))
