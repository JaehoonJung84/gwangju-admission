# -*- coding: utf-8 -*-
"""글월이 괘선(가로줄)을 뚫고 지나가는 곳을 찾는다.  python coll.py ug en"""
import fitz, sys, io
import cfg

def hrules(page):
    out = []
    for g in page.get_drawings():
        r = g['rect']
        if r.height < 2.5 and r.width > 8:
            out.append((round((r.y0 + r.y1) / 2, 2), round(r.x0, 2), round(r.x1, 2)))
    return out

def spans(page):
    out = []
    for b in page.get_text('dict')['blocks']:
        if b['type'] != 0:
            continue
        for l in b['lines']:
            for s in l['spans']:
                if s['text'].strip():
                    out.append((s['text'], [round(v, 2) for v in s['bbox']], round(s['size'],2)))
    return out

def hits(page, pad=1.6):
    rs = hrules(page)
    out = []
    for t, b, sz in spans(page):
        for y, x0, x1 in rs:
            if b[1] + pad < y < b[3] - pad and x0 < b[2] - 1 and x1 > b[0] + 1:
                out.append((round(y,1), b, t[:60], sz))
                break
    return out

def main(tag, lang):
    src = fitz.open(cfg.src(tag))
    doc = fitz.open('out_%s_%s.pdf' % (tag, lang))
    rep = []
    for pi in range(doc.page_count):
        base = {(round(h[0]), round(h[1][0] / 40)) for h in hits(src[pi])}
        for y, b, t, sz in hits(doc[pi]):
            if (round(y), round(b[0] / 40)) in base:
                continue
            rep.append('p%-3d rule y=%-7s box=%s sz%.1f | %s' % (pi + 1, y, b, sz, t))
    io.open('coll_%s_%s.txt' % (tag, lang), 'w', encoding='utf-8').write('\n'.join(rep))
    print(len(rep), 'hits')
    for r in rep[:200]:
        print(r)

main(sys.argv[1], sys.argv[2])
