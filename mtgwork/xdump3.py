import sys, os
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.stderr.reconfigure(encoding='utf-8', errors='replace')

B = r"C:\Users\user\Desktop\★국제협력처\1. 학부\2026-2학기\입학결과 보고"
p = os.path.join(B, r"★2026학년도 후기 외국인 유학생 학부 과정 신편입학 결과.xlsx")
d = open(p, 'rb').read()
print('size', len(d), 'sig', d[:8].hex())
for key in (b'W\x00o\x00r\x00k\x00b\x00o\x00o\x00k', b'B\x00o\x00o\x00k',
            b'Workbook', b'Book', b'W\x00o\x00r\x00d', b'H\x00w\x00p'):
    print(key[:12], d.find(key))
# print all 4-byte-ish ascii-ish directory names
import re
names = set(re.findall(rb'(?:[\x20-\x7e]\x00){3,31}', d[:len(d)]))
out = []
for n in names:
    try:
        s = n.decode('utf-16-le')
    except Exception:
        continue
    if len(s) >= 3:
        out.append(s)
print(sorted(set(out))[:60])
