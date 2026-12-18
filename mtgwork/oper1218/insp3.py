import io, re
s = io.open('sec0.xml', encoding='utf-8').read()
out = io.open('p1cp.txt', 'w', encoding='utf-8')
for m in re.finditer(r'<hp:p [^>]*>.*?</hp:p>', s[20543:67576], re.S):
    p = m.group(0)
    if '<hp:tbl' in p[:p.index('</hp:run>') if '</hp:run>' in p else len(p)]:
        pass
    pp = re.search(r'paraPrIDRef="(\d+)"', p).group(1)
    desc = []
    for rm in re.finditer(r'<hp:run charPrIDRef="(\d+)"(/>|>(.*?)</hp:run>)', p, re.S):
        cp, tail, inner = rm.group(1), rm.group(2), rm.group(3)
        if tail == '/>':
            desc.append('[%s]<e>' % cp)
        else:
            ts = ''.join(re.findall(r'<hp:t>(.*?)</hp:t>', inner, re.S))
            desc.append('[%s]%s%r' % (cp, 'TBL' if '<hp:tbl' in inner else '', ts[:50]))
    out.write('pp=%-3s %s\n' % (pp, ' '.join(desc)))
out.close()
