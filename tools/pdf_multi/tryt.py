# -*- coding: utf-8 -*-
"""칸 하나에 어떤 글월이 몇 pt 로 들어가는지 미리 재 본다.

  python tryt.py gr vi 2 48 "첫 줄" "둘째 줄"      (줄마다 따로 적는다)
  python tryt.py gr vi 2 48 --key                 (지금 대역 그대로 재 본다)
"""
import sys, importlib
import fitz
import lay, cfg, rend

tag, lang, pno, ci = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
args = sys.argv[5:]
tr = importlib.import_module('%s_%s' % (lang, tag))
OVER = getattr(tr, 'OVER', {})
F = rend.Fonts(lang)
lay.set_margin(cfg.DOCS[tag]['margin'])
doc = fitz.open(cfg.src(tag))
c = lay.cells_of(doc[pno - 1])[ci]
L0, R0 = c.get('cell0', c['cell'])
it = ((L0 > lay.PAGE_L + 0.5) or (R0 < lay.PAGE_R - 0.5)) and c.get('rowfound', True)
tx = OVER.get((tag, pno, ci), tr.T.get(c['key'])) if (not args or args == ['--key']) \
    else chr(10).join(args)
tx = rend.fix(rend.intl(tx or ''))
s, lines, left, avail, w = rend.layout_lines(c, tx, it, F)
f = F.font[F.w(c['font'])]
print('key  %r' % c['key'][:70])
print('칸 %s  폭 %.1f  줄높이 %.1f  디자인 %.2fpt  원래 %d줄  표=%s'
      % (c['cell'], avail, c['row'][1] - c['row'][0], c['size'], len(c['lines']), it))
print('-> %.2fpt  %d줄' % (s, len(lines)))
for t, ind in lines:
    print('   %6.1f/%6.1f  %s' % (f.text_length(t, s) + ind, avail, t))
print('   [디자인 크기에서 줄마다 넘치는 양]')
for seg in tx.split(chr(10)):
    print('   %+7.1f pt  %s' % (f.text_length(seg, c['size']) - avail, seg[:100]))
