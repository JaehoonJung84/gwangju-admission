# -*- coding: utf-8 -*-
"""내용흐름(content stream) 의 선·바탕칠·도형을 좌표로 찾아 지우거나 옮긴다."""
import re
NUM = r"[-+]?[0-9]*\.?[0-9]+"

def _n(v):
    s = ("%.4f" % v).rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s

# --- 선 : q 1 0 0 1 X Y cm [w/gs] 0 0 m A B l S Q ---------------------------
RE_SG = re.compile(r"q\s+1\s+0\s+0\s+1\s+(" + NUM + r")\s+(" + NUM + r")\s+cm\s*"
                   r"((?:(?:" + NUM + r"\s+w|/[A-Za-z0-9_.#\-]+\s+gs)\s*)*)"
                   r"0\s+0\s+m\s*(" + NUM + r")\s+(" + NUM + r")\s+l\s*S\s*Q")

class Seg(object):
    def __init__(s, m):
        s.span = m.span(); s.mid = m.group(3)
        s.x = float(m.group(1)); s.y = float(m.group(2))
        s.a = float(m.group(4)); s.b = float(m.group(5))
    @property
    def x0(s): return min(s.x, s.x + s.a)
    @property
    def x1(s): return max(s.x, s.x + s.a)
    @property
    def y0(s): return min(s.y, s.y + s.b)
    @property
    def y1(s): return max(s.y, s.y + s.b)
    def text(s):
        return "q 1 0 0 1 %s %s cm %s0 0 m %s %s l S Q" % (
            _n(s.x), _n(s.y), s.mid, _n(s.a), _n(s.b))

def segs(src): return [Seg(m) for m in RE_SG.finditer(src)]

# --- 바탕칠(토막 경로) : (X Y m / X Y l* / X Y l h)+  f --------------------
RE_PATH = re.compile(r"((?:" + NUM + r" " + NUM + r" m\n(?:" + NUM + r" " + NUM +
                     r" l\n)*" + NUM + r" " + NUM + r" l h\n)+)[ ]*f\n")

class Path(object):
    def __init__(s, m):
        s.span = m.span()
        s.subs = []
        for sp in re.findall(r"(?:" + NUM + r" " + NUM + r" m\n(?:" + NUM + r" " + NUM +
                             r" l\n)*" + NUM + r" " + NUM + r" l h\n)", m.group(1)):
            pts = [(float(a), float(b)) for a, b in
                   re.findall(r"(" + NUM + r") (" + NUM + r") [ml]", sp)]
            xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
            s.subs.append((min(xs), min(ys), max(xs), max(ys)))
    def bbox(s):
        return (min(b[0] for b in s.subs), min(b[1] for b in s.subs),
                max(b[2] for b in s.subs), max(b[3] for b in s.subs))

def paths(src): return [Path(m) for m in RE_PATH.finditer(src)]

# --- 네모칠 : X Y W H re ---------------------------------------------------
RE_RC = re.compile(r"(" + NUM + r") (" + NUM + r") (" + NUM + r") (" + NUM + r") re")

class Rc(object):
    def __init__(s, m):
        s.span = m.span()
        s.x, s.y, s.w, s.h = [float(m.group(i)) for i in range(1, 5)]
    def bbox(s):
        return (min(s.x, s.x + s.w), min(s.y, s.y + s.h),
                max(s.x, s.x + s.w), max(s.y, s.y + s.h))

def rects(src): return [Rc(m) for m in RE_RC.finditer(src)]

# --- 도형 덩이 : q 1 0 0 1 X Y cm ... Q (안에 q 가 없는 것) ----------------
RE_BLOB = re.compile(r"q\s*\n1 0 0 1 (" + NUM + r") (" + NUM + r") cm[ ]*\n"
                     r"((?:(?!\bq\b)(?!\bQ\b).)*?)\n[ ]*Q\b", re.S)

class Blob(object):
    def __init__(s, m):
        s.span = m.span(); s.body = m.group(3)
        s.x = float(m.group(1)); s.y = float(m.group(2))
        pts = [(float(a), float(b)) for a, b in
               re.findall(r"(" + NUM + r") (" + NUM + r")(?= [mlc])", s.body)]
        pts += [(float(a), float(b)) for a, b in
                re.findall(r"(" + NUM + r") (" + NUM + r") [a-z]*\n", "")]
        if not pts: pts = [(0.0, 0.0)]
        s.lx0 = min(p[0] for p in pts); s.ly0 = min(p[1] for p in pts)
        s.lx1 = max(p[0] for p in pts); s.ly1 = max(p[1] for p in pts)
    def bbox(s):
        return (s.x + s.lx0, s.y + s.ly0, s.x + s.lx1, s.y + s.ly1)
    def head(s):
        return "q\n1 0 0 1 %s %s cm \n" % (_n(s.x), _n(s.y))

def blobs(src): return [Blob(m) for m in RE_BLOB.finditer(src)]
