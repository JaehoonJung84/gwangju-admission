# -*- coding: utf-8 -*-
"""외국인 대학원 면접심사표 생성기.

틀: '광주대 면접평가표 1부.hwp' — 구역 정의를 담은 첫 문단(제목 포함)은 그대로 두고
본문을 새로 쓴다. 표는 셀 병합(colspan/rowspan)과 테두리를 position 에 맞춰 만든다.

본문 DSL (sim_content.FORMS[안][ 'body' ]):
  ('p',   text, cs, ps)          문단
  ('bl',  '')                    빈 줄
  ('tbl', {'w':[비율...], 'head':머리행수, 'rows':[[셀,...],...]})
셀 = 문자열 | 문자열목록(여러 줄) | (내용, colspan, rowspan) | (내용, colspan, rowspan, 'b'|'l')
     'b' 진하게 · 'l' 왼쪽맞춤
"""
import struct, zlib, os, sys
import hwpread as H
import olewrite
import sim_content

TPL = (r'C:\Users\user\Desktop\★국제협력처\2. 대학원\심사표'
       r'\광주대 면접평가표 1부.hwp')

TBL_W = 72274                 # 표 폭(틀의 표와 같게)
SEG_W = TBL_W
CELL_H = 2800                 # 셀 한 줄 높이
LINE_H = 1100
ANCHOR = '\x0b\u6c20\u7462\x00\x00\x00\x00\x0b'

# 틀에서 그대로 쓰는 번호
PS_C   = 2      # 가운데맞춤
PS_L   = 12     # 왼쪽(양쪽)맞춤
PS_TTL = 15     # 제목(가운데)
CS_10  = 1      # 10pt 보통
CS_9   = 5      # 9pt 보통
CS_12  = 0      # 12pt 보통

TYP = {'t': (1, 1), 'o': (1, 6), 'd': (8, 7)}   # 가는선 / 굵은선 / 이중선


def rec(tag, level, payload):
    if len(payload) < 0xFFF:
        return struct.pack('<I', tag | (level << 10) | (len(payload) << 20)) + payload
    return struct.pack('<II', tag | (level << 10) | (0xFFF << 20), len(payload)) + payload


def build(key, out_path):
    form = sim_content.FORMS[key]
    streams, clsid = olewrite.read_all(TPL)
    doc = zlib.decompress(streams['DocInfo'], -15)
    sec = zlib.decompress(streams['BodyText/Section0'], -15)

    srecs = list(H.records(sec))
    heads = [i for i, r in enumerate(srecs) if r[0] == H.T_PARA_HEADER]

    # ── 쓸 테두리 조합을 모은다
    need = []
    for ent in form['body']:
        if ent[0] != 'tbl':
            continue
        for box in _cells(ent[1]):
            if box['bf'] not in need:
                need.append(box['bf'])

    # ── DocInfo 손보기: 테두리·글자모양 추가
    drecs = list(H.records(doc))
    bf_idx = [i for i, r in enumerate(drecs) if r[0] == H.TAG + 4]
    cs_idx = [i for i, r in enumerate(drecs) if r[0] == H.T_CHAR_SHAPE]
    src_bf = drecs[bf_idx[3]]                      # bf4 = 네 변 모두 가는선
    bf_id, bf_recs = {}, []
    for combo in need:
        b = bytearray(src_bf[2])
        for k, ch in enumerate(combo):
            t, w = TYP[ch]
            b[2 + k * 6] = t
            b[2 + k * 6 + 1] = w
        bf_id[combo] = len(bf_idx) + len(bf_recs)
        bf_recs.append(rec(H.TAG + 4, src_bf[1], bytes(b)))

    # 제목 글자모양(15번)을 18pt 로 줄인다
    tb = bytearray(drecs[cs_idx[15]][2])
    struct.pack_into('<i', tb, 42, 1800)
    drecs[cs_idx[15]] = (drecs[cs_idx[15]][0], drecs[cs_idx[15]][1], bytes(tb),
                         drecs[cs_idx[15]][3], drecs[cs_idx[15]][4])

    src_cs = drecs[cs_idx[0]]                      # 12pt 보통
    new_cs, cs_recs = {}, []
    for size, bold in form['fonts']:
        b = bytearray(src_cs[2])
        struct.pack_into('<i', b, 42, size)
        pr = struct.unpack_from('<I', b, 46)[0]
        pr = (pr | 2) if bold else (pr & ~2)
        struct.pack_into('<I', b, 46, pr)
        new_cs[(size, bold)] = len(cs_idx) + len(cs_recs)
        cs_recs.append(rec(H.T_CHAR_SHAPE, src_cs[1], bytes(b)))

    out = bytearray()
    for i, (tag, lvl, p, ho, po) in enumerate(drecs):
        b = bytearray(p)
        if tag == H.TAG + 1:                       # ID_MAPPINGS
            n = struct.unpack_from('<i', b, 8 * 4)[0]
            assert n == len(bf_idx), '테두리 수가 안 맞음 %d/%d' % (n, len(bf_idx))
            struct.pack_into('<i', b, 8 * 4, n + len(bf_recs))
            m = struct.unpack_from('<i', b, 9 * 4)[0]
            assert m == len(cs_idx)
            struct.pack_into('<i', b, 9 * 4, m + len(cs_recs))
        if tag == H.TAG + 0 and len(b) >= 26:      # 캐럿 위치 초기화
            struct.pack_into('<III', b, 14, 0, 0, 0)
        out += rec(tag, lvl, bytes(b))
        if i == bf_idx[-1]:
            out += b''.join(bf_recs)
        if i == cs_idx[-1]:
            out += b''.join(cs_recs)
    doc_new = bytes(out)

    # ── 첫 문단(구역 정의 + 제목)만 남기고 본문은 새로
    cut = srecs[heads[1]][3]
    pre = bytearray()
    hdr_slot = None
    for tag, lvl, p, ho, po in H.records(sec[:cut]):
        if tag == H.T_PARA_HEADER:
            hdr_slot = (len(pre), len(rec(tag, lvl, p)), bytearray(p), lvl, tag)
            pre += rec(tag, lvl, p)
            continue
        if tag == H.T_PARA_TEXT and hdr_slot:
            s = p.decode('utf-16-le')
            k = s.find('2026')
            assert k > 0, '틀 제목을 못 찾음'
            data = (s[:k] + form['title'] + '\r').encode('utf-16-le')
            pre += rec(tag, lvl, data)
            slot, size, hb, hlvl, htag = hdr_slot
            old = struct.unpack_from('<I', hb, 0)[0]
            struct.pack_into('<I', hb, 0, (old & 0x80000000) | (len(data) // 2))
            pre[slot:slot + size] = rec(htag, hlvl, bytes(hb))
            hdr_slot = None
            continue
        pre += rec(tag, lvl, p)

    def line_seg(v, h, w):
        return struct.pack('<I8i', 0, v, h, h, h * 85 // 100, h * 3 // 5, 0, w, 0x00060000)

    def para(text, ps, cs, lvl=0, vert=0, h=LINE_H, w=SEG_W, last=False):
        if text is None:
            nch, trec = 1, b''
        else:
            d = (text + '\r').encode('utf-16-le')
            nch, trec = len(d) // 2, rec(H.T_PARA_TEXT, lvl + 1, d)
        hdr = struct.pack('<IIHBBHHHIH', nch | (0x80000000 if last else 0), 0,
                          ps, 0, 0, 1, 0, 1, 0, 0)
        return (rec(H.T_PARA_HEADER, lvl, hdr) + trec
                + rec(H.T_PARA_CHAR_SHAPE, lvl + 1, struct.pack('<II', 0, cs))
                + rec(H.T_PARA_LINE_SEG, lvl + 1, line_seg(vert, h, w)))

    def table(spec, vert, last):
        boxes = _cells(spec)
        nr = len(spec['rows'])
        ratio = spec['w']
        nc = len(ratio)
        tot = sum(ratio)
        widths = [TBL_W * r // tot for r in ratio]
        widths[-1] += TBL_W - sum(widths)
        u = spec.get('unit', 1550)
        rowh = [300 + u * max([-(-b['lines'] // b['rs']) for b in boxes if b['r'] == r] or [1])
                for r in range(nr)]
        height = sum(rowh)

        d = (ANCHOR + '\r').encode('utf-16-le')
        hdr = struct.pack('<IIHBBHHHIH', (len(d) // 2) | (0x80000000 if last else 0),
                          0x00000800, PS_L, 0, 0, 1, 0, 1, 0, 0)
        o = bytearray()
        o += rec(H.T_PARA_HEADER, 0, hdr)
        o += rec(H.T_PARA_TEXT, 1, d)
        o += rec(H.T_PARA_CHAR_SHAPE, 1, struct.pack('<II', 0, CS_10))
        o += rec(H.T_PARA_LINE_SEG, 1, line_seg(vert, LINE_H, 0))

        ctrl = bytearray(bytes.fromhex(
            '206c627411222a0800000000000000007a1b0100a657000001000000'
            '1c011c011c011c01123e437f000000000000'))
        struct.pack_into('<II', ctrl, 16, TBL_W, height)
        o += rec(H.T_CTRL_HEADER, 1, bytes(ctrl))

        cnt = [0] * nr
        for b in boxes:
            cnt[b['r']] += 1
        t = bytearray()
        t += struct.pack('<IHHH', 0x04000004, nr, nc, 0)
        t += struct.pack('<4h', 512, 512, 140, 140)
        t += b''.join(struct.pack('<H', c) for c in cnt)
        t += struct.pack('<HH', 3, 0)
        o += rec(H.T_TABLE, 2, bytes(t))

        for b in boxes:
            w = sum(widths[b['c']:b['c'] + b['cs']])
            h = sum(rowh[b['r']:b['r'] + b['rs']])
            lines = b['lines']
            lh = bytearray()
            lh += struct.pack('<Ii', lines, 0x00000020)
            lh += struct.pack('<4H', b['c'], b['r'], b['cs'], b['rs'])
            lh += struct.pack('<II', w, h)
            lh += struct.pack('<4h', 510, 510, 141, 141)
            lh += struct.pack('<H', bf_id[b['bf']])
            lh += struct.pack('<I', w)
            lh += b'\x00' * 9
            o += rec(H.T_LIST_HEADER, 2, bytes(lh))
            cs = new_cs[(b['size'], b['bold'])]
            ps = PS_L if b['left'] else PS_C
            for k, ln in enumerate(b['text']):
                o += para(ln if ln else None, ps, cs, lvl=2, vert=0,
                          h=LINE_H, w=w - 1020, last=(k == lines - 1))
        return bytes(o), height

    body = bytearray()
    vert = 0
    ents = form['body']
    for n, ent in enumerate(ents):
        last = (n == len(ents) - 1)
        if ent[0] == 'tbl':
            blk, hgt = table(ent[1], vert, last)
            body += blk
            vert += hgt + 300
        elif ent[0] == 'bl':
            body += para(None, PS_L, CS_10, vert=vert, h=LINE_H, last=last)
            vert += LINE_H * 16 // 10
        else:
            _, txt, size, bold, al = ent
            cs = new_cs[(size, bold)]
            ps = PS_TTL if al == 'c' else PS_L
            body += para(txt, ps, cs, vert=vert, h=size, last=last)
            vert += size * 16 // 10

    sec_new = bytes(pre) + bytes(body)
    streams['DocInfo'] = zlib.compress(doc_new, 9)[2:-4]
    streams['BodyText/Section0'] = zlib.compress(sec_new, 9)[2:-4]
    streams['PrvText'] = form['title'][:400].encode('utf-16-le')
    olewrite.write_all(out_path, streams, clsid)
    return len(need), len(form['body']), os.path.getsize(out_path)


def _cells(spec):
    """행 목록을 (열,행,colspan,rowspan,테두리,글월) 상자 목록으로 편다."""
    rows = spec['rows']
    nr, nc = len(rows), len(spec['w'])
    head = spec.get('head', 1)
    used = [[False] * nc for _ in range(nr)]
    boxes = []
    for r, row in enumerate(rows):
        c = 0
        for cell in row:
            while c < nc and used[r][c]:
                c += 1
            if isinstance(cell, tuple):
                val, cspan, rspan = cell[0], cell[1], cell[2]
                flag = cell[3] if len(cell) > 3 else ''
            else:
                val, cspan, rspan, flag = cell, 1, 1, ''
            lines = val if isinstance(val, list) else [val]
            for rr in range(r, r + rspan):
                for cc in range(c, c + cspan):
                    used[rr][cc] = True
            L = 'o' if c == 0 else 't'
            R = 'o' if c + cspan >= nc else 't'
            T = 'o' if r == 0 else ('d' if r == head else 't')
            B = 'o' if r + rspan >= nr else ('d' if r + rspan == head else 't')
            boxes.append({'c': c, 'r': r, 'cs': cspan, 'rs': rspan,
                          'bf': L + R + T + B, 'text': lines, 'lines': len(lines),
                          'bold': 'b' in flag or r < head, 'left': 'l' in flag,
                          'size': spec.get('size', 1000)})
            c += cspan
    return boxes


if __name__ == '__main__':
    key = sys.argv[1]
    out = sys.argv[2]
    nbf, nent, size = build(key, out)
    print('%s → %s  테두리 %d종 · 본문 %d덩이 · %d 바이트' % (key, out, nbf, nent, size))
