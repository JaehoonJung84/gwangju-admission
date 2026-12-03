# -*- coding: utf-8 -*-
import csv, io, sys
rows = list(csv.reader(io.open('sheet.csv', encoding='utf-8')))
c0 = int(sys.argv[1])
def g(r, c):
    return (rows[r][c] if c < len(rows[r]) else '') or ''
print('=== 묶음 시작 열', c0, '| 머리말:', g(1, c0).strip() or g(1, c0 - 0).strip())
for r in range(3, len(rows)):
    dept = g(r, c0).strip().replace('\n', '')
    who = g(r, c0 + 1).strip()
    if not any(g(r, c0 + k).strip() for k in range(5)):
        continue
    print('\n######', r, '| 부서:', dept, '| 작성자:', who)
    for k, lab in ((2, '실시'), (3, '계획'), (4, '협의')):
        v = g(r, c0 + k).strip()
        if v:
            print('  --[%s]--' % lab)
            for line in v.splitlines():
                print('   ', line)
