# -*- coding: utf-8 -*-
import sys, io, re
sys.path.insert(0, r'C:\projects\tools\hwp')
import hak5_build as B
sec = io.open('sec0.xml', encoding='utf-8').read()
o = io.open('ppr.txt', 'w', encoding='utf-8')
cells = B.outer_cells(sec)
o.write(u'outer cells: %s\n' % sorted(cells))
for col, row in ((0,4),(7,4),(0,5),(7,5),(0,6),(7,6)):
    if (col,row) not in cells: continue
    a, b = B.cell_span(sec, col, row)
    body = sec[a:b]
    o.write(u'\n===== cell (%d,%d) len=%d\n' % (col, row, len(body)))
    n = 0
    for m in re.finditer(r'<hp:p [^>]*paraPrIDRef="(\d+)"[^>]*>(.*?)</hp:p>', body, re.S):
        n += 1
        if n > 14: break
        runs = re.findall(r'charPrIDRef="(\d+)"(?:><hp:t>(.*?)</hp:t>)?', m.group(2))
        tbl = 'TBL' if '<hp:tbl' in m.group(2) else ''
        o.write(u'pp=%s %s %s\n' % (m.group(1), tbl, u' | '.join(u'%s:%r' % (c, t) for c, t in runs)[:220]))
o.close()
