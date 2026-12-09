# -*- coding: utf-8 -*-
"""만든 표가 앞뒤가 맞는지 본다 — 행별 셀 수, 격자 채움, 문단 수."""
import struct, sys, io
import hwpread as H
doc, secs, comp = H.sections(sys.argv[1])
out = io.StringIO()
bad = 0
cur = None
grid = None
paras_left = 0
for tag, lvl, p, ho, po in H.records(secs[0]):
    if tag == H.T_TABLE:
        nr, nc = struct.unpack_from('<HH', p, 4)
        cnts = list(struct.unpack_from('<%dH' % nr, p, 18))
        cur = {'nr': nr, 'nc': nc, 'cnts': cnts, 'seen': [0]*nr}
        grid = [[0]*nc for _ in range(nr)]
        out.write('표 %dx%d 행별셀수 %s\n' % (nr, nc, cnts))
    elif tag == H.T_LIST_HEADER and cur and len(p) >= 34:
        npara = struct.unpack_from('<I', p, 0)[0]
        c, r, cs, rs = struct.unpack_from('<4H', p, 8)
        cur['seen'][r] += 1
        for rr in range(r, r+rs):
            for cc in range(c, c+cs):
                if rr >= cur['nr'] or cc >= cur['nc']:
                    out.write('  !! 범위 밖 c%d r%d %dx%d\n' % (c, r, cs, rs)); bad += 1
                else:
                    grid[rr][cc] += 1
        paras_left = npara
    elif tag == H.T_PARA_HEADER and lvl == 2 and cur:
        paras_left -= 1
    if cur and all(cur['seen'][i] >= cur['cnts'][i] for i in range(cur['nr'])) and tag == H.T_PARA_LINE_SEG:
        pass
# 마지막 표 격자 확인
def finish(cur, grid):
    g = 0
    for r in range(cur['nr']):
        if cur['seen'][r] != cur['cnts'][r]:
            out.write('  !! %d행 셀수 선언 %d / 실제 %d\n' % (r, cur['cnts'][r], cur['seen'][r])); g += 1
    for r in range(cur['nr']):
        for c in range(cur['nc']):
            if grid[r][c] != 1:
                out.write('  !! 격자 r%d c%d = %d\n' % (r, c, grid[r][c])); g += 1
    return g
# 표별로 다시 돌면서 검사
tabs = []
cur = None
for tag, lvl, p, ho, po in H.records(secs[0]):
    if tag == H.T_TABLE:
        nr, nc = struct.unpack_from('<HH', p, 4)
        cnts = list(struct.unpack_from('<%dH' % nr, p, 18))
        cur = {'nr': nr, 'nc': nc, 'cnts': cnts, 'seen': [0]*nr, 'grid': [[0]*nc for _ in range(nr)], 'cells': []}
        tabs.append(cur)
    elif tag == H.T_LIST_HEADER and cur and len(p) >= 34:
        npara = struct.unpack_from('<I', p, 0)[0]
        c, r, cs, rs = struct.unpack_from('<4H', p, 8)
        cur['seen'][r] += 1
        cur['cells'].append([npara, 0])
        for rr in range(r, min(r+rs, cur['nr'])):
            for cc in range(c, min(c+cs, cur['nc'])):
                cur['grid'][rr][cc] += 1
    elif tag == H.T_PARA_HEADER and lvl == 2 and cur and cur['cells']:
        cur['cells'][-1][1] += 1
for n, cur in enumerate(tabs):
    out.write('표%d %dx%d\n' % (n, cur['nr'], cur['nc']))
    for r in range(cur['nr']):
        if cur['seen'][r] != cur['cnts'][r]:
            out.write('  !! %d행 셀수 선언 %d / 실제 %d\n' % (r, cur['cnts'][r], cur['seen'][r])); bad += 1
    for r in range(cur['nr']):
        for c in range(cur['nc']):
            if cur['grid'][r][c] != 1:
                out.write('  !! 격자 r%d c%d = %d\n' % (r, c, cur['grid'][r][c])); bad += 1
    for i, (dec, act) in enumerate(cur['cells']):
        if dec != act:
            out.write('  !! %d번째 칸 문단수 선언 %d / 실제 %d\n' % (i, dec, act)); bad += 1
out.write('문제 %d건\n' % bad)
sys.stdout.buffer.write(out.getvalue().encode('utf-8'))
