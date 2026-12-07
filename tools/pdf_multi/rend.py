# -*- coding: utf-8 -*-
"""디자인 PDF 의 글월만 다른 말로 갈아끼운다 — 판·그림·괘선은 그대로 둔다.

  python rend.py ug cn      → out_ug_cn.pdf
"""
import fitz, sys, io, re, os, importlib, tempfile
import lay, cfg
from fontTools.ttLib import TTFont
from fontTools import subset as ftsubset
from fontTools import merge

HERE = os.path.dirname(os.path.abspath(__file__))
HAN = re.compile(r'[가-힣]')
# 해외에서 거는 번호라 국가번호를 붙인다 — 062-670-2650 → +82-62-670-2650
PHONE = re.compile(r'(?<![\d+\-–])0(\d{1,2})[-–](\d{3,4})[-–](\d{4})(?![\d\-–])')


def intl(t):
    return PHONE.sub(lambda m: '+82-%s-%s-%s' % m.groups(), t)

# 원본 글꼴 → 대체 글꼴 굵기. 원본은 자소를 뺀 부분집합이라 다른 말을 찍을 수 없다.
FONTMAP = {
    'TTMGothicL': 300, 'TTMGothicR': 400, 'TTMGothicM': 500,
    'TTMGothicSB': 600, 'TTMGothicB': 700, 'TTMGothicEB': 800,
    'TTOmniGothicB': 700, 'TTOmniGothicH': 900,
    'SDGdGothic': 700, 'SDGyeokdongG204Rg': 400, 'SDGyeokdongG205Bd': 700,
    'SDGyeokdongG206Hv': 900, 'SDMyeongjoNeoa-dMd': 500,
    'SDGothicNeoa-bUltLt': 300, 'KoPubDotumLight': 300,
    'Freesentation-6SemiBold': 600, 'Freesentation-8ExtraBold': 800,
    'KBLJump_EB_ExtendedTTF': 800, 'EliceDXNeolli-Bd': 700,
    'FieldGothicTEST-No.36XBo': 800, 'Ownglyph_the_sea_breeze-Rg': 400,
}
WEIGHTS = sorted(set(FONTMAP.values()))

# 글꼴에 없는 글자는 모양이 같은 것으로 바꾼다.
SUBST = {'∼': '~', '–': '-', '⋅': '·', 'ㆍ': '·'}

# 중국어·일본어 글자 뒤에서는 낱말 사이가 아니어도 줄을 넘길 수 있다.
CJK = ('⺀', '鿿', '豈', '﫿', '＀', '￯')
NOBREAK_BEFORE = '，。、；：？！）」』】》%’”…·~-:/'
NOBREAK_AFTER = '（「『【《‘“'


def is_cjk(ch):
    o = ord(ch)
    return (0x2e80 <= o <= 0x9fff) or (0xf900 <= o <= 0xfaff) or (0xff00 <= o <= 0xffef)


# 영문은 베트남어판과 같은 Noto Sans KR 을 쓴다(로마자가 다 들어 있다)
FONTLANG = {'en': 'vi'}


class Fonts(object):
    def __init__(self, lang):
        self.lang = lang
        fl = FONTLANG.get(lang, lang)
        self.full = {w: os.path.join(HERE, 'fonts', 'Noto-%s-%d.ttf' % (fl, w))
                     for w in WEIGHTS}
        self.file = dict(self.full)
        self.font = {w: fitz.Font(fontfile=p) for w, p in self.full.items()}
        # 모자라는 글자를 떼어 올 글꼴(한글이 든 Noto Sans KR)
        self.alt = {w: fitz.Font(fontfile=os.path.join(HERE, 'fonts', 'Noto-vi-%d.ttf' % w))
                    for w in WEIGHTS}

    def has(self, name, ch):
        w = self.w(name)
        return self.font[w].has_glyph(ord(ch)) or self.alt[w].has_glyph(ord(ch))

    @staticmethod
    def _cut(src, codes, out):
        opt = ftsubset.Options()
        opt.drop_tables += ['DSIG']
        opt.layout_features = ['*']
        opt.notdef_outline = True
        sub = ftsubset.Subsetter(options=opt)
        sub.populate(unicodes=codes)
        f = ftsubset.load_font(src, opt)
        sub.subset(f)
        ftsubset.save_font(f, out, opt)

    def shrink(self, used, outdir):
        """쓴 글자만 남긴 글꼴을 따로 만들어 쓴다.

        doc.subset_fonts() 는 쓰면 안 된다 — 원본 디자인 글꼴(KBLJump 등)까지 건드려
        표지의 'GWANGJU' 가 겹쳐 찍힌다. 그래서 새로 넣는 글꼴만 미리 줄인다.
        중문 글꼴(Noto Sans SC)에는 한글이 한 자도 없다. 카카오 채널명처럼
        한글 그대로 두는 글월이 있으니, 모자라는 글자는 Noto Sans KR 에서 떼어 붙인다.
        """
        for w, chars in used.items():
            if not chars:
                continue
            out = os.path.join(outdir, 'sub-%s-%d.ttf' % (self.lang, w))
            codes = {ord(c) for c in chars}
            have = {c for c in codes if self.font[w].has_glyph(c)}
            lack = codes - have
            self._cut(self.full[w], have, out)
            if lack:
                alt = os.path.join(HERE, 'fonts', 'Noto-vi-%d.ttf' % w)   # 한글이 든 Noto Sans KR
                extra = os.path.join(outdir, 'extra-%s-%d.ttf' % (self.lang, w))
                self._cut(alt, lack, extra)
                merged = os.path.join(outdir, 'mrg-%s-%d.ttf' % (self.lang, w))
                merge.Merger().merge([out, extra]).save(merged)
                out = merged
            self.file[w] = out

    def w(self, name):
        return FONTMAP.get(name, 400)

    def f(self, name):
        return self.font[self.w(name)]


# 번호·글머리 뒤 글월은 넘어간 줄도 그 자리에 맞춰 내어쓴다(한글 Shift+Tab).
BULLET = re.compile(r'^(\s*(?:[①-⑳⓵-⓾❶-❿➊-➓Ⓐ-ⓩ○●■□▶▷◆◇★☆※•▪\-–]|\d{1,2}\.|\(\d{1,2}\))\s*)')


def fix(t):
    for a, b in SUBST.items():
        t = t.replace(a, b)
    return t


def rgb(color):
    return ((color >> 16) & 255) / 255.0, ((color >> 8) & 255) / 255.0, (color & 255) / 255.0


def chunks(seg):
    """줄을 넘길 수 있는 자리로 토막낸다. 한자는 글자마다, 로마자는 낱말마다."""
    out, cur = [], ''
    for i, ch in enumerate(seg):
        if ch == ' ':
            if cur:
                out.append(cur)
            cur = ''
            out.append(' ')
            continue
        nxt = seg[i + 1] if i + 1 < len(seg) else ''
        cur += ch
        if is_cjk(ch) and nxt and nxt not in NOBREAK_BEFORE and ch not in NOBREAK_AFTER:
            out.append(cur)
            cur = ''
    if cur:
        out.append(cur)
    return out


def wrap(text, font, size, width):
    """'\\n' 을 지키며 width 안에서 접는다. 넘어간 줄은 글머리 폭만큼 내어쓴다."""
    out = []
    hang = 0.0          # 바로 앞 글머리의 폭 — 적어 둔 줄나눔에도 내어쓰기를 잇는다
    for seg in text.split('\n'):
        seg = seg.rstrip()
        if not seg:
            out.append(('', 0.0))
            hang = 0.0
            continue
        m = BULLET.match(seg)
        if m:
            ind = font.text_length(m.group(1), size)
            base = 0.0
            hang = ind
        else:
            # 글머리 없는 줄은 앞 항목이 이어지는 줄이다 — hwp 의 Shift+Tab(내어쓰기)
            ind = base = hang

        def fold(base, ind):
            rows, cur = [], ''
            for piece in chunks(seg):
                if piece == ' ':
                    cur = cur + ' ' if cur else cur
                    continue
                cand = cur + piece
                lim = width - (base if not rows else ind)
                if font.text_length(cand.rstrip(), size) <= lim or not cur.strip():
                    cur = cand
                else:
                    rows.append(cur.rstrip())
                    cur = piece
            rows.append(cur.rstrip())
            return rows

        rows = fold(base, ind)
        # 적어 둔 줄이 내어쓰기 때문에 한 줄 더 접히면 내어쓰기를 포기한다 —
        # 글자 하나만 다음 줄로 넘어가는 꼴이 앞단 맞추기보다 더 보기 싫다.
        if base > 0.0 and len(rows) > 1:
            flat = fold(0.0, 0.0)
            if len(flat) < len(rows):
                rows, base, ind = flat, 0.0, 0.0
        out.extend((t, base if i == 0 else ind) for i, t in enumerate(rows))
    return out


def fill_across(text, font, size, avails):
    """한 문단을 여러 글줄 칸에 차례로 흘려 넣는다. 다 못 담으면 None."""
    words = text.split()
    if not words:
        return []
    out, i = [], 0
    for av in avails:
        cur = ''
        while i < len(words):
            cand = (cur + ' ' + words[i]).strip() if cur else words[i]
            if font.text_length(cand, size) <= av:
                cur, i = cand, i + 1
            elif not cur:
                return None          # 낱말 하나도 안 들어가면 더 줄여야 한다
            else:
                break
        out.append(cur)
        if i >= len(words):
            break
    if i < len(words):
        return None
    return out + [''] * (len(avails) - len(out))


def avail_of(c):
    L, R = c['cell']
    if c['align'] == 'C':
        return (R - L) - 6.0
    if c['align'] == 'R':
        return max(c['bbox'][2] - L - 3.0, min(20.0, R - L - 6.0))
    return max(R - 3.0 - c['bbox'][0], min(20.0, R - L - 6.0))


def balance(grp, texts, F):
    """한 문단을 이룬 칸 묶음에 같은 글자크기로 고르게 나눠 담는다."""
    size = grp[0]['size']
    font = F.font[F.w(grp[0]['font'])]
    avails = [avail_of(c) for c in grp]
    joined = ' '.join(' '.join(t.split()) for t in texts)
    s = size
    while s >= size * 0.55 - 0.001:
        rows = fill_across(joined, font, s, avails)
        if rows is not None:
            return s, rows
        s = round(s - 0.05, 2)
    return None, None


def layout_lines(c, tx, in_table, F, fixed=None):
    L, R = c['cell']
    first = c['lines'][0]
    w = F.w(c['font'])
    font = F.font[w]
    n0 = len(c['lines'])
    # 좁은 표 열에서 3pt 씩 띄우면 쓸 수 있는 폭이 1/5 쯤 날아간다 — 원본 디자인도
    # '인문사회' 를 1.7pt 여백으로 앉혀 놓았다. 열이 좁으면 여백을 줄인다.
    PAD = 1.5 if (in_table and (R - L) < 60.0) else 3.0
    if c['align'] == 'C':
        avail = (R - L) - 2 * PAD
        left = None
    elif c['align'] == 'R':
        avail = max(c['bbox'][2] - L - PAD, 20.0)
        left = c['bbox'][2]
    else:
        left = first['bbox'][0]
        # 20pt 바닥이 칸보다 넓으면 글월이 열 밖으로 삐져나간다(폭 22pt 짜리 '석사' 열)
        avail = max(R - PAD - left, min(20.0, R - L - 2 * PAD))
    size = c['size']
    if fixed is not None:
        return fixed, wrap(tx, font, fixed, avail), left, avail, w
    rowh = max(c['row'][1] - c['row'][0], c['bbox'][3] - c['bbox'][1] + 4.0)
    if not in_table:
        rowh = max(c['limit'] - c['bbox'][1], c['bbox'][3] - c['bbox'][1] + 2.0)

    def wide(lines, s):
        return max((font.text_length(t, s) + ind for t, ind in lines if t), default=0) > avail + 0.2

    def fits_row(s, n):
        # 글줄 상자는 글자크기보다 크다(한자·베트남어 성조는 더 크다) — 1.30배로 센다
        return (n - 1) * s * 1.15 + s * 1.30 <= rowh

    # 글머리(•)가 그림으로 박혀 있는 목록은 줄 수가 늘면 글머리와 글줄이 어긋난다.
    # 번역문의 줄 수가 원본과 같으면 글자를 줄여서라도 그 줄 수를 지킨다.
    nseg = len(tx.split(chr(10)))
    # 표 칸은 줄 수가 늘어도 줄 높이 안에 들어가기만 하면 글자를 줄이지 않는다 —
    # 적어 둔 줄 수를 지키느라 6pt 까지 작아지는 것보다 한 줄 더 접는 편이 낫다.
    if nseg >= 2 and in_table:
        l0 = wrap(tx, font, size, avail)
        # 넉넉히(2pt 여유) 들어갈 때만 — 아슬아슬하면 한자처럼 글자가 큰 글꼴에서 넘친다
        if (not wide(l0, size) and len(l0) <= len(c['lines']) + 2
                and (len(l0) - 1) * size * 1.15 + size * 1.30 <= rowh - 2.0):
            return size, l0, left, avail, w
    if nseg >= 2:
        # 번역문에 줄나눔을 적어 두었으면 그 줄 수를 지킨다. 더 접히면 글머리(•)와
        # 어긋나고, 표지 제목은 네 줄로 흘러 배지를 덮는다.
        # 큰 제목은 많이 줄여서라도 적어 둔 줄 수를 지키고(배지를 덮으면 안 된다),
        # 본문은 0.8배까지만 — 그보다 작아져야 한다면 차라리 접는 게 낫다.
        # 먼저 줄 높이까지 지켜 보고, 안 되면 줄 수만 지킨다. 표 칸에서는 줄 높이가
        # 먼저다 — 적어 둔 줄 수를 지키려다 아래 줄을 덮으면 안 된다.
        for hard in ((True,) if in_table else (True, False)):
            floor = (0.55 if size >= 14.0 else (0.65 if hard else 0.80))
            s = size
            while s >= size * floor - 0.001:
                lines = wrap(tx, font, s, avail)
                room = fits_row(s, nseg) if hard else (
                    (nseg - 1) * s * 1.15 + s * 1.30 <= rowh * 1.25)
                if len(lines) == nseg and not wide(lines, s) and room:
                    return s, lines, left, avail, w
                s = round(s - 0.25, 2)

    # 큰 제목(14pt 이상)이 원래 한 줄이면 한 줄로 둔다 — 두 줄로 흘리면
    # 엇갈려 앉힌 제목 짜임이 무너지고 윗줄과 겹친다. 0.7배까지 줄여 본다.
    # 표 밖의 한 줄짜리 칸도 되도록 한 줄로 둔다(0.80배까지). 두 줄로 접히면 굵은
    # 머리줄과 이어지는 줄이 한 줄에 뒤섞여 '서식 오류' 처럼 보인다(35쪽 교과목).
    if n0 == 1 and nseg == 1 and (size >= 14.0 or not in_table):
        floor1 = 0.50 if size >= 14.0 else 0.80
        s = size
        while s >= size * floor1 - 0.001:
            lines = wrap(tx, font, s, avail)
            # 낱말 하나(예: 'Graduate')는 접히지 않으므로 너비도 같이 봐야 한다
            if len(lines) == 1 and not wide(lines, s):
                return s, lines, left, avail, w
            s = round(s - 0.25, 2)

    cand = []
    s = size
    while True:
        lines = wrap(tx, font, s, avail)
        cand.append((s, lines))
        if not wide(lines, s):
            if len(lines) <= n0:
                return s, lines, left, avail, w
            # 표 칸에서 줄이 늘면 1.5pt 쯤 여유가 있어야 한다 — 아슬아슬하게 넣으면
            # 한자처럼 글자 상자가 큰 글꼴에서 윗 괘선을 물고 올라간다
            room = fits_row(s, len(lines)) and (
                not in_table
                or (len(lines) - 1) * s * 1.15 + s * 1.30 <= rowh - 1.5)
            if s <= size * 0.88 + 0.001 and room:
                return s, lines, left, avail, w
            if s == size and room:
                return s, lines, left, avail, w
        if s <= size * 0.58 + 0.001:
            break
        s = round(s - 0.25, 2)
    good = [(s, l) for s, l in cand if not wide(l, s)]
    pool = good or cand
    nmin = min(len(l) for _, l in pool)
    best = [(s, l) for s, l in pool if len(l) == nmin]
    # 큰 것부터 담겨 있다 — 줄 높이에 들어가는 가장 큰 크기를 고르고,
    # 그런 게 없으면 가장 작은 것(덜 넘치는 쪽)을 고른다.
    for s, lines in best:
        if fits_row(s, len(lines)):
            return s, lines, left, avail, w
    return best[-1][0], best[-1][1], left, avail, w


def draw_cell(page, c, tx, F, force=None):
    L, R = c['cell']
    # '표 안인가' 는 괘선으로 잡은 본래 경계로 가린다 — 옆 단 때문에 좁힌 것은 표가 아니다.
    L0, R0 = c.get('cell0', c['cell'])
    in_table = ((L0 > lay.PAGE_L + 0.5) or (R0 < lay.PAGE_R - 0.5)) and c.get('rowfound', True)
    # 위·아래 괘선이 다 있는 칸만 표로 본다. 머리글 띠에 걸쳐 오른끝만 잡힌 제목을
    # 표 칸으로 보면 세로 가운데 맞춤이 걸려 윗줄을 덮는다.
    size, lines, left, avail, w = layout_lines(c, tx, in_table, F, force)
    n0, n = len(c['lines']), len(lines)
    col = rgb(c['color'])
    fname = 'N%d' % w
    page.insert_font(fontname=fname, fontfile=F.file[w])
    font = F.font[w]

    # 줄 수가 원본과 같으면 글자가 작아졌더라도 원래 줄 자리에 그대로 앉힌다 —
    # 디자인의 글머리 점(•)은 그림이라 제자리에 박혀 있다. 줄 사이를 글자크기에
    # 맞춰 좁히면 점과 글줄이 어긋나 마지막 점 하나가 허공에 뜬다.
    if n == n0:
        ys = [l['origin'][1] for l in c['lines']]
    else:
        if n0 >= 2:
            lead0 = (c['lines'][-1]['origin'][1] - c['lines'][0]['origin'][1]) / (n0 - 1)
            lead = lead0 * size / c['size']
            # 줄이 늘어난 본문 덩이는 원래 줄 사이를 지킨다 — 글자가 작아졌다고 줄
            # 사이까지 좁히면 덩이가 위로 뭉쳐 상자 아래가 휑하게 빈다(유의사항 상자).
            if not in_table and n > n0:
                lead = max(lead, lead0)
        else:
            lead = size * 1.38
        if not in_table and n > 1:
            room = c['limit'] - c['bbox'][1] - size
            if room > 0:
                lead = min(lead, max(room / (n - 1), size * 1.02))
        if in_table:
            rtop, rbot = c['row']
            if n > 1:
                lead = min(lead, max((rbot - rtop - size - 0.8) / (n - 1), size * 1.02))
            mid = (rtop + rbot) / 2 if (rbot - rtop) > size else (c['bbox'][1] + c['bbox'][3]) / 2
            y0 = mid + size * 0.36 - lead * (n - 1) / 2
            # 글줄 덩이가 표 줄 밖으로 나가지 않게 — 아래로 삐져나오면 위로 당긴다
            if rbot - rtop > size:
                low = y0 + lead * (n - 1) + size * 0.24
                if low > rbot - 0.8:
                    y0 -= low - (rbot - 0.8)
                if y0 - size * 0.78 < rtop + 0.8:
                    y0 = rtop + 0.8 + size * 0.78
        else:
            y0 = c['lines'][0]['origin'][1]
        ys = [y0 + lead * i for i in range(n)]

    for y, (t, ind) in zip(ys, lines):
        if not t:
            continue
        if c['align'] == 'C':
            x = (L + R) / 2 - font.text_length(t, size) / 2
        elif c['align'] == 'R':
            x = left - font.text_length(t, size)
        else:
            x = left + ind
        page.insert_text((x, y), t, fontname=fname, fontsize=size, color=col)
    return n, n0, size


def run(tag, lang, out=None):
    # 대역은 문서마다 따로 둔다 — 같은 낱말이 문서마다 다른 뜻일 수 있다
    # (어학연수의 '중국' 은 나라 이름, 대학원의 '중국' 은 문의 언어라 中国/中文 으로 갈린다).
    tr = importlib.import_module('%s_%s' % (lang, tag))
    TRANS = tr.T
    OVER = getattr(tr, 'OVER', {})
    F = Fonts(lang)
    lay.set_margin(cfg.DOCS[tag]['margin'])
    tmp = tempfile.mkdtemp(prefix='pdfmulti')
    # 숫자·기호는 어느 굵기에서든 쓸 수 있게 미리 넣는다(전화번호를 +82- 꼴로 고쳐
    # 넣으면 그 굵기에 '+' 나 '8' 이 없어 ⌧ 로 찍히는 일이 있었다)
    used = {w: set('0123456789+-.,()·~:/ ') for w in WEIGHTS}
    pre = fitz.open(cfg.src(tag))
    for pi, page in enumerate(pre):
        for ci, c in enumerate(lay.cells_of(page)):
            tx = OVER.get((tag, pi + 1, ci), TRANS.get(c['key']))
            if tx is None:
                tx = intl(c['key'])
                if tx == c['key']:
                    continue
            if tx:
                used[F.w(c['font'])] |= set(fix(intl(tx)))
    pre.close()
    F.shrink(used, tmp)

    doc = fitz.open(cfg.src(tag))
    report = []
    for pi, page in enumerate(doc):
        cells = lay.cells_of(page)
        todo = []
        for ci, c in enumerate(cells):
            tx = OVER.get((tag, pi + 1, ci), TRANS.get(c['key']))
            if tx is None:
                # 대역이 없어도 전화번호는 국제전화 꼴로 바꿔 준다(학과실 번호 따위)
                ph = intl(c['key'])
                if ph != c['key']:
                    tx = ph
                elif HAN.search(c['key']):
                    report.append('MISS p%d.%02d %s' % (pi + 1, ci, c['key'][:80]))
                    continue
                else:
                    continue
            elif tx:
                tx = intl(tx)
            if tx == '':                 # 빈 값은 '지우기' — 지우고 아무것도 안 찍는다
                todo.append((c, ''))
                continue
            tx = fix(tx)
            miss = sorted({ch for ch in tx if ch not in chr(10) + ' ' and not F.has(c['font'], ch)})
            if miss:
                report.append('GLYPH p%d.%02d %s' % (pi + 1, ci, ' '.join(miss)))
            todo.append((c, tx))
        for c, tx in todo:
            for l in c['lines']:
                page.add_redact_annot(fitz.Rect(l['bbox'][0] - 0.6, l['bbox'][1] - 0.6,
                                                l['bbox'][2] + 0.6, l['bbox'][3] + 0.6),
                                      fill=None, cross_out=False)
        if todo:
            page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE,
                                  graphics=fitz.PDF_REDACT_LINE_ART_NONE,
                                  text=fitz.PDF_REDACT_TEXT_REMOVE)
        # 한 문단이 여러 글줄 칸으로 쪼개져 있으면 한 크기로 고르게 다시 흘린다 —
        # 줄마다 6pt·7.8pt 로 들쭉날쭉해지는 것을 막는다(학과소개 ①~⑥ 항목).
        forced, groups = {}, {}
        for c, tx in todo:
            if tx == '' or c.get('flow') is None:
                continue
            groups.setdefault(c['flow'], []).append((c, tx))
        for items in groups.values():
            if len(items) != items[0][0]['fn']:
                continue
            items.sort(key=lambda it: it[0]['fidx'])
            grp = [c for c, _ in items]
            need, worst = False, grp[0]['size']
            for c, tx in items:
                L0, R0 = c.get('cell0', c['cell'])
                it = ((L0 > lay.PAGE_L + 0.5) or (R0 < lay.PAGE_R - 0.5)) and c.get('rowfound', True)
                sz = layout_lines(c, tx, it, F)[0]
                worst = min(worst, sz)
                if sz < c['size'] - 0.02:
                    need = True
            if not need:
                continue
            sz, rows = balance(grp, [tx for _, tx in items], F)
            if sz is None or sz < worst + 0.02:
                continue
            for c, row in zip(grp, rows):
                forced[id(c)] = (sz, row)
        # 같은 크기·글꼴의 짧은 이름표(학과 이름·사진 설명)는 쪽 안에서 크기를 하나로 —
        # 칸 너비에 따라 7.9pt·9.9pt 로 갈리면 같은 줄에 놓인 것끼리도 따로 논다.
        # ① 같은 단(왼끝이 같고 위아래로 이어지는 칸)은 한 크기로 — 한 덩이 안에서
        #    줄마다 6pt·7.8pt 로 갈리는 것을 막는다(학과 쪽 '졸업 후 진로' 따위).
        chain = []
        for c, tx in todo:
            if tx == '' or c['size'] >= 14.0:
                continue
            L0, R0 = c.get('cell0', c['cell'])
            it = ((L0 > lay.PAGE_L + 0.5) or (R0 < lay.PAGE_R - 0.5)) and c.get('rowfound', True)
            if it:
                continue
            fc = forced.get(id(c))
            sz = fc[0] if fc is not None else layout_lines(c, tx, it, F)[0]
            chain.append((c, sz))
        # 굵기는 따지지 않는다 — 글머리 목록의 첫 줄만 굵게 쓴 자리가 많은데,
        # 굵은 줄만 따로 재면 그 줄 하나가 5pt 로 떨어져 덩이가 들쭉날쭉해진다.
        chain.sort(key=lambda t: (round(t[0]['size'], 2),
                                  round(t[0]['bbox'][0], 1), t[0]['bbox'][1]))
        grp = []
        for it in chain + [None]:
            if grp and it is not None:
                a, b = grp[-1][0], it[0]
                if (abs(a['size'] - b['size']) < 0.01
                        and abs(a['bbox'][0] - b['bbox'][0]) < 1.5
                        and -1.0 <= b['bbox'][1] - a['bbox'][3] <= max(14.0, 2.0 * b['size'])):
                    grp.append(it)
                    continue
            if len(grp) >= 2:
                sz0 = grp[0][0]['size']
                m = min(x[1] for x in grp)
                if sz0 - 0.01 > m >= sz0 * 0.62:
                    for c, x in grp:
                        if x > m + 0.01:
                            o = forced.get(id(c))
                            forced[id(c)] = (m, o[1] if o else None)
            grp = [] if it is None else [it]
        # ①-2 표는 한 열(세로)·한 줄(가로)끼리 글자크기를 하나로 — '사회복지학부' 는
        #     8pt 인데 바로 아래 '식품영양학과' 만 6.5pt 로 쪼그라들면 열이 들쭉날쭉하다.
        #     여러 줄짜리 칸도 함께 센다(제출서류 '비고' 열처럼 줄 수가 저마다 다른 열).
        #     가장 작은 칸에 맞추되 바닥(0.68배)보다 더 내려가지는 않는다 — 그 아래로
        #     떨어지는 칸은 글월을 줄여야 할 칸이지 열 전체를 끌어내릴 칸이 아니다.
        COLFLOOR = 0.68
        tcells = []
        for c, tx in todo:
            if tx == '' or c['size'] >= 14.0:
                continue
            L0, R0 = c.get('cell0', c['cell'])
            incol = (L0 > lay.PAGE_L + 0.5) or (R0 < lay.PAGE_R - 0.5)
            if not incol:
                continue
            # 세로로 길게 병합된 칸은 '줄' 을 못 잡지만(rowfound=False) 열은 분명하다 —
            # 열 맞추기에는 넣고, 줄 맞추기에서만 뺀다.
            tcells.append((c, tx, incol and c.get('rowfound', True)))

        def nat(c, tx, it):
            fc = forced.get(id(c))
            return fc[0] if fc is not None else layout_lines(c, tx, it, F)[0]

        natural = {id(c): nat(c, tx, it) for c, tx, it in tcells}
        target = {}

        def unify(lst):
            """한 묶음을 가장 작은 칸에 맞춘다. 혼자 유난히 작은 칸은 빼고 센다 —
            열 하나 때문에 나머지 열 칸이 다 쪼그라드는 것을 막는다."""
            if len(lst) < 2:
                return
            sz0 = min(c['size'] for c in lst)
            sizes = sorted(natural[id(c)] for c in lst)
            k = 1 if (len(lst) >= 4 and sizes[1] - sizes[0] > 0.9) else 0
            tgt = max(sizes[k], round(sz0 * COLFLOOR, 2))
            if tgt >= sz0 - 0.01:
                return
            for c in lst:
                if natural[id(c)] > tgt + 0.01:
                    old = target.get(id(c))
                    target[id(c)] = tgt if old is None else min(old, tgt)

        # 디자인 자체가 7.8pt·8.0pt 로 섞여 있는 자리가 있다(전형절차 상자) —
        # 0.5pt 단위로 뭉뚱그려 한 묶음으로 본다. 두 가름(열·줄)은 서로 영향을 주지
        # 않게 '본래 크기' 로만 재고, 마지막에 둘 중 작은 쪽을 쓴다.
        for keyf, need_row in (
                (lambda c: (round(c['cell'][0] / 2.0),), False),                   # 한 열
                (lambda c: (round(c['row'][0], 1), round(c['row'][1], 1)), True)):  # 한 줄
            grp = {}
            for c, tx, it in tcells:
                if need_row and not it:
                    continue
                # 글자 빛깔도 열쇠에 넣는다 — 머리글 띠(흰 글자)는 본문과 다른 덩이다.
                # 안 그러면 '평가내용' 머리글만 본문에 끌려 내려가 머리글 줄이 어긋난다.
                grp.setdefault(keyf(c) + (round(c['size'] * 2) / 2, c['color']), []).append(c)
            for lst in grp.values():
                if need_row:
                    unify(lst)
                    continue
                # 한 쪽에 표가 둘 있으면 왼끝이 같아도 다른 표다 — 위아래로 이어지는
                # 덩이끼리만 묶는다(전형일정 표와 전형기준 표가 한 크기로 엮이던 것).
                lst.sort(key=lambda c: c['bbox'][1])
                run = [lst[0]]
                for cur in lst[1:]:
                    prev = run[-1]
                    if cur['bbox'][1] - prev['bbox'][3] > max(30.0, 3.0 * prev['size']):
                        unify(run)
                        run = []
                    run.append(cur)
                unify(run)
        for c, tx, it in tcells:
            t = target.get(id(c))
            if t is not None:
                o = forced.get(id(c))
                forced[id(c)] = (t, o[1] if o else None)
        # ② 쪽 안의 짧은 이름표(학과 이름·사진 설명)도 크기를 하나로
        bysz = {}
        for c, tx in todo:
            if tx == '' or c['size'] >= 14.0:
                continue
            fc = forced.get(id(c))
            body = tx if fc is None or fc[1] is None else fc[1]
            if not body or len(body) > 80 or len(c['lines']) > 3:
                continue
            L0, R0 = c.get('cell0', c['cell'])
            it = ((L0 > lay.PAGE_L + 0.5) or (R0 < lay.PAGE_R - 0.5)) and c.get('rowfound', True)
            if it:
                continue
            if fc is not None:
                sz, ln = fc[0], [1]
            else:
                sz, ln = layout_lines(c, tx, it, F)[:2]
            if len(ln) > 3:
                continue
            bysz.setdefault((round(c['size'], 2), c['font']), []).append((c, sz))
        for (sz0, _f), lst in bysz.items():
            big = sz0 >= 12.0          # 큰 제목은 둘만 어긋나도 눈에 띈다
            if len(lst) < (2 if big else 3):
                continue
            m = min(s for _c, s in lst)
            if m >= sz0 - 0.01 or m < sz0 * (0.55 if big else 0.70):
                continue
            for c, s in lst:
                if s > m + 0.01:
                    old = forced.get(id(c))
                    forced[id(c)] = (m, old[1] if old else None)
        for c, tx in todo:
            if tx == '':
                continue
            fc = forced.get(id(c))
            if fc is not None:
                body = tx if fc[1] is None else fc[1]
                if not body:
                    continue
                n, n0, size = draw_cell(page, c, body, F, force=fc[0])
            else:
                n, n0, size = draw_cell(page, c, tx, F)
            if n != n0 or abs(size - c['size']) > 0.01:
                report.append('FIT  p%d lines %d->%d size %.2f->%.2f | %s'
                              % (pi + 1, n0, n, c['size'], size, tx[:60].replace('\n', '/')))
    try:
        post = importlib.import_module('post_' + tag)
    except ImportError:
        post = None
    if post is not None:
        post.apply(doc, lang)

    path = out or ('out_%s_%s.pdf' % (tag, lang))
    doc.save(path, garbage=4, deflate=True)
    io.open('report_%s_%s.txt' % (tag, lang), 'w', encoding='utf-8').write('\n'.join(report))
    print('saved', path, 'issues', len(report),
          'miss', sum(1 for r in report if r.startswith('MISS')))


if __name__ == '__main__':
    run(sys.argv[1], sys.argv[2])
