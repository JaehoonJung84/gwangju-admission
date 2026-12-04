# -*- coding: utf-8 -*-
"""원래 글자크기 그대로 들어가지 못한 칸을 찾아, 줄마다 얼마나 넘치는지 알려 준다.

  python fitchk.py kl en [최소낙폭]

디자인의 글머리 점(벡터)은 제자리에 있는데 글월만 작아지면 점과 줄이 어긋난다.
그래서 '몇 pt 가 모자라나' 가 아니라 '한 줄에서 몇 글자를 줄여야 하나' 를 본다.
"""
import fitz, sys, io, importlib
import lay, cfg, rend

tag, lang = sys.argv[1], sys.argv[2]
drop = float(sys.argv[3]) if len(sys.argv) > 3 else 0.25
tr = importlib.import_module('%s_%s' % (lang, tag))
OVER = getattr(tr, 'OVER', {})
F = rend.Fonts(lang)
lay.set_margin(cfg.DOCS[tag]['margin'])
doc = fitz.open(cfg.src(tag))
out = []
for pi, page in enumerate(doc):
    for ci, c in enumerate(lay.cells_of(page)):
        tx = OVER.get((tag, pi + 1, ci), tr.T.get(c['key']))
        if not tx:
            continue
        tx = rend.fix(rend.intl(tx))
        L0, R0 = c.get('cell0', c['cell'])
        it = ((L0 > lay.PAGE_L + 0.5) or (R0 < lay.PAGE_R - 0.5)) and c.get('rowfound', True)
        s, lines, left, avail, w = rend.layout_lines(c, tx, it, F)
        if s > c['size'] - drop + 0.001 and len(lines) <= len(c['lines']):
            continue
        f = F.font[F.w(c['font'])]
        segs = []
        for seg in tx.split(chr(10)):
            wd = f.text_length(seg, c['size'])
            segs.append((wd - avail, seg))
        out.append((c['size'] - s, pi + 1, ci, c['size'], s, len(c['lines']), len(lines), avail, segs))

out.sort(reverse=True)
for d, pno, ci, sz0, s, n0, n, avail, segs in out:
    print('p%-2d ci%-3d  %.2f -> %.2f   줄 %d -> %d   폭 %.1f' % (pno, ci, sz0, s, n0, n, avail))
    for over, seg in segs:
        if over > 0:
            print('      +%5.1f pt 넘침  %s' % (over, seg[:120]))
print(len(out), 'cells')
