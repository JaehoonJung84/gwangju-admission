# -*- coding: utf-8 -*-
"""대학원 베트남어판 — 검수 메모(2026-12-07) 반영."""
import io
import unicodedata as ud

p = 'vi_gr.py'
s = io.open(p, encoding='utf-8').read()

REPS = [
 # 4번 — 선발기준 두 줄 (칸이 좁아 어디서 넘길지 적어 둔다)
 ("   '○ Chọn trong số người đạt vòng hồ sơ và có điểm phỏng vấn từ 70 trở lên, theo thứ tự điểm cao\\n'",
  "   '○ Ứng viên đạt yêu cầu ở vòng xét hồ sơ và đạt từ 70 điểm trở lên trong vòng phỏng vấn\\n'\n"
  "   '  sẽ được xét tuyển theo thứ tự điểm từ cao xuống thấp.\\n'"),
 ("   '○ Nếu bằng điểm thì ưu tiên theo điểm quy đổi của trường cũ, rồi đến người học đúng ngành',",
  "   '○ Trường hợp bằng điểm, ưu tiên ứng viên có điểm học tập quy đổi cao hơn và có\\n'\n"
  "   '  chuyên ngành phù hợp với ngành đăng ký.',"),
 # 6번 — 법령상 동등 학력 인정
 ("'○ Người được công nhận có học lực tương đương trở lên theo quy định pháp luật khác'",
  "'○ Người được pháp luật công nhận có trình độ học vấn tương đương hoặc cao hơn.'"),
 # 8번 — 세부 지원자격
 ("'※ Điều kiện chi tiết theo học quy và quy định liên quan của Sau đại học'",
  "'※ Điều kiện dự tuyển chi tiết được thực hiện theo quy chế đào tạo sau đại học và\\n'\n"
  "   '   các quy định liên quan của Trường'"),
 # 10번 — 졸업(예정)증명서
 ("   '○ (Thạc sĩ) Bằng (hoặc giấy chứng nhận dự kiến) tốt nghiệp đại học\\n'",
  "   '○ Thạc sĩ: Giấy chứng nhận tốt nghiệp (hoặc dự kiến tốt nghiệp) đại học.\\n'"),
 ("   '○ (Tiến sĩ) Bằng tốt nghiệp đại học và bằng (hoặc giấy chứng nhận dự kiến) thạc sĩ\\n'",
  "   '○ Tiến sĩ: Giấy chứng nhận tốt nghiệp đại học và giấy chứng nhận tốt nghiệp\\n'\n"
  "   '  (hoặc dự kiến tốt nghiệp) thạc sĩ.\\n'"),
 # 11번 — 발급 30일 이내
 ("   '○ Cấp trong vòng 30 ngày\\n'",
  "   '○ Chỉ chấp nhận giấy tờ được cấp trong vòng 30 ngày kể từ ngày cấp.\\n'"),
 # 13·21번 호텔관광경영
 ("'호텔관광경영': 'QT Khách sạn'", "'호텔관광경영': 'Quản trị Khách sạn và Du lịch'"),
 # 14·15번 컴퓨터공학
 ("'컴퓨터공학과': 'Kỹ thuật Máy tính', '컴퓨터': 'Máy tính'",
  "'컴퓨터공학과': 'Khoa học Máy tính', '컴퓨터': 'Khoa học Máy tính'"),
 # 16·17·22·23번 방재안전공학
 ("'방재안전공학과': 'KT Phòng chống thiên tai'",
  "'방재안전공학과': 'Kỹ thuật An toàn và\\nPhòng chống Thiên tai'"),
 ("T['방재안전공학'] = 'Phòng chống thiên tai'",
  "T['방재안전공학'] = 'Kỹ thuật An toàn và\\nPhòng chống Thiên tai'"),
 # 24번 — 보건상담정책대학원 제목
 ("'3. 보건상담정책대학원 석사과정': '3. Sau ĐH Y tế - Tư vấn - Chính sách (Thạc sĩ)'",
  "'3. 보건상담정책대학원 석사과정':\n"
  "     '3. Chương trình thạc sĩ - Cao học Chính sách và Tư vấn Y tế'"),
 # 26번 임상상담심리 / 27·28번 임상언어치료
 ("'임상상담심리학과': 'Tâm lý lâm sàng'",
  "'임상상담심리학과': 'Khoa Tâm lý học\\nTham vấn Lâm sàng'"),
 ("'임상언어치료학과': 'Trị liệu ngôn ngữ LS', '임상언어치료': 'Trị liệu ngôn ngữ'",
  "'임상언어치료학과': 'Trị liệu ngôn ngữ lâm sàng',\n"
  " '임상언어치료': 'Trị liệu ngôn ngữ lâm sàng'"),
 # 37·38번 — 기숙사 호실 배정·결과 안내
 ("   'Ưu tiên xếp theo nguyện vọng 1; nếu chưa được xếp thì xếp theo nguyện vọng 2 · 3 · 4 trong số phòng còn trống\\n'",
  "   'Ưu tiên sắp xếp phòng theo nguyện vọng 1. Nếu không còn phòng phù hợp, nhà trường sẽ\\n'\n"
  "   '  lần lượt xem xét các nguyện vọng 2, 3 và 4 tùy theo số phòng còn trống.\\n'"),
 ("   'Kết quả phòng và lịch chi tiết đăng trên trang web KTX và thông báo riêng cho người được chọn',",
  "   'Thông tin số phòng và lịch trình chi tiết sẽ được đăng tải trên trang web ký túc xá,\\n'\n"
  "   '  đồng thời gửi thông báo riêng cho từng sinh viên được nhận vào ở.',"),
]

for a, b in REPS:
    a, b = ud.normalize('NFC', a), ud.normalize('NFC', b)
    n = s.count(a)
    if n < 1:
        raise SystemExit('NOT FOUND: ' + a[:70])
    s = s.replace(a, b)
    print('%d x  %s' % (n, a[:58]))

io.open(p, 'w', encoding='utf-8').write(s)
print('written')
