# -*- coding: utf-8 -*-
import sys, io, re
sys.path.insert(0, r'C:\projects\tools\hwp')
import hak5_build as B
sec = io.open('sec1.xml', encoding='utf-8').read()
o = io.open('top1.txt', 'w', encoding='utf-8')

def toplevel(body):
    """최상위 <hp:p> 들의 (시작,끝) 을 돌려준다."""
    depth = 0; st = None; out = []
    for m in re.finditer(r'<hp:p[ >]|</hp:p>', body):
        if m.group(0) == '</hp:p>':
            depth -= 1
            if depth == 0: out.append((st, m.end()))
        else:
            if depth == 0: st = m.start()
            depth += 1
    return out

for col, row, nm in ((7,4,u'실시'),(7,5,u'계획'),(7,6,u'협의')):
    a, b = B.cell_span(sec, col, row)
    body = sec[a:b]
    ps = toplevel(body)
    o.write(u'\n########## %s (%d,%d)  최상위 문단 %d개\n' % (nm, col, row, len(ps)))
    for s, e in ps:
        p = body[s:e]
        pp = re.search(r'paraPrIDRef="(\d+)"', p).group(1)
        if '<hp:tbl' in p:
            o.write(u'[pp=%s] <표>\n' % pp); continue
        txt = u''.join(re.findall(r'<hp:t>(.*?)</hp:t>', p, re.S))
        txt = txt.replace('&amp;','&').replace('&lt;','<').replace('&gt;','>')
        o.write(u'[pp=%s] %s\n' % (pp, txt))
o.close()
