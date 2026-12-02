# -*- coding: utf-8 -*-
"""공식 중문본에서 한국어→중국어 대역을 긁어모은다.

디자인 전/후 국문판과 중문판은 같은 판으로 조판돼 있어 쪽마다 칸 차례가 같다.
칸 차례가 맞는 쪽만 짝으로 삼는다(틀린 쪽은 버린다 — 지어낸 대역보다 빈 게 낫다).
"""
import fitz, io, re, json, sys
import lay

HAN = re.compile(r'[가-힣]')
CJK = re.compile(r'[\u4e00-\u9fff]')
B1 = r'C:/Users/user/Desktop/★국제협력처/8. 모집요강/2027학년도 모집요강/최종본/디자인 전/'
B2 = r'C:/Users/user/Desktop/★국제협력처/8. 모집요강/2027학년도 모집요강/최종본/디자인 후/'

PAIRS = [
    (B1 + '(한글)학부 2027학년도 광주대학교 국제협력처 신편입생 모집요강.pdf',
     B1 + '(중문)학부_2027학년도 광주대학교 국제협력처 신편입생 모집요강.pdf',
     (51.0, 385.5), 'ug1'),
    (B2 + '(한글)학부 2027학년도 광주대학교 국제협력처 신편입생 모집요강.pdf',
     B2 + '(중문)학부 2027학년도 광주대학교 국제협력처 신편입생 모집요강.pdf',
     (51.0, 385.5), 'ug2'),
    (B1 + '(한글)대학원_2027학년도 광주대학교 국제협력처 신편입생 모집요강.pdf',
     B1 + '(중문)대학원_2027학년도 광주대학교 국제협력처 신편입생 모집요강.pdf',
     (51.0, 385.5), 'gr1'),
    (B2 + '(한글)대학원 2027학년도 광주대학교 국제협력처 신편입생 모집요강.pdf',
     B2 + '(중문)대학원 2027학년도 광주대학교 국제협력처 신편입생 모집요강.pdf',
     (51.0, 385.5), 'gr2'),
]


def keys_of(path, margin):
    lay.set_margin(margin)
    d = fitz.open(path)
    out = []
    for p in d:
        out.append([c['key'] for c in lay.cells_of(p)])
    d.close()
    return out


def main():
    dic, log = {}, []
    for ko, cn, m, tag in PAIRS:
        A, B = keys_of(ko, m), keys_of(cn, m)
        for i in range(min(len(A), len(B))):
            a, b = A[i], B[i]
            if len(a) != len(b):
                log.append('%s p%d SKIP %d vs %d' % (tag, i + 1, len(a), len(b)))
                continue
            n = 0
            for x, y in zip(a, b):
                if not HAN.search(x) or not CJK.search(y):
                    continue
                if x in dic and dic[x] != y:
                    log.append('%s p%d DUP  %s | %s != %s' % (tag, i + 1, x[:30], dic[x][:30], y[:30]))
                    continue
                dic[x] = y
                n += 1
            log.append('%s p%d ok %d/%d' % (tag, i + 1, n, len(a)))
    json.dump(dic, io.open('ref_cn.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    with io.open('ref_cn.txt', 'w', encoding='utf-8') as f:
        for k, v in dic.items():
            f.write('%s\n  -> %s\n' % (k, v))
    io.open('ref_log.txt', 'w', encoding='utf-8').write('\n'.join(log))
    print('pairs', len(dic))


if __name__ == '__main__':
    main()
