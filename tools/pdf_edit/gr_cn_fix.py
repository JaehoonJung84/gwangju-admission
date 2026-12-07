# -*- coding: utf-8 -*-
import sys, os, re, fitz, csedit, csx

SRC = sys.argv[1]; OUT = sys.argv[2]
FDIR = "C:/projects/tools/pdf_multi/fonts"
doc = fitz.open(SRC)
H = doc[0].rect.height
log = []
def P(*a): log.append(" ".join(str(x) for x in a))

# ---------- 공통 : 빨간 검수 표시(글월) 와 화살표(주석) 지우기 --------------
for pg in doc:
    for an in list(pg.annots() or []):
        pg.delete_annot(an)
P("annots deleted")

def near(a, b, t=0.3): return abs(a - b) <= t

class Pg(object):
    def __init__(self, pno):
        self.cs = csedit.CS(doc, pno)
        self.st = self.cs.streams[0]          # 쪽 본문
        self.items = self.cs.items
    @property
    def src(self): return self.st.src
    def kill(self, a, b): self.st.raw(a, b, "")
    def drop_red(self):
        n = 0
        for it in self.items:
            if it.font.res.startswith("wspe_"):
                it.st.drop(it); n += 1
        return n

def del_col(pg, x0, xcut, ytop, ybot, col2r, dx, skip=()):
    """표 첫 칸을 지우고 둘째 칸을 왼쪽으로 넓힌다 (좌표는 fitz 위에서 잰 값)"""
    s = pg.src
    py0, py1 = H - ybot, H - ytop          # PDF 좌표 y 범위
    # 1) 세로선 지우기
    nv = 0
    for sg in csx.segs(s):
        if near(sg.x0, xcut) and near(sg.x1, xcut) and sg.y0 > py0 - 1 and sg.y1 < py1 + 1:
            pg.kill(*sg.span); nv += 1
    # 2) 가로선 왼쪽으로 늘이기 (그 y 에 첫 칸 토막이 없을 때만)
    hs = {}
    for sg in csx.segs(s):
        if not near(sg.y0, sg.y1): continue
        if not (py0 - 1 <= sg.y0 <= py1 + 1): continue
        hs.setdefault(round(sg.y0, 2), []).append(sg)
    nh = 0
    for y, lst in hs.items():
        if any(sg.x0 < xcut - 1 for sg in lst): continue      # 이미 첫 칸까지 그어져 있음
        left = min(lst, key=lambda g: g.x0)
        if not near(left.x0, xcut, 0.5): continue
        new = csx.Seg.__new__(csx.Seg)
        new.span, new.mid = left.span, left.mid
        new.x, new.y = x0, left.y
        new.a, new.b = left.x1 - x0, 0.0
        pg.st.raw(left.span[0], left.span[1], new.text()); nh += 1
    # 3) 첫 칸 바탕칠 지우기
    nf = 0
    for p in csx.paths(s):
        bb = p.bbox()
        if bb[0] > x0 - 1 and bb[2] < xcut + 1 and bb[1] > py0 - 1 and bb[3] < py1 + 1:
            pg.kill(*p.span); nf += 1
    for r in csx.rects(s):
        bb = r.bbox()
        if bb[0] > x0 - 1 and bb[2] < xcut + 1 and bb[1] > py0 - 1 and bb[3] < py1 + 1:
            pg.st.raw(r.span[0], r.span[1], "0 0 0 0 re"); nf += 1
    # 4) 글월 : 첫 칸은 지우고 둘째 칸은 옮긴다
    nd = nm = 0
    for it in pg.items:
        if it.font.res.startswith("wspe_"): continue
        top = H - it.y
        if not (ytop - 1 <= top <= ybot + 1): continue
        if it in skip: continue
        if it.x < xcut - 1:
            it.st.drop(it); nd += 1
        elif it.x < col2r:
            it.st.move(it, dx); nm += 1
    P("  del_col x=%.2f  세로선%d 가로선%d 바탕칠%d 글월지움%d 옮김%d" % (xcut, nv, nh, nf, nd, nm))

def recenter(pg, it, text, left, right):
    """같은 글꼴로 글월을 바꾸고 칸 한가운데 다시 놓는다"""
    w = it.font.width(text, it.size, it.hs) + it.tc * len(text) * it.d * it.hs
    nx = (left + right) / 2.0 - w / 2.0
    it.st.settext(it, text)
    it.st.move(it, nx - it.x)
    return nx

# ======================= 3쪽 : ※ 세 줄 지우기 ==============================
pg3 = Pg(2)
kill3 = ['※ 语言成绩仅认定报名截止日仍有效者',
         '※ 不限原专业均可申请，但须修读所申请专业规定的先修课程',
         '※ 详细资格条件依照我校研究生院学则及相关规定']
n = 0
for it in pg3.items:
    if it.text in kill3: it.st.drop(it); n += 1
P("p3 ※ 줄 지움 %d" % n)
assert n == 3

# ======================= 4쪽 : 표1·표2 첫 칸 삭제 ===========================
pg4 = Pg(3)
it_wh = [x for x in pg4.items if x.text == '文化内容系'][0]
del_col(pg4, 45.05, 87.27, 100.47, 385.72, 176.212, -21.11, skip=(it_wh,))
del_col(pg4, 45.05, 87.27, 418.09, 657.52, 179.41, -21.11)
recenter(pg4, it_wh, '文化产业管理系', 45.05, 176.212)
P("p4 文化内容系 -> 文化产业管理系")
P("p4 빨간글씨 %d" % pg4.drop_red())

# ======================= 5쪽 : 표3 첫 칸 삭제 + 용어 =========================
pg5 = Pg(4)
it_a = [x for x in pg5.items if x.text == '作业治疗系'][0]
it_b = [x for x in pg5.items if x.text == '作业治疗'][0]
del_col(pg5, 44.74, 74.41, 74.23, 290.04, 151.65, -14.835, skip=(it_a,))
recenter(pg5, it_a, '康复治疗学系', 44.74, 151.65)
recenter(pg5, it_b, '康复治疗学', 244.70, 342.49)
P("p5 作业治疗(系) -> 康复治疗学(系)")
P("p5 빨간글씨 %d" % pg5.drop_red())

# ======================= 6쪽 : ※ 문장 교체 =================================
pg6 = Pg(5)
it6 = [x for x in pg6.items if x.text.startswith('※ 校内奖学金')][0]
NEW6 = ['※ 校内奖学金按对申请人最有利的单一奖学金项目予以适用，奖学金适用期限共4个学期',
        '（插班生包括原就读学校已获认可的学期）']
it6.st.drop(it6)
P("p6 ※ 문장 교체 준비 (x=%.2f y=%.2f size=%.2f)" % (it6.x, it6.y, it6.size))
P("p6 빨간글씨 %d" % pg6.drop_red())

# ======================= 7쪽 ==============================================
pg7 = Pg(6)
# (1) 公布房间 -> 公布房间号
it = [x for x in pg7.items if x.text == '公布房间'][0]
recenter(pg7, it, '公布房间号', 328.10, 381.29)
# (2) 身份证 -> 护照 (글자 하나씩 찍힌 줄)
row = sorted([x for x in pg7.items if abs(x.y - 465.441) < 0.01], key=lambda x: x.x)
assert "".join(x.text for x in row).startswith('需自备：身份证、'), "".join(x.text for x in row)
row[4].st.settext(row[4], '护'); row[5].st.settext(row[5], '照')
row[6].st.drop(row[6])
for x in row[7:]: x.st.move(x, -8.0)
P("p7 身份证 -> 护照")
# (3) 舍监 -> 宿管老师 (师·老 글리프가 없어 줄을 통째로 다시 찍는다)
row2 = sorted([x for x in pg7.items if abs(x.y - 426.441) < 0.01], key=lambda x: x.x)
old2 = "".join(x.text for x in row2)
assert old2 == '中途退宿：须在退宿前3日于门户系统填写退宿申请表并经舍监确认', old2
NEW7 = '中途退宿：须在退宿前3日于门户系统填写退宿申请表并经宿管老师确认'
x7, y7, sz7 = row2[0].x, row2[0].y, row2[0].size
for x in row2: x.st.drop(x)
P("p7 舍监 -> 宿管老师")
# (4) 학위논문 대체제도 표 삭제
TB = (65.70, 510.20, 450.70, 538.55)      # fitz
pt0, pt1 = H - TB[3], H - TB[1]
nn = 0
s7 = pg7.src
for sg in csx.segs(s7):
    if sg.x0 > TB[0] - 1 and sg.x1 < TB[2] + 1 and sg.y0 > pt0 - 1 and sg.y1 < pt1 + 1:
        pg7.kill(*sg.span); nn += 1
for p in csx.paths(s7):
    bb = p.bbox()
    if bb[0] > TB[0] - 1 and bb[2] < TB[2] + 1 and bb[1] > pt0 - 1 and bb[3] < pt1 + 1:
        pg7.kill(*p.span); nn += 1
for r in csx.rects(s7):
    bb = r.bbox()
    if bb[0] > TB[0] - 1 and bb[2] < TB[2] + 1 and bb[1] > pt0 - 1 and bb[3] < pt1 + 1:
        pg7.st.raw(r.span[0], r.span[1], "0 0 0 0 re"); nn += 1
ntx = 0
for it in pg7.items:
    top = H - it.y
    if TB[1] - 2 <= top <= TB[3] + 2 and TB[0] <= it.x <= TB[2]:
        it.st.drop(it); ntx += 1
P("p7 표 삭제 : 도형%d 글월%d" % (nn, ntx))
assert ntx == 6, ntx
# (5) 표 아래 내용 끌어올리기
DY = 31.90
nmv = 0
for it in pg7.items:
    if it.font.res.startswith("wspe_"): continue
    if (H - it.y) > TB[3] + 1:
        it.st.move(it, 0.0, DY); nmv += 1
nbl = 0
for b in csx.blobs(pg7.src):
    bb = b.bbox()
    if (H - bb[1]) > TB[3] + 1 and bb[2] - bb[0] < 6 and bb[3] - bb[1] < 6 and ' c\n' in b.body:
        pg7.st.raw(b.span[0], b.span[0] + len(b.head()),
                   "q\n1 0 0 1 %s %s cm \n" % (csx._n(b.x), csx._n(b.y + DY)))
        nbl += 1
P("p7 끌어올림 : 글월%d 글머리%d" % (nmv, nbl))
P("p7 빨간글씨 %d" % pg7.drop_red())

# ---------------------------------------------------------------- 쓰기
for pg in (pg3, pg4, pg5, pg6, pg7):
    for st in pg.cs.streams: st.flush()

# ---------------------------------------------------------------- 새 글월
def subset(src, chars, out):
    from fontTools import subset as fts
    opt = fts.Options(); opt.drop_tables += ['DSIG']; opt.notdef_outline = True
    sub = fts.Subsetter(options=opt); sub.populate(unicodes=[ord(c) for c in set(chars)])
    f = fts.load_font(src, opt); sub.subset(f); fts.save_font(f, out, opt)
    return out
R4 = subset(os.path.join(FDIR, "Noto-cn-400.ttf"), "".join(NEW6), "x400.ttf")
R7 = subset(os.path.join(FDIR, "Noto-cn-700.ttf"), NEW7, "x700.ttf")
p6 = doc[5]
p6.insert_font(fontname="XR", fontfile=R4)
p6.insert_text((it6.x, H - it6.y), NEW6[0], fontname="XR", fontsize=it6.size, color=(0.251, 0.251, 0.255))
ind = fitz.Font(fontfile=R4).text_length('※ ', it6.size)
p6.insert_text((it6.x + ind, H - it6.y + 9.0), NEW6[1], fontname="XR", fontsize=it6.size, color=(0.251, 0.251, 0.255))
p7 = doc[6]
p7.insert_font(fontname="XB", fontfile=R7)
p7.insert_text((x7, H - y7), NEW7, fontname="XB", fontsize=sz7, color=(0.251, 0.251, 0.255))
P("새 글월 찍음")

doc.save(OUT, garbage=3, deflate=True)
P("saved %s  %.1f MB" % (OUT, os.path.getsize(OUT) / 1048576.0))
open("make.log", "w", encoding="utf-8").write("\n".join(log))
pass
