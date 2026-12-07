# -*- coding: utf-8 -*-
import sys, io, fitz, csedit, refit, grid
SRC, OUT, MODE = sys.argv[1], sys.argv[2], sys.argv[3]
doc = fitz.open(SRC); LOG = []
for pno in range(doc.page_count):
    try: cs = csedit.CS(doc, pno)
    except Exception: continue
    G = grid.Grid(doc[pno])
    if len(G.xs) < 2: continue
    jobs = refit.plan(cs, G)
    if not jobs: continue
    LOG.append("##### %d 쪽" % (pno + 1))
    if MODE == "apply":
        refit.apply(cs, jobs, LOG); cs.flush()
    else:
        for c, its, cur, s, lines in jobs:
            LOG.append("  [%6.1f~%6.1f, %6.1f~%6.1f] sz%.2f->%.2f  %s" %
                       (c[0], c[1], c[2], c[3], cur, s, lines))
if MODE == "apply":
    doc.save(OUT, deflate=True, garbage=0, clean=False)
io.open(sys.argv[4], "w", encoding="utf-8").write("\n".join(LOG) + "\n")
print("done", len(LOG))
