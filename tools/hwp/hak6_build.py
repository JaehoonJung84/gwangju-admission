# -*- coding: utf-8 -*-
r"""학처장회의 자료 — 직전 회차(20261223) HWPX 를 양식으로 삼아 본문 칸만 갈아끼운다.

  python hak5_build.py [작업폴더]
    1) <작업폴더>\h0.hwpx (직전 회차 최종본) 를 읽어
    2) 바깥표의 실시(c7r4)·계획(c7r5)·협의(c7r6) 칸 문단만 교체
    3) <작업폴더>\out.hwpx 로 내놓는다 (HWP 변환은 hwp_conv.py 로)

hak4 와 다른 점:
  * 20261216 양식에는 '(기준일자:…)' 줄이 없다. 실시 칸은 **맨 앞 [현안사항] 표 문단만**
    남기고 그 뒤를 전부 갈아끼운다(처장님 메모 문단 paraPr 13 도 함께 사라진다).
  * ※ 주석은 paraPr 71, '㉡' 이어줄은 paraPr 62 에 반각 16칸 들여쓰기(실측).

서식 번호(20261216 실측):
  부서 60/43, '① 제목' 60(52 공백3 + 43 기호 + 52 제목), '- 라벨: …' 62/53,
  '※ …' 71/53, '㉡' 이어줄 62/53, 빈 줄 62/53, 표 문단 23/52.
"""
import os
import re
import sys
import zipfile
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = sys.argv[1] if len(sys.argv) > 1 else r'C:\projects\mtgwork\w1230'
SRC_HWPX = os.path.join(WORK, 'h0.hwpx')
OUT_HWPX = os.path.join(WORK, 'out.hwpx')

sys.path.insert(0, HERE)
import hak6_content as C  # noqa: E402

CIRCLED = ''.join(chr(c) for c in range(0x2460, 0x2474))      # ①~⑳
CIRCLED_K = ''.join(chr(c) for c in range(0x3260, 0x327F))    # ㉠~
CLOSE = '</hp:subList>'

PP_DEPT = PP_ITEM = 60
PP_LINE = 62
PP_NOTE = 69            # 20261223 양식 실측(intent -4318)
PP_CONT = 62          # '㉡' 이어줄도 본문 문단모양 + 공백 들여쓰기
PP_TBL = 23           # [현안사항] 표가 앉은 문단
CP_DEPT = 43
CP_PLAIN = 52
CP_LINE = 53
CONT_INDENT = 16      # '    - 향후일정: ' 의 반각 폭


# ---------- 칸 찾기 (바깥표 = hp:tbl 중첩 깊이 1) ----------
def match_open(xml, close_pos):
    toks = [(m.start(), m.group(0)) for m in
            re.finditer(r'<hp:subList[ >]|</hp:subList>', xml[:close_pos + len(CLOSE)])]
    depth = 0
    for pos, t in reversed(toks):
        depth += 1 if t == CLOSE else -1
        if depth == 0 and t != CLOSE:
            return xml.index('>', pos) + 1
    raise SystemExit('subList 짝 맞추기 실패')


def outer_cells(xml):
    got, depth = {}, 0
    for m in re.finditer(r'<hp:tbl |</hp:tbl>|<hp:cellAddr colAddr="(\d+)" rowAddr="(\d+)"/>', xml):
        t = m.group(0)
        if t.startswith('<hp:tbl'):
            depth += 1
        elif t == '</hp:tbl>':
            depth -= 1
        elif depth == 1:
            got[(int(m.group(1)), int(m.group(2)))] = m.start()
    return got


def cell_span(xml, col, row):
    pos = outer_cells(xml)[(col, row)]
    close = xml.rindex(CLOSE, 0, pos)
    return match_open(xml, close), close


def first_para_end(body):
    """칸 본문에서 맨 앞 최상위 <hp:p> 가 끝나는 자리(표 안 문단은 세지 않는다)."""
    depth = 0
    for m in re.finditer(r'<hp:p[ >]|</hp:p>', body):
        if m.group(0) == '</hp:p>':
            depth -= 1
            if depth == 0:
                return m.end()
        else:
            depth += 1
    raise SystemExit('첫 문단을 못 찾음')


# ---------- 문단 만들기 ----------
def P(pp, runs):
    body = ''.join('<hp:run charPrIDRef="%d"><hp:t>%s</hp:t></hp:run>' % (cp, escape(t))
                   if t else '<hp:run charPrIDRef="%d"/>' % cp for cp, t in runs)
    return ('<hp:p id="2147483648" paraPrIDRef="%d" styleIDRef="0" pageBreak="0" '
            'columnBreak="0" merged="0">%s</hp:p>' % (pp, body))


def width(s):
    return sum(2 if ord(c) > 0x2000 else 1 for c in s)


def lines_to_paras(block):
    out = []
    cont = CONT_INDENT
    for raw in block.strip('\n').splitlines():
        t = raw.rstrip()
        if not t.strip():
            continue
        note = re.match(r'^( *)※', t)
        if t == '|':
            out.append(P(PP_LINE, [(CP_LINE, '')]))
        elif re.match(r'^\(\d+\)', t):
            out.append(P(PP_DEPT, [(CP_DEPT, t)]))
        elif t[0] in CIRCLED:
            out.append(P(PP_ITEM, [(CP_PLAIN, '   '), (CP_DEPT, t[0]), (CP_PLAIN, t[1:])]))
        elif t[0] in CIRCLED_K:                       # ㉡·㉢ … 이어 쓰는 줄
            out.append(P(PP_CONT, [(CP_LINE, ' ' * cont + t)]))
        elif note:
            out.append(P(PP_NOTE, [(CP_LINE, ' ' * (4 + len(note.group(1))) + t.lstrip())]))
        elif t.startswith('- '):
            m = re.match(r'^- ([^:]{1,10}): ?(.*)$', t)
            if m:
                w = width(m.group(1))
                assert w in (6, 8), '라벨 폭이 6/8 이 아니다: %r (%d)' % (m.group(1), w)
                cont = 4 + 2 + w + 2            # '    - 라벨: ' 의 반각 폭
            out.append(P(PP_LINE, [(CP_LINE, '    ' + t)]))
        else:
            raise SystemExit('종류를 모르는 줄: ' + t)
    return ''.join(out)


def main():
    z = zipfile.ZipFile(SRC_HWPX)
    items = [(i, z.read(i.filename)) for i in z.infolist()]
    z.close()
    sec = next(d for i, d in items if i.filename == 'Contents/section0.xml').decode('utf-8')

    # --- 협의(7,6) · 계획(7,5) : 칸 전체 교체 (뒤에서 앞으로) ---
    for (col, row), block in (((7, 6), C.DISCUSS), ((7, 5), C.PLAN)):
        a, b = cell_span(sec, col, row)
        body = lines_to_paras(block) if block.strip() else P(PP_LINE, [(CP_LINE, '')])
        sec = sec[:a] + body + sec[b:]

    # --- 실시(7,4) : 맨 앞 [현안사항] 표 문단만 남기고 그 뒤를 교체 ---
    a, b = cell_span(sec, 7, 4)
    keep_end = a + first_para_end(sec[a:b])
    assert '<hp:tbl' in sec[a:keep_end], '첫 문단에 표가 없다 — 양식이 바뀌었는지 확인'
    sec = (sec[:keep_end] + P(PP_TBL, [(CP_PLAIN, '')])
           + lines_to_paras(C.DONE) + sec[b:])

    # --- 머리표의 일시 바꾸기 ---
    tag = '<hp:t>%s</hp:t>' % escape(C.MEETING_OLD)
    assert sec.count(tag) == 1, '일시 글자 찾기 실패: %r' % C.MEETING_OLD
    sec = sec.replace(tag, '<hp:t>%s</hp:t>' % escape(C.MEETING_NEW))

    with zipfile.ZipFile(OUT_HWPX, 'w') as zo:
        for info, data in items:
            if info.filename == 'Contents/section0.xml':
                data = sec.encode('utf-8')
            ct = zipfile.ZIP_STORED if info.filename == 'mimetype' else zipfile.ZIP_DEFLATED
            zo.writestr(info.filename, data, compress_type=ct)
    print('만듦:', OUT_HWPX)


if __name__ == '__main__':
    main()
