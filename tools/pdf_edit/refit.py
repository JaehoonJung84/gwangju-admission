# -*- coding: utf-8 -*-
"""표 칸 안에서 혼자 작아진 글월을, 같은 열의 보통 크기로 되살려 다시 앉힌다."""
import sys, io, re, fitz, csedit, collections, encol, grid

PAD_X, PAD_Y = 2.5, 1.2
LEAD = 1.38                      # 줄 간격 = 글자크기 x 1.38 (이 책들의 규칙)
BASE = 0.358                     # 칸 가운데에서 글줄 밑선까지 = 글자크기 x 0.358
BULLET = ('○', '※', '-', '•', '·', '*', '▸', '□')

def rules(page):
    V, Hh = [], []
    for dr in page.get_drawings():
        if dr["type"] != "s": continue
        for it in dr["items"]:
            if it[0] != "l": continue
            (ax, ay), (bx, by) = it[1], it[2]
            if abs(ax - bx) < 0.06 and abs(by - ay) > 1.5:
                V.append((ax, min(ay, by), max(ay, by)))
            elif abs(ay - by) < 0.06 and abs(bx - ax) > 1.5:
                Hh.append((ay, min(ax, bx), max(ax, bx)))
    # 칠해진 네모의 위아래 테두리도 가로 경계로 쓴다 (머리칸 띠 등)
    pa = page.rect.width * page.rect.height
    for dr in page.get_drawings():
        if dr["type"] == "s": continue
        r = dr["rect"]
        if r.width < 20 or r.height < 5: continue
        if r.width * r.height > 0.45 * pa: continue
        Hh.append((r.y0, r.x0, r.x1)); Hh.append((r.y1, r.x0, r.x1))
    for dr in page.get_drawings():
        if dr["type"] != "s": continue
        for it in dr["items"]:
            if it[0] != "re": continue
            r = it[1]
            V.append((r.x0, r.y0, r.y1)); V.append((r.x1, r.y0, r.y1))
            Hh.append((r.y0, r.x0, r.x1)); Hh.append((r.y1, r.x0, r.x1))
    return V, Hh

def paragraphs(items):
    """한 칸의 글줄들을 월(문단)로 묶는다"""
    out = []
    for it in items:
        t = it.text.strip()
        if not out or t[:1] in BULLET:
            out.append([t])
        else:
            out[-1].append(t)
    return [" ".join(p) for p in out]

def wrap(font, text, size, hs, tc, d, width):
    words = text.split(" ")
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w) if cur else w
        if font.width(t, size, hs) + tc * len(t) * d * hs <= width or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def plan(cs, G, strict=0.80, gap=1.0, only=None):
    H = cs.H
    cells = collections.defaultdict(list)
    for it in cs.items:
        if not it.text.strip(): continue
        c = G.cell(it.x + it.width() / 2.0, H - it.y)
        ok = (c and c[1] - c[0] < 0.8 * cs.page.rect.width and 6 <= c[3] - c[2] <= 110
              and c[1] - c[0] >= 15
              and max(G.vreach(c[0], c[2], c[3]), G.vreach(c[1], c[2], c[3])) >= 0.9)
        if ok:
            cells[tuple(round(v, 1) for v in c)].append(it)
    bycol = collections.defaultdict(list); fkey = {}
    for c, its in cells.items():
        f0 = sorted(its, key=lambda x: (-x.size, -x.y, x.x))[0]
        fkey[c] = (c[0], c[1], f0.font.res)
        bycol[fkey[c]].append(f0.size)
    jobs = []
    for c, its in sorted(cells.items(), key=lambda kv: (kv[0][2], kv[0][0])):
        its.sort(key=lambda x: -x.y)
        cur = max(x.size for x in its)
        sz = bycol[fkey[c]]
        cnt = collections.Counter(round(v, 2) for v in sz)
        top = max(cnt.items(), key=lambda kv: (kv[1], kv[0]))
        tgt = top[0] if (top[1] >= 2 and top[1] >= 0.4 * len(sz)) else cur
        x0, x1, y0, y1 = c
        over = max([it.x + it.width() - (x1 - 1.0) for it in its] +
                   [(x0 + 1.0) - it.x for it in its])
        if not (over > 1.0 and x1 - x0 > 60 and len(its) == 1): over = 0.0
        under = (len(sz) >= 2 and cur < 7.0 and cur < tgt * strict
                 and tgt - cur >= gap)
        if not (under or over > 0.5): continue
        W, Hh2 = x1 - x0 - 2 * PAD_X, y1 - y0 - 2 * PAD_Y
        paras = paragraphs(its)
        f = its[0]
        best = None
        s = tgt if under else cur
        floor = (cur + 0.6) if under else cur          # 절대 줄이지 않는다
        while s >= floor:
            lines = []
            for p in paras:
                lines += wrap(f.font, p, s, f.hs, f.tc, f.d, W)
            wide = max(f.font.width(t, s, f.hs) + f.tc * len(t) * f.d * f.hs for t in lines)
            if wide <= W and (len(lines) - 1) * LEAD * s + s * 1.1 <= Hh2:
                best = (s, lines); break
            s -= 0.25
        if best and (best[0] >= cur + 0.6 or over > 0.5):
            jobs.append([c, its, cur, best[0], best[1]])
    # 같은 행(y 범위)의 칸은 글자 크기를 맞춘다
    byrow = collections.defaultdict(list)
    for j in jobs: byrow[(j[0][2], j[0][3])].append(j)
    for row in byrow.values():
        if len(row) < 2: continue
        s = min(j[3] for j in row)
        if any(s < j[2] for j in row): continue
        for j in row:
            if j[3] == s: continue
            c, its, cur, _, _ = j
            f = its[0]; W = c[1] - c[0] - 2 * PAD_X
            lines = []
            for p in paragraphs(its): lines += wrap(f.font, p, s, f.hs, f.tc, f.d, W)
            j[3], j[4] = s, lines
    return jobs

def apply(cs, jobs, log):
    H = cs.H
    for c, its, cur, s, lines in jobs:
        x0, x1, y0, y1 = c
        cy = H - (y0 + y1) / 2.0              # PDF 좌표 칸 가운데
        centred = all(abs((it.x + it.width() / 2.0) - (x0 + x1) / 2.0) < 3.0 for it in its)
        f = its[0]
        n = len(lines)
        base0 = cy - BASE * s + (n - 1) / 2.0 * LEAD * s
        wid = [f.font.width(t, s, f.hs) + f.tc * len(t) * f.d * f.hs for t in lines]
        mw = max(wid)
        lx = min(q.x for q in its)
        if lx + mw > x1 - PAD_X or lx < x0 + PAD_X - 0.5:   # 칸을 벗어나면 가운데로
            lx = max(x0 + PAD_X, min((x0 + x1) / 2.0 - mw / 2.0, x1 - PAD_X - mw))
        for it in its: it.st.drop(it)
        for i, t in enumerate(lines):
            w = wid[i]
            nx = (x0 + x1) / 2.0 - w / 2.0 if centred else lx
            f.st.clone(f, t, nx, base0 - i * LEAD * s, size=s)
        log.append("  [%6.1f~%6.1f, %6.1f~%6.1f] sz%.2f->%.2f %s  %s"
                   % (x0, x1, y0, y1, cur, s, "가운데" if centred else "왼쪽", lines))
