# -*- coding: utf-8 -*-
"""학부 베트남어판 — 검수 메모 4차."""
import io
import unicodedata as ud

REPS = {
 'vi_ug.py': [
  # ── 43번 학과 이름
  ("'반려동물보건산업학과': 'Công nghiệp Thú cưng',",
   "'반려동물보건산업학과': 'Công nghiệp Y tế Thú cưng',"),
 ],
 'vi_ug2.py': [
  # ── 48번 반려동물 수상 이력 둘째·셋째 줄
  ("- Giải Tân binh nghệ thuật, bảng đại học Level B, cuộc thi lần 6",
   "- Đạt Giải Nghệ thuật Tân binh, bảng đại học Level B, Cuộc thi Tạo mẫu & Văn hóa Nghệ thuật "
   "Thú cưng Hàn Quốc lần thứ 6"),
  ("- Giải Khuyến khích hạng mục Wig K-OPEN Pet Grooming, Pet Art Festival Cúp LIKEI lần 10",
   "- Đạt Giải Khuyến khích hạng mục Wig K-OPEN Pet Grooming tại Lễ hội Nghệ thuật Thú cưng "
   "Cúp Lee K lần thứ 10"),
  # ── 61번 주얼리 창업
  ("Marketing thời trang, Khởi nghiệp kim hoàn",
   "Marketing thời trang, Nghiệp vụ khởi nghiệp kim hoàn"),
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
