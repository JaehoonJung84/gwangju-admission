import re, io
sec = open('sec0.xml', encoding='utf-8').read()
out = io.open('cmt.txt', 'w', encoding='utf-8')
for m in re.finditer(r'<hp:p [^>]*paraPrIDRef="13"[^>]*>.*?</hp:p>', sec, re.S):
    ts = ''.join(re.findall(r'<hp:t>(.*?)</hp:t>', m.group(0), re.S))
    out.write('@%d %r\n\n' % (m.start(), ts))
out.close()
