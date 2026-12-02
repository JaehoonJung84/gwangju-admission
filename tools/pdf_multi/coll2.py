# -*- coding: utf-8 -*-
"""글월이 네모 상자(띠·버튼)의 위·아래 모서리를 뚫는 곳.  python coll2.py ug en"""
import fitz, sys, io
import cfg

def edges(page):
    out = []
    for g in page.get_drawings():
        r = g['rect']
        if r.width > 8 and r.height > 4:
            out.append((round(r.y0, 2), round(r.x0, 2), round(r.x1, 2)))
            out.append((round(r.y1, 2), round(r.x0, 2), round(r.x1, 2)))
    return out

def hits(page, pad=1.2):
    rs = edges(page)
    out = []
    for b in page.get_text('dict')['blocks']:
        if b['type'] != 0: continue
        for l in b['lines']:
            for s in l['spans']:
                if not s['text'].strip(): continue
                bb = [round(v, 2) for v in s['bbox']]
                for y, x0, x1 in rs:
                    if bb[1] + pad < y < bb[3] - pad and x0 < bb[2] - 1 and x1 > bb[0] + 1:
                        out.append((round(y,1), bb, s['text'][:55], round(s['size'],1)))
                        break
    return out

tag, lang = sys.argv[1], sys.argv[2]
src = fitz.open(cfg.src(tag)); doc = fitz.open('out_%s_%s.pdf' % (tag, lang))
rep = []
for pi in range(doc.page_count):
    base = {(round(h[0]), round(h[1][0] / 40)) for h in hits(src[pi])}
    for y, b, t, sz in hits(doc[pi]):
        if (round(y), round(b[0] / 40)) in base: continue
        rep.append('p%-3d edge y=%-7s box=%s sz%.1f | %s' % (pi + 1, y, b, sz, t))
io.open('coll2_%s_%s.txt' % (tag, lang), 'w', encoding='utf-8').write('\n'.join(rep))
print(len(rep), 'hits')
for r in rep: print(r)
