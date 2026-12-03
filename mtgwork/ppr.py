# -*- coding: utf-8 -*-
import re, sys, zipfile
h = zipfile.ZipFile(sys.argv[1]).read('Contents/header.xml').decode('utf-8')
want = [int(x) for x in sys.argv[2:]]
for m in re.finditer(r'<hh:paraPr id="(\d+)".*?</hh:paraPr>', h, re.S):
    i = int(m.group(1))
    if want and i not in want:
        continue
    b = m.group(0)
    it = re.findall(r'<hc:intent value="(-?\d+)"', b)
    lf = re.findall(r'<hc:left value="(-?\d+)"', b)
    ls = re.search(r'<hh:lineSpacing type="(\w+)" value="(\d+)"', b)
    print('paraPr %-3d intent=%-16s left=%-10s 줄간격=%s' %
          (i, ','.join(it), ','.join(lf), (ls.group(1) + ' ' + ls.group(2)) if ls else '-'))
