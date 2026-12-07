import sys, os, collections
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import openpyxl

p = r"C:\Users\user\Desktop\★국제협력처\1. 학부\2026-2학기\입학결과 보고\raw data(정보전산원).xlsx"
wb = openpyxl.load_workbook(p, data_only=True)
for ws in wb.worksheets:
    rows = [list(r) for r in ws.iter_rows(values_only=True)]
    ne = [r for r in rows if any(("" if v is None else str(v).strip()) for v in r)]
    print(f"=== [{ws.title}] rows={len(ne)} cols={ws.max_column}")
    for i, r in enumerate(ne[:8], 1):
        cells = ["" if v is None else str(v).strip() for v in r]
        while cells and cells[-1] == "":
            cells.pop()
        print(" ", i, " | ".join(cells)[:300])
