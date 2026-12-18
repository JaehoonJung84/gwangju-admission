# -*- coding: utf-8 -*-
"""제6차 국제협력운영위원회 회의자료 — 안건2(학부)·안건3(대학원) 쪽을 채운다.

이미 만들어진 제6차 HWP(안건 제목만 있고 알맹이가 빈 쪽)를 HWPX 로 바꾼 뒤
안건2·안건3 의 본문 칸(cellAddr 0,1 / colSpan 2)만 새로 짠다.
양식·서식은 제3차 회의자료(참고 샘플)의 같은 안건 쪽을 그대로 본떴다.

서식 번호(제6차 실측): 안건번호 charPr 31 · 제목 charPr 46 · 본문 paraPr 20 /
표칸 paraPr 4(가운데) · 10pt charPr 2 · 표머리 10pt 굵게 charPr 47(새로 붙임) ·
표칸 테두리 borderFill 3(흰바탕) / 11(#BFBFBF 머리)
새 서식은 반드시 목록 맨 뒤에 붙인다(가운데 끼우면 뒤 번호가 전부 밀린다).
"""
import io, os, re, sys, zipfile, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
from oper6_content import ROWS, TRACK, TRACK_NAME, UG, GR

SRC = 'C:/mtgwork/cur6.hwpx'
WORK = 'C:/mtgwork/x6'
OUT = 'C:/mtgwork/new6.hwpx'

CP_LABEL = 31      # 가. 나. 라벨 15pt 굵게 (이 문서 안건1 과 같은 서식)
CP_B12 = 39        # 본문 12pt
CP_T10 = 2         # 표 안 10pt
CP_S9 = 3          # 빈 줄용 9pt
CP_TH10 = 47       # 표 머리 10pt 굵게 — 새로 붙임
PP_BODY = 20       # 본문 문단
PP_CELL = 4        # 표 칸 가운데
BF_HEAD = 11       # #BFBFBF 머리 칸
BF_BODY = 3        # 흰 바탕 본문 칸

TOTAL_W = 46393
H_ROW = 1700


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def para(ppr, runs, cp_empty=CP_B12):
    s = '<hp:p id="0" paraPrIDRef="%d" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">' % ppr
    if not runs:
        s += '<hp:run charPrIDRef="%d"/>' % cp_empty
    for cp, t in runs:
        s += '<hp:run charPrIDRef="%d"><hp:t>%s</hp:t></hp:run>' % (cp, esc(t))
    return s + '</hp:p>'


def cell(txt, cp, col, row, w, h, bf, cs=1, rs=1):
    lines = txt if isinstance(txt, (list, tuple)) else [txt]
    inner = ''.join(para(PP_CELL, [(cp, t)] if t else [], cp_empty=cp) for t in lines)
    return (
        '<hp:tc name="" header="0" hasMargin="0" protect="0" editable="0" dirty="0" borderFillIDRef="%d">'
        '<hp:subList id="" textDirection="HORIZONTAL" lineWrap="BREAK" vertAlign="CENTER"'
        ' linkListIDRef="0" linkListNextIDRef="0" textWidth="0" textHeight="0" hasTextRef="0" hasNumRef="0">'
        '%s</hp:subList>'
        '<hp:cellAddr colAddr="%d" rowAddr="%d"/><hp:cellSpan colSpan="%d" rowSpan="%d"/>'
        '<hp:cellSz width="%d" height="%d"/>'
        '<hp:cellMargin left="510" right="510" top="141" bottom="141"/></hp:tc>'
        % (bf, inner, col, row, cs, rs, w, h))


_tid = [1250571100]


def wrap_tbl(trs, nrow, ncol, widths, tid=None):
    _tid[0] += 7
    h = H_ROW * nrow
    tbl = ('<hp:tbl id="%d" zOrder="%d" numberingType="TABLE" textWrap="TOP_AND_BOTTOM"'
           ' textFlow="BOTH_SIDES" lock="0" dropcapstyle="None" pageBreak="CELL" repeatHeader="1"'
           ' rowCnt="%d" colCnt="%d" cellSpacing="0" borderFillIDRef="3" noAdjust="1">'
           '<hp:sz width="%d" widthRelTo="ABSOLUTE" height="%d" heightRelTo="ABSOLUTE" protect="0"/>'
           '<hp:pos treatAsChar="0" affectLSpacing="0" flowWithText="1" allowOverlap="0"'
           ' holdAnchorAndSO="0" vertRelTo="PARA" horzRelTo="PARA" vertAlign="TOP" horzAlign="LEFT"'
           ' vertOffset="0" horzOffset="0"/>'
           '<hp:outMargin left="0" right="0" top="0" bottom="0"/>'
           '<hp:inMargin left="510" right="510" top="141" bottom="141"/>%s</hp:tbl>'
           % (_tid[0], 10 + (_tid[0] % 5), nrow, ncol, sum(widths), h, ''.join(trs)))
    return ('<hp:p id="0" paraPrIDRef="%d" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
            '<hp:run charPrIDRef="%d">%s<hp:t/></hp:run></hp:p>' % (PP_BODY, CP_T10, tbl))


# ── 가. 지원자 현황 표 ────────────────────────────────────────────────
TRACK_ORDER = ['한', '중', '영']


def status_table(rows, two_line_gubun):
    """국가(트랙)별 지원자 수 표. two_line_gubun 이면 구분 칸에 과정/신편입 두 줄."""
    # 국가·트랙 칸 차례: 인원 많은 국가 먼저, 트랙은 한→중→영
    cnt = {}
    first = {}
    for i, r in enumerate(rows):
        cnt[r[3]] = cnt.get(r[3], 0) + 1
        first.setdefault(r[3], i)
    countries = sorted(cnt, key=lambda c: (-cnt[c], first[c]))
    cols = []                       # [(국가, 트랙)]
    spans = []                      # [(국가, 트랙수)]
    for c in countries:
        ts = sorted({TRACK[r[5]] for r in rows if r[3] == c}, key=TRACK_ORDER.index)
        spans.append((c, len(ts)))
        cols += [(c, t) for t in ts]
    n = len(cols)

    W_G, W_S, W_C = 5500, 4000, 5200
    W_D = TOTAL_W - W_G - W_S - W_C * n
    widths = [W_G, W_D] + [W_C] * n + [W_S]

    # 묶음(과정+신편입)별 학부(과) 차례
    groups, gorder = {}, []
    for r in rows:
        k = (r[0], r[1])
        if k not in groups:
            groups[k] = []
            gorder.append(k)
        if r[4] not in groups[k]:
            groups[k].append(r[4])

    def num(sel):
        """sel(행 거르개) 로 추린 칸별 인원 + 계"""
        v = [sum(1 for r in rows if sel(r) and r[3] == c and TRACK[r[5]] == t) for c, t in cols]
        return [str(x) if x else '' for x in v] + [str(sum(v))]

    trs, ri = [], 0
    # 머리 두 줄
    tr = [cell('구분', CP_TH10, 0, 0, W_G, H_ROW * 2, BF_HEAD, rs=2),
          cell('학부(과)', CP_TH10, 1, 0, W_D, H_ROW * 2, BF_HEAD, rs=2)]
    ci = 2
    for c, k in spans:
        tr.append(cell(c, CP_TH10, ci, 0, W_C * k, H_ROW, BF_HEAD, cs=k))
        ci += k
    tr.append(cell('계', CP_TH10, ci, 0, W_S, H_ROW * 2, BF_HEAD, rs=2))
    trs.append('<hp:tr>' + ''.join(tr) + '</hp:tr>')
    trs.append('<hp:tr>' + ''.join(
        cell(t, CP_TH10, 2 + i, 1, W_C, H_ROW, BF_HEAD) for i, (c, t) in enumerate(cols)) + '</hp:tr>')
    ri = 2

    for k in gorder:
        deps = groups[k]
        gtxt = list(k) if two_line_gubun else [k[1]]
        for j, d in enumerate(deps):
            tr = []
            if j == 0:
                tr.append(cell(gtxt, CP_TH10, 0, ri, W_G, H_ROW * (len(deps) + 1),
                               BF_BODY, rs=len(deps) + 1))
            tr.append(cell(d, CP_T10, 1, ri, W_D, H_ROW, BF_BODY))
            vals = num(lambda r, k=k, d=d: (r[0], r[1]) == k and r[4] == d)
            tr += [cell(vals[i], CP_T10, 2 + i, ri, widths[2 + i], H_ROW, BF_BODY)
                   for i in range(n + 1)]
            trs.append('<hp:tr>' + ''.join(tr) + '</hp:tr>')
            ri += 1
        vals = num(lambda r, k=k: (r[0], r[1]) == k)
        tr = [cell('소계', CP_TH10, 1, ri, W_D, H_ROW, BF_HEAD)]
        tr += [cell(vals[i], CP_TH10, 2 + i, ri, widths[2 + i], H_ROW, BF_HEAD)
               for i in range(n + 1)]
        trs.append('<hp:tr>' + ''.join(tr) + '</hp:tr>')
        ri += 1

    vals = num(lambda r: True)
    tr = [cell('합계', CP_TH10, 0, ri, W_G + W_D, H_ROW, BF_HEAD, cs=2)]
    tr += [cell(vals[i], CP_TH10, 2 + i, ri, widths[2 + i], H_ROW, BF_HEAD)
           for i in range(n + 1)]
    trs.append('<hp:tr>' + ''.join(tr) + '</hp:tr>')
    ri += 1

    tracks = sorted({TRACK[r[5]] for r in rows}, key=TRACK_ORDER.index)
    note = '*트랙: ' + ', '.join(TRACK_NAME[t] for t in tracks)
    return wrap_tbl(trs, ri, n + 3, widths), note


# ── 나. 지원자 명단 및 합격 여부 표 ──────────────────────────────────
HEAD = ['순번', '성명', '성별', '국적', '구분', '지원학부(과)', '트랙', '결과']
LW = [3300, 12800, 3300, 4400, 5700, 10000, 3100, 3793]
assert sum(LW) == TOTAL_W, sum(LW)


def list_table(rows, with_course):
    trs = ['<hp:tr>' + ''.join(
        cell(HEAD[i], CP_TH10, i, 0, LW[i], H_ROW, BF_HEAD) for i in range(8)) + '</hp:tr>']
    for n, r in enumerate(rows, start=1):
        gubun = ('%s %s' % (r[0], r[1])) if with_course else r[1]
        vals = [str(n), r[2], '', r[3], gubun, r[4], TRACK[r[5]], '합격']
        trs.append('<hp:tr>' + ''.join(
            cell(vals[i], CP_T10, i, n, LW[i], H_ROW, BF_BODY) for i in range(8)) + '</hp:tr>')
    return wrap_tbl(trs, len(rows) + 1, 8, LW)


L = lambda t: para(PP_BODY, [(CP_LABEL, t)])
N = lambda t: para(PP_BODY, [(CP_T10, t)])
E = lambda: para(PP_BODY, [], cp_empty=CP_S9)


def body(rows, two_line_gubun, with_course, pad):
    st, note = status_table(rows, two_line_gubun)
    return ''.join([
        L('가. 지원자 현황'),
        N(' ' * pad + note),
        st,
        E(),
        L('나. 지원자 명단 및 합격 여부'),
        list_table(rows, with_course),
    ])


# ── 원본 열기 ─────────────────────────────────────────────────────────
shutil.rmtree(WORK, ignore_errors=True)
os.makedirs(WORK, exist_ok=True)
zipfile.ZipFile(SRC).extractall(WORK)

# HWP→HWPX 변환이 표지 로고(jpg)를 'BinData/image1.' 로 내보내고 크기를 0 으로 적어
# 그림이 사라진다 — 이름·형식·크기를 되살린다.
_bd = os.path.join(WORK, 'BinData', 'image1')
if os.path.exists(_bd):
    os.rename(_bd, os.path.join(WORK, 'BinData', 'image1.jpg'))
    for _f in ('Contents/content.hpf', 'META-INF/manifest.xml'):
        _p = os.path.join(WORK, *_f.split('/'))
        if os.path.exists(_p):
            _t = open(_p, encoding='utf-8').read()
            _t = _t.replace('href="BinData/image1." media-type="image/"',
                            'href="BinData/image1.jpg" media-type="image/jpg"')
            _t = _t.replace('BinData/image1.&quot;', 'BinData/image1.jpg&quot;')
            open(_p, 'w', encoding='utf-8').write(_t)
    print('로고 되살림')

sec = os.path.join(WORK, 'Contents', 'section0.xml')
s = open(sec, encoding='utf-8').read()
head = s[:s.index('<hp:p ')]
tops, depth, start = [], 0, None
for m in re.finditer(r'<hp:p\b[^>]*?(/?)>|</hp:p>', s):
    if m.group(0).startswith('</'):
        depth -= 1
        if depth == 0:
            tops.append((start, m.end()))
    else:
        if m.group(1) == '/':
            if depth == 0:
                tops.append((m.start(), m.end()))
            continue
        if depth == 0:
            start = m.start()
        depth += 1
P = [s[a:b] for a, b in tops]
print('바깥 문단', len(P))
assert len(P) == 5, len(P)


def fill(T, inner):
    """안건 쪽 바깥표의 본문 칸(cellAddr 0,1 / colSpan 2) 안을 갈아끼운다."""
    k = T.index('<hp:cellAddr colAddr="0" rowAddr="1"/><hp:cellSpan colSpan="2"')
    j = T.rindex('</hp:subList>', 0, k)
    tr2 = T.index('<hp:tr>', T.index('</hp:tr>'))
    sl = T.index('hasNumRef="0">', tr2) + len('hasNumRef="0">')
    pre = T[:sl]
    i = pre.rindex('vertAlign="CENTER"') if 'vertAlign="CENTER"' in pre[sl - 400:] else -1
    return pre + inner + T[j:]


P[2] = fill(P[2], body(UG, False, False, 56))
P[3] = fill(P[3], body(GR, True, True, 46))

out = head + ''.join(P) + '</hs:sec>'
out = re.sub(r'<hp:linesegarray>.*?</hp:linesegarray>', '', out, flags=re.S)
open(sec, 'w', encoding='utf-8').write(out)
print('section0', len(out))

# ── 서식은 목록 맨 뒤에 붙인다 ────────────────────────────────────────
hp = os.path.join(WORK, 'Contents', 'header.xml')
h = open(hp, encoding='utf-8').read()
ncp = int(re.search(r'<hh:charProperties itemCnt="(\d+)"', h).group(1))
assert CP_TH10 == ncp, (ncp, CP_TH10)
ctpl = re.search(r'<hh:charPr id="2" .*?</hh:charPr>', h, re.S).group(0)
c = ctpl.replace('id="2" ', 'id="%d" ' % CP_TH10, 1)
assert '<hh:bold/>' not in c
c = c.replace('<hh:underline', '<hh:bold/><hh:underline', 1)
assert '<hh:bold/>' in c
h = h.replace('</hh:charProperties>', c + '</hh:charProperties>', 1)
h = h.replace('<hh:charProperties itemCnt="%d"' % ncp,
              '<hh:charProperties itemCnt="%d"' % (ncp + 1), 1)
open(hp, 'w', encoding='utf-8').write(h)
print('charPr', ncp, '→', ncp + 1)

# ── 다시 묶기 ─────────────────────────────────────────────────────────
if os.path.exists(OUT):
    os.remove(OUT)
names = []
for root, _, files in os.walk(WORK):
    for f in files:
        full = os.path.join(root, f)
        names.append((full, os.path.relpath(full, WORK).replace(os.sep, '/')))
names.sort(key=lambda t: (t[1] != 'mimetype', t[1]))
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
    for full, rel in names:
        z.write(full, rel,
                compress_type=zipfile.ZIP_STORED if rel == 'mimetype' else zipfile.ZIP_DEFLATED)
print('만듦', OUT, os.path.getsize(OUT))
