# -*- coding: utf-8 -*-
import sys, io, fitz, csedit
from encol import place, log, LOG

SRC, OUT = sys.argv[1], sys.argv[2]
doc = fitz.open(SRC)

def find(cs, txt, ylo=-1e9, yhi=1e9):
    hits = [it for it in cs.items if it.text == txt and ylo <= it.y <= yhi]
    if len(hits) != 1:
        raise KeyError("%r 를 %d 개 찾음" % (txt, len(hits)))
    return hits[0]

# ---- 5 쪽 -----------------------------------------------------------------
cs = csedit.CS(doc, 4)
it = find(cs, 'Speech Therapy')
place(it, 'Clinical Speech-Language', 6.0, 74.41, 151.65, 479.501)
w = it.font.width('Therapy', 6.0, it.hs)
it.st.clone(it, 'Therapy', (74.41 + 151.65) / 2.0 - w / 2.0, 471.221, size=6.0)
log("  + 둘째 줄 'Therapy'")
it = find(cs, 'Nat.')
place(it, 'Natural', it.size, 44.74, 74.41)
it = find(cs, 'Science', 440, 470)
place(it, 'Science', it.size, 44.74, 74.41)
print("p5:", cs.flush())

# ---- 7 쪽 -----------------------------------------------------------------
cs = csedit.CS(doc, 6)
it = find(cs, 'Room')
c = it.x + it.width() / 2.0
place(it, 'Room number', it.size, c - 50, c + 50)
for old, new in [
    ('What to bring: ID, bedding, toiletries, personal items',
     'What to bring: passport, bedding, toiletries, personal items'),
    ('Early withdrawal: file the form on the portal 3 days ahead, confirmed by the supervisor',
     'Early withdrawal: file the form on the portal 3 days ahead, confirmed by the dormitory supervisor'),
]:
    it = find(cs, old)
    it.st.settext(it, new)
    log("    %r -> %r" % (old, new))
print("p7:", cs.flush())

doc.save(OUT, deflate=True, garbage=0, clean=False)
io.open("gr_rest_log.txt", "w", encoding="utf-8").write("\n".join(LOG) + "\n")
print("saved", OUT)
