# -*- coding: utf-8 -*-
"""심사표 양식의 뼈대 재기 — 문단모양/글자모양 번호, 표 구조(병합 포함)."""
import struct, sys, io
import hwpread as H

path = sys.argv[1]
doc, secs, comp = H.sections(path)
out = io.StringIO()
out.write('압축 %s | DocInfo %d | 구역 %d %s\n' % (comp, len(doc), len(secs), [len(s) for s in secs]))

for tag, lvl, p, ho, po in H.records(doc):
    if tag == H.TAG + 1:
        n = len(p) // 4
        out.write('ID_MAPPINGS %s\n' % (struct.unpack_from('<%di' % n, p, 0),))
        break

sec = secs[0]
pi = -1
cur = None
for tag, lvl, p, ho, po in H.records(sec):
    if tag == H.T_PARA_HEADER:
        pi += 1
        nch = struct.unpack_from('<I', p, 0)[0]
        ctrl = struct.unpack_from('<I', p, 4)[0]
        ps = struct.unpack_from('<H', p, 8)[0]
        cur = [pi, lvl, nch & 0x7fffffff, ctrl, ps, '', None]
    elif tag == H.T_PARA_TEXT and cur:
        cur[5] = p.decode('utf-16-le', 'replace').replace('\r', '')
    elif tag == H.T_PARA_CHAR_SHAPE and cur:
        cur[6] = struct.unpack_from('<I', p, 4)[0]
        t = cur[5]
        t = ''.join(ch if ord(ch) > 31 else '·' for ch in t)
        out.write('P%-3d L%d ps=%-3d cs=%-3s ctrl=%08x |%s|\n' % (cur[0], cur[1], cur[4], cur[6], cur[3], t[:70]))
        cur = None
    elif tag == H.T_TABLE:
        nr, nc = struct.unpack_from('<HH', p, 4)
        pad = struct.unpack_from('<4h', p, 10)
        cnts = struct.unpack_from('<%dH' % nr, p, 18)
        bf = struct.unpack_from('<H', p, 18 + nr * 2)[0]
        out.write('  TABLE %dx%d pad=%s 행별셀수=%s bf=%d\n' % (nr, nc, pad, cnts, bf))
    elif tag == H.T_CTRL_HEADER and len(p) >= 24 and p[:4] == b' lbt':
        w, h = struct.unpack_from('<II', p, 16)
        out.write('  CTRL tbl w=%d h=%d raw=%s\n' % (w, h, p.hex()))
    elif tag == H.T_LIST_HEADER and len(p) >= 30:
        n, attr = struct.unpack_from('<Ii', p, 0)
        c, r, cs_, rs = struct.unpack_from('<4H', p, 8)
        w, hgt = struct.unpack_from('<II', p, 16)
        mg = struct.unpack_from('<4h', p, 24)
        bfi = struct.unpack_from('<H', p, 32)[0] if len(p) >= 34 else -1
        out.write('   CELL c%-2d r%-2d span%dx%d w=%-6d h=%-5d mg=%s bf=%d len=%d\n'
                  % (c, r, cs_, rs, w, hgt, mg, bfi, len(p)))
sys.stdout.buffer.write(out.getvalue().encode('utf-8'))
