import sys, collections, re
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import openpyxl, xlrd

# --- 1) 비자불허 11명
vp = (r"C:\Users\user\Desktop\★국제협력처\1. 학부\2026-2학기\입학취소"
      r"\2026-2학기 비자불허 입학취소 대상자 명단.xls")
wb = xlrd.open_workbook(vp)
ws = wb.sheet_by_index(0)
vh = [str(v).strip() for v in ws.row_values(0)]
vi = {h: i for i, h in enumerate(vh)}
deny = []
for r in range(1, ws.nrows):
    row = [str(v).strip() for v in ws.row_values(r)]
    if not row[vi['이름']]:
        continue
    deny.append({'학번': row[vi['학번']].split('.')[0], '이름': row[vi['이름']],
                 '영문': row[vi['영문이름']], '구분': row[vi['입학구분']],
                 '국적': row[vi['국적']], '학과': row[vi['학부(과)']],
                 '학적': row[vi['학적상태']]})
print("비자불허:", len(deny))

# --- 2) 지원자(=합격자) 명단
ap = (r"C:\Users\user\Desktop\★국제협력처\0. 유학생 통계\2026-2학기 학위 과정 유학생 현황"
      r"\★2026-2학기 학부 및 대학원 신편입생 지원자 명단(입금일자)_20260827 반영.xlsx")
awb = openpyxl.load_workbook(ap, data_only=True)
aws = awb['Sheet1 (2)']
rows = [["" if v is None else str(v).strip() for v in r]
        for r in aws.iter_rows(values_only=True)]
rows = [r for r in rows if any(r)]
hdr = rows[0]
I = {}
for i, h in enumerate(hdr):
    if h:
        I.setdefault(h, []).append(i)
ap_rows = rows[1:]


def c(r, k):
    i = I[k][0]
    return r[i] if i < len(r) else ''


def key(name):
    return frozenset(re.sub(r'[^A-Z ]', '', name.upper()).split())


und = [r for r in ap_rows if c(r, '과정') == '학부' and c(r, '구분') != '교환']
print("학부 신편입 지원자:", len(und))

byname = collections.defaultdict(list)
for r in und:
    byname[key(c(r, '영문명'))].append(r)

matched, unmatched = [], []
for d in deny:
    k = key(d['영문'])
    hit = byname.get(k)
    # 입학취소 명단과 지원자 명단의 영문 표기가 다른 2건(철자 오기)은 수동 대응
    ALIAS = {'SHAH AABAS ALI': 'SHAH ABBAS ALI',
             'RAKHMONOV ZAFARBEK UKTAM UGLI': 'RAKHMANOV ZAFARBEK UKTAM UGLI'}
    if not hit and d['영문'] in ALIAS:
        hit = byname.get(key(ALIAS[d['영문']]))
    if hit:
        matched.append((d, hit[0]))
    else:
        unmatched.append(d)
print("매칭:", len(matched), "미매칭:", len(unmatched))
print("중복 후보:", [(d['이름'], len(byname.get(key(d['영문']), []))) for d in deny])
for d in unmatched:
    print("  ?", d['이름'], d['영문'], d['국적'])

print("\n== 비자불허 11명 상세 (지원자 명단 대조)")
for d, r in matched:
    pay = I['실납부액\n(A+B-C)'][0]
    print(f"  {d['학번']} {d['이름']:<22} {d['국적']:<8} {c(r,'구분'):<4} "
          f"{c(r,'트랙'):<4} {c(r,'학부(과)')} / 납부 {c(r,'납부일자')[:10]} {r[pay]}")

# --- 3) 분모별 집계
den_nat = collections.Counter(d['국적'] for d in deny)
app_nat = collections.Counter(c(r, '국가명') for r in und)
print("\n== 국적별: 지원(=합격) / 비자불허 / 불허율")
norm = {'우즈베키스탄': '우즈베키스탄'}
for nat, n in app_nat.most_common():
    k = den_nat.get(nat, 0)
    print(f"  {nat:<10} {n:>4} {k:>3}  {k/n*100:5.1f}%")

print("\n== 트랙·구분별: 지원 / 불허")
app_tr = collections.Counter((c(r, '트랙'), c(r, '구분')) for r in und)
den_tr = collections.Counter()
for d, r in matched:
    den_tr[(c(r, '트랙'), c(r, '구분'))] += 1
for k in sorted(app_tr):
    print(f"  {k[0]:<4} {k[1]:<5} 지원 {app_tr[k]:>3}  불허 {den_tr.get(k,0):>2}")

# --- 4) 등록(납부) 기준 분모
paid = [r for r in und if c(r, '납부일자')]
print("\n학부 신편입 지원 162 중 납부일자 기재:", len(paid))
