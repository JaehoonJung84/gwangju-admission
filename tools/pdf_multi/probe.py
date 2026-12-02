# -*- coding: utf-8 -*-
import fitz, sys, io, importlib
import lay, cfg, rend
tag, lang, pno = sys.argv[1], sys.argv[2], int(sys.argv[3])
pat = sys.argv[4] if len(sys.argv) > 4 else ''
tr = importlib.import_module('%s_%s' % (lang, tag))
F = rend.Fonts(lang)
lay.set_margin(cfg.DOCS[tag]['margin'])
doc = fitz.open(cfg.src(tag))
page = doc[pno - 1]
for ci, c in enumerate(lay.cells_of(page)):
    tx = tr.T.get(c['key'])
    if pat and pat not in (tx or '') and pat not in c['key']:
        continue
    L0, R0 = c.get('cell0', c['cell'])
    it = ((L0 > lay.PAGE_L + 0.5) or (R0 < lay.PAGE_R - 0.5)) and c.get('rowfound', True)
    print('--- ci%d  key=%r' % (ci, c['key'][:70]))
    print('    cell=%s cell0=%s bbox=%s row=%s found=%s limit=%s align=%s sz=%.2f n0=%d table=%s'
          % (c['cell'], c['cell0'], [round(v,1) for v in c['bbox']], c['row'], c['rowfound'],
             c['limit'], c['align'], c['size'], len(c['lines']), it))
    if tx:
        s, lines, left, avail, w = rend.layout_lines(c, rend.fix(tx), it, F)
        print('    -> sz%.2f n=%d avail=%.1f  %r' % (s, len(lines), avail, [t for t,_ in lines]))
