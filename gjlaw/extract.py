# -*- coding: utf-8 -*-
"""직제 규정 첨부파일에서 글월만 뽑아 text/ 에 저장한다."""
import io, json, os, re, sys, zipfile
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.path.insert(0, r'C:\projects\tools\hwp')

def from_hwpx(p):
    z = zipfile.ZipFile(p)
    names = sorted(n for n in z.namelist() if re.match(r'Contents/section\d+\.xml', n))
    out = []
    for n in names:
        x = z.read(n).decode('utf-8')
        x = x.replace('</hp:p>', '\n')
        out.append(re.sub(r'<[^>]+>', '', x))
    import html
    return html.unescape('\n'.join(out))

def from_hwp(p):
    import hwpread
    paras, _, _ = hwpread.read(p)
    return '\n'.join(a['text'] for a in paras)

def from_pdf(p):
    import fitz
    d = fitz.open(p)
    return '\n'.join(pg.get_text() for pg in d)

os.makedirs('text', exist_ok=True)
revs = json.load(open('revs.json', encoding='utf-8'))
for r in revs:
    for k, f in enumerate(r['files']):
        name, url, dst = f
        out = 'text/%s.txt' % os.path.splitext(os.path.basename(dst))[0]
        if os.path.exists(out):
            continue
        ext = os.path.splitext(dst)[1].lower()
        try:
            t = {'.hwpx': from_hwpx, '.hwp': from_hwp, '.pdf': from_pdf}[ext](dst)
        except Exception as e:
            print('실패', dst, type(e).__name__, e)
            continue
        t = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', '', t)
        t = re.sub(r'\n{3,}', '\n\n', t)
        open(out, 'w', encoding='utf-8').write(t)
print('뽑은 글월:', len(os.listdir('text')))
