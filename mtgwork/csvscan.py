# -*- coding: utf-8 -*-
import csv, io, re, sys
rows = list(csv.reader(io.open('sheet.csv', encoding='utf-8')))
print('행', len(rows), '열', max(len(r) for r in rows))
for ri, r in enumerate(rows[:6]):
    for ci, v in enumerate(r):
        v = (v or '').strip()
        if v and len(v) < 60:
            print(ri, ci, repr(v))
    print('---')
