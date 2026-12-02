# -*- coding: utf-8 -*-
"""국문 디자인판과 중문 디자인판을 쪽마다 나란히 적는다(사람이 읽을 용도)."""
import fitz, io, re
import lay, ref

def cells(path):
    lay.set_margin((51.0, 385.5))
    d = fitz.open(path); out=[]
    for p in d:
        out.append([c['key'] for c in lay.cells_of(p) if c['key'].strip()])
    d.close(); return out

for ko, cn, m, tag in ref.PAIRS:
    if tag.endswith('2'):
        continue
    A, B = cells(ko), cells(cn)
    f = io.open('side_%s.txt' % tag[:2], 'w', encoding='utf-8')
    for i in range(max(len(A), len(B))):
        f.write('\n######## PAGE %d ########\n--- KO\n' % (i + 1))
        for t in (A[i] if i < len(A) else []):
            f.write('  %s\n' % t)
        f.write('--- CN\n')
        for t in (B[i] if i < len(B) else []):
            f.write('  %s\n' % t)
    f.close()
    print(tag, len(A), len(B))
