# -*- coding: utf-8 -*-
"""학부 베트남어판 — 검수 메모 5차(35쪽 항공서비스 서식, 32쪽 과목 줄나눔)."""
import io
import unicodedata as ud

N = '\\n'
REPS = {
 'vi_ug2.py': [
  # ── 65번 항공 머리말 — 세 줄로 흐르면 아래 '학과장' 줄을 덮는다. 두 줄로 줄인다.
  ("'“Đào tạo chuyên gia dịch vụ hàng không toàn cầu" + N + "có năng lực thực hành”'",
   "'“Đào tạo chuyên gia dịch vụ HK" + N + "toàn cầu có năng lực thực hành”'"),
  # ── 67번 항공 교과목 — 굵은 줄과 이어지는 줄에 고르게 나눠 담는다.
  #    (한 줄에 다 안 들어가 굵은 글씨와 보통 글씨가 한 줄에 뒤섞여 보였다)
  ("'Năm 1: Xây dựng hình ảnh tiếp viên, Tiếng Anh hàng không 1·2, Nhập vai dịch vụ, "
   "Nhập môn hàng không - du lịch,'",
   "'Năm 1: Xây dựng hình ảnh tiếp viên, Tiếng Anh HK 1·2, Nhập vai dịch vụ, "
   "Nhập môn HK - du lịch,'"),
  ("'Lý thuyết dịch vụ khoang hành khách, Địa lý du lịch hàng không, Thực hành dịch vụ khoang'",
   "'Lý thuyết dịch vụ khoang hành khách, Địa lý du lịch HK, Thực hành dịch vụ khoang'"),
  ("'Năm 2: Đồ ăn - thức uống hàng không, Tiếng Trung hàng không, Thực hành F&B, "
   "Tiếng Nhật hàng không,'",
   "'Năm 2: Đồ ăn - thức uống HK, Tiếng Trung HK, Thực hành F&B, Tiếng Nhật HK,'"),
  ("'Năm 3: Cấu tạo tàu bay, Thực hành dịch vụ sân bay, An toàn hàng không, Xuất vé, "
   "Sức khỏe hàng không,'",
   "'Năm 3: Cấu tạo tàu bay, Thực hành dịch vụ sân bay, An toàn HK, Xuất vé, Sức khỏe HK,'"),
  ("'Tiếng Anh HK 5·6, Bơi an toàn hàng không, Thực hành phỏng vấn 1·2, Phát thanh trên khoang'",
   "'Tiếng Anh HK 5·6, Bơi an toàn HK, Thực hành phỏng vấn 1·2, Phát thanh trên khoang'"),
  ("'Năm 4: Doanh nghiệp dịch vụ hàng không, Thực hành phỏng vấn, Đồ án tốt nghiệp, "
   "Seminar nghề nghiệp,'",
   "'Năm 4: Doanh nghiệp dịch vụ HK, Thực hành phỏng vấn, Đồ án tốt nghiệp, Seminar nghề nghiệp,'"),
  ("'Tiếng Anh phỏng vấn HK 1·2, Thực tập hiện trường, Viết hồ sơ xin việc hàng không'",
   "'Tiếng Anh phỏng vấn HK 1·2, Thực tập hiện trường, Viết hồ sơ xin việc HK'"),
  # ── 32쪽 주요과목 — 적어 둔 줄나눔 때문에 'CAD,' 'Metaverse,' 만 남는 토막 줄이 생긴다.
  #    좁은 칸이니 줄나눔을 빼고 그대로 흘린다.
  ("'Lý thuyết thiết kế, Thiết kế kỹ thuật thời trang, Rhino CAD," + N
   + "Thiết kế phụ kiện, Phát triển sản phẩm hội tụ IT, Metaverse," + N
   + "Trình diễn thời trang 3D, Marketing thời trang, Nghiệp vụ khởi nghiệp kim hoàn'",
   "'Lý thuyết thiết kế, Thiết kế kỹ thuật thời trang, Rhino CAD, Thiết kế phụ kiện, "
   "Phát triển sản phẩm hội tụ IT, Metaverse, Trình diễn thời trang 3D, Marketing thời trang, "
   "Nghiệp vụ khởi nghiệp kim hoàn'"),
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
