# -*- coding: utf-8 -*-
"""대학원 베트남어판 — 글머리 점 줄맞춤·글자크기 고르기 (2026-12-07).

글머리 점(•)은 디자인에 박힌 그림이다. 한 덩이의 '적어 둔 줄 수' 가 원본과 같아야
점과 글줄이 맞는다. 그래서 항목 하나는 반드시 한 줄로 적고, 칸 폭에 들어가도록
문장을 줄인다(6.5pt 에 들어가는 길이를 기준으로 잡았다).
"""
import io
import unicodedata as ud

p = 'vi_gr.py'
s = io.open(p, encoding='utf-8').read()

REPS = [
 # 2쪽 전형방법 '평가내용' 열 — 한 줄짜리 칸이라 줄일 수밖에 없다
 ("'○ Đánh giá tổng hợp năng lực học chuyên ngành, năng lực ngôn ngữ, kế hoạch nghiên cứu, "
  "ý chí học tập, điều kiện du học'",
  "'○ Đánh giá tổng hợp chuyên môn, ngôn ngữ, kế hoạch nghiên cứu, ý chí học tập, điều kiện du học'"),
 # 2쪽 선발기준 — 줄나눔을 적어 두면 4줄이 되어 4.5pt 까지 떨어진다. 그냥 흘린다.
 ("   '○ Ứng viên đạt yêu cầu ở vòng xét hồ sơ và đạt từ 70 điểm trở lên trong vòng phỏng vấn\\n'\n"
  "   '  sẽ được xét tuyển theo thứ tự điểm từ cao xuống thấp.\\n'",
  "   '○ Ứng viên đạt yêu cầu ở vòng xét hồ sơ và đạt từ 70 điểm trở lên trong vòng phỏng vấn "
  "sẽ được xét tuyển theo thứ tự điểm từ cao xuống thấp.\\n'"),
 ("   '○ Trường hợp bằng điểm, ưu tiên ứng viên có điểm học tập quy đổi cao hơn và có\\n'\n"
  "   '  chuyên ngành phù hợp với ngành đăng ký.',",
  "   '○ Trường hợp bằng điểm, ưu tiên ứng viên có điểm học tập quy đổi cao hơn và có "
  "chuyên ngành phù hợp với ngành đăng ký.',"),
 # 7쪽 입사절차 — 항목마다 한 줄
 ("'Đăng ký ở: trang web KTX → Đăng ký cho SV mới · chuyển tiếp (đăng nhập bằng ngày sinh) "
  "→ Điền đơn (kèm giấy xác nhận xét nghiệm lao)'",
  "'Đăng ký ở: trang web KTX → SV mới · chuyển tiếp (đăng nhập bằng ngày sinh) "
  "→ điền đơn kèm giấy xét nghiệm lao'"),
 ("   'Ưu tiên sắp xếp phòng theo nguyện vọng 1. Nếu không còn phòng phù hợp, nhà trường sẽ\\n'\n"
  "   '  lần lượt xem xét các nguyện vọng 2, 3 và 4 tùy theo số phòng còn trống.\\n'",
  "   'Ưu tiên xếp phòng theo nguyện vọng 1; nếu hết phòng sẽ xét tiếp nguyện vọng 2, 3, 4 "
  "theo số phòng còn trống\\n'"),
 ("   'Nộp phí KTX: in phiếu thu từ trang web (không gửi bưu điện) rồi nộp qua Ngân hàng Gwangju "
  "hoặc tài khoản ảo\\n'",
  "   'Nộp phí KTX: in phiếu thu từ trang web (không gửi bưu điện), nộp qua Ngân hàng Gwangju "
  "hoặc tài khoản ảo\\n'"),
 ("   'Thông tin số phòng và lịch trình chi tiết sẽ được đăng tải trên trang web ký túc xá,\\n'\n"
  "   '  đồng thời gửi thông báo riêng cho từng sinh viên được nhận vào ở.',",
  "   'Số phòng và lịch chi tiết đăng trên trang web KTX, đồng thời thông báo riêng "
  "cho từng người được nhận',"),
 # 7쪽 생활안내 — 셋째 줄만 넘쳤다
 ("   'Nội quy: nghiêm cấm hút thuốc (kể cả thuốc lá điện tử) trong tòa nhà, giữ yên lặng sau "
  "22 giờ, đóng cửa hoàn toàn từ 01:00~05:00\\n'",
  "   'Nội quy: cấm hút thuốc (cả thuốc lá điện tử) trong tòa nhà, giữ yên lặng sau 22 giờ, "
  "đóng cửa 01:00~05:00\\n'"),
 ("   'Rời KTX giữa chừng: điền đơn trên hệ thống cổng thông tin trước 3 ngày và được quản lý "
  "KTX xác nhận\\n'",
  "   'Rời KTX giữa chừng: điền đơn trên cổng thông tin trường trước 3 ngày, được quản lý "
  "KTX xác nhận\\n'"),
 ("   'Hoàn tiền: phí quản lý quyết toán theo quy định KTX; tiền ăn hoàn theo số ngày còn lại "
  "trừ đi 5 ngày',",
  "   'Hoàn tiền: phí quản lý quyết toán theo quy định KTX; tiền ăn hoàn theo số ngày còn lại "
  "trừ 5 ngày',"),
]

for a, b in REPS:
    a, b = ud.normalize('NFC', a), ud.normalize('NFC', b)
    if s.count(a) != 1:
        raise SystemExit('%d x NOT UNIQUE/FOUND: %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
    print('ok  %s' % a[:62])

io.open(p, 'w', encoding='utf-8').write(s)
print('written')
