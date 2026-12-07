import sys, os, collections
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import openpyxl

FILES = [
 r"C:\Users\user\Desktop\★국제협력처\0. 유학생 통계\2026-2학기 학위 과정 유학생 현황\★2026-2학기 학부 및 대학원 신편입생 지원자 명단(입금일자)_20260827 반영.xlsx",
 r"C:\Users\user\Desktop\★국제협력처\1. 학부\2026-2학기\합격자 발표(전산 입력)\★2026학년도 2학기 학부 및 대학원 과정 신편입학 합격자 명단(종합).xlsx",
]
for p in FILES:
    print("#### ", os.path.basename(p))
    if not os.path.exists(p):
        print("   (없음)"); continue
    wb = openpyxl.load_workbook(p, data_only=True)
    for ws in wb.worksheets:
        print(f"=== [{ws.title}] {ws.max_row}x{ws.max_column}")
        for r, row in enumerate(ws.iter_rows(max_row=min(ws.max_row, 6), values_only=True), 1):
            cells = ["" if v is None else str(v).strip() for v in row]
            while cells and cells[-1] == "":
                cells.pop()
            if cells:
                print("  ", r, " | ".join(cells)[:300])
