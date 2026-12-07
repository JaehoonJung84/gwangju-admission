# -*- coding: utf-8 -*-
"""글머리 점(•)과 글줄이 어긋날 자리를 찾는다.  python dots.py kl vi

디자인의 점은 그림이라 제자리에 박혀 있다. 번역문의 줄 수가 원본과 다르면
점 하나가 허공에 뜨거나 점 없는 줄이 생긴다. 표 밖(본문 덩이)만 본다.
"""
import fitz, sys, io, importlib
import lay, cfg, rend

tag, lang = sys.argv[1], sys.argv[2]
tr = importlib.import_module('%s_%s' % (lang, tag))
OVER = getattr(tr, 'OVER', {})
F = rend.Fonts(lang)
lay.set_margin(cfg.DOCS[tag]['margin'])
doc = fitz.open(cfg.src(tag))
rows = []
for pi, page in enumerate(doc):
    for ci, c in enumerate(lay.cells_of(page)):
        tx = OVER.get((tag, pi + 1, ci), tr.T.get(c['key']))
        if not tx:
            continue
        L0, R0 = c.get('cell0', c['cell'])
        it = ((L0 > lay.PAGE_L + 0.5) or (R0 < lay.PAGE_R - 0.5)) and c.get('rowfound', True)
        if it or len(c['lines']) < 2:
            continue
        s, lines, left, avail, w = rend.layout_lines(c, rend.fix(rend.intl(tx)), it, F)
        n = len([1 for t, _ in lines if t])
        if n == len(c['lines']):
            continue
        rows.append('p%-3d ci%-3d 줄 %d -> %d  %.2f->%.2f  폭 %.1f | %s'
                    % (pi + 1, ci, len(c['lines']), n, c['size'], s, avail,
                       tx[:70].replace(chr(10), ' / ')))
io.open('dots_%s_%s.txt' % (tag, lang), 'w', encoding='utf-8').write(chr(10).join(rows))
print(len(rows), 'cells')
for r in rows:
    print(r)
