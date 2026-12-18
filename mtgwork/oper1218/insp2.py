import io, re
s = io.open('sec0.xml', encoding='utf-8').read()
A, B = 20543, 67576
p = s[A:B]
out = io.open('p1.txt', 'w', encoding='utf-8')
depth = 0
for m in re.finditer(r'<hp:tbl |</hp:tbl>|<hp:cellAddr [^/]*/>|<hp:p [^>]*>|<hp:t>(.*?)</hp:t>|<hp:cellSz [^/]*/>|<hp:cellSpan [^/]*/>|vertAlign="[A-Z]+"', p, re.S):
    t = m.group(0)
    if t.startswith('<hp:tbl'):
        depth += 1; out.write('  '*depth + 'TBL@%d\n' % (A+m.start())); continue
    if t == '</hp:tbl>':
        out.write('  '*depth + '/TBL\n'); depth -= 1; continue
    if t.startswith('<hp:cellAddr'):
        out.write('  '*depth + ' CELL ' + re.sub(r'<hp:cellAddr |/>','',t) + ' @%d' % (A+m.start())); continue
    if t.startswith('<hp:cellSpan') or t.startswith('<hp:cellSz'):
        out.write(' ' + re.sub(r'<hp:cell(Span|Sz) |/>','',t)); continue
    if t.startswith('vertAlign'):
        out.write(' ' + t + '\n'); continue
    if t.startswith('<hp:p '):
        pp = re.search(r'paraPrIDRef="(\d+)"', t).group(1)
        out.write('  '*depth + '  p pp=%s @%d\n' % (pp, A+m.start())); continue
    txt = m.group(1)
    if txt.strip():
        out.write('  '*depth + '     t: ' + txt[:90] + '\n')
out.close()
