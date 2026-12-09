# -*- coding: utf-8 -*-
import struct, sys, io
import hwpread as H
doc, secs, comp = H.sections(sys.argv[1])
out = io.StringIO()
ci = pi = -1
for tag, lvl, p, ho, po in H.records(doc):
    if tag == H.T_CHAR_SHAPE:
        ci += 1
        size = struct.unpack_from('<i', p, 14)[0]
        prop = struct.unpack_from('<I', p, 26)[0]
        col = struct.unpack_from('<I', p, 34)[0]
        faces = struct.unpack_from('<7H', p, 0)
        out.write('cs=%-3d size=%-5d prop=%08x bold=%d ital=%d color=%06x face=%s\n'
                  % (ci, size, prop, (prop >> 1) & 1, prop & 1, col & 0xffffff, faces[:2]))
    elif tag == H.TAG + 9:
        pi += 1
        left, right, ind = struct.unpack_from('<iii', p, 4)
        prop1 = struct.unpack_from('<I', p, 0)[0]
        align = (prop1 >> 2) & 7
        out.write('ps=%-3d 왼%-6d 오%-6d 내어%-6d 정렬%d\n' % (pi, left, right, ind, align))
sys.stdout.buffer.write(out.getvalue().encode('utf-8'))
