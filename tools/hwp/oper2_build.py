# -*- coding: utf-8 -*-
r"""국제협력운영위원회 회의자료 — '(안)(오하선)' 원고를 간결한 회의자료로 다시 짠다.

  python oper2_build.py            (작업폴더 C:\projects\mtgwork\oper1218)
    p0.hwpx(원고를 HWPX 로 바꾼 것) → 표지는 그대로 두고
    안건 쪽(바깥표 한 개 = 한 쪽) 껍데기만 재사용해 안건1·안건2 를 새로 짠다 → out.hwpx

서식 번호(원고 실측):
  라벨 '가.' paraPr 39 / charPr 43(14pt굵게),  '  - ' 내어쓰기 paraPr 40 / charPr 45(12pt),
  '※' paraPr 39 / charPr 53(9pt굵게)+52,  표 머리 charPr 51(12pt굵게)·본문 49(12pt),
  표칸 문단 가운데 paraPr 42 / 왼쪽 44,  테두리 borderFill 머리 14 · 본문 3.
  쪽 너비(표) 46681 HWPUNIT.
"""
import io
import os
import re
import shutil
import sys
import zipfile

WORK = sys.argv[1] if len(sys.argv) > 1 else r'C:\projects\mtgwork\oper1218'
SRC = os.path.join(WORK, 'p0.hwpx')
TMP = os.path.join(WORK, 'x')
OUT = os.path.join(WORK, 'out.hwpx')

PP_LABEL, PP_DASH = 39, 40
PP_CELL_C, PP_CELL_L = 42, 44
CP_LABEL, CP_BODY = 43, 45
CP_NOTE_M, CP_NOTE = 53, 52
CP_TH, CP_TD = 51, 49
BF_HEAD, BF_BODY = 14, 3
TBL_W = 46681
H_HEAD, H_LINE = 2048, 1815


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def para(pp, runs):
    s = '<hp:p id="0" paraPrIDRef="%d" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">' % pp
    if not runs:
        s += '<hp:run charPrIDRef="%d"/>' % CP_BODY
    for cp, t in runs:
        s += ('<hp:run charPrIDRef="%d"><hp:t>%s</hp:t></hp:run>'
              % (cp, esc(t).replace('\n', '<hp:lineBreak/>')))
    return s + '</hp:p>'


L = lambda t: para(PP_LABEL, [(CP_LABEL, t)])
D = lambda t: para(PP_DASH, [(CP_BODY, '  - ' + t)])
N = lambda t: para(PP_LABEL, [(CP_NOTE_M, '※ '), (CP_NOTE, t)])
E = lambda: para(PP_LABEL, [])

_TID = [1276363300]


def cell(txt, cp, col, row, w, h, bf, pp, colspan=1):
    return (
        '<hp:tc name="" header="0" hasMargin="0" protect="0" editable="0" dirty="0" borderFillIDRef="%d">'
        '<hp:subList id="" textDirection="HORIZONTAL" lineWrap="BREAK" vertAlign="CENTER"'
        ' linkListIDRef="0" linkListNextIDRef="0" textWidth="0" textHeight="0" hasTextRef="0" hasNumRef="0">'
        '%s</hp:subList>'
        '<hp:cellAddr colAddr="%d" rowAddr="%d"/><hp:cellSpan colSpan="%d" rowSpan="1"/>'
        '<hp:cellSz width="%d" height="%d"/>'
        '<hp:cellMargin left="510" right="510" top="141" bottom="141"/></hp:tc>'
        % (bf, para(pp, [(cp, txt)]), col, row, colspan, w, h))


def table(head, rows, wid, lines=None):
    """head: 머리 글자 목록(없으면 None) / rows: 줄 목록 / lines: 줄별 줄 수"""
    _TID[0] += 2
    trs, h = [], 0
    r = 0
    if head:
        trs.append('<hp:tr>' + ''.join(
            cell(head[i], CP_TH, i, 0, wid[i], H_HEAD, BF_HEAD, PP_CELL_C)
            for i in range(len(head))) + '</hp:tr>')
        h += H_HEAD
        r = 1
    for n, row in enumerate(rows):
        nl = (lines[n] if lines else 1)
        rh = H_LINE * nl
        trs.append('<hp:tr>' + ''.join(
            cell(row[i], CP_TH if i == 0 else CP_TD, i, r + n, wid[i], rh, BF_BODY,
                 PP_CELL_C if i == 0 else PP_CELL_L)
            for i in range(len(row))) + '</hp:tr>')
        h += rh
    tbl = ('<hp:tbl id="%d" zOrder="6" numberingType="TABLE" textWrap="TOP_AND_BOTTOM"'
           ' textFlow="BOTH_SIDES" lock="0" dropcapstyle="None" pageBreak="CELL" repeatHeader="1"'
           ' rowCnt="%d" colCnt="%d" cellSpacing="0" borderFillIDRef="3" noAdjust="0">'
           '<hp:sz width="%d" widthRelTo="ABSOLUTE" height="%d" heightRelTo="ABSOLUTE" protect="0"/>'
           '<hp:pos treatAsChar="0" affectLSpacing="0" flowWithText="1" allowOverlap="0"'
           ' holdAnchorAndSO="0" vertRelTo="PARA" horzRelTo="PARA" vertAlign="TOP" horzAlign="LEFT"'
           ' vertOffset="0" horzOffset="0"/>'
           '<hp:outMargin left="141" right="141" top="141" bottom="141"/>'
           '<hp:inMargin left="510" right="510" top="141" bottom="141"/>%s</hp:tbl>'
           % (_TID[0], len(trs), len(wid), sum(wid), h, ''.join(trs)))
    return ('<hp:p id="0" paraPrIDRef="%d" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
            '<hp:run charPrIDRef="%d">%s<hp:t/></hp:run></hp:p>' % (PP_LABEL, CP_LABEL, tbl))


# ── 안건1 ─────────────────────────────────────────────────────────────
W2 = [11000, TBL_W - 11000]
W3 = [9000, 18840, TBL_W - 9000 - 18840]

OVERVIEW = [
    ('사 업 명', '몽골 만달고비시 한국어 교원 파견(센터 명칭(안) 광주대학교 한·몽 문화센터)', 1),
    ('요청기관', '몽골 만달고비시 · 나란차츠랄트 재단', 1),
    ('파 견 지', '만달고비시청 인근 교육센터', 1),
    ('기간·인원', '2027. 1. 4.(월) ∼ 2. 19.(금), 7주 / 한국어 교원 1명(본교 어학연수과정 시간강사)', 1),
    ('운영·시수', '오전·오후반 각 1개 반, 1일 4시간·주 5일 / 주 20시간, 총 140시간', 1),
    ('수강대상', '만달고비시 고등학생 60∼80명(반당 30∼40명)', 1),
]

BUDGET = [
    ('내  역',
     '강의료 7,700,000원\n(140시간 × 55,000원)\n해외여행자보험 약 750,000원',
     '왕복 항공료 1,100,000원\n식비 약 480,000원\n숙소·강의실·안전·수강생 모집(현물)', 3),
    ('합  계', '8,450,000원', '약 1,580,000원', 1),
]


def body1():
    rows = [(a, b) for a, b, _ in OVERVIEW]
    lines = [c for _, _, c in OVERVIEW]
    bud = [(a, b, c) for a, b, c, _ in BUDGET]
    bl = [d for _, _, _, d in BUDGET]
    return ''.join([
        L('가. 파견 개요'),
        table(['구분', '내용'], rows, W2, lines),
        E(),
        L('나. 소요 예산'),
        table(['구분', '광주대학교 부담', '만달고비시 부담'], bud, W3, bl),
        N('1투그릭 = 약 0.4원 적용, 현물 제공분은 금액 산정에서 제외'),
        N('보험료는 추정치로, 추진 확정 시 재무회계팀과 재산출 예정'),
        E(),
        L('다. 추진 경과'),
        D('2026. 9. 만달고비시·나란차츠랄트 재단, 한국어 교육센터 설립 및 교원 파견 제안'),
        D('2026. 12. 16. 파견 조건(본교 강의료 부담, 재단 항공·숙식·안전·모집 부담) 공문 발송'),
        E(),
        L('라. 심의 요청사항'),
        D('(시수) 주 20시간 담당에 대한 예외 인정 '
          '— 「한국어 어학연수과정 운영 시행세칙」 제14조 제2항 제1호(주 15시간 미만)'),
        D('(단가) 강의료 시간당 55,000원 적용 — 안건 2 지급 기준 제정과 연계 심의'),
        D('(재원) 앵커사업단 지원 불가, 본예산·추경 중 확정 필요'),
        E(),
        N('심의 통과 후 총장 결재 예정'),
    ])


# ── 안건2 ─────────────────────────────────────────────────────────────
STANDARD = [
    ('적용대상', '외국대학과의 교류협력·해외 한국어교육 사업을 위하여 해외에 파견되는 교원(시간강사 포함)', 1),
    ('강 의 료', '시간당 55,000원', 1),
    ('담당시수', '파견 기간 중 주 20시간까지 인정', 1),
    ('지급방법', '파견 종료 후 실제 수행 시수 기준 정산 지급', 1),
    ('시행일자', '2027. 1. 1.', 1),
]


def body2():
    rows = [(a, b) for a, b, _ in STANDARD]
    lines = [c for _, _, c in STANDARD]
    return ''.join([
        L('가. 제정 사유'),
        D('해외 파견 교원의 경비는 국제협력처가 정하도록 되어 있으나 세부 기준이 없어 '
          '파견 때마다 개별 심의가 필요함'),
        D('교내 기준(시간당 33,000원, 주 15시간 미만)은 해외 장기 체류 파견에 그대로 적용하기 어려움'),
        E(),
        L('나. 지급 기준(안)'),
        table(['구분', '내용'], rows, W2, lines),
        E(),
        L('다. 관련 근거'),
        D('「외국대학과의 교류협력에 따른 교원 해외파견 운영지침」 제6조(파견경비)'),
        D('「한국어 어학연수과정 운영 시행세칙」 제14조 제2항 제1호·제2호'),
        E(),
        L('라. 심의 요청사항'),
        D('「해외 파견 교원 강의료 지급 기준(안)」 제정'),
        E(),
        N('심의 통과 후 총장 결재 예정'),
    ])


# ── 원본 풀기 ─────────────────────────────────────────────────────────
shutil.rmtree(TMP, ignore_errors=True)
os.makedirs(TMP, exist_ok=True)
zipfile.ZipFile(SRC).extractall(TMP)

bd = os.path.join(TMP, 'BinData', 'image1.')
if os.path.exists(bd):
    os.rename(bd, os.path.join(TMP, 'BinData', 'image1.jpg'))
    p = os.path.join(TMP, 'Contents', 'content.hpf')
    t = io.open(p, encoding='utf-8').read()
    t = t.replace('href="BinData/image1." media-type="image/"',
                  'href="BinData/image1.jpg" media-type="image/jpg"')
    io.open(p, 'w', encoding='utf-8').write(t)
    print('로고 되살림')

secp = os.path.join(TMP, 'Contents', 'section0.xml')
s = io.open(secp, encoding='utf-8').read()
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
assert len(P) == 3, '양식이 바뀌었다'

# ── 표지 ─────────────────────────────────────────────────────────────
cover = P[0].replace('<hp:curSz width="0" height="0"/>', '<hp:curSz width="5669" height="5669"/>')
cover = cover.replace('2026. 12. 18.(금 )', '2026. 12. 18.(금)')
cover = cover.replace(' 1. 2026학년도 몽골 동부지역 만달고비시 한국어 강사 파견 심의',
                      ' 1. 몽골 만달고비시 한국어 강사 파견 심의')

# ── 안건 쪽 껍데기 ───────────────────────────────────────────────────
TPL = P[1]
_k = TPL.index('<hp:cellAddr colAddr="0" rowAddr="1"/><hp:cellSpan colSpan="2"')
_j = TPL.rindex('</hp:subList>', 0, _k)
_tr2 = TPL.index('<hp:tr>', TPL.index('</hp:tr>'))
_sl = TPL.index('hasNumRef="0">', _tr2) + len('hasNumRef="0">')
OLD_TITLE = '2026학년도 몽골 동부지역 만달고비시 한국어 강사 <hp:lineBreak/>파견 심의'


def page(tag, title, inner):
    pre = TPL[:_sl]
    i = pre.rindex('vertAlign="CENTER"')       # 본문 칸은 위 정렬
    pre = pre[:i] + 'vertAlign="TOP"' + pre[i + len('vertAlign="CENTER"'):]
    t = pre + inner + TPL[_j:]
    t = t.replace('<hp:t>안건1</hp:t>', '<hp:t>%s</hp:t>' % esc(tag))
    t = t.replace('<hp:t>%s</hp:t>' % OLD_TITLE, '<hp:t>%s</hp:t>' % esc(title))
    assert esc(title) in t, '제목 교체 실패'
    return t


out = (head + cover
       + page('안건1', '몽골 만달고비시 한국어 강사 파견 심의', body1())
       + page('안건2', '해외 파견 교원 강의료 지급 기준(안) 제정 심의', body2())
       + P[2] + '</hs:sec>')
out = re.sub(r'<hp:linesegarray>.*?</hp:linesegarray>', '', out, flags=re.S)
io.open(secp, 'w', encoding='utf-8').write(out)
print('section0', len(out))

# ── 다시 묶기 ─────────────────────────────────────────────────────────
if os.path.exists(OUT):
    os.remove(OUT)
names = []
for root, _, files in os.walk(TMP):
    for f in files:
        full = os.path.join(root, f)
        names.append((full, os.path.relpath(full, TMP).replace(os.sep, '/')))
names.sort(key=lambda t: (t[1] != 'mimetype', t[1]))
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
    for full, rel in names:
        z.write(full, rel,
                compress_type=zipfile.ZIP_STORED if rel == 'mimetype' else zipfile.ZIP_DEFLATED)
print('만듦', OUT, os.path.getsize(OUT))
