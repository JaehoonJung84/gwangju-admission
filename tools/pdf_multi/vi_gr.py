# -*- coding: utf-8 -*-
"""대학원 모집요강(4단 리플렛) — 베트남어 대역."""

T = {
 # ── 표지
 '2027학년도 전기 광주대학교': 'Năm học 2027 Học kỳ 1 - ĐH Gwangju',
 '외국인 신·편입생 특별전형 모집요강': 'Thông tin tuyển sinh dành cho người nước ngoài',
 '대학원': 'Sau ĐH',

 # ── 01 전형일정
 '전형일정': 'Lịch tuyển sinh',
 '구분': 'Hạng mục',
 '1차': 'Đợt 1', '2차': 'Đợt 2',
 '원서접수': 'Nhận hồ sơ',
 '서류심사': 'Xét hồ sơ',
 '면접심사': 'Phỏng vấn',
 '합격자 발표': 'Công bố kết quả',
 '등록금 납부': 'Nộp học phí',
 '표준입학허가서 발급': 'Cấp Giấy phép nhập học',
 '비자 신청': 'Xin visa',
 '개강': 'Khai giảng',
 '2026. 11. 16.(월) 10:00 ∼ 12. 4.(금) 17:00': '16/11/2026 (T2) 10:00 ~ 04/12 (T6) 17:00',
 '2026. 12. 14.(월) 10:00 ∼ 12. 31.(목) 17:00': '14/12/2026 (T2) 10:00 ~ 31/12 (T5) 17:00',
 '2026. 12. 7.(월) ∼ 12. 10.(목)': '07/12/2026 (T2) ~ 10/12 (T5)',
 '2027. 1. 4.(월) ∼ 1. 7.(목)': '04/01/2027 (T2) ~ 07/01 (T5)',
 '2026. 12. 15.(화) ∼ 12. 18.(금)': '15/12/2026 (T3) ~ 18/12 (T6)',
 '2027. 1. 12.(화) ∼ 1. 15.(금)': '12/01/2027 (T3) ~ 15/01 (T6)',
 '2026. 12. 23.(수)': '23/12/2026 (T4)',
 '2027. 1. 21.(목)': '21/01/2027 (T5)',
 '2027. 1. 4.(월) ∼ 1. 8.(금)': '04/01/2027 (T2) ~ 08/01 (T6)',
 '2027. 1. 25.(월) ∼ 1. 29.(금)': '25/01/2027 (T2) ~ 29/01 (T6)',
 '등록금 납부 및 제출서류 확인 후 발급': 'Cấp sau khi nộp học phí và xác minh hồ sơ',
 '2027. 1월 ∼ 2월': 'Tháng 1 ~ tháng 2/2027',
 '2027. 3. 2.(화)': '02/3/2027 (T3)',
 '※ 모든 일정은 한국 시간(KST) 기준 ※ 원서 및 제출서류는 접수 마감일까지 본교에 도착한 것에 한하여 접수 ※ 아포스티유·영사확인 원본 서류는 합격 후 등록기간까지 제출 가능 ※ 면접 일시 및 방법은 지원자에게 개별 안내 ※ 세부일정은 전형 진행 상황에 따라 변동 및 추가모집 가능':
   '※ Mọi mốc thời gian theo giờ Hàn Quốc (KST)\n'
   '※ Hồ sơ chỉ được tiếp nhận nếu đến Nhà trường trước hạn chót nhận hồ sơ\n'
   '※ Bản gốc có Apostille · chứng nhận lãnh sự có thể nộp đến hết thời hạn nhập học sau khi trúng tuyển\n'
   '※ Thời gian và hình thức phỏng vấn được thông báo riêng cho từng thí sinh\n'
   '※ Lịch chi tiết có thể thay đổi theo tiến độ tuyển sinh và có thể tuyển bổ sung',

 # ── 02 전형방법
 '전형방법': 'Phương thức tuyển sinh',
 '1. 전형절차': '1. Quy trình tuyển sinh',
 '입국 · 개강': 'Nhập cảnh · Khai giảng',
 '2. 전형요소': '2. Tiêu chí tuyển chọn',
 '평가내용': 'Nội dung đánh giá',
 '배점': 'Điểm',
 '○ 지원자격 충족 여부, 전적 대학(원) 학력·성적, 어학능력, 재정능력 확인 ○ 제출서류 진위 확인':
   '○ Kiểm tra điều kiện dự tuyển, học lực · điểm số tại trường cũ, năng lực ngôn ngữ, năng lực tài chính\n'
   '○ Xác minh tính xác thực của hồ sơ',
 '적격 / 부적격': 'Đạt /\nKhông đạt',
 '○ 전공 수학능력, 어학능력, 연구계획, 학업의지, 유학여건 등 종합 평가':
   '○ Đánh giá tổng hợp chuyên môn, ngôn ngữ, kế hoạch nghiên cứu, ý chí học tập, điều kiện du học',
 '100점': '100 điểm',
 '○ 서류심사 적격자 중 면접심사 70점 이상 득점자를 고득점자 순으로 선발 ○ 동점자는 전적 대학(원) 성적 환산점수, 동일계 전공자 순으로 선발':
   '○ Ứng viên đạt yêu cầu ở vòng xét hồ sơ và đạt từ 70 điểm trở lên trong vòng phỏng vấn sẽ được xét tuyển theo thứ tự điểm từ cao xuống thấp.\n'
   '○ Trường hợp bằng điểm, ưu tiên ứng viên có điểm học tập quy đổi cao hơn và có chuyên ngành phù hợp với ngành đăng ký.',
 '선발기준': 'Tiêu chuẩn\ntuyển chọn',
 '※ 최소 수강인원에 미달하는 모집단위는 선발하지 않을 수 있음':
   '※ Ngành không đạt số lượng tối thiểu có thể không tuyển',
 '※ 전형료: 50,000원(입금계좌: 광주은행 1127-020-252652 광주대학교)':
   '※ Lệ phí dự tuyển: 50.000 KRW (tài khoản: Ngân hàng Gwangju 1127-020-252652 Gwangju University)',

 # ── 03 지원자격
 '지원자격': 'Điều kiện dự tuyển',
 '내용': 'Nội dung',
 '○ 부모가 모두 외국인인 외국인 ○ 이중 국적자 및 무국적자는 외국인으로 인정하지 않음':
   '○ Người nước ngoài có cả cha và mẹ đều là người nước ngoài\n'
   '○ Người hai quốc tịch và người không quốc tịch không được công nhận là người nước ngoài',
 '공통': 'Chung',
 '○ 국내·외 대학에서 학사학위를 취득한 자 (2027년 2월 학사학위 취득예정자 포함) ○ 기타 법령에 의하여 위와 동등 이상의 학력이 있다고 인정된 자':
   '○ Người đã có bằng cử nhân tại Hàn Quốc hoặc nước ngoài (gồm người dự kiến nhận bằng vào tháng 2/2027)\n'
   '○ Người được pháp luật công nhận có trình độ học vấn tương đương hoặc cao hơn.',
 '석사': 'Thạc sĩ', '박사': 'Tiến sĩ',
 '신입학': 'Nhập học mới', '편입학': 'Chuyển tiếp',
 '○ 국내·외 대학에서 석사학위를 취득한 자 (2027년 2월 석사학위 취득예정자 포함) ○ 기타 법령에 의하여 위와 동등 이상의 학력이 있다고 인정된 자':
   '○ Người đã có bằng thạc sĩ tại Hàn Quốc hoặc nước ngoài (gồm người dự kiến nhận bằng vào tháng 2/2027)\n'
   '○ Người được pháp luật công nhận có trình độ học vấn tương đương hoặc cao hơn.',
 '○ 동일계열 학과 전공자로서 국내·외 대학원에서 석사과정 2학기 이상 이수한 자':
   '○ Người học đúng nhóm ngành và đã hoàn thành từ 2 học kỳ trở lên chương trình thạc sĩ tại Hàn Quốc hoặc nước ngoài',
 '○ 동일계열 학과 전공자로서 국내·외 대학원에서 박사과정 2학기 이상 이수한 자':
   '○ Người học đúng nhóm ngành và đã hoàn thành từ 2 học kỳ trở lên chương trình tiến sĩ tại Hàn Quốc hoặc nước ngoài',
 '○ 간호사 면허(RN) 소지자에 한하여 지원 가능하며, 면접심사에서 학업계획서를 심의함 ○ 박사과정 지원자가 동일계열이 아닌 경우 재학 중 간호학 필수과목 2개(6학점)를 이수하여야 함':
   '○ Chỉ người có chứng chỉ điều dưỡng (RN) được dự tuyển; kế hoạch học tập được xét trong vòng phỏng vấn\n'
   '○ Thí sinh tiến sĩ không đúng nhóm ngành phải học 2 môn bắt buộc ngành điều dưỡng (6 tín chỉ) trong thời gian học',
 '간호학과': 'Ngành Điều dưỡng',
 '○ TOPIK(TOPIK IBT 포함) 3급 이상 또는 동등 자격 취득자 (예체능 2급 이상) - 동등 자격: 세종학당 중급1 이상 수료, 사회통합프로그램 3단계 이상 이수 (사전평가 61점 이상)':
   '○ Có TOPIK (gồm TOPIK IBT) cấp 3 trở lên hoặc chứng chỉ tương đương (khối nghệ thuật · thể dục: cấp 2 trở lên)\n'
   '   - Tương đương: hoàn thành Sejong Hakdang Trung cấp 1 trở lên, hoàn thành KIIP bậc 3 trở lên (điểm sơ khảo từ 61)',
 '한국어트랙 (자격 소지자)': 'Hệ tiếng Hàn\n(có chứng chỉ)',
 '언어능력': 'Năng lực\nngôn ngữ',
 '○ 위 한국어능력 자격을 충족하지 못한 자는 이중언어과정으로 지원 가능 ○ 입학 후 본교가 지정하는 한국어 교육과정을 의무적으로 이수하여야 함 - 1년 이내에 200시간 이상의 한국어 연수를 이수하여야 함. 단, TOPIK 3급 이상 또는 이와 동등한 자격을 취득한 자는 제외(예체능계열은 2급 이상)':
   '○ Người chưa đạt điều kiện tiếng Hàn nêu trên có thể dự tuyển hệ song ngữ\n'
   '○ Sau khi nhập học bắt buộc học chương trình tiếng Hàn do Nhà trường chỉ định\n'
   '   - Phải học từ 200 giờ tiếng Hàn trở lên trong vòng 1 năm; trừ người có TOPIK cấp 3 trở lên hoặc tương đương (khối nghệ thuật · thể dục: cấp 2 trở lên)',
 '한국어트랙 (이중언어과정)': 'Hệ tiếng Hàn\n(song ngữ)',
 '○ TOPIK 4급 이상 또는 GU-TOPIK 4급 이상 취득': '○ Đạt TOPIK cấp 4 trở lên hoặc GU-TOPIK cấp 4 trở lên',
 '졸업요건': 'Điều kiện\ntốt nghiệp',
 '※ 어학 성적은 원서접수 마감일 기준 유효한 것만 인정 ※ 출신학과에 관계없이 지원이 가능하나, 지원학과에서 정한 선수과목을 이수하여야 함 ※ 상세한 자격 요건은 본교 대학원 학칙 및 관련 규정에 따름':
   '※ Chỉ công nhận chứng chỉ ngôn ngữ còn hiệu lực tính đến hạn chót nhận hồ sơ\n'
   '※ Có thể dự tuyển bất kể ngành đã học, nhưng phải học các môn tiên quyết do ngành dự tuyển quy định\n'
   '※ Điều kiện dự tuyển chi tiết được thực hiện theo quy chế đào tạo sau đại học và\n'
   '   các quy định liên quan của Trường',

 # ── 04 제출서류
 '제출서류': 'Hồ sơ dự tuyển',
 '순번': 'STT',
 '비고': 'Ghi chú',
 '○ 지원서, 학업·연구계획서, 자기소개서 ○ 개인정보 수집·이용·제공 동의서, 학력조회 동의서':
   '○ Đơn dự tuyển, kế hoạch học tập · nghiên cứu, bản giới thiệu bản thân\n'
   '○ Giấy đồng ý thu thập · sử dụng · cung cấp thông tin cá nhân, giấy đồng ý xác minh học lực',
 '입학지원서 (본교 소정양식)': 'Đơn xin nhập học (mẫu của Nhà trường)',
 '여권 사본 및 여권용 사진 2매': 'Bản sao hộ chiếu và 2 ảnh thẻ',
 '○ 여권 유효기간 입학일 기준 6개월 이상': '○ Hộ chiếu còn hạn từ 6 tháng trở lên tính từ ngày nhập học',
 '본인 및 부모 신분증 사본': 'Bản sao CMND/CCCD bản thân và cha mẹ',
 '○ 본국 신분증 또는 시민권': '○ Giấy tờ tùy thân hoặc giấy chứng nhận quốc tịch của nước sở tại',
 '○ 중국: 호구부 사본 (2개 이상 소지 시 친족관계증명서 공증본) ○ 한부모 가정은 사망증명서·이혼증명서 등 공증본 제출 ○ 그 밖의 국가: 가족관계증명서 또는 출생증명서(영문)':
   '○ Trung Quốc: bản sao sổ hộ khẩu (từ 2 sổ trở lên: thêm giấy chứng nhận quan hệ thân tộc công chứng)\n'
   '○ Gia đình đơn thân nộp bản công chứng giấy chứng tử · giấy ly hôn\n'
   '○ Nước khác: giấy chứng nhận quan hệ gia đình hoặc giấy khai sinh (tiếng Anh)',
 '가족관계 증명서류': 'Giấy tờ chứng minh quan hệ gia đình',
 '○ 국내 체류자에 한함': '○ Chỉ áp dụng với người đang cư trú tại Hàn Quốc',
 '외국인등록증 사본': 'Bản sao thẻ cư trú (ARC)',
 '○ (석사 지원) 대학 졸업(예정)증명서 ○ (박사 지원) 대학 졸업증명서 및 석사 학위(예정)증명서 ○ (편입학) 석사·박사과정 재학(수료·제적)증명서 추가 제출 ○ 중국: 학력인증보고서(CHSI 발급) 별도 제출 필수 ○ 중국 외 국가: 아포스티유 또는 재외공관 영사확인 원본 ○ 접수 시 사본 제출, 원본은 등록기간까지 제출 가능':
   '○ Thạc sĩ: Giấy chứng nhận tốt nghiệp (hoặc dự kiến tốt nghiệp) đại học.\n'
   '○ Tiến sĩ: Giấy chứng nhận tốt nghiệp đại học và giấy chứng nhận tốt nghiệp\n'
   '  (hoặc dự kiến tốt nghiệp) thạc sĩ.\n'
   '○ (Chuyển tiếp) Nộp thêm giấy xác nhận đang học (hoàn thành · thôi học) chương trình thạc sĩ · tiến sĩ\n'
   '○ Trung Quốc: bắt buộc nộp thêm báo cáo xác minh học lực (CHSI)\n'
   '○ Nước ngoài khác: bản gốc có Apostille hoặc chứng nhận lãnh sự\n'
   '○ Nộp bản sao khi dự tuyển; bản gốc nộp đến hết thời hạn nhập học',
 '전적 대학(원) 졸업(예정)증명서': 'Bằng tốt nghiệp (dự kiến) trường cũ',
 '○ (석사 지원) 대학 전 학년 성적증명서 ○ (박사 지원) 대학 및 석사과정 성적증명서 각 1부 ○ 외국대학은 한국어 또는 영어 번역 공증본 제출 필수':
   '○ (Thạc sĩ) Bảng điểm toàn khóa đại học\n'
   '○ (Tiến sĩ) Bảng điểm đại học và thạc sĩ, mỗi loại 1 bản\n'
   '○ Trường nước ngoài bắt buộc nộp bản dịch công chứng tiếng Hàn hoặc tiếng Anh',
 '전적 대학(원) 성적증명서': 'Bảng điểm trường cũ',
 '○ 박사과정 지원자 중 해당자에 한함 (A4 3매 이내)': '○ Chỉ áp dụng với thí sinh tiến sĩ có luận văn (tối đa 3 trang A4)',
 '석사학위 논문 요약본': 'Tóm tắt luận văn thạc sĩ',
 '○ 국내 체류자: 국내은행 잔고증명서 16,000,000원 이상 ○ 국외 체류자: 외국은행 6개월 이상 정기예금 잔고증명서 ○ 발급일로부터 30일 이내 발급분 ○ 지도예정교수 재정지원확인서로 대체 가능(본교 소정양식) - 지도예정교수가 작성하여 국제협력처로 직접 제출 - 지원액 16,000,000원 미만 시 차액 잔고증명서 추가 제출 ※ 입학전형 심사용 서류로, 비자 신청 시에는 별도 준비 필요':
   '○ Đang ở Hàn Quốc: giấy xác nhận số dư ngân hàng Hàn Quốc từ 16.000.000 KRW\n'
   '○ Đang ở nước ngoài: giấy xác nhận tiền gửi có kỳ hạn từ 6 tháng tại ngân hàng nước ngoài\n'
   '○ Chỉ chấp nhận giấy tờ được cấp trong vòng 30 ngày kể từ ngày cấp.\n'
   '○ Có thể thay bằng giấy xác nhận hỗ trợ tài chính của giáo sư hướng dẫn dự kiến (mẫu của Nhà trường)\n'
   '   - Do giáo sư hướng dẫn dự kiến lập và nộp trực tiếp cho Phòng Hợp tác Quốc tế\n'
   '   - Nếu mức hỗ trợ dưới 16.000.000 KRW thì nộp thêm giấy xác nhận số dư phần chênh lệch\n'
   '   ※ Đây là hồ sơ xét tuyển; khi xin visa cần chuẩn bị riêng',
 '재정보증 서류': 'Giấy tờ chứng minh tài chính',
 '○ 재직증명서: 근무처 발행 (자영업자는 사업자등록증 사본) ○ 수입증명서: 최근 1년간 소득금액 확인 서류 ○ 원본에 한국어 또는 영어 번역본 첨부':
   '○ Giấy xác nhận công tác: do nơi làm việc cấp (hộ kinh doanh: bản sao giấy phép kinh doanh)\n'
   '○ Giấy chứng minh thu nhập: tài liệu xác nhận thu nhập 1 năm gần nhất\n'
   '○ Bản gốc phải kèm bản dịch tiếng Hàn hoặc tiếng Anh',
 '부모 재직증명서 및 수입증명서': 'Giấy xác nhận công tác và thu nhập của cha mẹ',
 '○ 한국어트랙(자격 소지자): TOPIK 성적증명서 1부 ※ 원서접수 시작일 기준으로 유효기간 이내여야 함':
   '○ Hệ tiếng Hàn (có chứng chỉ): 1 bản chứng chỉ TOPIK\n'
   '   ※ Phải còn hiệu lực tính đến ngày bắt đầu nhận hồ sơ',
 '공인 어학성적표': 'Chứng chỉ năng lực ngôn ngữ',
 '※ 모든 제출서류는 발급일 기준으로 3개월이 지나지 않아야 하며, 사본 제출 시 원본을 제시하여야 함 ※ 한국어·영어 이외의 언어로 작성된 서류는 한국어 또는 영어 번역본 첨부 ※ 심사에 필요한 경우 본교가 추가 서류를 요구할 수 있음':
   '※ Mọi giấy tờ phải được cấp trong vòng 3 tháng; khi nộp bản sao phải xuất trình bản gốc\n'
   '※ Giấy tờ bằng ngôn ngữ khác tiếng Hàn · tiếng Anh phải kèm bản dịch tiếng Hàn hoặc tiếng Anh\n'
   '※ Nhà trường có thể yêu cầu bổ sung giấy tờ nếu cần cho việc xét tuyển',

 # ── 05 모집단위
 '모집단위': 'Ngành tuyển sinh',
 '1. 일반대학원 석사과정': '1. Sau đại học - Chương trình Thạc sĩ',
 '2. 일반대학원 박사과정': '2. Sau đại học - Chương trình Tiến sĩ',
 '3. 보건상담정책대학원 석사과정':
     '3. Chương trình thạc sĩ - Cao học Chính sách và Tư vấn Y tế',
 '한국어트랙': 'Hệ tiếng Hàn',
 '영어트랙': 'Hệ tiếng Anh',
 '이중언어과정': 'Hệ song ngữ',
 '대학': 'Khối',
 '구 분': 'Phân loại',
 '계 열': 'Khối',
 '학위수여 가능전공': 'Chuyên ngành cấp bằng',
 '등록금(원)': 'Học phí (KRW)',
 '인문사회': 'Nhân văn\nXã hội',
 '인문 사회': 'Nhân văn\nXã hội',
 '공학': 'Kỹ thuật',
 '예체능': 'Nghệ thuật\nThể dục',
 '자연과학': 'Khoa học\ntự nhiên',
 '자연 과학': 'Khoa học\ntự nhiên',
 '단독과정': 'Đơn ngành',
 '협동과정': 'Liên ngành',
 '경영학과': 'Quản trị kinh doanh', '경영': 'Quản trị KD',
 '회계세무학과': 'Kế toán - Thuế', '회계, 세무': 'Kế toán, Thuế',
 '물류유통경영학과': 'Quản trị Logistics', '물류유통경영': 'Quản trị Logistics',
 '호텔관광경영학과': 'Quản trị Khách sạn - Du lịch', '호텔관광경영': 'Quản trị Khách sạn và Du lịch',
 '호텔외식조리학과': 'Ẩm thực Khách sạn', '호텔외식조리': 'Ẩm thực Khách sạn',
 '경찰학과': 'Cảnh sát học', '경찰': 'Cảnh sát',
 '유아교육학과': 'Giáo dục Mầm non', '유아교육': 'GD Mầm non',
 '문헌정보학과': 'Thông tin - Thư viện', '문헌정보': 'Thông tin - Thư viện',
 '도시재생·부동산학과': 'Tái thiết ĐT · BĐS',
 '도시재생, 부동산': 'Tái thiết ĐT,\nBất động sản',
 '컴퓨터공학과': 'Khoa học Máy tính', '컴퓨터': 'Khoa học Máy tính',
 '정보통신공학과': 'KT Thông tin - Truyền thông',
 '정보통신': 'Thông tin,\nTruyền thông',
 '토목공학과': 'Kỹ thuật Xây dựng công trình', '토목': 'Xây dựng CT',
 '건축공학과': 'Kỹ thuật Kiến trúc', '건축공': 'KT Kiến trúc',
 '건축학과': 'Kiến trúc', '건축': 'Kiến trúc',
 '미래융합기술공학과': 'Công nghệ hội tụ tương lai',
 '에너지융합, 기계자동차융합': 'Hội tụ năng lượng,\nCơ khí ô tô',
 '방재안전공학과': 'Kỹ thuật An toàn và\nPhòng chống Thiên tai',
 '방재안전공학': 'Phòng chống\nthiên tai',
 '디자인학과': 'Thiết kế',
 '시각영상, 산업, 주얼리, 인테리어': 'Thị giác, Công nghiệp,\nTrang sức, Nội thất',
 '사진학과': 'Nhiếp ảnh', '사진': 'Nhiếp ảnh',
 '뷰티미용학과': 'Làm đẹp',
 '헤어미용, 피부미용 메이크업, 네일미용': 'Tóc, Da liễu,\nTrang điểm, Nail',
 '문화콘텐츠학과': 'Nội dung văn hóa', '문화콘텐츠': 'Nội dung văn hóa',
 '식품영양학과': 'Dinh dưỡng thực phẩm',
 '식품영양,커피산업융합': 'Dinh dưỡng TP,\nNgành cà phê',
 '의상학과': 'Thời trang', '의상': 'Thời trang',
 '평생교육학과': 'Giáo dục thường xuyên', '평생교육': 'GD thường xuyên',
 '창업학과': 'Khởi nghiệp', '창업학': 'Khởi nghiệp',
 '창업학, 프랜차이즈': 'Khởi nghiệp,\nNhượng quyền',
 '한국어문화교육콘텐츠학과': 'Nội dung GD Ngôn ngữ - Văn hóa Hàn',
 '한국어문화교육, 문화교육콘텐츠': 'GD ngôn ngữ-VH Hàn,\nNội dung GD văn hóa',
 '간호': 'Điều dưỡng',
 '경찰·사법·행정학과': 'Cảnh sát · Tư pháp · HC',
 '경찰, 법, 행정': 'Cảnh sát, Luật,\nHành chính',
 '광·정보통신공학과': 'KT Quang · Thông tin TT',
 '광통신, 정보통신': 'Quang TT,\nThông tin TT',
 '청소년교육·상담학과': 'GD · Tư vấn thanh thiếu niên', '교육학': 'Giáo dục học',
 '임상상담심리학과': 'Khoa Tâm lý học\nTham vấn Lâm sàng',
 '임상심리, 상담심리': 'Tâm lý lâm sàng,\nTâm lý tư vấn',
 '보건의료관리학과': 'Quản lý Y tế', '보건의료관리, 의료경영': 'Quản lý y tế,\nQuản trị y tế',
 '한국어교육과': 'Giáo dục tiếng Hàn', '한국어교육': 'GD tiếng Hàn',
 '법학과': 'Luật', '법학': 'Luật học',
 '임상언어치료학과': 'Trị liệu ngôn ngữ lâm sàng',
 '임상언어치료': 'Trị liệu ngôn ngữ lâm sàng',
 '작업치료학과': 'Hoạt động trị liệu', '작업치료': 'Hoạt động trị liệu',
 '스포츠지도학과': 'Huấn luyện thể thao', '스포츠윤리': 'Đạo đức thể thao',
 '※ 수업연한: 석사학위과정 2년(24학점), 박사학위과정 2년(36학점) ※ 수업방법: 학과별 주·야간 전일제 운영 ※ 등록금은 2026학년도 기준이며, 매 학년도 등록금 조정에 따라 변동 가능':
   '※ Thời gian đào tạo: thạc sĩ 2 năm (24 tín chỉ), tiến sĩ 2 năm (36 tín chỉ)\n'
   '※ Hình thức học: toàn thời gian, ban ngày · ban đêm tùy ngành\n'
   '※ Học phí theo năm học 2026, có thể thay đổi theo điều chỉnh hằng năm',

 # ── 06 비자 신청
 '국내 체류자': 'Người đang ở Hàn Quốc',
 '국외 체류자': 'Người đang ở nước ngoài',
 '신청 기관': 'Nơi nộp',
 '광주대학교 국제협력처': 'Phòng Hợp tác Quốc tế, ĐH Gwangju',
 '본국 주재 대한민국 공관': 'ĐSQ/LSQ Hàn Quốc tại nước sở tại',
 '체류자격 변경 (D-2)': 'Chuyển đổi tư cách lưu trú (D-2)',
 '유학(D-2) 사증 발급': 'Cấp visa du học (D-2)',
 '신청 내용': 'Nội dung',
 '신청 시기': 'Thời điểm',
 '2027. 2월': 'Tháng 2/2027',
 '○ 국제협력처 체류자격 변경 설명회 참석 ○ 안내에 따라 신청서류 준비':
   '○ Tham dự buổi hướng dẫn chuyển đổi tư cách lưu trú của Phòng HTQT\n'
   '○ Chuẩn bị hồ sơ theo hướng dẫn',
 '○ 등록금 납부·원본서류 확인 후 본교가 비자 서류 발송 ○ 서류 구비 후 본국 공관에 직접 신청':
   '○ Sau khi nộp học phí · xác minh bản gốc, Nhà trường gửi hồ sơ xin visa\n'
   '○ Chuẩn bị đủ hồ sơ rồi nộp trực tiếp tại ĐSQ/LSQ Hàn Quốc',
 '절차': 'Quy trình',
 '○ 체류기간 만료 전·개강 전 신청 ○ 변경 절차 완료 시까지 국내 체류':
   '○ Nộp trước khi hết hạn lưu trú · trước khai giảng\n'
   '○ Ở lại Hàn Quốc đến khi xong thủ tục chuyển đổi',
 '유의사항': 'Lưu ý',
 '○ 입국 직후 외국인 등록': '○ Đăng ký người nước ngoài ngay sau khi nhập cảnh',
 '※ 등록금 납부자에 한하여 표준입학허가서 발급 ※ 사증(비자) 발급 지연·거부에 따른 불이익은 지원자 본인 부담':
   '※ Chỉ cấp Giấy phép nhập học cho người đã nộp học phí\n'
   '※ Thiệt hại do chậm trễ · bị từ chối cấp visa do người dự tuyển tự chịu',

 # ── 07 장학금
 '장학금': 'Học bổng',
 '※ 교내 장학은 대상자에게 유리한 단일 항목을 적용하며, 총 4학기(편입생은 전적학교 인정학기 포함) 동안 적용':
   '※ Học bổng trong trường áp dụng một hạng mục có lợi nhất cho người nhận, trong tối đa 4 học kỳ '
   '(sinh viên chuyển tiếp tính cả học kỳ được công nhận ở trường cũ)',
 '1. 어학능력 장학금': '1. Học bổng năng lực ngôn ngữ',
 '장학명': 'Tên học bổng',
 '장학내용': 'Nội dung học bổng',
 'TOPIK 4급 이상 소지자': 'Có TOPIK cấp 4 trở lên',
 'TOPIK 3급 소지자': 'Có TOPIK cấp 3',
 '수업료 50% 감면': 'Giảm 50% học phí',
 '수업료 40% 감면': 'Giảm 40% học phí',
 'TOPIK 장학': 'HB TOPIK',
 '※ 이중언어과정 입학자는 TOPIK 성적 취득 시 이후 학기부터 적용':
   '※ Sinh viên hệ song ngữ khi đạt TOPIK sẽ được áp dụng từ học kỳ kế tiếp',
 '2. 그 밖의 교내·외 장학금': '2. Các học bổng khác trong và ngoài trường',
 '교내': 'Trong\ntrường', '교외': 'Ngoài\ntrường',
 '호심특별장학': 'HB đặc biệt Hosim',
 '대학발전에 기여한 자': 'Người có đóng góp cho sự phát triển của trường',
 '특별추천서에 지정': 'Theo thư tiến cử đặc biệt',
 '호심장학': 'HB Hosim',
 '본교 학사·석사 학위 취득자': 'Người đã nhận bằng cử nhân · thạc sĩ tại trường',
 '입학금 면제 수업료 50%': 'Miễn phí nhập học\nHọc phí 50%',
 '특별장학': 'HB đặc biệt',
 '계약학과 등': 'Ngành hợp đồng...',
 '수업료 지정': 'Học phí theo chỉ định',
 '교직원복지장학': 'HB phúc lợi cán bộ',
 '본 대학교와 학교법인에 재직하면서 사학연금에 가입 중인 교직원 및 임직원':
   'Cán bộ, nhân viên đang công tác tại trường và pháp nhân nhà trường,\n'
   'có tham gia quỹ hưu trí trường tư',
 '입학금 면제 석사: 수업료 70% 박사: 수업료 50%':
   'Miễn phí nhập học\nThạc sĩ: học phí 70%\nTiến sĩ: học phí 50%',
 '대학원동창회장학': 'HB hội cựu SV',
 '지정/봉사자, 기타': 'Chỉ định/tình nguyện, khác',
 '산학협동재단장학': 'HB quỹ hợp tác',
 '지정/봉사액': 'Mức theo chỉ định',
 '기타 교외장학': 'HB ngoài trường khác',
 '※ 어학 성적은 등록금 고지서 발급일 기준 유효기간 이내의 것만 인정':
   '※ Chỉ công nhận chứng chỉ ngôn ngữ còn hiệu lực tính đến ngày phát hành phiếu thu học phí',

 # ── 08 기숙사
 '기숙사': 'Ký túc xá',
 '1. 안내': '1. Hướng dẫn chung',
 '신·편입생은 기숙사 또는 외부 거주 중 선택 가능 입사 신청 시 「결핵검사확인서」 제출 신·편입생은 1일 1식 이상 의무식 (최소 1식 식비 반드시 납부) 입사자는 사생수칙(기숙사 홈페이지 게시)을 준수하여야 하며, 위반 시 벌점 부과 및 강제퇴사 가능':
   'Sinh viên mới · chuyển tiếp có thể chọn ở ký túc xá hoặc ở ngoài\n'
   'Khi đăng ký ở phải nộp「Giấy xác nhận xét nghiệm lao」\n'
   'Bắt buộc ăn tối thiểu 1 bữa/ngày (phải nộp tiền ăn ít nhất 1 bữa)\n'
   'Người ở phải tuân thủ nội quy ký túc xá (đăng trên trang web); vi phạm sẽ bị trừ điểm và có thể bị buộc rời ký túc xá',
 '2. 기간 및 비용': '2. Thời gian và chi phí',
 '기간: 2027년 2월말 입국 시 ∼ 2027. 8. 27.(금)':
   'Thời gian: từ khi nhập cảnh cuối tháng 2/2027 ~ 27/8/2027 (T6)',
 '관리비 (180일 기준)': 'Phí quản lý (tính 180 ngày)',
 '식비 (130일 기준, 1식 4,500원)': 'Tiền ăn (tính 130 ngày, 4.500 KRW/bữa)',
 '2인실': 'Phòng 2', '3인실': 'Phòng 3', '4인실': 'Phòng 4',
 '1일 1식': '1 bữa/ngày', '1일 2식': '2 bữa/ngày', '1일 3식': '3 bữa/ngày',
 '1,306,800원': '1.306.800 KRW', '1,119,600원': '1.119.600 KRW',
 '889,200원': '889.200 KRW', '585,000원': '585.000 KRW',
 '1,170,000원': '1.170.000 KRW', '1,755,000원': '1.755.000 KRW',
 '※ 2인실·3인실은 잔여 객실 범위 내에서만 신청 가능하며, 초과 시 신청 불가 ※ 최소 1일 1식 식비(585,000원) 의무 납부, 식당 현장 구매 시 1식 5,500원 ※ 식당은 주말 및 명절 연휴 미운영 ※ 식수 변경은 개강 초 식수변경기간에만 가능하며, 이후 변경·환불 불가 (일정 추후 공지) ※ 기간은 학사일정에 따라 변경 가능하며, 이에 따라 관리비·식비도 변동 가능':
   '※ Phòng 2 · 3 người chỉ đăng ký được trong phạm vi phòng còn trống; vượt quá sẽ không nhận\n'
   '※ Bắt buộc nộp tiền ăn tối thiểu 1 bữa/ngày (585.000 KRW); mua trực tiếp tại nhà ăn là 5.500 KRW/bữa\n'
   '※ Nhà ăn không hoạt động vào cuối tuần và dịp lễ Tết\n'
   '※ Chỉ được đổi số bữa ăn trong thời gian đổi bữa đầu học kỳ; sau đó không đổi · không hoàn tiền (lịch thông báo sau)\n'
   '※ Thời gian có thể thay đổi theo lịch học, kéo theo phí quản lý · tiền ăn cũng có thể thay đổi',
 '3. 입사절차': '3. Quy trình vào ký túc xá',
 '기숙사 선택': 'Chọn KTX', '입사 신청': 'Đăng ký ở', '기숙사비 납부': 'Nộp phí KTX',
 '호실 발표': 'Công bố phòng', '입사': 'Vào ở',
 '입사 신청: 기숙사 홈페이지 → 신·편입생 입사신청(생년월일 로그인) → 신청서 작성(결핵검사확인서 첨부)':
   'Đăng ký ở: trang web KTX → SV mới · chuyển tiếp (đăng nhập bằng ngày sinh) → điền đơn kèm giấy xét nghiệm lao',
 '국외 체류 유학생은 국제협력처를 통하여 입사신청서를 작성·제출 1지망 인실 우선 배정, 미배정 시 잔여 객실에 한하여 2·3·4지망 순으로 배정 기숙사비 납부: 홈페이지에서 고지서 출력(우편 미발송) 후 광주은행 또는 가상계좌 입금 납부기간 내 미납 시 불합격 처리, 납부 후 인실 변경 불가 호실 발표 및 세부 일정은 기숙사 홈페이지 공지 및 합격자 개별 안내':
   'Du học sinh đang ở nước ngoài điền · nộp đơn qua Phòng Hợp tác Quốc tế\n'
   'Ưu tiên xếp phòng theo nguyện vọng 1; nếu hết phòng sẽ xét tiếp nguyện vọng 2, 3, 4 theo số phòng còn trống\n'
   'Nộp phí KTX: in phiếu thu từ trang web (không gửi bưu điện), nộp qua Ngân hàng Gwangju hoặc tài khoản ảo\n'
   'Không nộp trong thời hạn sẽ bị loại; sau khi nộp không được đổi loại phòng\n'
   'Số phòng và lịch chi tiết đăng trên trang web KTX, đồng thời thông báo riêng cho từng người được nhận',
 '4. 생활 안내': '4. Hướng dẫn sinh hoạt',
 '준비물: 신분증, 침구류, 세면도구, 개인 생활용품 반입 금지: TV, 전열 취사도구, 인화성 물질, 애완동물, 도박성 오락기구, 과도 등 생활수칙: 건물 내 흡연(전자담배 포함) 엄금, 22시 이후 정숙, 01:00 ∼ 05:00 출입 전면 폐쇄 중도퇴사: 퇴사 3일 전까지 포털시스템에서 퇴사신청서 작성 후 사감 확인 환불: 관리비는 기숙사 규정에 따라 차등 정산, 식비는 잔여일수 중 5일을 제외한 일수 기준 환불':
   'Cần mang theo: giấy tờ tùy thân, chăn gối, đồ vệ sinh cá nhân, đồ dùng cá nhân\n'
   'Cấm mang vào: TV, dụng cụ nấu ăn bằng điện, vật dễ cháy, thú cưng, dụng cụ cờ bạc, dao gọt...\n'
   'Nội quy: cấm hút thuốc (cả thuốc lá điện tử) trong tòa nhà, giữ yên lặng sau 22 giờ, đóng cửa 01:00~05:00\n'
   'Rời KTX giữa chừng: điền đơn trên cổng thông tin trường trước 3 ngày, được quản lý KTX xác nhận\n'
   'Hoàn tiền: phí quản lý quyết toán theo quy định KTX; tiền ăn hoàn theo số ngày còn lại trừ 5 ngày',
 '중도퇴사자는 해당 학기 및 계절학기 재입사 불가 공동생활 에티켓 준수 (생활관 홈페이지 참조) 객실 내 누전차단기 멀티콘센트 사용, 문어발식 콘센트 연결 금지 유학생 조리실 사용 후 정리정돈 및 위생·청결 유지':
   'Người rời KTX giữa chừng không được vào lại trong học kỳ đó và học kỳ hè/đông\n'
   'Tuân thủ phép ứng xử trong sinh hoạt tập thể (xem trang web KTX)\n'
   'Trong phòng phải dùng ổ cắm có cầu dao chống rò điện; cấm cắm nối nhiều ổ điện\n'
   'Sau khi dùng bếp dành cho du học sinh phải dọn dẹp và giữ vệ sinh · sạch sẽ',
 '문의: 기숙사 행정실 062-670-2803 / https://dorm.gwangju.ac.kr':
   'Liên hệ: Văn phòng KTX 062-670-2803 / https://dorm.gwangju.ac.kr',

 # ── 09 기타사항
 '기타사항': 'Các vấn đề khác',
 '1. 학사 일정': '1. Lịch học',
 '개강일: 2027. 3. 2.(화)': 'Ngày khai giảng: 02/3/2027 (T3)',
 '신·편입생 오리엔테이션: 2027년 2월 말 (세부 일정 개별 안내)':
   'Định hướng cho SV mới · chuyển tiếp: cuối tháng 2/2027 (lịch chi tiết thông báo riêng)',
 '2. 학위 취득': '2. Lấy bằng',
 '수업연한: 석사학위과정 2년(24학점), 박사학위과정 2년(36학점) 석사학위 취득 방법: 「석사학위논문작성」과 「학위청구논문대체제도」 중 선택':
   'Thời gian đào tạo: thạc sĩ 2 năm (24 tín chỉ), tiến sĩ 2 năm (36 tín chỉ)\n'
   'Cách lấy bằng thạc sĩ: chọn giữa「viết luận văn thạc sĩ」và「chế độ thay thế luận văn」',
 '일 반 대 학 원': 'Sau đại học',
 '보 건 상 담 정 책 대 학 원': 'Sau ĐH Y tế - Tư vấn - Chính sách',
 '9학점 수강': 'Học 9 tín chỉ',
 '6학점 수강': 'Học 6 tín chỉ',
 '학위청구논문대체제도 (논문작성 대신 논문대체 교과목 수강)':
   'Chế độ thay thế luận văn\n(học môn thay thế thay cho viết luận văn)',
 '졸업 어학요건: TOPIK 4급 이상 또는 동등한 자격 취득':
   'Điều kiện ngôn ngữ tốt nghiệp: đạt TOPIK cấp 4 trở lên hoặc chứng chỉ tương đương',
 '3. 수강신청': '3. Đăng ký môn học',
 '상담: 오리엔테이션 이후 소속 학과 주임교수 상담을 거쳐 수강신청 방법: 광주대학교 포털시스템에서 온라인 신청':
   'Tư vấn: sau buổi định hướng, đăng ký môn học sau khi tư vấn với giáo sư chủ nhiệm ngành\n'
   'Cách thức: đăng ký trực tuyến trên hệ thống cổng thông tin ĐH Gwangju',
 '4. 국민건강보험': '4. Bảo hiểm y tế quốc dân',
 '가입: 국내에서 외국인등록을 마치면 국민건강보험 지역가입자로 자동 가입 보험료: 가입자는 매월 보험료를 납부하여야 하며, 체납 시 비자 연장 등 각종 체류허가가 제한됨 자격 유지: 유학생은 재학 기간 동안 국민건강보험과 민간보험 자격을 모두 유지하여야 함':
   'Tham gia: sau khi đăng ký người nước ngoài tại Hàn Quốc sẽ tự động tham gia BHYT quốc dân theo khu vực\n'
   'Phí bảo hiểm: phải đóng hằng tháng; nếu nợ phí sẽ bị hạn chế gia hạn visa và các loại phép lưu trú\n'
   'Duy trì: du học sinh phải duy trì cả BHYT quốc dân và bảo hiểm tư nhân trong suốt thời gian học',

 # ── 10 유의사항
 '1. 지원자는 두 개 이상의 모집단위에 중복 지원 불가 2. 원서의 기재 사항은 모두 정확히 입력하여야 하며, 입력 착오·누락·오기 및 제출서류 미비로 발생하는 불이익은 지원자 본인 부담 3. 기재 사항이 사실과 다르거나 입학사정에 중대한 영향을 미칠 사항을 사전에 고지하지 않은 경우 합격 취소 4. 입학사정에 사용된 전형자료에 주요 사항의 누락·허위·부정이 확인될 경우 입학 전후를 불문하고 합격 및 입학 취소, 재학 중이라도 부정한 방법으로 입학한 사실이 드러나면 입학 허가 취소 5. 제4호에 따라 입학 허가가 취소된 경우 납부한 등록금은 본교 등록금 반환 기준에 따라 반환 6. 입학성적 및 평가 내용은 공개하지 않음 7. 제출한 원서 및 서류는 합격 여부와 관계없이 반환하지 않으므로, 비자 신청 등에 필요한 서류는 별도 준비 필요 8. 필수 제출서류를 기한 내 제출하지 않을 경우 면접 대상에서 제외하고 불합격 처리하며, 합격 후 확인된 경우 합격(입학) 무효 처리 9. 졸업예정증명서 제출자는 입학 전까지 졸업(학위)증명서를 제출하여야 함 10. 원서접수가 완료(전형료 결제 및 입금)된 후에는 지원을 취소할 수 없으며 전형료는 반환하지 않음 11. 등록기간 내 등록금 미납 시 합격 취소하며, 입학 첫 학기는 분할·카드 납부 불가 12. 등록을 포기하려는 경우 학기 개시일 7일 전까지 국제협력처에 등록 포기 의사를 통보 13. 사증(비자) 발급 거부 또는 체류자격 변경 불허로 입국하지 못한 경우 입학 허가 취소, 등록금은 본교 규정에 따라 반환 14. 신입생은 입학 후 첫 학기 휴학 불가 15. 원서접수 후 TOPIK 급수 상승 시 면접심사 전까지 성적증명서를 제출하여야 장학금 산정에 반영 16. 번역공증·아포스티유·영사확인 등 인증 절차는 해당 발급기관에 문의 17. 수집된 개인정보자료는 입학전형 외 다른 목적으로는 사용하지 않으며, 일정 기간이 지나면 모두 삭제함 (다만 합격·등록한 자의 개인정보는 본 대학원의 학사업무에 활용) 18. 연락처는 전형 기간 중 연락 가능한 것으로 정확히 기재하여야 하며, 연락처 오류로 인한 안내 미수신의 불이익은 지원자 본인 부담 19. 본 요강의 국문본과 다국어 번역본의 내용이 서로 다를 경우 국문본을 우선 적용 20. 본 요강에 명시되지 않은 사항은 대학원위원회에서 정한 규정에 따르며, 입학 후의 제반 사항은 본 대학원 규정에 따름 21. 문의: 062-670-2855(중국), 2779(베트남), 2569(몽골 및 기타 국가), 2858(영어)':
   '1. Thí sinh không được dự tuyển đồng thời từ hai ngành trở lên\n'
   '2. Mọi thông tin trong đơn phải khai chính xác; thiệt hại do khai sai · thiếu sót · nhầm lẫn và hồ sơ không đầy đủ do thí sinh tự chịu\n'
   '3. Nếu thông tin khai không đúng sự thật, hoặc không báo trước những điều có ảnh hưởng lớn đến việc xét tuyển, kết quả trúng tuyển sẽ bị hủy\n'
   '4. Nếu phát hiện hồ sơ xét tuyển có thiếu sót · gian dối · gian lận ở nội dung quan trọng thì hủy trúng tuyển và nhập học bất kể trước hay sau nhập học; đang học mà phát hiện nhập học gian lận cũng bị hủy giấy phép nhập học\n'
   '5. Trường hợp bị hủy giấy phép nhập học theo mục 4, học phí đã nộp được hoàn theo tiêu chuẩn hoàn học phí của Nhà trường\n'
   '6. Không công bố điểm xét tuyển và nội dung đánh giá\n'
   '7. Đơn và hồ sơ đã nộp không hoàn trả bất kể kết quả, vì vậy hãy chuẩn bị riêng giấy tờ cần cho việc xin visa\n'
   '8. Không nộp hồ sơ bắt buộc đúng hạn sẽ bị loại khỏi danh sách phỏng vấn và coi như không trúng tuyển; nếu phát hiện sau khi trúng tuyển thì kết quả (nhập học) bị vô hiệu\n'
   '9. Người nộp giấy chứng nhận dự kiến tốt nghiệp phải nộp bằng tốt nghiệp (học vị) trước khi nhập học\n'
   '10. Sau khi hoàn tất nộp hồ sơ (đã thanh toán lệ phí) thì không được hủy đăng ký và lệ phí không hoàn lại\n'
   '11. Không nộp học phí trong thời hạn sẽ bị hủy trúng tuyển; học kỳ đầu không được trả góp · thanh toán thẻ\n'
   '12. Nếu muốn từ bỏ nhập học, phải báo cho Phòng Hợp tác Quốc tế trước ngày bắt đầu học kỳ 7 ngày\n'
   '13. Nếu không nhập cảnh được do bị từ chối cấp visa hoặc không được chuyển đổi tư cách lưu trú thì hủy giấy phép nhập học, học phí hoàn theo quy định của Nhà trường\n'
   '14. Sinh viên mới không được bảo lưu trong học kỳ đầu tiên\n'
   '15. Nếu TOPIK tăng cấp sau khi nộp hồ sơ, phải nộp chứng chỉ trước vòng phỏng vấn mới được tính vào xét học bổng\n'
   '16. Các thủ tục chứng thực như dịch công chứng · Apostille · chứng nhận lãnh sự xin liên hệ cơ quan cấp\n'
   '17. Thông tin cá nhân thu thập được chỉ dùng cho việc tuyển sinh, sẽ bị xóa sau một thời hạn nhất định (riêng thông tin của người trúng tuyển · nhập học được dùng cho công tác đào tạo của Sau đại học)\n'
   '18. Thông tin liên lạc phải ghi chính xác và liên lạc được trong thời gian tuyển sinh; thiệt hại do sai thông tin dẫn đến không nhận được thông báo do thí sinh tự chịu\n'
   '19. Nếu bản tiếng Hàn và bản dịch các ngôn ngữ khác có nội dung khác nhau, áp dụng bản tiếng Hàn\n'
   '20. Những điều không nêu trong thông báo này theo quy định của Hội đồng Sau đại học; các vấn đề sau khi nhập học theo quy định của Sau đại học\n'
   '21. Liên hệ: 062-670-2855 (Trung Quốc), 2779 (Việt Nam), 2569 (Mông Cổ và các nước khác), 2858 (tiếng Anh)',

 # ── 11 캠퍼스 안내
 '캠퍼스 안내': 'Bản đồ khuôn viên trường',
 '※ 건물 위치 및 내부 VR 보기: https://www.gwangju.ac.kr/page/?site=pvr&mn=871 ※ 주소: (61743) 전남광주통합특별시 남구 효덕로 277 광주대학교 국제협력처(호심관 6층)':
   '※ Vị trí tòa nhà và xem VR bên trong: https://www.gwangju.ac.kr/page/?site=pvr&mn=871\n'
   '※ Địa chỉ: (61743) Phòng Hợp tác Quốc tế (tầng 6 tòa Hosim), ĐH Gwangju, 277 Hyodeok-ro, Nam-gu, Jeonnam-Gwangju',
 '언어 · 국가': 'Ngôn ngữ · Quốc gia',
 '전화번호': 'Số điện thoại',
 '중국': 'Tiếng Trung', '베트남': 'Tiếng Việt', '영어': 'Tiếng Anh',
 '몽골 및 기타 국가': 'Mông Cổ và các nước khác',
 '※ 국제협력처 홈페이지: https://ie.gwangju.ac.kr':
   '※ Trang web Phòng Hợp tác Quốc tế: https://ie.gwangju.ac.kr',
 # ── 4. 사회복지전문대학원
 '4. 사회복지전문대학원 석·박사과정': '4. Sau ĐH Phúc lợi xã hội (Thạc sĩ · Tiến sĩ)',
 '모집인원': 'Chỉ tiêu',
 '과정': 'Hệ',
 '이중언어 과정': 'Hệ song\nngữ',
 '신입': 'Mới',
 '편입': 'C.tiếp',
 '사회복지학과': 'Phúc lợi xã hội',
 '사회복지정책, 사회복지실천방법': 'Chính sách PLXH,\nPhương pháp thực hành PLXH',
 '사회복지정책·행정, 정신보건·의료복지, 노인·가족복지, 아동·청소년복지, 재활·장애인복지':
   'Chính sách · hành chính PLXH, Sức khỏe tâm thần · phúc lợi y tế,\n'
   'Phúc lợi người cao tuổi · gia đình, trẻ em · thanh thiếu niên,\n'
   'Phục hồi chức năng · người khuyết tật',
 '25명': '25', '11명': '11', '10명': '10', '3명': '3',
}

# 2026-12-03: 한 줄짜리 칸에 두 줄로 들어가 괘선을 넘던 것 (대학원 2쪽)
T['경찰, 법, 행정'] = 'Cảnh sát, Luật, HC'
T['광통신, 정보통신'] = 'Quang · Thông tin TT'
T['방재안전공학'] = 'Kỹ thuật An toàn và\nPhòng chống Thiên tai'
