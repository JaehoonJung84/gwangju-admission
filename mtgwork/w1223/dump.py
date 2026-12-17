import re, io
sec = open('sec0.xml', encoding='utf-8').read()
out = io.open('struct.txt', 'w', encoding='utf-8')
toks = [(m.start(), m.group(0)) for m in re.finditer(
    r'<hp:tbl |</hp:tbl>|<hp:cellAddr [^/]*/>|<hp:t>[^<]*</hp:t>', sec)]
depth = 0
for pos, t in toks:
    if t.startswith('<hp:tbl'):
        depth += 1; out.write('  '*depth + 'TBL@%d\n' % pos); continue
    if t == '</hp:tbl>':
        out.write('  '*depth + '/TBL\n'); depth -= 1; continue
    if t.startswith('<hp:cellAddr'):
        out.write('  '*depth + ' CELL ' + re.sub(r'<hp:cellAddr |/>', '', t) + ' @%d\n' % pos); continue
    s = t[6:-7]
    if s.strip():
        out.write('  '*depth + '   txt: ' + s[:70] + '\n')
out.close()
