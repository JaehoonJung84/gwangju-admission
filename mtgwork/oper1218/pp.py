import io, re
h = io.open('hdr.xml', encoding='utf-8').read()
out = io.open('pp.txt', 'w', encoding='utf-8')
for idn in (7, 18, 36, 37, 38, 39, 40, 41, 42, 44, 45, 46, 47, 48):
    m = re.search(r'<hh:paraPr id="%d".*?</hh:paraPr>' % idn, h, re.S)
    if not m:
        out.write('pp %d 없음\n' % idn); continue
    t = m.group(0)
    al = re.search(r'<hh:align[^/]*/>', t)
    mg = re.search(r'<hh:margin>.*?</hh:margin>', t, re.S)
    out.write('pp %-3d %s\n     %s\n' % (idn, al.group(0) if al else '', mg.group(0) if mg else ''))
out.write('\n--- charPr ---\n')
for idn in (23, 42, 43, 44, 45, 46, 48, 49, 50, 51, 52, 53):
    m = re.search(r'<hh:charPr id="%d".*?</hh:charPr>' % idn, h, re.S)
    if not m:
        out.write('cp %d 없음\n' % idn); continue
    t = m.group(0)
    out.write('cp %-3d height=%s bold=%s color=%s\n' % (
        idn, re.search(r'height="(\d+)"', t).group(1),
        'Y' if '<hh:bold/>' in t else 'n',
        re.search(r'textColor="([^"]+)"', t).group(1)))
out.close()
