import re, io
sec = open('sec1.xml', encoding='utf-8').read()
CLOSE = '</hp:subList>'

def match_open(xml, close_pos):
    toks = [(m.start(), m.group(0)) for m in
            re.finditer(r'<hp:subList[ >]|</hp:subList>', xml[:close_pos + len(CLOSE)])]
    depth = 0
    for pos, t in reversed(toks):
        depth += 1 if t == CLOSE else -1
        if depth == 0 and t != CLOSE:
            return xml.index('>', pos) + 1
    raise SystemExit('fail')

def outer_cells(xml):
    """바깥표(= hp:tbl 중첩 깊이 1) 의 cellAddr 위치만 돌려준다."""
    got = {}
    depth = 0
    for m in re.finditer(r'<hp:tbl |</hp:tbl>|<hp:cellAddr colAddr="(\d+)" rowAddr="(\d+)"/>', xml):
        t = m.group(0)
        if t.startswith('<hp:tbl'):
            depth += 1
        elif t == '</hp:tbl>':
            depth -= 1
        elif depth == 1:
            got[(int(m.group(1)), int(m.group(2)))] = m.start()
    return got

CELLS = outer_cells(sec)

def cell_span(xml, col, row):
    pos = CELLS[(col, row)]
    close = xml.rindex(CLOSE, 0, pos)
    return match_open(xml, close), close

out = io.open('ppr1.txt', 'w', encoding='utf-8')
out.write('바깥표 칸: %s\n' % sorted(CELLS))
for col, row, nm in ((7, 4, 'DONE'), (7, 5, 'PLAN'), (7, 6, 'DISCUSS')):
    a, b = cell_span(sec, col, row)
    out.write('==== %s cell(%d,%d) %d..%d len=%d\n' % (nm, col, row, a, b, b - a))
    body = sec[a:b]
    for m in re.finditer(r'<hp:p [^>]*>.*?</hp:p>', body, re.S):
        p = m.group(0)
        pp = re.search(r'paraPrIDRef="(\d+)"', p).group(1)
        desc = []
        for rm in re.finditer(r'<hp:run charPrIDRef="(\d+)"(/>|>(.*?)</hp:run>)', p, re.S):
            cp, tail, inner = rm.group(1), rm.group(2), rm.group(3)
            if tail == '/>':
                desc.append('[%s]<empty>' % cp)
            else:
                ts = ''.join(re.findall(r'<hp:t>(.*?)</hp:t>', inner, re.S))
                extra = 'TBL' if '<hp:tbl' in inner else ''
                desc.append('[%s]%s%r' % (cp, extra, ts[:55]))
        out.write('  pp=%-4s %s\n' % (pp, ' '.join(desc)))
out.close()
