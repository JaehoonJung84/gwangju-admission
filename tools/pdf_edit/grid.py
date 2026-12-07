# -*- coding: utf-8 -*-
"""쪽 안의 표를 격자로 읽어, 한 점이 들어 있는 칸(합쳐진 칸 포함)을 돌려준다."""
import collections

TOL = 1.0

def _merge(vals):
    out = []
    for v in sorted(vals):
        if out and v - out[-1][-1] <= TOL: out[-1].append(v)
        else: out.append([v])
    return [sum(g) / len(g) for g in out]

def _near(keys, v):
    return min(keys, key=lambda k: abs(k - v))

class Grid(object):
    def __init__(s, page):
        V = collections.defaultdict(list); Hh = collections.defaultdict(list)
        for dr in page.get_drawings():
            if dr["type"] != "s": continue
            for it in dr["items"]:
                if it[0] == "l":
                    (ax, ay), (bx, by) = it[1], it[2]
                    if abs(ax - bx) < .06 and abs(by - ay) > 1.0:
                        V[round(ax, 1)].append((min(ay, by), max(ay, by)))
                    elif abs(ay - by) < .06 and abs(bx - ax) > 1.0:
                        Hh[round(ay, 1)].append((min(ax, bx), max(ax, bx)))
                elif it[0] == "re":
                    r = it[1]
                    V[round(r.x0, 1)].append((r.y0, r.y1)); V[round(r.x1, 1)].append((r.y0, r.y1))
                    Hh[round(r.y0, 1)].append((r.x0, r.x1)); Hh[round(r.y1, 1)].append((r.x0, r.x1))
        pa = page.rect.width * page.rect.height
        for dr in page.get_drawings():          # 머리칸 띠 같은 바탕칠의 위·아래 모서리
            if dr["type"] == "s": continue
            r = dr["rect"]
            if r.width < 20 or r.height < 5 or r.width * r.height > .45 * pa: continue
            Hh[round(r.y0, 1)].append((r.x0, r.x1)); Hh[round(r.y1, 1)].append((r.x0, r.x1))
        # 바깥 테두리 보충
        if V and Hh:
            for y, segs in list(Hh.items()):
                pass
            allx = [a for segs in Hh.values() for a, b in segs] + \
                   [b for segs in Hh.values() for a, b in segs]
            ally = [a for segs in V.values() for a, b in segs] + \
                   [b for segs in V.values() for a, b in segs]
        def runs(segs):
            out = []
            for a, b in sorted(segs):
                if out and a <= out[-1][1] + 0.8: out[-1][1] = max(out[-1][1], b)
                else: out.append([a, b])
            return [tuple(r) for r in out]
        s.V = dict((k, runs(v)) for k, v in V.items())
        s.H = dict((k, runs(v)) for k, v in Hh.items())
        s.xs = _merge(list(V) + ([min(allx), max(allx)] if V and Hh else []))
        s.ys = _merge(list(Hh) + ([min(ally), max(ally)] if V and Hh else []))

    def _cov(s, segs, a, b):
        if b - a <= 0: return 0.0
        tot = 0.0
        for p, q in sorted(segs):
            lo, hi = max(a, p), min(b, q)
            if hi > lo: tot += hi - lo
        return tot / (b - a)

    def vsep(s, x, y0, y1):
        k = _near(list(s.V), x) if s.V else None
        if k is None or abs(k - x) > TOL: return False
        return s._cov(s.V[k], y0, y1) >= 0.7

    def hsep(s, y, x0, x1):
        k = _near(list(s.H), y) if s.H else None
        if k is None or abs(k - y) > TOL: return False
        return s._cov(s.H[k], x0, x1) >= 0.7

    def hreach(s, y, x0, x1):
        k = _near(list(s.H), y) if s.H else None
        if k is None or abs(k - y) > TOL: return 0.0
        return s._cov(s.H[k], x0, x1)

    def vreach(s, x, y0, y1):
        k = _near(list(s.V), x) if s.V else None
        if k is None or abs(k - x) > TOL: return 0.0
        return s._cov(s.V[k], y0, y1)

    def _bound_h(s, cx, cy):
        """점을 위아래에서 감싸는 가로줄과, 둘이 함께 뻗은 x 범위"""
        up = dn = None
        for y, segs in s.H.items():
            for a, b in segs:
                if not (a - .4 <= cx <= b + .4): continue
                if y <= cy + .3 and (up is None or y > up[0]): up = (y, a, b)
                if y >= cy - .3 and (dn is None or y < dn[0]): dn = (y, a, b)
        if up is None or dn is None or dn[0] - up[0] < 3: return None
        return up[0], dn[0], max(up[1], dn[1]), min(up[2], dn[2])

    def cell(s, cx, cy):
        bh = s._bound_h(cx, cy)
        if bh is None: return None
        yu, yd, lo, hi = bh
        xs = [x for x in s.xs if lo - .4 <= x <= hi + .4]
        xs = _merge(xs + [lo, hi])
        j = None
        for k in range(len(xs) - 1):
            if xs[k] - .3 <= cx < xs[k + 1]: j = k; break
        if j is None: return None
        a, b = j, j
        while a > 0 and not s.vsep(xs[a], yu, yd): a -= 1
        while b < len(xs) - 2 and not s.vsep(xs[b + 1], yu, yd): b += 1
        x0, x1 = xs[a], xs[b + 1]
        # 위아래로 합쳐진 칸인지
        ys = [y for y in s.ys if y >= min(yu, yd) - 60 and y <= max(yu, yd) + 60]
        ys = _merge(ys + [yu, yd])
        iu = ys.index(_near(ys, yu)); idd = ys.index(_near(ys, yd))
        lim = max(s.vreach(x0, 0, 1e4), s.vreach(x1, 0, 1e4))
        def colok(p, q):
            return max(s.vreach(x0, p, q), s.vreach(x1, p, q)) >= 0.95
        u, d = iu, idd
        while u > 0 and not s.hsep(ys[u], x0, x1) and colok(ys[u - 1], ys[d]): u -= 1
        while d < len(ys) - 1 and not s.hsep(ys[d], x0, x1) and colok(ys[u], ys[d + 1]): d += 1
        return (x0, x1, ys[u], ys[d])
