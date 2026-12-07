# -*- coding: utf-8 -*-
"""어학연수 베트남어판 — 검수 메모(2026-12-07) 반영.

· 3번: 모집일정 표의 '학기'·'구분' 두 열 용어를 메모 그림(빨간 상자)대로 바꾼다.
  같은 열쇠를 쓰는 전형절차 흐름 상자는 칸이 좁아 OVER 로 짧게 따로 적는다.
· 글머리 점(•)은 디자인에 박힌 그림이라, 항목 하나는 반드시 한 줄로 적는다.

짝을 맞출 때 파이썬 따옴표는 되도록 끼우지 않는다 — 긴 글 '안쪽' 조각이 많아
따옴표로 감싸면 어긋난다. 대신 '꼭 한 번만 나오는지' 를 센다.
"""
import io
import unicodedata as ud

p = 'vi_kl.py'
s = io.open(p, encoding='utf-8').read()
N = '\\n'          # vi_kl.py 안에 글자 그대로 적혀 있는 줄나눔

REPS = [
 # ── 1번 표지
 ("'Năm học 2027 - ĐH Gwangju'", "'Năm học 2027 - Đại học Gwangju'"),
 ("'Tuyển sinh tiếng Hàn',", "'Tuyển sinh hệ học tiếng',"),
 # ── 3번 모집일정 표 용어 (빨간 상자 안 두 열)
 ("'Học kỳ Xuân'", "'Học kỳ xuân'"),
 ("'Học kỳ Hạ'", "'Học kỳ hè'"),
 ("'Học kỳ Thu'", "'Học kỳ thu'"),
 ("'Học kỳ Đông'", "'Học kỳ đông'"),
 ("'합격자 발표': 'Công bố kết quả',", "'합격자 발표': 'Thông báo kết quả trúng tuyển',"),
 ("'표준입학허가서 발급': 'Cấp Giấy phép nhập học',",
  "'표준입학허가서 발급': 'Cấp Giấy báo nhập học tiêu chuẩn',"),
 # ── 4번 원서 교부
 ("'입학원서 교부': 'Nhận mẫu" + N + "hồ sơ',",
  "'입학원서 교부': 'Cấp đơn đăng ký" + N + "nhập học',"),
 # ── 7번 중국 학력인증보고서
 ("Bản gốc có Apostille hoặc chứng nhận lãnh sự; Trung Quốc: báo cáo xác minh học lực",
  "Bản gốc có Apostille hoặc chứng nhận lãnh sự; riêng Trung Quốc nộp báo cáo xác minh trình độ học vấn"),
 # ── 8번 제출서류 미반환
 ("※ Hồ sơ đã nộp không hoàn trả, bất kể kết quả trúng tuyển",
  "※ Hồ sơ đã nộp sẽ không được hoàn trả, bất kể thí sinh có trúng tuyển hay không"),
 # ── 12번 환불 수수료 (한 항목 한 줄로 들어가게 줄인다)
 ("phí chuyển khoản ngân hàng (kể cả chuyển khoản quốc tế) do người xin hoàn tiền tự chịu",
  "phí chuyển khoản ngân hàng (kể cả quốc tế) do người xin hoàn tiền tự chịu"),
 # ── 14번 본국 공관 신청
 ("○ Chuẩn bị đủ hồ sơ rồi nộp trực tiếp tại cơ quan đại diện Hàn Quốc",
  "○ Chuẩn bị đầy đủ hồ sơ và nộp trực tiếp tại cơ quan đại diện ngoại giao Hàn Quốc ở nước sở tại"),
 # ── 16번 한국적응 프로그램
 ("Cơ hội tham gia hoạt động kèm cặp cùng sinh viên Hàn Quốc (Language Exchange, hoạt động ngoại khóa, "
  "đời sống văn hóa, hòa nhập cuộc sống du học)",
  "Cơ hội kèm cặp cùng sinh viên Hàn Quốc (Language Exchange, ngoại khóa, đời sống văn hóa, hòa nhập du học)"),
 # ── 17번 생활지원
 ("Hỗ trợ ổn định cuộc sống sau khi nhập cảnh (vào ký túc xá, đăng ký người nước ngoài, "
  "mở tài khoản ngân hàng, tham quan trường, làm thẻ thư viện...)",
  "Hỗ trợ ổn định cuộc sống sau nhập cảnh (vào ký túc xá, đăng ký người nước ngoài, mở tài khoản, "
  "làm thẻ thư viện...)"),
 # ── 19번 기숙사 안내
 ("Trừ trường hợp có gia đình hoặc họ hàng tại Hàn Quốc, phải đăng ký ở theo đơn vị 6 tháng; "
  "mức phí mỗi 6 tháng có thể thay đổi",
  "Trừ người có gia đình hoặc họ hàng tại Hàn Quốc, phải đăng ký theo đơn vị 6 tháng; "
  "mức phí có thể thay đổi"),
 ("Người ở phải tuân thủ nội quy ký túc xá (đăng trên trang web ký túc xá); vi phạm sẽ bị trừ điểm "
  "và có thể bị buộc rời ký túc xá",
  "Người ở phải tuân thủ nội quy ký túc xá (đăng trên trang web); vi phạm sẽ bị trừ điểm "
  "và có thể bị buộc rời"),
 # ── 20번 입사절차
 ("Đăng ký ở: trang web ký túc xá → Đăng ký ở (đăng nhập bằng ngày sinh) → Điền đơn "
  "(kèm giấy xác nhận xét nghiệm lao)",
  "Đăng ký ở: trang web ký túc xá → Đăng ký ở (đăng nhập bằng ngày sinh) → Điền đơn "
  "kèm giấy xét nghiệm lao"),
 ("Nộp phí ký túc xá: in phiếu thu từ trang web (không gửi bưu điện) rồi nộp qua Ngân hàng Gwangju "
  "hoặc tài khoản ảo",
  "Nộp phí ký túc xá: in phiếu thu từ trang web (không gửi bưu điện), nộp qua Ngân hàng Gwangju "
  "/ tài khoản ảo"),
 # ── 21·22번 호실 배정·결과 안내
 ("Ưu tiên xếp theo nguyện vọng 1; nếu chưa được xếp thì xếp theo nguyện vọng 2 · 3 · 4 "
  "trong số phòng còn trống",
  "Ưu tiên xếp phòng theo nguyện vọng 1; nếu hết phòng sẽ xét tiếp nguyện vọng 2, 3, 4 "
  "theo số phòng còn trống"),
 ("Kết quả phòng và lịch chi tiết đăng trên trang web ký túc xá và thông báo riêng cho người được chọn",
  "Kết quả phòng và lịch chi tiết đăng trên trang web ký túc xá, đồng thời thông báo riêng "
  "cho người được nhận"),
 # ── 24번 생활안내
 ("Nội quy: nghiêm cấm hút thuốc (kể cả thuốc lá điện tử) trong tòa nhà, giữ yên lặng sau 22 giờ, "
  "đóng cửa hoàn toàn từ 01:00~05:00",
  "Nội quy: cấm hút thuốc (cả thuốc lá điện tử) trong tòa nhà, giữ yên lặng sau 22 giờ, "
  "đóng cửa 01:00~05:00"),
 ("Rời ký túc xá giữa chừng: điền đơn trên hệ thống cổng thông tin trước 3 ngày và được quản lý "
  "ký túc xá xác nhận",
  "Rời ký túc xá giữa chừng: điền đơn trên cổng thông tin trường trước 3 ngày, được quản lý "
  "ký túc xá xác nhận"),
 ("Hoàn tiền: phí quản lý quyết toán theo quy định ký túc xá; tiền ăn hoàn theo số ngày còn lại "
  "trừ đi 5 ngày",
  "Hoàn tiền: phí quản lý quyết toán theo quy định ký túc xá; tiền ăn hoàn theo số ngày còn lại "
  "trừ 5 ngày"),
 # ── 26·27·28·29·30·31번 유의사항
 ("④ Nếu chỉ với hồ sơ đã nộp mà khó xác minh sự thật, Nhà trường có thể yêu cầu bổ sung; "
  "nếu thiếu giấy tờ cần thiết, có thể bị loại khỏi diện xét tuyển",
  "④ Nếu không thể xác minh thông tin chỉ dựa trên hồ sơ đã nộp, Nhà trường có thể yêu cầu bổ sung "
  "giấy tờ; trường hợp hồ sơ không đủ để xác minh, thí sinh có thể bị loại khỏi đợt xét tuyển"),
 ("thiệt hại do mất liên lạc do người dự tuyển tự chịu",
  "thí sinh tự chịu mọi bất lợi phát sinh do không liên lạc được"),
 ("⑥ Nếu phát hiện trúng tuyển (nhập học) bằng cách gian lận như làm giả giấy tờ · phỏng vấn hộ, "
  "sẽ hủy kết quả trúng tuyển · nhập học",
  "⑥ Nếu phát hiện thí sinh trúng tuyển (nhập học) bằng các phương thức gian lận như làm giả hồ sơ, "
  "nhờ người khác phỏng vấn thay, Nhà trường sẽ hủy kết quả trúng tuyển và hủy nhập học"),
 ("⑧ Hồ sơ đã nộp không hoàn trả bất kể kết quả, vì vậy hãy chuẩn bị riêng giấy tờ cần cho việc xin visa",
  "⑧ Hồ sơ đã nộp sẽ không được hoàn trả, bất kể thí sinh có trúng tuyển hay không; "
  "giấy tờ cần cho việc xin visa phải chuẩn bị riêng"),
 ("⑩ Sau khi có giấy phép nhập học, nếu điều kiện dự tuyển có sai phạm hoặc không được nhập cảnh "
  "do bị từ chối cấp visa, sẽ hủy nhập học",
  "⑩ Ngay cả sau khi được cấp giấy phép nhập học, nếu thí sinh không đáp ứng đủ điều kiện nhập học "
  "hoặc bị từ chối cấp visa, không được phép nhập cảnh, Nhà trường sẽ hủy kết quả nhập học"),
 ("⑪ Hủy kết quả trúng tuyển nếu không nộp học phí trong thời hạn",
  "⑪ Nếu không nộp học phí trong thời hạn quy định, kết quả trúng tuyển sẽ bị hủy"),
 ("⑫ Người nộp giấy chứng nhận dự kiến tốt nghiệp phải nộp bằng tốt nghiệp trước khi nhập học",
  "⑫ Thí sinh nộp giấy chứng nhận dự kiến tốt nghiệp phải nộp giấy chứng nhận tốt nghiệp chính thức "
  "trước khi nhập học"),
 ("⑰ Những điều không nêu trong thông báo này theo quy định học vụ của Nhà trường; "
  "các vấn đề khác do Phòng Hợp tác Quốc tế quyết định",
  "⑰ Những nội dung không được quy định trong thông báo tuyển sinh này sẽ được áp dụng theo quy định "
  "liên quan đến công tác đào tạo của Nhà trường; các vấn đề khác do Phòng Hợp tác Quốc tế quyết định"),
]

for a, b in REPS:
    a, b = ud.normalize('NFC', a), ud.normalize('NFC', b)
    n = s.count(a)
    if n != 1:
        raise SystemExit('%d x  %s' % (n, a[:80]))
    s = s.replace(a, b)
    print('ok  %s' % a[:58])

TAIL = """
# 9번 — 이 칸만 글월이 로마자뿐이라 대역이 없어 원본 디자인 글꼴 그대로 남았다.
# 같은 열의 다른 칸은 Noto 로 다시 찍혀 글꼴·크기가 따로 놀았다. 그대로 다시 찍는다.
T['Family Census'] = 'Family Census'

# 3번 — 모집일정 표 용어를 길게 바꾸면 전형절차 흐름 상자(3쪽)가 넘친다.
# 상자는 폭이 67~90pt 뿐이라 여기서만 짧게 적는다.
OVER = {
 ('kl', 3, 62): 'Thông báo\\nkết quả',
 ('kl', 3, 63): 'Đóng học phí',
 ('kl', 3, 64): 'Cấp Giấy báo\\nnhập học',
}
"""
s = s.rstrip() + '\n' + TAIL
io.open(p, 'w', encoding='utf-8').write(s)
print('written')
