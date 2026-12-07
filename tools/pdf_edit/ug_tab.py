# -*- coding: utf-8 -*-
import sys, io, fitz, csedit
from encol import mk_map, remap_geom, place, log, LOG

SRC, OUT = sys.argv[1], sys.argv[2]
doc = fitz.open(SRC)

P17 = dict(pno=16, y=(42.0, 492.0), hdr=472.0,
    old=[42.52, 90.63, 184.17, 237.32, 286.93, 327.10, 377.19],
    new=[42.52, 90.63, 199.95, 253.10, 300.10, 327.10, 377.19],
    hdrcell={'College': (0, 1), 'Department/Division': (1, 2), 'Field': (2, 3),
             'Korean Track': (3, 4), 'English': (4, 5), 'Track': (4, 5),
             'Tuition (KRW)': (5, 6)},
    size={}, sz2={(3, 'Korean Track'): 6.5, (4, 'English'): 6.5, (4, 'Track'): 6.5}, yy={},
    txt={(1, 'Photography & Media'): 'Photography, Image & Media',
         (1, 'Hotel Culinary & Baking'): 'Hotel Culinary & Baking Arts',
         (1, 'Library & Info. Science'): 'Library & Information Sciences',
         (1, 'Mechanical & Auto. Eng.'): 'Mechanical & Automotive'})
P18 = dict(pno=17, y=(66.0, 492.0), hdr=461.0,
    old=[42.52, 84.74, 178.78, 217.62, 266.80, 326.19, 376.36],
    new=[42.52, 84.74, 227.35, 266.19, 290.19, 326.19, 376.36],
    hdrcell={'College': (0, 1), 'Department/Division': (1, 2), 'Field': (2, 3),
             'Korean Track': (3, 5), 'Bilingual': (4, 5),
             'Tuition': (5, 6), '(KRW)': (5, 6)},
    size={}, sz2={(4, 'Bilingual'): 7.5}, yy={},
    txt={(1, 'Hotel Culinary & Baking'): 'Hotel Culinary & Baking Arts',
         (1, 'Youth & Lifelong Education'): 'Youth Counseling & Lifelong Education',
         (1, 'Library & Info. Science'): 'Library & Information Sciences',
         (1, 'Mechanical & Auto. Eng.'): 'Mechanical & Automotive Engineering'})

for T in (P17, P18):
    cs = csedit.CS(doc, T['pno'])
    mp = mk_map(T['old'], T['new'])
    y0, y1 = T['y']
    n = sum(remap_geom(st, y0, y1, mp) for st in cs.streams)
    log("%d 쪽: 선/칠 %d 개 다시 매김" % (T['pno'] + 1, n))
    old = T['old']
    if T['pno'] == 16:
        mech = [x for x in cs.items if x.text == 'Mechanical & Auto. Eng.'][0]
        T['yy'][(1, 'Mechanical & Auto. Eng.')] = mech.y + 3.8
    for it in cs.items:
        if not (y0 <= it.y <= y1):
            continue
        cx = it.x + it.width() / 2.0
        i = None
        for k in range(len(old) - 1):
            if old[k] - 0.5 <= cx < old[k + 1]:
                i = k; break
        if i is None:
            log("  ? 칸 못찾음 %r x=%.2f y=%.2f" % (it.text, it.x, it.y)); continue
        if it.y >= T['hdr']:
            cell = T['hdrcell'].get(it.text)
            if cell is None:
                log("  ? 머리칸 모름 %r" % it.text); continue
            a, b = cell
        else:
            a, b = i, i + 1
        if T['new'][a] == old[a] and T['new'][b] == old[b] and (i, it.text) not in T['txt'] \
           and (i, it.text) not in T['sz2']:
            continue
        txt = T['txt'].get((i, it.text), it.text)
        sz = T['sz2'].get((i, it.text), T['size'].get(i, it.size))
        place(it, txt, sz, T['new'][a], T['new'][b], T['yy'].get((i, it.text)))
    # 기계자동차공학부(17쪽) 둘째 줄
    if T['pno'] == 16:
        w = mech.font.width('Engineering', mech.size, mech.hs)
        mech.st.clone(mech, 'Engineering', (T['new'][1] + T['new'][2]) / 2.0 - w / 2.0,
                      mech.y - 3.8, size=mech.size)
        log("  + 둘째 줄 'Engineering'")
    print(T['pno'] + 1, "streams:", cs.flush())

doc.save(OUT, deflate=True, garbage=0, clean=False)
io.open("ug_tab_log.txt", "w", encoding="utf-8").write("\n".join(LOG) + "\n")
print("saved", OUT)
