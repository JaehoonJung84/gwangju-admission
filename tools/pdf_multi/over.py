# -*- coding: utf-8 -*-
"""칸에 주어진 세로 공간을 넘치는 글월을 찾는다.  python over.py ug en"""
import fitz, sys, io, importlib
import lay, cfg, rend

tag, lang = sys.argv[1], sys.argv[2]
tr = importlib.import_module('%s_%s' % (lang, tag)); F = rend.Fonts(lang)
lay.set_margin(cfg.DOCS[tag]['margin'])
doc = fitz.open(cfg.src(tag))
rows = []
for pi, page in enumerate(doc):
    for c in lay.cells_of(page):
        tx = tr.T.get(c['key'])
        if not tx:
            continue
        L0, R0 = c.get('cell0', c['cell'])
        it = ((L0 > lay.PAGE_L + 0.5) or (R0 < lay.PAGE_R - 0.5)) and c.get('rowfound', True)
        s, lines, left, avail, w = rend.layout_lines(c, rend.fix(tx), it, F)
        n = len([1 for t, _ in lines if t])
        rowh = (c['row'][1] - c['row'][0]) if it else max(c['limit'] - c['bbox'][1],
                                                          c['bbox'][3] - c['bbox'][1] + 2.0)
        need = (n - 1) * s * 1.15 + s * 1.22
        if need > rowh + 0.3:
            rows.append('p%-3d over %5.1f>%.1f sz%.2f n%d->%d | %s'
                        % (pi + 1, need, rowh, s, len(c['lines']), n, tx[:70].replace(chr(10), ' / ')))
io.open('over_%s_%s.txt' % (tag, lang), 'w', encoding='utf-8').write('\n'.join(rows))
print(len(rows), 'cells')
for r in rows:
    print(r)
