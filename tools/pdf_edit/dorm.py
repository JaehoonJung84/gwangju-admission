# -*- coding: utf-8 -*-
import sys, io, fitz, csedit
from encol import place, log, LOG

SRC, OUT, WHICH = sys.argv[1], sys.argv[2], sys.argv[3]
doc = fitz.open(SRC)

JOBS = {
 'ug': [(19, [('Room', 'Room number', 'center')]),
        (20, [('○ What to bring: ID card, bedding, toiletries and personal items',
               '○ What to bring: passport, bedding, toiletries and personal items', 'left'),
              ('and obtain the supervisor’s confirmation',
               'and obtain the dormitory supervisor’s confirmation', 'left')])],
 'kl': [(6, [('Room', 'Room number', 'center'),
             ('What to bring: ID, bedding, toiletries, personal items',
              'What to bring: passport, bedding, toiletries, personal items', 'left'),
             ('Early withdrawal: file the form on the portal 3 days ahead, confirmed by the supervisor',
              'Early withdrawal: file the form on the portal 3 days ahead, confirmed by the dormitory supervisor',
              'left')])],
}
for pno, jobs in JOBS[WHICH]:
    cs = csedit.CS(doc, pno)
    for a, b, how in jobs:
        hits = [it for it in cs.items if it.text == a]
        if len(hits) != 1:
            raise KeyError("%s p%d %r -> %d 개" % (WHICH, pno + 1, a, len(hits)))
        it = hits[0]
        if how == 'center':
            c = it.x + it.width() / 2.0
            place(it, b, it.size, c - 60, c + 60)
        else:
            LIM = 473.0
            w = it.font.width(b, it.size, it.hs)
            sz = it.size
            if it.x + w > LIM:
                sz = round(it.size * (LIM - it.x) / w * 20) / 20.0
                it.st.drop(it); it.st.clone(it, b, it.x, it.y, size=sz)
            else:
                it.st.settext(it, b)
            log("p%-3d %r -> %r sz%.2f 끝 x=%.1f" % (pno + 1, a, b, sz,
                it.x + it.font.width(b, sz, it.hs)))
    print(pno + 1, cs.flush())
doc.save(OUT, deflate=True, garbage=0, clean=False)
io.open("dorm_%s.txt" % WHICH, "w", encoding="utf-8").write("\n".join(LOG) + "\n")
print("saved", OUT)
