# -*- coding: utf-8 -*-
"""학부 베트남어판 — 검수 메모(2026-12-07) 반영.

검수본은 12-03 원본 교체 이전 파일이라 26쪽(식품영양) 같은 곳은 이미 고쳐져 있다.
현재 빌드와 대조해 아직 남은 것만 손본다.
"""
import io
import unicodedata as ud

REPS = {
 'vi_ug.py': [
  # ── 1·2·3번 차례 머리글
  ("'HELLO 광주대학교': 'HELLO Đại học Gwangju',",
   "'HELLO 광주대학교': 'Chào mừng đến với Đại học Gwangju',"),
  ("'CHALLENGE 광주대학교': 'CHALLENGE Đại học Gwangju',",
   "'CHALLENGE 광주대학교': 'Bứt phá cùng Đại học Gwangju',"),
  ("'HAPPY 광주대학교': 'HAPPY Đại học Gwangju',",
   "'HAPPY 광주대학교': 'Hạnh phúc tại Đại học Gwangju',"),
  # ── 4번 차례 '캠퍼스 안내'
  ("'ⅩⅠ. 캠퍼스 안내': 'ⅩⅠ. Bản đồ trường',",
   "'ⅩⅠ. 캠퍼스 안내': 'ⅩⅠ. Giới thiệu khuôn viên trường',"),
  # ── 6번 연혁
  ("'“Khai giảng Cao đẳng Kinh Thương Gwangju”'",
   "'“Khai giảng Cao đẳng Kinh tế - Thương mại Gwangju”'"),
  # ── 7번 7쪽 큰 글
  ("'꿈 미래를,': 'Ước mơ và tương lai,',", "'꿈 미래를,': 'Ước mơ & Tương lai -',"),
  ("'너의 멋진 모습을!': 'và hình ảnh rạng rỡ của bạn!',",
   "'너의 멋진 모습을!': 'Hình ảnh rạng rỡ của bạn!',"),
  ("'Ánh sáng của bạn ôm trọn tương lai - Tinh thần khởi nghiệp, Đại học Gwangju'",
   "'Ánh sáng của bạn ôm trọn tương lai, Đại học Gwangju với tinh thần Doanh Nhân'"),
  # ── 8번 8쪽 큰 제목 (HELLO·CHALLENGE·HAPPY 는 쪽마다 따로 찍혀 있다)
  ("'단과대학 및 학과소개': 'Các khoa và ngành đào tạo',",
   "'HELLO': 'Chào mừng đến với',\n 'CHALLENGE': 'Bứt phá cùng',\n 'HAPPY': 'Hạnh phúc tại',\n"
   " '단과대학 및 학과소개': 'Giới thiệu các trường trực thuộc và ngành đào tạo',"),
  # ── 9번 대학일자리 플러스사업
  ("'대학일자리 플러스사업': 'Dự án Việc làm Đại học PLUS',",
   "'대학일자리 플러스사업': 'Dự án Plus Việc làm Đại học',"),
  # ── 10번 지역혁신중심대학
  ("'지역혁신중심대학 지원사업': 'Dự án đại học trung tâm đổi mới vùng',",
   "'지역혁신중심대학 지원사업': 'Dự án Hỗ trợ Đại học Trọng điểm Đổi mới Địa phương (RISE)',"),
  # ── 11번 국가지원으로 성장하는 대학
  ("'국가지원으로': 'Đại học phát triển',", "'국가지원으로': 'Ngôi trường phát triển',"),
  ("'성장하는 대학!': 'nhờ hỗ trợ nhà nước!',",
   "'성장하는 대학!': 'cùng sự hỗ trợ từ nhà nước!',"),
  # ── 13번 제주도 문화탐방
  ("'2025 Du khảo văn hóa đảo Jeju dành cho du học sinh'",
   "'2025 Trải nghiệm văn hóa tại đảo Jeju dành cho Du học sinh'"),
  # ── 15번 표준입학허가서 발급 조건
  ("'등록금 납부 및 제출서류 확인 후 발급': 'Cấp sau khi nộp học phí và xác minh hồ sơ',",
   "'등록금 납부 및 제출서류 확인 후 발급': 'Cấp sau khi nộp học phí và kiểm tra hồ sơ đã nộp',"),
  # ── 16번 아포스티유 원본 제출 시한
  ("※ Bản gốc có Apostille · chứng nhận lãnh sự có thể nộp đến hết thời hạn nhập học sau khi trúng tuyển",
   "※ Bản gốc có xác nhận Apostille hoặc hợp pháp hóa lãnh sự có thể nộp đến hết "
   "thời hạn làm thủ tục đăng ký sau khi trúng tuyển"),
  # ── 20번 지원서 등
  ("○ Đơn dự tuyển, kế hoạch du học, bản giới thiệu bản thân, cam kết chi trả chi phí",
   "○ Đơn dự tuyển, kế hoạch học tập, bản giới thiệu bản thân, bản cam kết chi trả chi phí du học"),
  # ── 22번 편입학 제출서류
  ("○ (Chuyển tiếp) Bằng (học vị) và bảng điểm cao đẳng trở lên;",
   "○ (Chuyển tiếp) Bằng tốt nghiệp/học vị từ cao đẳng trở lên và bảng điểm"),
  ("   SV đang học đại học 4 năm nộp thêm giấy xác nhận hoàn thành",
   "   (đang học đại học 4 năm: kèm giấy chứng nhận hoàn thành/quá trình học tập)"),
  # ── 23번 3개월 이내 발급
  ("○ Cấp trong vòng 3 tháng tính từ ngày nộp đơn",
   "○ Bản cấp trong vòng 3 tháng tính từ ngày nộp hồ sơ dự tuyển"),
  # ── 27번 기숙사 사생수칙
  ("○ Người ở phải tuân thủ nội quy ký túc xá (đăng trên trang web); vi phạm sẽ bị trừ điểm "
   "và có thể bị buộc rời KTX",
   "○ SV ở KTX phải tuân thủ nội quy KTX (đăng trên website KTX); vi phạm có thể bị "
   "trừ điểm phạt và buộc rời KTX"),
  # ── 28번 식당 운영
  ("※ Nhà ăn không hoạt động vào cuối tuần và dịp lễ Tết",
   "※ Nhà ăn không hoạt động vào cuối tuần và ngày lễ"),
 ],
 'vi_ug2.py': [
  # ── 36번 보건행정 머리글
  ("'trở thành chuyên gia y tế toàn cầu hoạt động trong lĩnh vực\\nbệnh viện·chăm sóc sức khỏe "
   "ở Hàn Quốc và quê nhà!'",
   "'trở thành chuyên gia y tế · chăm sóc sức khỏe toàn cầu\\nhoạt động tại Hàn Quốc và quê nhà!'"),
  # ── 38번 보건의료정보관리사 면허 설명
  ("- Chứng chỉ quốc gia (có thể thi): Quản lý Thông tin Y tế - chứng chỉ chuyên gia quản lý "
   "bệnh án·thông tin y tế",
   "- Chứng chỉ quốc gia (có thể thi): Quản lý Thông tin Y tế (giấy phép chuyên gia quản lý "
   "hồ sơ bệnh án & thông tin y tế tại cơ sở y tế Hàn Quốc)"),
  # ── 39번 ADsP
  ("Phân tích dữ liệu\\n'\n   '  bán chuyên (ADsP), Kỹ sư phân tích dữ liệu lớn",
   "Chuyên viên Sơ cấp\\n'\n   '  Phân tích Dữ liệu (ADsP), Kỹ sư phân tích dữ liệu lớn"),
  # ── 40번 한국 의료기관의 해외 진출 병원
  ("quản lý bệnh án·thông tin y tế, bệnh viện Hàn Quốc\\nở nước ngoài",
   "quản lý bệnh án·thông tin y tế, bệnh viện có vốn\\nđầu tư Hàn Quốc tại nước sở tại"),
  # ── 46번 반려동물 전공 실습 과목
  ("'- Ngoại khoa thú y và thực hành\\n- Thực hành tại bệnh viện thú y'",
   "'- Ngoại khoa điều dưỡng thú y & thực hành\\n- Nghiệp vụ bệnh viện thú y & thực hành'"),
  # ── 48번 반려동물 수상 이력
  ("- Giải Nghệ thuật, bảng đại học Level B, Cuộc thi làm đẹp thú cưng lần 5",
   "- Đạt Giải Nghệ thuật, bảng đại học Level B, Cuộc thi Tạo mẫu & Văn hóa Nghệ thuật "
   "Thú cưng Hàn Quốc lần thứ 5"),
  # ── 50번 뉴스포츠
  ("Năm 2: Thể thao mới, Giáo dục học thể thao",
   "Năm 2: Thể thao mới (New Sports), Giáo dục học thể thao"),
  # ── 51번 스포츠경영관리사
  ("'- Quản lý kinh doanh thể thao',", "'- Chuyên viên Quản lý Kinh doanh Thể thao',"),
  # ── 52번 스포츠과학 수상
  ("- Giải Xuất sắc cuộc thi Giải phẫu chức năng sinh viên lần 23 tại Đại hội Vận động học 2025",
   "- Đạt Giải Xuất sắc Cuộc thi Giải phẫu chức năng sinh viên lần 23 tại Hội nghị Học thuật "
   "Vận động học 2025 và Đại hội Chuyên viên Vận động lần 26"),
  # ── 54·55번 태권도 과목
  ("- Nhập môn Taekwondo, Động tác ứng dụng, Huấn luyện, Taekwondo mạo hiểm, Lý thuyết đối kháng,",
   "- Nhập môn Taekwondo, Động tác ứng dụng, Lý thuyết huấn luyện Taekwondo, "
   "Taekwondo mạo hiểm, Lý thuyết đối kháng,"),
  ("  Kỹ thuật công phá, Dàn dựng biểu diễn", "  Kỹ thuật công phá Taekwondo, Dàn dựng biểu diễn"),
 ],
}

for path, reps in REPS.items():
    s = io.open(path, encoding='utf-8').read()
    for a, b in reps:
        a, b = ud.normalize('NFC', a), ud.normalize('NFC', b)
        n = s.count(a)
        if n != 1:
            raise SystemExit('%s: %d x  %s' % (path, n, a[:80]))
        s = s.replace(a, b)
        print('%-12s ok  %s' % (path, a[:52]))
    io.open(path, 'w', encoding='utf-8').write(s)

# 한 쪽에 같은 국문 열쇠가 두 번 나와 서로 다르게 적어야 하는 자리
TAIL = """

# ── 검수 메모(2026-12-07) 56번: 29쪽 4번 칸은 '수상 이력' 이 아니라 국제교류 내용이다.
#    국문 열쇠가 5번 칸과 똑같아 자리로 집어 따로 적는다.
OVER = {
 ('ug', 29, 17): 'Hợp tác quốc tế · Giao lưu',
}
"""
s = io.open('vi_ug.py', encoding='utf-8').read()
if 'OVER = {' not in s:
    io.open('vi_ug.py', 'w', encoding='utf-8').write(s.rstrip() + '\n' + TAIL)
    print('OVER added')
print('written')
