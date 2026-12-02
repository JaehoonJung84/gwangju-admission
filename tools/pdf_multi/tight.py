# -*- coding: utf-8 -*-
"""너무 작아진 칸을 찾아 '한 줄에 몇 자까지' 를 알려준다.  python tight.py gr en 6.8"""
import fitz, sys, io, importlib
import lay, cfg, rend

tag, lang = sys.argv[1], sys.argv[2]
lim = float(sys.argv[3]) if len(sys.argv) > 3 else 6.8
tr = importlib.import_module('%s_%s' % (lang, tag))
F = rend.Fonts(lang)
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
        if s < lim:
            fo = F.font[w]
            per = int(avail / (fo.text_length('abcdefghij', c['size']) / 10.0))
            longest = max((len(t) for t, _ in lines), default=0)
            rows.append('p%-3d sz%.2f->%.2f  n%d->%d  avail%.0f  한줄 %d자까지 | %s'
                        % (pi + 1, c['size'], s, len(c['lines']), len(lines), avail, per, tx[:60].replace(chr(10), ' / ')))
io.open('tight_%s_%s.txt' % (tag, lang), 'w', encoding='utf-8').write(chr(10).join(rows))
print(len(rows), '개')
