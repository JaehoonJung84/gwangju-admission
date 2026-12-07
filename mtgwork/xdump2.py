import sys, os
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.stderr.reconfigure(encoding='utf-8', errors='replace')

B = r"C:\Users\user\Desktop\★국제협력처\1. 학부\2026-2학기"
TARGETS = [
    (os.path.join(B, r"입학결과 보고\★2026학년도 후기 외국인 유학생 학부 과정 신편입학 결과.xlsx"), 60),
    (os.path.join(B, r"2026학년도 2학기 학부 과정 신편입학 지원 현황(최종)_20260706.xlsx"), 60),
    (os.path.join(B, r"입학취소\2026-2학기 비자불허 입학취소 대상자 명단.xls"), 40),
]


def rows_of(p):
    """Yield (sheet_title, dims, list_of_rows) regardless of xls/xlsx."""
    with open(p, 'rb') as f:
        sig = f.read(8)
    if sig[:2] == b'PK':
        import openpyxl
        wb = openpyxl.load_workbook(p, data_only=True)
        for ws in wb.worksheets:
            yield ws.title, f"{ws.max_row}x{ws.max_column}", [
                list(r) for r in ws.iter_rows(values_only=True)]
    else:
        import xlrd
        wb = xlrd.open_workbook(p)
        for ws in wb.sheets():
            yield ws.name, f"{ws.nrows}x{ws.ncols}", [
                ws.row_values(i) for i in range(ws.nrows)]


def dump(p, maxr):
    print("#### FILE:", p)
    for title, dims, rows in rows_of(p):
        print(f"=== [{title}] {dims}")
        for r, row in enumerate(rows[:maxr], 1):
            cells = ["" if v is None else str(v).strip() for v in row]
            while cells and cells[-1] == "":
                cells.pop()
            if cells:
                print(r, " | ".join(cells))


for p, m in TARGETS:
    try:
        dump(p, m)
    except Exception as e:
        print("!! FAILED", p, type(e).__name__, e)
