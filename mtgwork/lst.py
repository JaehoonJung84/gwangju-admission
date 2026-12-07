import sys, collections
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import openpyxl

p = (r"C:\Users\user\Desktop\★국제협력처\0. 유학생 통계\2026-2학기 학위 과정 유학생 현황"
     r"\★2026-2학기 학부 및 대학원 신편입생 지원자 명단(입금일자)_20260827 반영.xlsx")
wb = openpyxl.load_workbook(p, data_only=True)
for sheet in ('Sheet1 (2)', '중복 제외', '중복 제외 (2)', '20260827 최종'):
    ws = wb[sheet]
    rows = [["" if v is None else str(v).strip() for v in r]
            for r in ws.iter_rows(values_only=True)]
    rows = [r for r in rows if any(r)]
    hdr = rows[0]
    idx = {h: i for i, h in enumerate(hdr) if h}
    data = rows[1:]
    print(f"=== [{sheet}] 데이터={len(data)}")
    c = collections.Counter((r[idx['과정']], r[idx['구분']]) for r in data)
    for k, v in sorted(c.items()):
        print("   ", k, v)
    # 비고 columns
    bigo_cols = [i for i, h in enumerate(hdr) if h == '비고']
    marks = collections.Counter()
    for r in data:
        for i in bigo_cols:
            if i < len(r) and r[i]:
                marks[r[i]] += 1
    for k, v in marks.most_common(12):
        print("    비고:", k[:60], v)
    # 납부일자 여부
    if '납부일자' in idx:
        paid = sum(1 for r in data if idx['납부일자'] < len(r) and r[idx['납부일자']])
        print("    납부일자 기재:", paid)
