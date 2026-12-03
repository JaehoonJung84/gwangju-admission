# -*- coding: utf-8 -*-
"""학부 모집요강 뒷손질 — 글월이 아닌 것들.

① 앞·뒤표지 제목: 글자가 '윤곽선(벡터)' 이라 글월이 없다. 그 자리의 선그림만 지우고 새로 찍는다.
② 쪽마다 있는 카카오 말풍선 아이콘: 도형이라 글월을 지워도 남는다. 따로 지운다.
   (GWANGJU UNIVERSITY 도 윤곽선이지만 영문이라 그대로 둔다.)
"""
import os
import tempfile
import fitz

HERE = os.path.dirname(os.path.abspath(__file__))
NAVY = (0.0296, 0.1888, 0.3090)
WHITE = (1, 1, 1)

# 표지 글월
COVER = {
    'cn': ('2027学年度第1学期 光州大学',
           '外国留学生新生·插班生特别招生简章',
           '本科'),
    'vi': ('Năm học 2027 Học kỳ 1 - ĐH Gwangju',
           'Tuyển sinh đặc biệt sinh viên nước ngoài',
           'Hệ đại học'),
    # 영문 제목은 한 줄에 안 들어가 두 줄로 나눈다(배지는 첫 줄 옆으로 올린다)
    'en': ('2027 Spring Semester, Gwangju University',
           ['Special Admission for International', 'Freshmen and Transfer Students'],
           'Undergraduate'),
}

# 카카오 말풍선 아이콘 자리(모든 쪽 같은 자리)
KAKAO_ICON = fitz.Rect(352.6, 563.4, 365.8, 575.4)


_SUB = {}


def _subset(lang, w):
    """표지에 쓸 글자만 남긴 작은 글꼴. 통짜로 넣으면 파일이 6MB 넘게 불어난다."""
    key = (lang, w)
    if key in _SUB:
        return _SUB[key]
    from fontTools import subset as ftsubset
    def flat(t):
        for x in t:
            if isinstance(x, list):
                for y in x:
                    yield y
            else:
                yield x
    chars = set(''.join(''.join(flat(t)) for t in COVER.values()))
    import rend
    src = os.path.join(HERE, 'fonts',
                       'Noto-%s-%d.ttf' % (rend.FONTLANG.get(lang, lang), w))
    out = os.path.join(tempfile.mkdtemp(prefix='cover'), 'cv-%s-%d.ttf' % (lang, w))
    opt = ftsubset.Options()
    opt.drop_tables += ['DSIG']
    opt.layout_features = ['*']
    opt.notdef_outline = True
    sub = ftsubset.Subsetter(options=opt)
    sub.populate(unicodes={ord(c) for c in chars})
    f = ftsubset.load_font(src, opt)
    sub.subset(f)
    ftsubset.save_font(f, out, opt)
    _SUB[key] = out
    return out


def _font(page, lang, w):
    name = 'PX%d' % w
    path = _subset(lang, w)
    page.insert_font(fontname=name, fontfile=path)
    return name, fitz.Font(fontfile=path)


def _fit(font, text, size, width, floor=0.5):
    """width 안에 한 줄로 들어가는 가장 큰 글자크기."""
    s = size
    while s > size * floor and font.text_length(text, s) > width:
        s = round(s - 0.25, 2)
    return s


def _badge(page, fname, font, x0, ymid, word, size, h, pad=7.0):
    tw = font.text_length(word, size)
    r = fitz.Rect(x0, ymid - h / 2, x0 + tw + pad * 2, ymid + h / 2)
    page.draw_rect(r, color=None, fill=NAVY, radius=0.28)
    page.insert_text((r.x0 + pad, ymid + size * 0.35), word,
                     fontname=fname, fontsize=size, color=WHITE)
    return r


def front(doc, lang):
    """1쪽 앞표지. 제목 두 줄과 '학부' 배지를 갈아끼운다."""
    p = doc[0]
    l1, l2, bd = COVER[lang]
    p.add_redact_annot(fitz.Rect(55.0, 167.0, 355.0, 208.5), fill=None, cross_out=False)
    p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE,
                       graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED,
                       text=fitz.PDF_REDACT_TEXT_REMOVE)
    fn, fo = _font(p, lang, 700)
    if isinstance(l2, list):
        # 영문: 제목이 두 줄이라 배지를 첫 줄(연도) 옆으로 올린다
        bs = 10.0
        s1 = _fit(fo, l1, 10.5, 377.0 - 59.2 - 6.3 - (fo.text_length(bd, bs) + 14.0))
        p.insert_text((59.2, 182.2), l1, fontname=fn, fontsize=s1, color=NAVY)
        _badge(p, fn, fo, 59.2 + fo.text_length(l1, s1) + 6.3, 177.8, bd, bs, 15.0)
        s2 = min(_fit(fo, l2[0], 16.0, 318.0), _fit(fo, l2[1], 16.0, 318.0))
        p.insert_text((58.7, 205.2), l2[0], fontname=fn, fontsize=s2, color=NAVY)
        p.insert_text((58.7, 205.2 + s2 * 1.20), l2[1], fontname=fn, fontsize=s2, color=NAVY)
        return
    s1 = _fit(fo, l1, 12.0 if lang == 'cn' else 11.5, 300.0)
    p.insert_text((59.2, 182.2), l1, fontname=fn, fontsize=s1, color=NAVY)
    # 둘째 줄 + 배지가 오른쪽 여백(377) 안에 들어가도록 크기를 맞춘다
    bs, h = (12.0, 17.7) if lang == 'cn' else (10.5, 17.7)
    s2 = 18.0 if lang == 'cn' else 16.0
    while s2 > 10.0:
        w2 = fo.text_length(l2, s2)
        bw = fo.text_length(bd, bs) + 14.0
        if 58.7 + w2 + 6.3 + bw <= 377.0:
            break
        s2 = round(s2 - 0.25, 2)
    p.insert_text((58.7, 205.2), l2, fontname=fn, fontsize=s2, color=NAVY)
    _badge(p, fn, fo, 58.7 + fo.text_length(l2, s2) + 6.3, 196.8, bd, bs, h)


def back(doc, lang):
    """56쪽 뒤표지. 가운데 맞춤 제목 두 줄과 배지."""
    p = doc[len(doc) - 1]
    l1, l2, bd = COVER[lang]
    p.add_redact_annot(fitz.Rect(110.0, 257.0, 308.0, 318.5), fill=None, cross_out=False)
    p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE,
                       graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED,
                       text=fitz.PDF_REDACT_TEXT_REMOVE)
    fn, fo = _font(p, lang, 700)
    cx = 208.8
    rows = [l1] + (l2 if isinstance(l2, list) else [l2])
    base = 12.5 if lang == 'cn' else 12.0
    s1 = _fit(fo, rows[0], base, 330.0)
    p.insert_text((cx - fo.text_length(rows[0], s1) / 2, 272.0), rows[0],
                  fontname=fn, fontsize=s1, color=NAVY)
    s2 = min(_fit(fo, t, base, 330.0) for t in rows[1:])
    y = 272.0
    for t in rows[1:]:
        y += s2 * 1.38
        p.insert_text((cx - fo.text_length(t, s2) / 2, y), t,
                      fontname=fn, fontsize=s2, color=NAVY)
    bs = 10.0 if lang == 'cn' else 9.0
    bw = fo.text_length(bd, bs) + 12.0
    _badge(p, fn, fo, cx - bw / 2, y + 14.0, bd, bs, 14.9, pad=6.0)


def kakao(doc):
    """쪽마다 있는 카카오 말풍선 아이콘을 지운다(글월은 대역에서 이미 지웠다)."""
    n = 0
    for p in doc:
        hit = [g['rect'] for g in p.get_drawings()
               if g.get('fill') and abs(g['fill'][0] - 0.985) < 0.02
               and abs(g['fill'][1] - 0.853) < 0.02 and abs(g['fill'][2] - 0.017) < 0.02
               and KAKAO_ICON.contains(g['rect'])]
        if not hit:
            continue
        p.add_redact_annot(KAKAO_ICON, fill=None, cross_out=False)
        p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE,
                           graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED,
                           text=fitz.PDF_REDACT_TEXT_REMOVE)
        n += 1
    return n


# 23쪽 '캠퍼스 안내' — 사진 아래가 휑하게 비어 글이 위로만 쏠려 보인다.
# 문의처 상자를 통째로 내려 남은 자리 한가운데에 앉힌다(크기는 그대로 — 늘이면
# 글자까지 늘어난다). 띠 안에는 그 상자 말고 다른 것이 없다.
# 위끝은 주소 줄의 내려긋는 획(g·p·y)보다 아래라야 한다 — 357.5 쯤에서 끝난다
CONTACT_BAND = fitz.Rect(40.0, 359.5, 380.0, 456.0)
CONTACT_DOWN = 47.0


def campus(doc):
    if len(doc) < 23:
        return 0
    p = doc[22]
    if not p.get_drawings():
        return 0
    src = fitz.open()
    src.insert_pdf(doc, from_page=22, to_page=22)
    p.add_redact_annot(CONTACT_BAND, fill=None, cross_out=False)
    p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE,
                       graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED,
                       text=fitz.PDF_REDACT_TEXT_REMOVE)
    tgt = fitz.Rect(CONTACT_BAND.x0, CONTACT_BAND.y0 + CONTACT_DOWN,
                    CONTACT_BAND.x1, CONTACT_BAND.y1 + CONTACT_DOWN)
    p.show_pdf_page(tgt, src, 0, clip=CONTACT_BAND)
    src.close()
    return 1


def apply(doc, lang):
    front(doc, lang)
    back(doc, lang)
    n = kakao(doc)
    c = campus(doc)
    print('   post_ug: 표지 2쪽 + 카카오 아이콘 %d쪽 + 캠퍼스 %d쪽' % (n, c))
