import sys, os, collections
sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def rows_of(p):
    with open(p, 'rb') as f:
        sig = f.read(2)
    if sig == b'PK':
        import openpyxl
        wb = openpyxl.load_workbook(p, data_only=True)
        for ws in wb.worksheets:
            yield ws.title, [list(r) for r in ws.iter_rows(values_only=True)]
    else:
        import xlrd
        wb = xlrd.open_workbook(p)
        for ws in wb.sheets():
            yield ws.name, [ws.row_values(i) for i in range(ws.nrows)]


B = r"C:\Users\user\Desktop\★국제협력처\1. 학부\2026-2학기\합격자 발표(전산 입력)\전산입력\2차"
P = [
    os.path.join(B, "(신입편입대학원)2026-2학기 중국 유학생 지원자 현황(2차).xlsx"),
    os.path.join(B, "(편입)ipsi_suhum_2026-편입(2차)_정리본.xls"),
]
for p in P:
    print("####", os.path.basename(p))
    for title, rows in rows_of(p):
        ne = [r for r in rows if any(("" if v is None else str(v).strip()) for v in r)]
        print(f"=== [{title}] rows={len(ne)}")
        for i, r in enumerate(ne, 1):
            cells = ["" if v is None else str(v).strip() for v in r]
            while cells and cells[-1] == "":
                cells.pop()
            print(i, " | ".join(cells)[:240])
