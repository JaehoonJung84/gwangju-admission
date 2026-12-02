# -*- coding: utf-8 -*-
"""국문판↔중문판 글줄을 쪽마다 짝지어 대역 모음을 만든다."""
import fitz, io, re, json
import ref

HAN = re.compile(r'[가-힣]')
CJK = re.compile(r'[一-鿿]')


def lines_of(path):
    d = fitz.open(path)
    out = []
    for p in d:
        ls = []
        for b in p.get_text('dict')['blocks']:
            if b['type'] != 0:
                continue
            for l in b['lines']:
                t = ' '.join(''.join(s['text'] for s in l['spans']).split())
                if t:
                    ls.append((round(l['bbox'][1], 1), round(l['bbox'][0], 1), t))
        ls.sort()
        out.append([x[2] for x in ls])
    d.close()
    return out


def main():
    dic, log = {}, []
    for ko, cn, m, tag in ref.PAIRS:
        A, B = lines_of(ko), lines_of(cn)
        for i in range(min(len(A), len(B))):
            a, b = A[i], B[i]
            if len(a) != len(b):
                log.append('%s p%d SKIP %d/%d' % (tag, i + 1, len(a), len(b)))
                continue
            for x, y in zip(a, b):
                if not HAN.search(x) or not CJK.search(y) or x == y:
                    continue
                dic.setdefault(x, [])
                if y not in dic[x]:
                    dic[x].append(y)
    with io.open('ref_lines.txt', 'w', encoding='utf-8') as f:
        for k in sorted(dic, key=lambda s: (-len(s), s)):
            f.write('%s\n  = %s\n' % (k, '  |  '.join(dic[k])))
    io.open('ref2_log.txt', 'w', encoding='utf-8').write('\n'.join(log))
    print('lines', len(dic), 'skipped pages', len(log))


if __name__ == '__main__':
    main()
