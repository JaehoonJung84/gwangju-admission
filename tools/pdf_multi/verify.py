# -*- coding: utf-8 -*-
"""만든 PDF 자동 점검 — ① 한글이 남았는지 ② 글줄이 겹치는지 ③ 쪽을 넘쳤는지.

python verify.py ug cn
"""
import fitz, sys, io, re
import cfg

HAN = re.compile(r'[가-힣]')
# 한글 그대로 두기로 한 것들(카카오 채널명, 사람 이름 등)
KEEP = re.compile(r'광주대학교입학상담')


def lines(page):
    out = []
    for b in page.get_text('dict')['blocks']:
        if b['type'] != 0:
            continue
        for l in b['lines']:
            t = ''.join(s['text'] for s in l['spans'])
            if t.strip():
                out.append((t, [round(v, 1) for v in l['bbox']]))
    return out


def overlaps(page):
    ls = lines(page)
    out = set()
    for i in range(len(ls)):
        for j in range(i + 1, len(ls)):
            a, c = ls[i][1], ls[j][1]
            if min(a[2], c[2]) - max(a[0], c[0]) > 3 and min(a[3], c[3]) - max(a[1], c[1]) > 3:
                out.add((round(a[1]), round(a[0]), round(c[1]), round(c[0])))
    return out


def main(tag, lang):
    src = fitz.open(cfg.src(tag))
    doc = fitz.open('out_%s_%s.pdf' % (tag, lang))
    assert doc.page_count == src.page_count, 'page count changed'
    rep, nhan, nover, nout = [], 0, 0, 0
    W, H = doc[0].rect.x1, doc[0].rect.y1
    for pi in range(doc.page_count):
        ls = lines(doc[pi])
        for t, b in ls:
            if HAN.search(t) and not KEEP.search(t):
                rep.append('HANGUL p%d %s' % (pi + 1, t[:70]))
                nhan += 1
            if b[0] < -1 or b[2] > W + 1 or b[1] < -1 or b[3] > H + 1:
                rep.append('OUT    p%d [%s] %s' % (pi + 1, b, t[:50]))
                nout += 1
        # 원본에도 있던 겹침(디자인상 일부러 포갠 제목 등)은 빼고 샌다
        base = overlaps(src[pi])
        ls2 = lines(doc[pi])
        for i in range(len(ls2)):
            for j in range(i + 1, len(ls2)):
                a, c = ls2[i][1], ls2[j][1]
                if min(a[2], c[2]) - max(a[0], c[0]) <= 3 or min(a[3], c[3]) - max(a[1], c[1]) <= 3:
                    continue
                if any(abs(k[0] - a[1]) < 3 and abs(k[2] - c[1]) < 3 for k in base):
                    continue
                rep.append('OVERLAP p%d %s || %s' % (pi + 1, ls2[i][0][:34], ls2[j][0][:34]))
                nover += 1
    io.open('verify_%s_%s.txt' % (tag, lang), 'w', encoding='utf-8').write('\n'.join(rep))
    print('%s %s  pages %d | hangul %d  overlap %d  out-of-page %d'
          % (tag, lang, doc.page_count, nhan, nover, nout))


if __name__ == '__main__':
    if len(sys.argv) > 2:
        main(sys.argv[1], sys.argv[2])
    else:
        for t in ('ug', 'gr', 'kl'):
            for g in ('cn', 'vi'):
                main(t, g)
