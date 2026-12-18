import io, re
s = io.open('sec0.xml', encoding='utf-8').read()
out = io.open('cov.txt', 'w', encoding='utf-8')
for m in re.finditer(r'<hp:p [^>]*>.*?</hp:p>', s[873:20543], re.S):
    p = m.group(0)
    pp = re.search(r'paraPrIDRef="(\d+)"', p).group(1)
    desc = []
    for rm in re.finditer(r'<hp:run charPrIDRef="(\d+)"(/>|>(.*?)</hp:run>)', p, re.S):
        cp, tail, inner = rm.group(1), rm.group(2), rm.group(3)
        if tail == '/>':
            desc.append('[%s]<e>' % cp)
        else:
            ts = ''.join(re.findall(r'<hp:t>(.*?)</hp:t>', inner, re.S))
            desc.append('[%s]%s%r' % (cp, 'TBL' if '<hp:tbl' in inner else '', ts[:70]))
    out.write('@%-6d pp=%-3s %s\n' % (873 + m.start(), pp, ' '.join(desc)))
out.close()
