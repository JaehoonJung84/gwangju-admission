import sys, os, glob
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


B = r"C:\Users\user\Desktop\★국제협력처\1. 학부\2026-2학기\합격자 발표(전산 입력)\전산입력"
files = []
for root, dirs, fs in os.walk(B):
    for f in fs:
        if f.lower().endswith(('.xls', '.xlsx')) and not f.startswith('~$'):
            files.append(os.path.join(root, f))
files.append(r"C:\Users\user\Desktop\★국제협력처\1. 학부\2026-2학기\2026-2학기 1차 원서 접수(중국-강향옥)_추가.xlsx")
files.append(r"C:\Users\user\Desktop\★국제협력처\1. 학부\2026-2학기\2026-2학기 1차 원서 접수(중국-강향옥).xlsx")

for p in sorted(set(files)):
    print("####", os.path.relpath(p, os.path.dirname(B)) if p.startswith(B) else os.path.basename(p))
    try:
        for title, rows in rows_of(p):
            nonempty = [r for r in rows if any(
                ("" if v is None else str(v).strip()) for v in r)]
            print(f"  === [{title}] rows={len(nonempty)}")
            for r in nonempty[:3]:
                cells = ["" if v is None else str(v).strip() for v in r]
                while cells and cells[-1] == "":
                    cells.pop()
                print("    ", " | ".join(cells)[:260])
    except Exception as e:
        print("  !! FAIL", type(e).__name__, e)
