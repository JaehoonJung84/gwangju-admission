# -*- coding: utf-8 -*-
import html, re, sys, zipfile
sys.path.insert(0, r'C:\projects\tools\hwp')

def from_hwpx(p):
    z = zipfile.ZipFile(p)
    out = []
    for n in sorted(x for x in z.namelist() if re.match(r'Contents/section\d+\.xml$', x)):
        s = z.read(n).decode('utf-8').replace('</hp:p>', '\n')
        out.append(html.unescape(re.sub(r'<[^>]+>', '', s)))
    return '\n'.join(out)

def from_hwp(p):
    import hwpread
    return '\n'.join(a['text'] for a in hwpread.read(p)[0])

p = sys.argv[1]
print(from_hwpx(p) if p.lower().endswith('.hwpx') else from_hwp(p))
