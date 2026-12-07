# -*- coding: utf-8 -*-
"""글월이 세로 괘선(열 경계)을 뚫고 나간 곳을 찾는다.  python vcoll.py ug vi

가로 괘선만 보던 coll.py 로는 '글자가 테두리에 겹친다' 는 지적을 못 잡는다.
원본(국문)에서도 같은 자리가 걸리면 디자인이 원래 그런 것이므로 뺀다.
"""
import fitz, sys, io
import cfg


def vrules(page):
    out = []
    for g in page.get_drawings():
        r = g['rect']
        if r.width < 2.5 and r.height > 5:
            out.append((round((r.x0 + r.x1) / 2, 2), round(r.y0, 2), round(r.y1, 2)))
        elif r.width > 5 and r.height > 5:
            out.append((round(r.x0, 2), round(r.y0, 2), round(r.y1, 2)))
            out.append((round(r.x1, 2), round(r.y0, 2), round(r.y1, 2)))
    return out


def hits(page, pad=0.8):
    rs = vrules(page)
    out = []
    for b in page.get_text('dict')['blocks']:
        if b['type'] != 0:
            continue
        for l in b['lines']:
            for s in l['spans']:
                if not s['text'].strip():
                    continue
                bb = [round(v, 2) for v in s['bbox']]
                for x, y0, y1 in rs:
                    if bb[0] + pad < x < bb[2] - pad and y0 < bb[3] - 1 and y1 > bb[1] + 1:
                        out.append((round(x, 1), bb, s['text'][:55], round(s['size'], 1)))
                        break
    return out


def main(tag, lang):
    src = fitz.open(cfg.src(tag))
    doc = fitz.open('out_%s_%s.pdf' % (tag, lang))
    rep = []
    for pi in range(doc.page_count):
        base = {(round(h[0]), round(h[1][1] / 20)) for h in hits(src[pi])}
        for x, bb, t, sz in hits(doc[pi]):
            if (round(x), round(bb[1] / 20)) in base:
                continue
            rep.append('p%-3d rule x=%-7s box=%s sz%.1f | %s' % (pi + 1, x, bb, sz, t))
    io.open('vcoll_%s_%s.txt' % (tag, lang), 'w', encoding='utf-8').write('\n'.join(rep))
    print(len(rep), 'hits')
    for r in rep[:120]:
        print(r)


main(sys.argv[1], sys.argv[2])
