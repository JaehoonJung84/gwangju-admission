import sys, os, collections
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import openpyxl

p = (r"C:\Users\user\Desktop\★국제협력처\1. 학부\2026-2학기\입학결과 보고"
     r"\작업자료(전산원 자료 및 작업)_정보보완_20261028.xlsx")
wb = openpyxl.load_workbook(p, data_only=True)
ws = wb.worksheets[0]
rows = [list(r) for r in ws.iter_rows(values_only=True)]
hdr = [("" if v is None else str(v).strip()) for v in rows[2]]
print("HDR:", hdr)
idx = {h: i for i, h in enumerate(hdr) if h}

data = []
for r in rows[3:]:
    cells = ["" if v is None else str(v).strip() for v in r]
    if not any(cells):
        continue
    data.append(cells)
print("data rows:", len(data))

def g(row, key):
    i = idx.get(key)
    return row[i] if i is not None and i < len(row) else ""

print("\n-- 구분 x 사정결과")
c = collections.Counter((g(r, '구분'), g(r, '사정결과')) for r in data)
for k, v in sorted(c.items()):
    print(k, v)

print("\n-- 구분 x 사정결과 x 등록결과")
c = collections.Counter((g(r, '구분'), g(r, '사정결과'), g(r, '등록결과')) for r in data)
for k, v in sorted(c.items()):
    print(k, v)

print("\n-- 트랙 x 구분")
c = collections.Counter((g(r, '트랙'), g(r, '구분')) for r in data)
for k, v in sorted(c.items()):
    print(k, v)

print("\n-- 국적")
c = collections.Counter(g(r, '국적') for r in data)
for k, v in sorted(c.items(), key=lambda x: -x[1]):
    print(k, v)

# 수험번호 duplicates
nos = [g(r, '수험번호') for r in data]
dup = [k for k, v in collections.Counter(nos).items() if v > 1]
print("\n중복 수험번호:", dup)
print("빈 수험번호 행:", sum(1 for n in nos if not n))

# 등록완료자 중 비자불허 11명 대조 (학번 없으므로 영문명으로)
print("\n-- 등록결과 전체 분포")
for k, v in collections.Counter(g(r, '등록결과') for r in data).items():
    print(repr(k), v)
print("\n-- 사정결과 전체 분포")
for k, v in collections.Counter(g(r, '사정결과') for r in data).items():
    print(repr(k), v)
