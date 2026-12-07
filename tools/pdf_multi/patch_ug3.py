# -*- coding: utf-8 -*-
"""학부 베트남어판 — 검수 메모 3차(학과 쪽 글월)."""
import io
import unicodedata as ud

N = '\\n'
REPS = {
 'vi_ug2.py': [
  # ── 44번 반려동물 머리말 — 오른쪽 그림을 물지 않게 줄마다 짧게
  ("'“Qua lý thuyết và thực hành toàn diện về làm đẹp·huấn luyện" + N
   + "hành vi·chăm sóc sức khỏe·phúc lợi động vật, đào tạo nhân lực" + N
   + "thực hành dẫn dắt ngành thú cưng toàn cầu”'",
   "'“Đào tạo nhân lực thực hành dẫn dắt" + N
   + "ngành thú cưng toàn cầu qua lý thuyết và thực hành" + N
   + "toàn diện về làm đẹp, huấn luyện hành vi," + N
   + "chăm sóc sức khỏe và phúc lợi động vật”'"),
  # ── 63번 뷰티미용 주요과목
  ("Chăm sóc da y học, Thực hành mỹ phẩm cơ bản và trang điểm",
   "Chăm sóc da y khoa, Thực hành sản xuất mỹ phẩm cơ bản, Thực hành sản xuất mỹ phẩm trang điểm"),
  # ── 64번 뷰티미용 자격증
  ("'Thợ làm đẹp (tổng hợp, da, trang điểm, nail)," + N + "Thợ cắt tóc,",
   "'Chuyên viên Làm đẹp (Tổng hợp, Da, Trang điểm, Nail)," + N + "Chuyên viên Cắt tóc,"),
  # ── 58번 시각영상 국내 자격증 설명
  ("- Chứng chỉ dân lập liên thông quốc tế (có thi viết tiếng Hàn): Vận hành đồ họa máy tính, Thiết kế web...",
   "- Chứng chỉ kỹ thuật quốc gia liên thông quốc tế (có phần thi viết tiếng Hàn): "
   "Kỹ thuật viên Vận hành Đồ họa Máy tính, Kỹ thuật viên Thiết kế Web..."),
 ],
 'vi_ug.py': [
  # ── 59번 패션주얼리 학과 이름(학과 쪽 큰 제목은 줄여 쓴 것을 풀어 쓴다)
  ("'패션주얼리디자인학부': 'TK Thời trang - Trang sức',",
   "'패션주얼리디자인학부': 'Thiết kế Thời trang - Trang sức',"),
 ],
}

for path, reps in REPS.items():
    s = io.open(path, encoding='utf-8').read()
    for a, b in reps:
        a, b = ud.normalize('NFC', a), ud.normalize('NFC', b)
        n = s.count(a)
        if n != 1:
            raise SystemExit('%s: %d x  %s' % (path, n, a[:90]))
        s = s.replace(a, b)
        print('%-12s ok  %s' % (path, a[:52]))
    io.open(path, 'w', encoding='utf-8').write(s)
print('written')
