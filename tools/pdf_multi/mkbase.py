# -*- coding: utf-8 -*-
"""11월 영문본(pdf_en/trans_*.py)에서 이번 판에도 쓰이는 대역만 뽑아 적는다.

남는 열쇠는 todo_en_<tag>.txt 로 나온다 — 그건 손으로 옮긴다.
"""
import io, sys
sys.path.insert(0, r'C:\projects\tools\pdf_en')
import trans_ug, trans_gr

NL = chr(10)


def keys(tag):
    out = []
    for blk in io.open('keys_%s.txt' % tag, encoding='utf-8').read().split(NL + NL):
        ls = blk.strip().split(NL)
        if len(ls) >= 2:
            out.append(ls[-1])
    return out


def look(k, M, P):
    """정확히 맞는 대역이 없으면 앞머리 일치(PREFIX)로 찾는다.

    4단 리플렛은 글머리 '○' 를 벡터 점으로 빼 열쇠에 없다. 그 경우 대역의 '○ ' 도 떼어낸다.
    """
    if k in M:
        return M[k]
    for pre, pv in P:
        if k.startswith(pre):
            return pv
        if pre.startswith('○ ') and k.startswith(pre[2:]):
            return NL.join(l[2:] if l.startswith('○ ') else l for l in pv.split(NL))
    return None


def dump(tag, M, P):
    P = sorted((P or {}).items(), key=lambda kv: -len(kv[0]))
    ks = keys(tag)
    f = io.open('en_%s_base.py' % tag, 'w', encoding='utf-8')
    f.write('# -*- coding: utf-8 -*-' + NL
            + '"""영문 대역 — 11월 영문본(pdf_en/trans_%s.py)에서 가져온 것.' % tag + NL + NL
            + 'mkbase.py 가 만든다. 손대지 말고 en_%s.py 에서 덮어쓸 것.' % tag + NL + '"""'
            + NL + NL + 'T = {' + NL)
    n = 0
    for k in ks:
        v = look(k, M, P)
        if v is not None:
            f.write(' %r:%s   %r,%s' % (k, NL, v, NL))
            n += 1
    f.write('}' + NL)
    f.close()
    miss = [k for k in ks if look(k, M, P) is None]
    io.open('todo_en_%s.txt' % tag, 'w', encoding='utf-8').write(NL.join(miss))
    print('en_%s_base.py : %d / %d  (남은 %d)' % (tag, n, len(ks), len(miss)))


dump('ug', trans_ug.TRANS, getattr(trans_ug, 'PREFIX', {}))
dump('gr', trans_gr.TRANS, getattr(trans_gr, 'PREFIX', {}))
