import sys, openpyxl
p = sys.argv[1]
maxr = int(sys.argv[2]) if len(sys.argv) > 2 else 400
wb = openpyxl.load_workbook(p, data_only=True)
for ws in wb.worksheets:
    print(f"=== [{ws.title}] dims={ws.dimensions} max_row={ws.max_row} max_col={ws.max_column}")
    for r, row in enumerate(ws.iter_rows(max_row=min(ws.max_row, maxr), values_only=True), 1):
        cells = ["" if v is None else str(v).strip() for v in row]
        while cells and cells[-1] == "":
            cells.pop()
        if cells:
            print(r, " | ".join(cells))
