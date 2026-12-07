# -*- coding: utf-8 -*-
import sys, io, fitz, csedit, csx, encol
from encol import mk_map, remap_geom, place, log, LOG

SRC, OUT = sys.argv[1], sys.argv[2]
doc = fitz.open(SRC)
cs = csedit.CS(doc, 3)
H = cs.H

T1 = dict(
    y=(322.0, 609.0), hdr=585.0,
    old=[45.05, 87.269, 176.212, 213.913, 269.756, 310.698, 395.738, 450.571],
    new=[45.05, 87.269, 217.690, 240.690, 276.690, 310.698, 395.738, 450.571],
    hdrcell={'College': (0, 1), 'Department': (1, 2), 'Korean Track': (2, 4),
             'Bilingual': (3, 4), 'English': (4, 5), 'Majors Available': (5, 6),
             'Tuition': (6, 7), '(KRW)': (6, 7)},
    size={1: 6.75}, sz2={(3, 'Bilingual'): 7.5}, yy={},
    txt={(1, 'Business Admin.'): 'Business Administration',
         (1, 'Logistics Mgmt.'): 'Logistics & Distribution Management',
         (1, 'Hotel & Tourism'): 'Hotel & Tourism Management',
         (1, 'Hotel Culinary Arts'): 'Hotel & Food Service Culinary Arts',
         (1, 'Early Childhood'): 'Early Childhood Education',
         (1, 'Library & Info.'): 'Library & Information Sciences',
         (1, 'Urban & Real Estate'): 'Urban Regeneration & Real Estate',
         (1, 'Info. & Comm. Eng.'): 'Information & Communication Eng.',
         (1, 'Future Conv. Tech.'): 'Future Convergence Technology Eng.',
         (1, 'Disaster Safety Eng.'): 'Disaster Prevention & Safety Eng.',
         (0, 'Hum.\u00b7Soc.'): 'Hum.\u00b7Social',
         (0, 'Nat.'): 'Natural', (0, 'Science'): 'Science'},
)
T2 = dict(
    y=(50.0, 291.0), hdr=269.5,
    old=[45.05, 87.269, 179.410, 214.560, 270.400, 333.330, 396.260, 450.450],
    new=[45.05, 87.269, 240.330, 263.330, 299.330, 333.330, 396.260, 450.450],
    hdrcell={'Category': (0, 1), 'Department': (1, 2), 'Korean Track': (2, 4),
             'Bilingual': (3, 4), 'English': (4, 5), 'Majors': (5, 6),
             'Available': (5, 6), 'Tuition': (6, 7), '(KRW)': (6, 7)},
    size={1: 7.00}, sz2={(0, 'Inter-disc.'): 6.0, (3, 'Bilingual'): 7.5},
    yy={(0, 'Inter-disc.'): 63.5, (1, 'Korean Lang. Culture'): 177.5},
    txt={(1, 'Business Admin.'): 'Business Administration',
         (1, 'Logistics Mgmt.'): 'Logistics & Distribution Management',
         (1, 'Urban & Real Estate'): 'Urban Regeneration & Real Estate',
         (1, 'Hotel & Tourism'): 'Hotel & Tourism Management',
         (1, 'Early Childhood'): 'Early Childhood Education',
         (1, 'Korean Lang. Culture'): 'Korean Language\u00b7Culture',
         (1, 'Future Conv. Tech.'): 'Future Convergence Technology Eng.',
         (1, 'Disaster Safety Eng.'): 'Disaster Prevention & Safety Eng.',
         (1, 'Police, Law, Adm.'): 'Police\u00b7Judicial\u00b7Public Administration',
         (1, 'Photonics & ICT Eng.'): 'Photonics\u00b7Information Communication Eng.',
         (0, 'Inter-disc.'): 'Inter-'},
)

for T in (T1, T2):
    mp = mk_map(T['old'], T['new'])
    y0, y1 = T['y']
    n = sum(remap_geom(st, y0, y1, mp) for st in cs.streams)
    log("표 %s: 선/칠 %d 개 다시 매김" % (T['new'][2], n))
    for it in cs.items:
        if not (y0 <= it.y <= y1):
            continue
        cx = it.x + it.width() / 2.0
        old = T['old']
        i = None
        for k in range(len(old) - 1):
            if old[k] - 0.5 <= cx < old[k + 1]:
                i = k; break
        if i is None:
            log("  ? 칸 못찾음 %r x=%.2f" % (it.text, it.x)); continue
        if it.y >= T['hdr']:
            cell = T['hdrcell'].get(it.text)
            if cell is None:
                log("  ? 머리칸 모름 %r" % it.text); continue
            a, b = cell
        else:
            a, b = i, i + 1
        if a == b - 1 and T['new'][a] == old[a] and T['new'][b] == old[b] \
           and (i, it.text) not in T['txt']:
            continue                      # 안 움직이고 안 바뀌는 칸
        txt = T['txt'].get((i, it.text), it.text)
        sz = T['sz2'].get((i, it.text), T['size'].get(i, it.size))
        place(it, txt, sz, T['new'][a], T['new'][b], T['yy'].get((i, it.text)))

# --- 손으로 덧붙이는 두 번째 줄 ------------------------------------------
def find(txt, ylo, yhi):
    for it in cs.items:
        if it.text == txt and ylo <= it.y <= yhi: return it
    raise KeyError(txt)

# 표2: 한국어문화교육콘텐츠 — 둘째 줄
it = find('Korean Lang. Culture', 50, 291)
t2 = 'Education Contents'
w = it.font.width(t2, 7.0, it.hs)
it.st.clone(it, t2, (87.269 + 240.330) / 2.0 - w / 2.0, 169.0, size=7.0)
log("  + 둘째 줄 %r sz7.00 y168.281" % t2)

# 표2: 협동과정 — 둘째 줄
it = find('Inter-disc.', 50, 291)
t2 = 'disciplinary'
w = it.font.width(t2, 6.0, it.hs)
it.st.clone(it, t2, (45.05 + 87.269) / 2.0 - w / 2.0, 56.0, size=6.0)
log("  + 둘째 줄 %r sz6.00 y56.0" % t2)

print(cs.flush(), "streams changed")
doc.save(OUT, deflate=True, garbage=0, clean=False)
io.open("gr4log.txt", "w", encoding="utf-8").write("\n".join(LOG) + "\n")
print("saved", OUT)
