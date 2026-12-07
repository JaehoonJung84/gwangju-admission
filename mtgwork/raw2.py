import sys, collections
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import openpyxl

p = r"C:\Users\user\Desktop\★국제협력처\1. 학부\2026-2학기\입학결과 보고\raw data(정보전산원).xlsx"
wb = openpyxl.load_workbook(p, data_only=True)
store = {}
for name in ('신입', '편입'):
    ws = wb[name]
    rows = [["" if v is None else str(v).strip() for v in r]
            for r in ws.iter_rows(values_only=True)]
    rows = [r for r in rows if any(r)]
    hdr = rows[0]
    idx = {h: i for i, h in enumerate(hdr) if h}
    data = rows[1:]
    store[name] = (idx, data)
    print(f"=== [{name}] 데이터행={len(data)}")
    for key in ('합격유무', '납부여부', '취소여부', '전형', '접수시기'):
        if key in idx:
            c = collections.Counter(r[idx[key]] if idx[key] < len(r) else '' for r in data)
            print("  ", key, dict(c))
    nos = [r[idx['수험번호']] for r in data]
    print("   수험번호 prefix:", dict(collections.Counter(n[:3] for n in nos)))
    dup = [k for k, v in collections.Counter(nos).items() if v > 1]
    print("   중복:", dup)

# Sheet4 = ?
ws = wb['Sheet4']
s4 = [str(r[0]).strip() for r in ws.iter_rows(values_only=True) if r[0] is not None]
print("Sheet4 count:", len(s4), "unique:", len(set(s4)))
allnos = set()
for name in ('신입', '편입'):
    idx, data = store[name]
    allnos |= {r[idx['수험번호']] for r in data}
print("raw 신입+편입 unique 수험번호:", len(allnos))
print("Sheet4 - raw:", sorted(set(s4) - allnos)[:20])
print("raw - Sheet4:", sorted(allnos - set(s4))[:20])
