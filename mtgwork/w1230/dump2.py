# -*- coding: utf-8 -*-
import csv, io
rows = list(csv.reader(io.open('sheet2.csv', encoding='utf-8')))
o = io.open('cur2.txt','w',encoding='utf-8')
for i, r in enumerate(rows):
    if i < 3: continue
    cell = lambda j: (r[j].strip() if j < len(r) else u'')
    if not any(cell(j) for j in range(0,5)): continue
    o.write(u"\n===== row %d  부서=%s  작성자=%s\n" % (i, cell(0), cell(1)))
    for j, nm in ((2,u'실시'),(3,u'계획'),(4,u'협의')):
        if cell(j):
            o.write(u"--[%s]--\n%s\n" % (nm, cell(j)))
o.close()
