# -*- coding: utf-8 -*-
import csv, io
rows = list(csv.reader(io.open('sheet.csv', encoding='utf-8')))
o = io.open('hdr.txt','w',encoding='utf-8')
o.write(u"rows=%d cols=%d\n" % (len(rows), max(len(r) for r in rows)))
for i, r in enumerate(rows[:4]):
    for j, c in enumerate(r):
        if c.strip(): o.write(u"r%d c%d: %s\n" % (i, j, c.strip()[:80]))
    o.write(u"---\n")
o.close()
