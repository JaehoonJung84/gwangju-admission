# -*- coding: utf-8 -*-
"""디자인 PDF 의 글줄을 '칸(cell)' 단위로 묶는다.

칸 경계는 표의 세로 괘선과 색칠 사각형 모서리에서 뽑는다.
"""
import fitz
import re

# 번호 항목·글머리로 시작하는 줄은 줄 사이가 넓어도 같은 덩어리로 본다.
LISTY = re.compile(r'^(?:[○※•-]|\d{1,2}\.)\s')

PAGE_L, PAGE_R = 42.0, 377.5     # 본문 좌우 여백 — set_margin() 으로 문서마다 바꾼다
PAGE_W = 420.0                   # 쪽 너비(재단선 밖까지) — cells_of() 가 채운다


def set_margin(m):
    global PAGE_L, PAGE_R
    PAGE_L, PAGE_R = m


def cuts_for(page):
    out = []
    for g in page.get_drawings():
        r = g['rect']
        if r.width < 2.0 and r.height > 4:          # 세로 괘선
            out.append((round((r.x0 + r.x1) / 2, 2), r.y0, r.y1))
        elif r.width > 4 and r.height > 4:          # 색칠/테두리 사각형
            out.append((round(r.x0, 2), r.y0, r.y1))
            out.append((round(r.x1, 2), r.y0, r.y1))
    return out


def img_cuts(page):
    """사진·QR·마스코트 같은 그림도 글월을 막는 벽이다 — 번역문이 길어지면 그 밑으로
    기어들어가 글자가 가려진다(학과 쪽 머리말·교수 연락처).

    줄 단위로 재면 그림에 걸친 줄과 안 걸친 줄의 칸 경계가 달라져 한 문단이 쪼개진다.
    그래서 칸을 다 묶은 뒤에 덩이째로 좁힌다. 쪽 너비의 60% 가 넘는 큰 그림은 배경이다.
    """
    out = []
    lim = 0.6 * page.rect.width
    for im in page.get_image_info():
        r = im['bbox']
        if not (4 < r[2] - r[0] <= lim) or r[3] - r[1] < 4:
            continue
        out.append((round(r[0], 2), r[1], r[3]))
        out.append((round(r[2], 2), r[1], r[3]))
    return out


def hcuts_for(page):
    """가로 괘선: (y, x0, x1) — 줄 사이에 끼면 다른 칸이다."""
    out = []
    for g in page.get_drawings():
        r = g['rect']
        if r.height < 2.0 and r.width > 8:
            out.append((round((r.y0 + r.y1) / 2, 2), r.x0, r.x1))
        elif r.width > 8 and r.height > 4:
            out.append((round(r.y0, 2), r.x0, r.x1))
            out.append((round(r.y1, 2), r.x0, r.x1))
    return out


def crossed(hcuts, prev, cur):
    """두 글줄 사이를 지나는 가로 괘선이 있는가."""
    y0, y1 = prev['bbox'][3], cur['bbox'][1]
    if y1 <= y0:
        return False
    x0 = max(prev['bbox'][0], cur['bbox'][0])
    x1 = min(prev['bbox'][2], cur['bbox'][2])
    if x1 < x0:
        x0, x1 = min(prev['bbox'][0], cur['bbox'][0]), max(prev['bbox'][2], cur['bbox'][2])
    for y, a, b in hcuts:
        if y0 - 0.3 <= y <= y1 + 0.3 and a <= x1 + 0.5 and b >= x0 - 0.5:
            return True
    return False


def cell_bounds(cuts, bbox):
    x0, y0, x1, y1 = bbox
    ymid = (y0 + y1) / 2
    left, right = PAGE_L, PAGE_R
    for x, a, b in cuts:
        if b < ymid - 0.5 or a > ymid + 0.5:
            continue
        if x <= x0 + 0.6 and x > left:
            left = x
        if x >= x1 - 0.6 and x < right:
            right = x
    # 말풍선처럼 재단선 밖까지 뻗은 도형 안에 든 글월은 그 도형의 오른끝까지 쓴다.
    # (사진 설명 알약이 쪽 여백보다 넓어 두 줄로 접히던 것 — 9~12쪽)
    if right >= PAGE_R - 0.01 and left > PAGE_L + 0.5:
        ext = PAGE_W
        for x, a, b in cuts:
            if b < ymid - 0.5 or a > ymid + 0.5:
                continue
            if PAGE_R - 0.01 <= x < ext:
                ext = x
        if ext < PAGE_W:
            right = ext
    return round(left, 2), round(right, 2)


def split_runs(spans):
    """한 글줄이라도 글자크기가 확 다르거나 사이가 멀면 딴 글상자로 본다.

    표지의 '… 모집요강' + 배지 '대학원' 처럼 같은 줄에 찍힌 별개의 글상자를
    한 덩이로 묶으면 번역·자리잡기가 다 어긋난다. 굵은 머리말 뒤에 본문이 붙는
    경우(사이 0, 크기 같음)는 나누지 않는다.
    """
    runs, cur, last = [], [spans[0]], spans[0]
    for b in spans[1:]:
        if not b['text'].strip():          # 띄어쓰기만 든 조각은 앞에 붙인다
            cur.append(b)
            continue
        gap = b['bbox'][0] - last['bbox'][2]
        if abs(b['size'] - last['size']) > 1.0 or gap > 0.8 * max(last['size'], b['size']):
            runs.append(cur)
            cur = [b]
        else:
            cur.append(b)
        last = b
    runs.append(cur)
    return runs


def _ink_x(run):
    """글자가 실제로 찍히기 시작하는 x. 디자인에서 들여쓰기는 앞 빈칸으로 준다 —
    빈칸까지 왼끝으로 삼으면 번역문이 한 칸 왼쪽으로 밀려 앞단이 안 맞는다."""
    for s in run:
        for ch in s.get('chars', ()):
            if ch['c'].strip():
                return ch['bbox'][0]
    return min(s['bbox'][0] for s in run)


def lines_of(page):
    out = []
    for b in page.get_text('rawdict')['blocks']:
        if b['type'] != 0:
            continue
        for l in b['lines']:
            for s in l['spans']:
                s['text'] = ''.join(c['c'] for c in s.get('chars', ()))
            if not ''.join(s['text'] for s in l['spans']).strip():
                continue
            spans = l['spans']
            while spans and not spans[0]['text'].strip():
                spans = spans[1:]
            for run in split_runs(spans):
                s0 = run[0]
                x0 = _ink_x(run)
                x1 = max(s['bbox'][2] for s in run)
                out.append(dict(text=''.join(s['text'] for s in run),
                                bbox=[round(x0, 2), round(l['bbox'][1], 2),
                                      round(x1, 2), round(l['bbox'][3], 2)],
                                font=s0['font'].split('+')[-1], size=round(s0['size'], 2),
                                color=s0['color'], origin=[round(v, 2) for v in s0['origin']]))
    out.sort(key=lambda d: (round(d['bbox'][1], 1), d['bbox'][0]))
    return out


def cells_of(page):
    global PAGE_W
    PAGE_W = round(page.rect.x1, 2)
    cuts = cuts_for(page)
    hcuts = hcuts_for(page)
    lines = lines_of(page)
    for l in lines:
        l['cell'] = cell_bounds(cuts, l['bbox'])

    cells = []
    for l in lines:
        for c in cells:
            if c['cell'] != l['cell'] or abs(c['size'] - l['size']) > 0.01:
                continue
            prev = c['lines'][-1]
            if prev['font'] != l['font']:
                continue
            # 가로로 전혀 겹치지 않으면 다른 단(段)이다 — 괘선 없는 2단 짜임에서
            # 왼쪽 단과 오른쪽 단 글줄이 한 덩이로 묶이는 것을 막는다.
            if l['bbox'][0] >= prev['bbox'][2] or prev['bbox'][0] >= l['bbox'][2]:
                continue
            gap = l['bbox'][1] - prev['bbox'][3]
            lim = l['size'] * (1.25 if LISTY.match(l['text'].lstrip()) else 0.75)
            if -1.0 <= gap <= lim and not crossed(hcuts, prev, l):
                c['lines'].append(l)
                break
        else:
            cells.append(dict(cell=l['cell'], size=l['size'], lines=[l]))
    for c in cells:
        c['text'] = '\n'.join(x['text'] for x in c['lines'])
        c['key'] = ' '.join(' '.join(x['text'].split()) for x in c['lines']).strip()
        c['font'] = c['lines'][0]['font']
        c['color'] = c['lines'][0]['color']
        xs0 = min(x['bbox'][0] for x in c['lines'])
        xs1 = max(x['bbox'][2] for x in c['lines'])
        L, R = c['cell']
        gl, gr = xs0 - L, R - xs1
        bullet = c['text'].lstrip()[:1] in ('○', '※', '-')
        # 가운데 맞춤은 '모든 줄이 저마다 가운데' 일 때만. 덩이 전체의 좌우 여백만 보면
        # 길이가 들쭉날쭉한 글머리 목록이 통째로 가운데로 쏠린다.
        each_c = all(abs((x['bbox'][0] - L) - (R - x['bbox'][2])) < 3.0 and (x['bbox'][0] - L) > 2.0
                     for x in c['lines'])
        if each_c and abs(gl - gr) < 3.0 and gl > 2.0 and not bullet:
            c['align'] = 'C'
        elif len(c['lines']) == 1 and gr < 12.0 and gl > 25.0 and not bullet:
            c['align'] = 'R'
        else:
            c['align'] = 'L'
        c['centered'] = c['align'] == 'C'
        c['bbox'] = [xs0, c['lines'][0]['bbox'][1], xs1, c['lines'][-1]['bbox'][3]]
        rb = row_bounds(hcuts, c['bbox'], c['cell'], c['size'])
        c['row'], c['rowfound'] = rb[:2], rb[2]
    # 띠 안에 다른 글월이 들어 있으면 그 띠는 표 줄이 아니다 — 가름줄로 나눈 목록
    # (8쪽 국가지원사업)을 표로 보면 세로 가운데 맞춤이 걸려 윗줄을 덮는다.
    for c in cells:
        if not c['rowfound']:
            continue
        top, bot = c['row']
        for o in cells:
            if o is c:
                continue
            if o['bbox'][2] < c['cell'][0] + 1 or o['bbox'][0] > c['cell'][1] - 1:
                continue
            if o['bbox'][3] > top + 0.5 and o['bbox'][1] < c['bbox'][1] - 0.5:
                c['rowfound'] = False
                break
            if o['bbox'][1] < bot - 0.5 and o['bbox'][3] > c['bbox'][3] + 0.5:
                c['rowfound'] = False
                break
    # 바로 위아래 칸과 왼끝이 똑같으면 왼쪽 맞춤 덩이다 — 어쩌다 좌우 여백이
    # 비슷해졌다고 가운데·오른쪽 맞춤으로 보면 그 줄만 따로 논다(24쪽 ④번 항목).
    for c in cells:
        if c['align'] == 'L':
            continue
        for o in cells:
            if o is c:
                continue
            # 가운데 맞춤은 같은 칸(표의 한 열)끼리만 견준다 — 열이 다르면 폭이 달라
            # 왼끝이 같을 수 없다. 오른쪽 맞춤은 칸 경계와 상관없이 본다.
            if c['align'] == 'C' and (abs(o['cell'][0] - c['cell'][0]) > 1.0
                                      or abs(o['cell'][1] - c['cell'][1]) > 1.0):
                continue
            if c['align'] == 'R' and (o['bbox'][0] >= c['bbox'][2] or c['bbox'][0] >= o['bbox'][2]):
                continue
            if abs(o['bbox'][0] - c['bbox'][0]) > 1.5:
                continue
            # 글월 길이가 똑같으면 왼끝이 같은 것은 당연하다 — 증거가 못 된다.
            # ('석사'·'박사' 처럼 두 글자씩 가운데 놓인 열이 왼쪽으로 쏠렸다)
            if c['align'] == 'C' and abs(o['bbox'][2] - c['bbox'][2]) <= 1.5:
                continue
            dy = max(o['bbox'][1] - c['bbox'][3], c['bbox'][1] - o['bbox'][3])
            if dy < 4.0 * c['size']:
                c['align'] = 'L'
                c['centered'] = False
                break
    # 표의 한 열은 맞춤이 같아야 한다 — 열 안의 글월이 모두 좌우 여백이 고른데도
    # 길이가 같다는 이유로 몇 칸만 왼쪽 맞춤으로 떨어지면 그 열만 들쭉날쭉해진다.
    # (17·18쪽 '학부(과)'·'계열' 열) 열 전체가 가운데에 놓여 있을 때만 통째로 올린다.
    col = {}
    for c in cells:
        if not c['rowfound'] or len(c['lines']) != 1:
            continue
        L, R = c['cell']
        if L <= PAGE_L + 0.5 and R >= PAGE_R - 0.5:
            continue
        col.setdefault((round(L, 1), round(R, 1)), []).append(c)
    for (L, R), lst in col.items():
        if len(lst) < 3 or all(c['align'] == 'C' for c in lst):
            continue
        # 디자인에서 가운데 맞춤을 준 열이라도 글자 폭 때문에 좌우 여백이 몇 pt 씩
        # 어긋난다 — 너무 빡빡하게 보면 열 전체가 왼쪽 맞춤으로 떨어지고, 긴 이름
        # 하나 때문에 열 전체가 6pt 로 쪼그라든다('표준입학허가서 발급' 줄).
        tol = max(4.0, 0.10 * (R - L))
        ok = True
        for c in lst:
            gl, gr = c['bbox'][0] - L, R - c['bbox'][2]
            if gl < 2.0 or gr < 2.0 or abs(gl - gr) > tol:
                ok = False
                break
        if ok:
            for c in lst:
                c['align'] = 'C'
                c['centered'] = True
    cells.sort(key=lambda c: (round(c['bbox'][1], 1), c['bbox'][0]))
    flow(cells, hcuts)
    # 괘선이 없어 칸의 오른끝이 쪽 여백까지 열려 있으면, 옆 단 글월을 덮어쓴다.
    # 세로로 겹치면서 오른쪽에 있는 다른 칸의 왼끝까지로 좁힌다.
    icuts = img_cuts(page)
    for c in cells:
        c['cell0'] = c['cell']          # 괘선으로 잡은 본래 경계(표 안인지 가릴 때 쓴다)
        L, R = c['cell']
        for x, y0, y1 in icuts:         # 그림에 가리지 않게 덩이째 좁힌다
            if y1 <= c['bbox'][1] + 1 or y0 >= c['bbox'][3] - 1:
                continue
            if x >= c['bbox'][2] - 0.6:
                R = min(R, x)
            elif x <= c['bbox'][0] + 0.6:
                L = max(L, x)
        # 글월 '옆' 에서 오른쪽으로 뻗는 장식 가로줄도 벽이다 — 9쪽 'HAPPY' 처럼
        # 글자 높이 한가운데를 지나는 줄에 번역문이 길어지면 줄 위에 덧찍힌다.
        for y, a, b in hcuts:
            if b - a < 20 or not (c['bbox'][1] + 0.5 < y < c['bbox'][3] - 0.5):
                continue
            if a > c['bbox'][2] - 0.6:
                R = min(R, a)
        for o in cells:
            if o is c or o['bbox'][0] < c['bbox'][2] - 0.5:
                continue
            if o['bbox'][3] <= c['bbox'][1] + 1 or o['bbox'][1] >= c['bbox'][3] - 1:
                continue      # 세로로 안 겹치면 남
            R = min(R, o['bbox'][0] - 6.0)
        c['cell'] = (L, round(max(R, c['bbox'][2] + 1.0), 2))
    # 아래쪽으로 쓸 수 있는 공간 — 가로로 겹치는 다음 칸의 윗머리까지
    H = page.rect.y1
    for i, c in enumerate(cells):
        lim = H - 18.0
        for o in cells:
            # 아래에 있는 칸은 글상자가 조금 겹치더라도 '아래 칸' 으로 센다 —
            # 30pt 제목처럼 글상자가 큰 경우 바로 아랫줄을 놓쳐 두 줄로 흘러넘친다.
            if o is c or o['bbox'][1] <= c['bbox'][1] + 1.0:
                continue
            if o['bbox'][2] < c['cell'][0] + 1 or o['bbox'][0] > c['cell'][1] - 1:
                continue
            lim = min(lim, o['bbox'][1] - 4.0)   # 아래 칸과의 안전 간격
        # 글월 아래를 지나는 가로 괘선·띠 모서리도 한계다 — 넘으면 줄을 뚫는다.
        for y, a, b in hcuts:
            if y <= c['bbox'][3] - 0.5:
                continue
            if b < c['cell'][0] + 1 or a > c['cell'][1] - 1:
                continue
            lim = min(lim, y - 2.6)
        c['limit'] = round(max(lim, c['bbox'][3]), 2)
    return cells


def row_bounds(hcuts, bbox, cell, size=8.0):
    """칸이 든 표 줄의 위·아래 괘선 y. 위·아래 다 찾았는지도 함께 돌려준다.

    글월 바로 위·아래의 가장 가까운 괘선을 찾는다. 예전에는 5pt 안만 뒤져서
    머리글 띠처럼 글월과 괘선 사이가 조금만 떨어져도 '표가 아니다' 로 보았고,
    그 바람에 줄 높이를 지키지 못해 글월이 괘선을 뚫고 나갔다.
    """
    L, R = cell
    t0, b0 = bbox[1] - 5.0, bbox[3] + 5.0
    top = bot = None
    for y, a, b in hcuts:
        if b < L + 1 or a > R - 1:
            continue
        if y <= bbox[1] + 0.8 and (top is None or y > top):
            top = y
        if y >= bbox[3] - 0.8 and (bot is None or y < bot):
            bot = y
    if top is None or bot is None:
        return round(t0, 2), round(b0, 2), False
    # 너무 높은 띠는 표 줄이 아니다(쪽 전체를 덮은 바탕 네모 따위).
    # 또 본디 글월이 띠 안에 세로로 가운데 놓여 있을 때만 표 줄로 본다 —
    # 위로 쏠려 있던 글월을 가운데로 옮기면 디자인이 틀어진다.
    ok = ((bot - top) <= max((bbox[3] - bbox[1]) + 2.4 * size + 10.0,
                             (bbox[3] - bbox[1]) * 1.8)
          and abs((bbox[1] - top) - (bot - bbox[3])) <= max(3.0, 0.5 * size))
    return round(top, 2), round(bot, 2), ok


# 글머리·번호로 새 항목이 시작되는 자리
MARK = re.compile(r'^\s*(?:[①-⑳○●■□▶▷◆◇★☆※•▪\-–]|[Ⅰ-Ⅻⅰ-ⅻ]+\s*[.)]|\d{1,2}[.)]|\(\d{1,2}\))')


def flow(cells, hcuts):
    """한 문단이 여러 칸(=여러 글줄)으로 쪼개진 것을 한 묶음으로 센다.

    굵은 머리말과 본문은 글꼴이 달라 딴 칸이 되지만, 번역하면 길이가 달라져
    줄마다 글자크기가 들쭉날쭉해진다. 묶음을 알면 한 크기로 고르게 흘릴 수 있다.
    """
    gid = 0
    for c in cells:
        c['flow'] = None
    for i, c in enumerate(cells):
        if c['flow'] is not None or c['align'] != 'L' or len(c['lines']) != 1:
            continue
        grp = [c]
        for o in cells[i + 1:]:
            if o['flow'] is not None or o['align'] != 'L' or len(o['lines']) != 1:
                continue
            p = grp[-1]
            if abs(o['cell'][0] - p['cell'][0]) > 1.0 or abs(o['cell'][1] - p['cell'][1]) > 1.0:
                continue
            if abs(o['size'] - p['size']) > 0.01:
                continue
            gap = o['bbox'][1] - p['bbox'][3]
            if gap < -1.0 or gap > 0.9 * p['size']:
                continue
            if o['bbox'][0] >= p['bbox'][2] or p['bbox'][0] >= o['bbox'][2]:
                continue
            if MARK.match(o['text']) or o['bbox'][0] < grp[0]['bbox'][0] - 0.5:
                break
            if crossed(hcuts, p['lines'][-1], o['lines'][0]):
                break
            grp.append(o)
        if len(grp) < 2:
            continue
        for k, g in enumerate(grp):
            g['flow'], g['fidx'], g['fn'] = gid, k, len(grp)
        gid += 1
