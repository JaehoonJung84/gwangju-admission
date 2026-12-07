import sys, os
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.stderr.reconfigure(encoding='utf-8', errors='replace')
import openpyxl

B = r"C:\Users\user\Desktop\★국제협력처\1. 학부\2026-2학기\입학결과 보고"
TARGETS = [
    (os.path.join(B, "(ASSIST) 경쟁률 및 등록률(9월) 모집인원_29_008_작성_20261028.xlsx"), 40),
    (os.path.join(B, "작업자료(전산원 자료 및 작업)_정보보완_20261028.xlsx"), 15),
]

for p, maxr in TARGETS:
    print("#### FILE:", p)
    wb = openpyxl.load_workbook(p, data_only=True)
    for ws in wb.worksheets:
        print(f"=== [{ws.title}] {ws.max_row}x{ws.max_column}")
        for r, row in enumerate(ws.iter_rows(max_row=min(ws.max_row, maxr), values_only=True), 1):
            cells = ["" if v is None else str(v).strip() for v in row]
            while cells and cells[-1] == "":
                cells.pop()
            if cells:
                print(r, " | ".join(cells))
