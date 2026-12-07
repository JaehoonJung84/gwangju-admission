# -*- coding: utf-8 -*-
import sys, io, fitz, csedit
from encol import place, log, LOG

SRC, OUT = sys.argv[1], sys.argv[2]
doc = fitz.open(SRC)

def one(cs, txt, **kw):
    hits = [it for it in cs.items if it.text == txt]
    if 'xlt' in kw: hits = [h for h in hits if h.x < kw['xlt']]
    if len(hits) != 1: raise KeyError("%r %d 개" % (txt, len(hits)))
    return hits[0]

# --- 6 쪽 단과대학·학과 안내 (왼쪽 맞춤이라 글월만 교체) --------------------
cs = csedit.CS(doc, 5)
for a, b in [('Sport Science', 'Sports Science'),
             ('Photography & Media', 'Photography, Image & Media'),
             ('Hotel Culinary & Baking', 'Hotel Culinary & Baking Arts'),
             ('Accounting & Taxation', 'Accounting & Tax'),
             ('Library & Info. Science', 'Library & Information Sciences')]:
    it = one(cs, a); it.st.settext(it, b)
    log("p6   %-26r -> %r  (끝 x=%.1f)" % (a, b, it.x + it.font.width(b, it.size, it.hs)))
print("p6:", cs.flush())

# --- 학과 소개 쪽 제목 -----------------------------------------------------
for pno, a, b in [(33, 'Photography & Media', 'Photography, Image & Media'),
                  (35, 'Hotel Culinary & Baking', 'Hotel Culinary & Baking Arts'),
                  (41, 'Library & Information Science', 'Library & Information Sciences')]:
    cs = csedit.CS(doc, pno)
    hits = [it for it in cs.items if it.text == a and it.size > 12]
    assert len(hits) == 1, (pno, a, len(hits))
    it = hits[0]
    w = it.font.width(b, it.size, it.hs)
    sz = it.size
    if it.x + w > 320.0:                       # 이 책 제목은 x=320 을 넘지 않는다
        sz = round(it.size * (320.0 - it.x) / w * 2) / 2.0
        it.st.drop(it); it.st.clone(it, b, it.x, it.y, size=sz)
    else:
        it.st.settext(it, b)
    log("p%-3d %-32r -> %r sz%.2f 끝 x=%.1f" % (pno + 1, a, b, sz,
        it.x + it.font.width(b, sz, it.hs)))
    cs.flush()

# --- 17·18 쪽 공과대학 이름에 'College of' 덧붙이기 ------------------------
for pno in (16, 17):
    cs = csedit.CS(doc, pno)
    it = one(cs, 'Engineering', xlt=90.0)
    L, R = 42.52, (90.63 if pno == 16 else 84.74)
    w = it.font.width('College of', it.size, it.hs)
    it.st.clone(it, 'College of', (L + R) / 2.0 - w / 2.0, it.y + 4.4, size=it.size)
    place(it, 'Engineering', it.size, L, R, it.y - 4.4)
    log("p%-3d 공과대학 -> 'College of' + 'Engineering'" % (pno + 1))
    cs.flush()

doc.save(OUT, deflate=True, garbage=0, clean=False)
io.open("ug_rest_log.txt", "w", encoding="utf-8").write("\n".join(LOG) + "\n")
print("saved", OUT)
