# -*- coding: utf-8 -*-
"""문서에서 '칸' 을 뽑아 번역 작업목록을 만든다.  python ext.py ug

작업목록 한 덩이:
  # p<쪽> n<원본 줄수> sz<글자크기> w<칸 너비> <정렬>  [ // 원본 줄나눔 ]
  <열쇠(공백 정규화한 한 줄)>
"""
import fitz, sys, io, re, collections
import lay, cfg

HAN = re.compile(r'[가-힣]')


def cells(tag):
    lay.set_margin(cfg.DOCS[tag]['margin'])
    doc = fitz.open(cfg.src(tag))
    out = []
    for pi, page in enumerate(doc):
        for ci, c in enumerate(lay.cells_of(page)):
            out.append((pi + 1, ci, c))
    return doc, out


def main(tag):
    doc, cl = cells(tag)
    keys, raw = collections.OrderedDict(), {}
    for pno, ci, c in cl:
        if not HAN.search(c['key']):
            continue
        k = c['key']
        raw.setdefault(k, c['text'])
        keys.setdefault(k, []).append((pno, ci, len(c['lines']), c['size'],
                                       round(c['cell'][1] - c['cell'][0], 1), c['align']))
    with io.open('keys_%s.txt' % tag, 'w', encoding='utf-8') as f:
        for k, v in keys.items():
            p = v[0]
            head = '#%s p%s n%d sz%.1f w%.0f %s' % (
                ('x%d' % len(v)) if len(v) > 1 else '', p[0], p[2], p[3], p[4], p[5])
            if p[2] > 1:
                head += '  // ' + raw[k].replace('\n', ' | ')
            f.write('%s\n%s\n\n' % (head, k))
    print(tag, 'cells', len(cl), 'hangul keys', len(keys),
          'chars', sum(len(k) for k in keys))


if __name__ == '__main__':
    for t in (sys.argv[1:] or ['ug', 'gr', 'kl']):
        main(t)
