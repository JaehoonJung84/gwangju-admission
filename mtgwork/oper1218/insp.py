import io, re, zipfile
z = zipfile.ZipFile('p0.hwpx')
print([i.filename for i in z.infolist()])
s = z.read('Contents/section0.xml').decode('utf-8')
io.open('sec0.xml', 'w', encoding='utf-8').write(s)
h = z.read('Contents/header.xml').decode('utf-8')
io.open('hdr.xml', 'w', encoding='utf-8').write(h)
print('paraPr itemCnt', re.search(r'<hh:paraProperties itemCnt="(\d+)"', h).group(1))
print('charPr itemCnt', re.search(r'<hh:charProperties itemCnt="(\d+)"', h).group(1))
print('borderFill itemCnt', re.search(r'<hh:borderFills itemCnt="(\d+)"', h).group(1))

# 최상위 문단
tops, depth, start = [], 0, None
for m in re.finditer(r'<hp:p\b[^>]*?(/?)>|</hp:p>', s):
    if m.group(0).startswith('</'):
        depth -= 1
        if depth == 0:
            tops.append((start, m.end()))
    else:
        if m.group(1) == '/':
            if depth == 0:
                tops.append((m.start(), m.end()))
            continue
        if depth == 0:
            start = m.start()
        depth += 1
out = io.open('tops.txt', 'w', encoding='utf-8')
out.write('바깥 문단 %d\n' % len(tops))
for n, (a, b) in enumerate(tops):
    p = s[a:b]
    pp = re.search(r'paraPrIDRef="(\d+)"', p)
    ts = ''.join(re.findall(r'<hp:t>(.*?)</hp:t>', p, re.S))
    out.write('[%d] %d..%d len=%d pp=%s tbl=%d %r\n'
              % (n, a, b, b - a, pp.group(1) if pp else '-', p.count('<hp:tbl'), ts[:120]))
out.close()
