import sys, collections
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import openpyxl

p = (r"C:\Users\user\Desktop\★국제협력처\0. 유학생 통계\2026-2학기 학위 과정 유학생 현황"
     r"\★2026-2학기 학부 및 대학원 신편입생 지원자 명단(입금일자)_20260827 반영.xlsx")
wb = openpyxl.load_workbook(p, data_only=True)
ws = wb['Sheet1 (2)']
rows = [["" if v is None else str(v).strip() for v in r]
        for r in ws.iter_rows(values_only=True)]
rows = [r for r in rows if any(r)]
hdr = rows[0]
idx = {}
for i, h in enumerate(hdr):
    if h:
        idx.setdefault(h, []).append(i)
data = rows[1:]
bigos = idx['비고']
print("hdr:", hdr)


def bigo(r):
    return " / ".join(r[i] for i in bigos if i < len(r) and r[i])


print("\n-- 불합격/취소/포기 표시 행")
for r in data:
    b = bigo(r)
    if any(k in b for k in ('불합격', '취소', '포기', '비자')):
        print(f"  {r[idx['과정'][0]]} {r[idx['구분'][0]]} {r[idx['수험번호'][0]]} "
              f"{r[idx['한글명'][0]]} ({r[idx['국가명'][0]]}) :: {b}")

print("\n-- 학부 신편입 국가별")
c = collections.Counter(r[idx['국가명'][0]] for r in data
                        if r[idx['과정'][0]] == '학부' and r[idx['구분'][0]] != '교환')
for k, v in c.most_common():
    print("   ", k, v)
print("   합계", sum(c.values()))

print("\n-- 학부 신편입 트랙별")
c = collections.Counter((r[idx['트랙'][0]], r[idx['구분'][0]]) for r in data
                        if r[idx['과정'][0]] == '학부' and r[idx['구분'][0]] != '교환')
for k, v in sorted(c.items()):
    print("   ", k, v)
