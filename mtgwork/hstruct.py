# -*- coding: utf-8 -*-
"""HWPX section0.xml 을 문단 단위로 훑어 본다 — 문단모양·글자모양 번호와 글월."""
import html, re, sys, zipfile
z = zipfile.ZipFile(sys.argv[1])
s = z.read('Contents/section0.xml').decode('utf-8')
# 표 칸 경계 표시
out = []
i = 0
depth = []
for m in re.finditer(r'<hp:p [^>]*paraPrIDRef="(\d+)"[^>]*>(.*?)</hp:p>|<hp:cellAddr colAddr="(\d+)" rowAddr="(\d+)"/>|<hp:tbl |</hp:tbl>', s, re.S):
    if m.group(3) is not None:
        out.append('        <<< 칸 끝 col=%s row=%s' % (m.group(3), m.group(4)))
        continue
    if m.group(0).startswith('<hp:tbl '):
        out.append('    ### 표 시작'); continue
    if m.group(0) == '</hp:tbl>':
        out.append('    ### 표 끝'); continue
    pp, body = m.group(1), m.group(2)
    cps = re.findall(r'charPrIDRef="(\d+)"', body)
    txt = html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'<hp:tbl .*?</hp:tbl>', '[표]', body, flags=re.S)))
    out.append('p%-4s cp=%-18s |%s' % (pp, ','.join(dict.fromkeys(cps)), txt[:110]))
print('\n'.join(out))
