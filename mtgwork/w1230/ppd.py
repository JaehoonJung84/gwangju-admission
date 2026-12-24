# -*- coding: utf-8 -*-
import io, re
h = io.open('hdr.xml', encoding='utf-8').read()
o = io.open('ppd.txt','w',encoding='utf-8')
paras = re.findall(r'<hh:paraPr [^>]*id="(\d+)".*?</hh:paraPr>', h, re.S)
for m in re.finditer(r'<hh:paraPr\b[^>]*\bid="(\d+)"[^>]*>(.*?)</hh:paraPr>', h, re.S):
    i = int(m.group(1))
    if i not in (23,54,55,60,62,69,70,71,72,73,64,65,66,67,25): continue
    mg = re.search(r'<hp:margin>(.*?)</hp:margin>', m.group(2), re.S)
    intent = re.search(r'<hc:intent [^>]*value="(-?\d+)"', mg.group(1)) if mg else None
    left = re.search(r'<hc:left [^>]*value="(-?\d+)"', mg.group(1)) if mg else None
    al = re.search(r'align="(\w+)"', m.group(0))
    o.write(u'paraPr %-3d align=%s intent=%s left=%s\n' % (i, al.group(1) if al else '?',
            intent.group(1) if intent else '-', left.group(1) if left else '-'))
o.close()
