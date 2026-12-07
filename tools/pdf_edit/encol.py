# -*- coding: utf-8 -*-
"""대학원 영문: ○ 칸을 좁혀 학과명 칸을 넓히고 정식 영문 학과명을 넣는다."""
import sys, re, fitz, csedit, csx

NUM = r"-?\d*\.?\d+"
LOG = []
def log(*a): LOG.append(" ".join(str(x) for x in a))


# 색·굵기 명령이 cm 과 0 0 m 사이에 끼어도 잡는 선분 패턴
RE_SG2 = re.compile(r"q\s+1\s+0\s+0\s+1\s+(" + NUM + r")\s+(" + NUM + r")\s+cm\s*"
                    r"((?:[-+0-9./A-Za-z\[\]]+\s+)*?)"
                    r"0\s+0\s+m\s*(" + NUM + r")\s+(" + NUM + r")\s+l\s*S\s*Q")

class Sg2(object):
    def __init__(s, m):
        s.mid = m.group(3)
        s.x = float(m.group(1)); s.y = float(m.group(2))
        s.a = float(m.group(4)); s.b = float(m.group(5))
    @property
    def y0(s): return min(s.y, s.y + s.b)
    @property
    def y1(s): return max(s.y, s.y + s.b)

def mk_map(old, new):
    def m(x):
        for o, n in zip(old, new):
            if abs(x - o) < 0.6:
                return n + (x - o)
        for i in range(len(old) - 1):
            if old[i] < x < old[i + 1]:
                t = (x - old[i]) / (old[i + 1] - old[i])
                return new[i] + t * (new[i + 1] - new[i])
        return x
    return m

def fmt(v):
    s = "%.3f" % v
    s = s.rstrip("0").rstrip(".")
    return s if s not in ("", "-") else "0"

def remap_geom(st, y0, y1, mp):
    """표 영역(y0..y1) 안의 선·칠을 x 로 다시 매긴다"""
    src = st.src
    n = 0
    for m in RE_SG2.finditer(src):
        sg = Sg2(m)
        if not (y0 - 1 <= sg.y0 and sg.y1 <= y1 + 1):
            continue
        nx = mp(sg.x); na = mp(sg.x + sg.a) - nx
        if abs(nx - sg.x) < 1e-6 and abs(na - sg.a) < 1e-6:
            continue
        a, b = m.span()
        st.raw(a, b, "q 1 0 0 1 %s %s cm %s0 0 m %s %s l S Q" % (
            fmt(nx), fmt(sg.y), sg.mid, fmt(na), fmt(sg.b)))
        n += 1
    for m in csx.RE_PATH.finditer(src):
        p = csx.Path(m)
        bx0, by0, bx1, by1 = p.bbox()
        if not (y0 - 1 <= by0 and by1 <= y1 + 1):
            continue
        a, b = m.span(1)
        body = src[a:b]
        nb = re.sub(r"(" + NUM + r") (" + NUM + r") ([ml])",
                    lambda q: "%s %s %s" % (fmt(mp(float(q.group(1)))), q.group(2), q.group(3)),
                    body)
        if nb != body:
            st.raw(a, b, nb); n += 1
    for m in csx.RE_RC.finditer(src):
        rc = csx.Rc(m)
        lo, hi = min(rc.y, rc.y + rc.h), max(rc.y, rc.y + rc.h)
        if not (y0 - 1 <= lo and hi <= y1 + 1):
            continue
        nx = mp(rc.x); nw = mp(rc.x + rc.w) - nx
        if abs(nx - rc.x) < 1e-6 and abs(nw - rc.w) < 1e-6:
            continue
        a, b = m.span()
        st.raw(a, b, "%s %s %s %s re" % (fmt(nx), fmt(rc.y), fmt(nw), fmt(rc.h)))
        n += 1
    return n

def place(it, text, size, left, right, y=None):
    """칸 가운데에 글월을 놓는다 (필요하면 크기도 바꾼다)"""
    w = it.font.width(text, size, it.hs) + it.tc * len(text) * it.d * it.hs
    nx = (left + right) / 2.0 - w / 2.0
    if abs(size - it.size) < 1e-6:
        if text != it.text:
            it.st.settext(it, text)
        it.st.move(it, nx - it.x, 0 if y is None else y - it.y)
    else:
        it.st.drop(it)
        it.st.clone(it, text, nx, it.y if y is None else y, size=size)
    log("    %-42r -> %-42r sz%.2f x%.2f w%.1f (칸 %.1f)" % (it.text, text, size, nx, w, right - left))
    return w
