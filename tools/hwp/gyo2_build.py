# -*- coding: utf-8 -*-
r"""교무위원회의 자료(국제협력처) — 직전 회차 HWP 를 양식으로 삼아 본문을 새로 쓴다.

  python gyo2_build.py [작업폴더]
    1) <작업폴더>\g0.hwpx (직전 회차 최종본을 COM 으로 HWPX 로 바꾼 것) 를 읽어
    2) 첫 문단('1. 국제협력처', 구역 설정이 들어 있어 손대지 않는다) 뒤를 전부 새로 쓰고
    3) 표 두 개([MOU 신규 체결 현황], 모집일정)는 원본 문단째 떼어다 다시 끼운다
    4) <작업폴더>\gout.hwpx 로 내놓는다 (HWP 변환은 hwp_conv.py 로)

서식 번호(20261111 최종본 실측):
  ' 가. 보고사항' 17/17, '  1) 실시사항' 17/18, '  2) 계획사항' 33/18,
  '    [부서]' 30/20, '     (n) 항목' 30/16,
  '       - 라벨3: …' 32/16, '라벨4' 31/16, '㉠ 묶음' 35/16, '         ※ …' 70/16,
  빈 줄 23/16, '2. 협의사항' 23/19, '   해당 없음' 34/16.
"""
import os
import re
import sys
import zipfile
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = sys.argv[1] if len(sys.argv) > 1 else r'C:\projects\mtgwork'
SRC = os.path.join(WORK, 'g0.hwpx')
OUT = os.path.join(WORK, 'gout.hwpx')

sys.path.insert(0, HERE)
import gyo2_content as C  # noqa: E402

CIRCLED_K = ''.join(chr(c) for c in range(0x3260, 0x327F))   # ㉠ ㉡ ㉢ …

PP = {'ga': 17, 'done': 17, 'plan': 33, 'dept': 30, 'item': 30,
      'l3': 32, 'l4': 31, 'grp': 35, 'note': 70, 'bl': 23, 'tail': 23, 'none': 34}
CP = {'ga': 17, 'done': 18, 'plan': 18, 'dept': 20, 'body': 16, 'tail': 19}

IND_ITEM = 5        # '     (1) '
IND_LINE = 7        # '       - '
IND_NOTE = 9        # '         ※ '


def P(pp, cp, text=''):
    run = ('<hp:run charPrIDRef="%d"><hp:t>%s</hp:t></hp:run>' % (cp, escape(text))
           if text else '<hp:run charPrIDRef="%d"/>' % cp)
    return ('<hp:p id="2147483648" paraPrIDRef="%d" styleIDRef="0" pageBreak="0" '
            'columnBreak="0" merged="0">%s</hp:p>' % (pp, run))


def width(s):
    return sum(2 if ord(c) > 0x2000 else 1 for c in s)


# ---------- 맨 바깥 문단 쪼개기 ----------
def top_paras(xml, start, end):
    out, depth, a = [], 0, None
    for m in re.finditer(r'<hp:p[ >]|</hp:p>', xml[start:end]):
        if m.group(0) != '</hp:p>':
            if depth == 0:
                a = start + m.start()
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                out.append((a, start + m.end()))
    return out


# ---------- 표 칸 글월 바꾸기 ----------
def cell_set(tbl, col, row, text):
    addr = '<hp:cellAddr colAddr="%d" rowAddr="%d"/>' % (col, row)
    i = tbl.index(addr)
    close = tbl.rindex('</hp:subList>', 0, i)
    toks = [(m.start(), m.group(0)) for m in
            re.finditer(r'<hp:subList[ >]|</hp:subList>', tbl[:close + 13])]
    depth, open_end = 0, None
    for pos, t in reversed(toks):
        depth += 1 if t == '</hp:subList>' else -1
        if depth == 0 and t != '</hp:subList>':
            open_end = tbl.index('>', pos) + 1
            break
    inner = tbl[open_end:close]
    pp = int(re.search(r'paraPrIDRef="(\d+)"', inner).group(1))
    cp = int(re.search(r'charPrIDRef="(\d+)"', inner).group(1))
    return tbl[:open_end] + P(pp, cp, text) + tbl[close:]


def row_block(tbl, row):
    """rowAddr=row 를 담은 <hp:tr>…</hp:tr> 의 범위."""
    i = tbl.index('<hp:cellAddr colAddr="0" rowAddr="%d"/>' % row)
    a = tbl.rindex('<hp:tr>', 0, i)
    b = tbl.index('</hp:tr>', i) + len('</hp:tr>')
    return a, b


def add_row(tbl, src_row, new_row, texts):
    """src_row 를 베껴 new_row 로 붙인다(맨 끝에). 표 높이도 늘린다."""
    a, b = row_block(tbl, src_row)
    tr = tbl[a:b]
    h = int(re.search(r'<hp:cellSz width="\d+" height="(\d+)"', tr).group(1))
    tr = re.sub(r'rowAddr="%d"' % src_row, 'rowAddr="%d"' % new_row, tr)
    tr = re.sub(r'<hp:linesegarray>.*?</hp:linesegarray>', '', tr, flags=re.S)
    end = tbl.rindex('</hp:tr>') + len('</hp:tr>')
    tbl = tbl[:end] + tr + tbl[end:]
    for c, t in enumerate(texts):
        tbl = cell_set(tbl, c, new_row, t)
    tbl = re.sub(r'rowCnt="(\d+)"', lambda m: 'rowCnt="%d"' % (int(m.group(1)) + 1), tbl, 1)
    tbl = re.sub(r'(<hp:sz width="\d+" widthRelTo="ABSOLUTE" height=")(\d+)',
                 lambda m: m.group(1) + str(int(m.group(2)) + h), tbl, 1)
    return tbl


# ---------- 본문 짓기 ----------
def build_body(block, mou, sched):
    out, cont = [], 17
    for raw in block.strip('\n').splitlines():
        t = raw.rstrip()
        if not t.strip():
            continue
        if t == '|':
            out.append(P(PP['bl'], CP['body']))
        elif t == '@MOU':
            out.append(mou)
        elif t == '@SCHED':
            out.append(sched)
        elif t[:2] in ('A|', 'B|', 'C|', 'T|', 'N|'):
            k = {'A|': ('ga', 'ga'), 'B|': ('done', 'done'), 'C|': ('plan', 'plan'),
                 'T|': ('tail', 'tail'), 'N|': ('none', 'body')}[t[:2]]
            out.append(P(PP[k[0]], CP[k[1]], t[2:]))
        elif t.startswith('['):
            out.append(P(PP['dept'], CP['dept'], ' ' * 4 + t))
        elif re.match(r'^\(\d+\)', t):
            out.append(P(PP['item'], CP['body'], ' ' * IND_ITEM + t))
        elif t.startswith('※'):
            out.append(P(PP['note'], CP['body'], ' ' * IND_NOTE + t))
        elif t[0] in CIRCLED_K:
            out.append(P(PP['grp'], CP['body'], ' ' * cont + t))
        elif t.startswith('- '):
            m = re.match(r'^- ([^:]{1,10}): ?(.*)$', t)
            assert m, '라벨을 못 읽음: ' + t
            w = width(m.group(1))
            assert w in (6, 8), '라벨 폭이 6/8 이 아니다: %r (%d)' % (m.group(1), w)
            cont = IND_LINE + 2 + w + 2          # ㉡ 이어줄이 설 자리
            grp = m.group(2)[:1] in CIRCLED_K
            out.append(P(PP['grp'] if grp else (PP['l3'] if w == 6 else PP['l4']),
                         CP['body'], ' ' * IND_LINE + t))
        else:
            raise SystemExit('종류를 모르는 줄: ' + t)
    return ''.join(out)


def main():
    z = zipfile.ZipFile(SRC)
    items = [(i, z.read(i.filename)) for i in z.infolist()]
    z.close()
    sec = next(d for i, d in items if i.filename == 'Contents/section0.xml').decode('utf-8')

    head = sec.index('<hp:p ')
    tail = sec.index('</hs:sec>')
    ps = top_paras(sec, head, tail)
    mou = sec[ps[C.MOU_PARA][0]:ps[C.MOU_PARA][1]]
    sched = sec[ps[C.SCHED_PARA][0]:ps[C.SCHED_PARA][1]]
    assert '<hp:tbl ' in mou and '<hp:tbl ' in sched, '표 문단을 잘못 집었다'

    # MOU 표 손보기
    cap_old = '<hp:t>%s</hp:t>' % escape(C.MOU_CAPTION_OLD)
    assert mou.count(cap_old) == 1, '표 제목의 기준기간을 못 찾음'
    mou = mou.replace(cap_old, '<hp:t>%s</hp:t>' % escape(C.MOU_CAPTION_NEW))
    for (col, row), txt in C.MOU_EDITS:
        mou = cell_set(mou, col, row, txt)
    nrow = int(re.search(r'rowCnt="(\d+)"', mou).group(1))
    for texts in C.MOU_NEW_ROWS:
        mou = add_row(mou, 1, nrow, texts)
        nrow += 1

    body = build_body(C.BODY, mou, sched)
    sec = sec[:ps[0][1]] + body + sec[tail:]

    with zipfile.ZipFile(OUT, 'w') as zo:
        for info, data in items:
            if info.filename == 'Contents/section0.xml':
                data = sec.encode('utf-8')
            ct = zipfile.ZIP_STORED if info.filename == 'mimetype' else zipfile.ZIP_DEFLATED
            zo.writestr(info.filename, data, compress_type=ct)
    print('만듦:', OUT)


if __name__ == '__main__':
    main()
