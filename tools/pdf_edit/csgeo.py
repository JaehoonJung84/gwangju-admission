# -*- coding: utf-8 -*-
"""표의 선·바탕칠을 내용흐름에서 직접 옮긴다(색은 건드리지 않는다).

디자인 PDF 의 표는
  · 바탕칠: 칸마다 `x y w h re` 한 개씩
  · 선     : `q 1 0 0 1 X Y cm  0 0 m  W H l  S  Q`
로 그려져 있어, 숫자만 바꾸면 색·굵기·투명도가 그대로 따라온다.
"""
import re
NUM=r"[-+]?[0-9]*\.?[0-9]+"
def _n(v):
    s=("%.4f"%v).rstrip("0").rstrip(".")
    return "0" if s in ("","-0") else s

class Rc:
    """x y w h re"""
    def __init__(st, span, x,y,w,h): st.span=span; st.x=x; st.y=y; st.w=w; st.h=h
    @property
    def y0(st): return min(st.y, st.y+st.h)
    @property
    def y1(st): return max(st.y, st.y+st.h)
    def text(st): return "%s %s %s %s re"%(_n(st.x),_n(st.y),_n(st.w),_n(st.h))

class Sg:
    """q 1 0 0 1 X Y cm [.6 w /GS1 gs] 0 0 m A B l S Q"""
    def __init__(st, span, x,y,mid,a,b):
        st.span=span; st.x=x; st.y=y; st.mid=mid; st.a=a; st.b=b
    def text(st):
        return "q 1 0 0 1 %s %s cm %s0 0 m %s %s l S Q"%(
            _n(st.x),_n(st.y),st.mid,_n(st.a),_n(st.b))

RE_RC=re.compile(r"("+NUM+r")\s+("+NUM+r")\s+("+NUM+r")\s+("+NUM+r")\s+re")
RE_SG=re.compile(r"q\s+1\s+0\s+0\s+1\s+("+NUM+r")\s+("+NUM+r")\s+cm\s*"
                 r"((?:(?:"+NUM+r"\s+w|/[A-Za-z0-9_.#\-]+\s+gs)\s*)*)"
                 r"0\s+0\s+m\s*("+NUM+r")\s+("+NUM+r")\s+l\s*S\s*Q")

def scan(src):
    rcs=[Rc(m.span(), *[float(m.group(i)) for i in range(1,5)]) for m in RE_RC.finditer(src)]
    sgs=[Sg(m.span(), float(m.group(1)), float(m.group(2)), m.group(3),
            float(m.group(4)), float(m.group(5))) for m in RE_SG.finditer(src)]
    return rcs, sgs

def apply(src, objs):
    ed=sorted(((o.span[0],o.span[1],o.text()) for o in objs))
    out=[]; last=0
    for a,b,t in ed:
        if a<last: raise RuntimeError("겹친 수정")
        out.append(src[last:a]); out.append(t); last=b
    out.append(src[last:])
    return "".join(out)
