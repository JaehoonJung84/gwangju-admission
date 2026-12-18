import io, re
s = io.open('sec0.xml', encoding='utf-8').read()
out = io.open('bf.txt', 'w', encoding='utf-8')
for name, st, en in (('개요표', 24166, 40231), ('예산표', 40667, 60229)):
    seg = s[st:en]
    out.write(name + ' ' + str(sorted(set(re.findall(r'<hp:tc [^>]*borderFillIDRef="(\d+)"', seg)))) + '\n')
    for n, r in enumerate(re.findall(r'<hp:tr>.*?</hp:tr>', seg, re.S)):
        bf = re.findall(r'borderFillIDRef="(\d+)"', r)
        ts = re.findall(r'<hp:t>(.*?)</hp:t>', r, re.S)
        hs = re.findall(r'height="(\d+)"', r)
        out.write('  row %d bf=%s h=%s %s\n' % (n, bf, hs[:1], ts[:4]))
out.close()
