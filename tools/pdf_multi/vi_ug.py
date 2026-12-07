# -*- coding: utf-8 -*-
"""학부 모집요강(56쪽 브로슈어) — 베트남어 대역. 1부: 표지~캠퍼스 안내(3~23쪽).

사람 이름(교수)은 한글 그대로 두고 직함만 옮긴다.
"""

T = {
 # ── 3쪽 CONTENTS
 'HELLO 광주대학교': 'Chào mừng đến với Đại học Gwangju',
 'CHALLENGE 광주대학교': 'Bứt phá cùng Đại học Gwangju',
 'HAPPY 광주대학교': 'Hạnh phúc tại Đại học Gwangju',
 'Ⅰ. 전형일정': 'Ⅰ. Lịch tuyển sinh',
 'Ⅱ. 전형방법': 'Ⅱ. Phương thức tuyển sinh',
 'Ⅲ. 지원자격': 'Ⅲ. Điều kiện dự tuyển',
 'Ⅳ. 제출서류': 'Ⅳ. Hồ sơ dự tuyển',
 'Ⅴ. 모집단위': 'Ⅴ. Ngành tuyển sinh',
 'Ⅵ. 비자 신청': 'Ⅵ. Xin thị thực',
 'Ⅶ. 장학금': 'Ⅶ. Học bổng',
 'Ⅷ. 기숙사': 'Ⅷ. Ký túc xá',
 'Ⅸ. 기타사항': 'Ⅸ. Các vấn đề khác',
 'Ⅹ. 유의사항': 'Ⅹ. Lưu ý',
 'ⅩⅠ. 캠퍼스 안내': 'ⅩⅠ. Giới thiệu khuôn viên trường',
 'ⅩⅡ. 학과소개': 'ⅩⅡ. Giới thiệu các ngành',

 # ── 4~5쪽 연혁
 '광주대학교': 'Đại học Gwangju',
 '김인곤 설립자': 'Người sáng lập 김인곤',
 '김혁종 총장님 취임식': 'Lễ nhậm chức Hiệu trưởng 김혁종',
 '대학의 문을 열다!': 'Mở cánh cửa đại học!',
 '“광주경상전문대학 개교”': '“Khai giảng Cao đẳng Kinh tế - Thương mại Gwangju”',
 '4년제 대학으로 도약!': 'Vươn lên thành đại học 4 năm!',
 '“광주개방대학 승격”': '“Nâng cấp thành Đại học Mở Gwangju”',
 '일반종합 대학으로 도약!': 'Vươn lên thành đại học tổng hợp!',
 '“광주대학교 탄생”': '“Đại học Gwangju ra đời”',
 '제5대 총장 김혁종 박사 취임': 'TS. 김혁종 nhậm chức Hiệu trưởng thứ 5',
 '“취업·창업중심 교육명문대학으로 도약”': '“Vươn lên thành đại học danh tiếng lấy việc làm·khởi nghiệp làm trọng tâm”',
 '꿈 미래를,': 'Ước mơ & Tương lai -',
 '너의 멋진 모습을!': 'Hình ảnh rạng rỡ của bạn!',
 '미래를 품은 당신의 빛, 기업가정신 광주대학교':
   'Ánh sáng của bạn ôm trọn tương lai, Đại học Gwangju với tinh thần Doanh Nhân',
 '김동진 총장님 취임식': 'Lễ nhậm chức Hiệu trưởng 김동진',
 '송숙남 이사장님 취임식': 'Lễ nhậm chức Chủ tịch HĐQT 송숙남',
 '제10대 총장 김동진 박사 취임': 'TS. 김동진 nhậm chức Hiệu trưởng thứ 10',
 '개교 45주년': 'Kỷ niệm 45 năm thành lập',
 '“기업가정신으로 세상을 바꿀 인재 양성”':
   '“Đào tạo nhân tài thay đổi thế giới bằng tinh thần khởi nghiệp”',
 '제5대 이사장 송숙남 교수 취임': 'GS. 송숙남 nhậm chức Chủ tịch HĐQT thứ 5',

 # ── 6~7쪽 단과대학 및 학과소개
 'HELLO': 'Chào mừng đến với',
 'CHALLENGE': 'Bứt phá cùng',
 'HAPPY': 'Hạnh phúc tại',
 '단과대학 및 학과소개': 'Các trường trực thuộc và ngành đào tạo',
 '보건복지 대학': 'Khoa Y tế\n- Phúc lợi',
 '문화산업 대학': 'Khoa Công\nnghiệp VH',
 '인문사회 과학대학': 'Khoa KH\nNhân văn XH',
 '공과 대학': 'Khoa\nKỹ thuật',
 'AI앙트십 대학': 'Khoa AI\nKhởi nghiệp',
 '보건행정학과★': 'Quản trị Y tế★',
 '반려동물보건산업학과': 'Công nghiệp Y tế Thú cưng',
 '사회복지학부': 'Phúc lợi xã hội',
 '식품영양학과 응급구조학과': 'Dinh dưỡng thực phẩm\nCấp cứu ngoại viện',
 '스포츠과학부 태권도학과': 'Khoa học thể thao\nTaekwondo',
 '뷰티미용학과★ 사진영상미디어학과 ♣': 'Làm đẹp★\nNhiếp ảnh - Truyền thông ♣',
 '시각영상디자인학과 ♣ 인테리어디자인학과 패션주얼리디자인학과':
   'Thiết kế Thị giác ♣\nThiết kế Nội thất\nThiết kế Thời trang - Trang sức',
 '항공서비스학과': 'Dịch vụ hàng không',
 '호텔조리제과제빵학과': 'Ẩm thực - Bánh Khách sạn',
 '교육상담학과 심리학과': 'Giáo dục - Tư vấn\nTâm lý học',
 '경영학과 회계세무학과': 'Quản trị kinh doanh\nKế toán - Thuế',
 '경찰행정학과 소방행정학과': 'Hành chính Cảnh sát\nHành chính PCCC',
 '무역유통학과': 'Thương mại - Phân phối',
 '문헌정보학과★': 'Thông tin - Thư viện★',
 '★ 표시: 교육인증 학과 ★ 표시: 교직 이수 가능 학과 ♣ 문화예술교육사 취득 가능 학과 AI앙트십대학: 유학생, 제복공무원, 성인학습자 교육대학':
   '★ Ngành được kiểm định giáo dục\n'
   '★ Ngành có thể học chương trình sư phạm\n'
   '♣ Ngành có thể lấy chứng chỉ Giáo dục Văn hóa Nghệ thuật\n'
   'Khoa AI Khởi nghiệp: khoa đào tạo du học sinh, công chức mặc đồng phục, người học trưởng thành',
 '2027학년도 1학기 외국인 학부 신·편입생 특별전형 모집요강':
   'Tuyển sinh đặc biệt SV nước ngoài hệ đại học - HK1 năm học 2027',
 '건축공학과': 'Kỹ thuật Kiến trúc',
 '기계자동차공학과': 'Kỹ thuật Cơ khí - Ô tô',
 '컴퓨터공학과 전기공학과 토목공학과': 'Kỹ thuật Máy tính\nKỹ thuật Điện\nKỹ thuật Xây dựng',
 '글로벌콘텐츠학부': 'Nội dung toàn cầu',
 '카카오플러스친구 @광주대학교입학상담': 'Kênh KakaoTalk @광주대학교입학상담',

 # ── 8쪽 국가지원사업
 '국가지원사업 실적': 'Thành tích các dự án nhà nước',
 '국가지원으로': 'Ngôi trường phát triển',
 '성장하는 대학!': 'cùng sự hỗ trợ từ nhà nước!',
 '고용노동부': 'Bộ Việc làm và Lao động',
 '대학일자리 플러스사업': 'Dự án Plus Việc làm Đại học',
 '사회적기업가육성사업': 'Dự án bồi dưỡng doanh nhân xã hội',
 '광주청년일자리스테이션': 'Trạm việc làm thanh niên Gwangju',
 '교육부': 'Bộ Giáo dục',
 '대학혁신지원사업 A등급': 'Dự án hỗ trợ đổi mới đại học - Hạng A',
 '지역혁신중심대학 지원사업': 'Dự án Hỗ trợ Đại học Trọng điểm Đổi mới Địa phương (RISE)',
 '대학기관평가인증대학': 'Đại học được kiểm định đánh giá cơ sở',
 '국가장학금지원대학': 'Đại học được hỗ trợ học bổng nhà nước',
 '첨단산업 인재양성 부트캠프': 'Bootcamp đào tạo nhân lực ngành công nghệ cao',
 '산업통상자원부': 'Bộ Thương mại, Công nghiệp và Năng lượng',
 '창의융합형공학인재 양성사업': 'Dự án đào tạo kỹ sư sáng tạo - liên ngành',
 '중소벤처기업부': 'Bộ Doanh nghiệp vừa và nhỏ',
 '창업보육센터운영 지원사업': 'Dự án hỗ trợ vận hành vườn ươm khởi nghiệp',
 '소상공인디지털특성화 대학사업': 'Dự án đại học đặc thù số hóa hộ kinh doanh nhỏ',

 # ── 9~12쪽 캠퍼스 라이프
 '강진 2025 향교·서원국가유산 활용사업':
   'Gangjin 2025 - Dự án phát huy di sản quốc gia Hyanggyo·Seowon',
 '함께라서 더 즐겁고, 매일매일이 새로운 우리들의': 'Vui hơn vì có nhau, mỗi ngày đều mới mẻ -',
 '캠퍼스 라이프!': 'Cuộc sống sinh viên của chúng mình!',
 '2025 외국인 유학생 제주도 문화탐방': '2025 Trải nghiệm văn hóa tại đảo Jeju dành cho Du học sinh',
 '우리들의 Global Campus Life': 'Global Campus Life\ncủa chúng mình',
 '2025 기회균형 프로그램(K-역사속으로)': '2025 Chương trình cân bằng cơ hội (Bước vào lịch sử Hàn Quốc)',
 '2026 전남 기업 탐방 및 지역 사회공헌 플로깅 봉사활동':
   '2026 Tham quan doanh nghiệp Jeonnam và hoạt động tình nguyện plogging',
 '함께라서 더 즐겁고, 특별해지는 순간들!': 'Những khoảnh khắc vui hơn, đặc biệt hơn vì có nhau!',
 '광주대학교 축제': 'Lễ hội Đại học Gwangju',
 '2025 후기 외국인 유학생 학위수여식': 'Lễ tốt nghiệp du học sinh đợt cuối năm 2025',
 '함께하는 Global Campus Story': 'Global Campus Story\ncùng nhau viết nên',
 '순창 2026 외국인 유학생 발효캠프 행사': 'Sunchang 2026 - Trại trải nghiệm thực phẩm lên men',
 '우리의 청춘이 빛나는 순간, 바로 광주대학교!':
   'Khoảnh khắc tuổi trẻ tỏa sáng, chính là Đại học Gwangju!',
 '2025 외국인 태권도 경연축제': '2025 Lễ hội thi đấu Taekwondo dành cho người nước ngoài',

 # ── 13쪽 교내 주요시설
 '광주대에서': 'Tại ĐH Gwangju',
 '너의 꿈을 펼쳐봐!': 'hãy vẽ ước mơ!',
 '교내 주요시설': 'Cơ sở chính của trường',
 '호심도서관': 'Thư viện Hosim',
 '호심기념관': 'Nhà tưởng niệm Hosim',
 '호심미술관': 'Bảo tàng mỹ thuật Hosim',
 '스마트 강의실': 'Phòng học thông minh',
 '라이티 라운지': 'Lighty Lounge',
 '셀프 스터디 공간': 'Không gian tự học',

 # ── 14쪽 전형일정·전형방법
 '전형일정': 'Lịch tuyển sinh',
 '구분': 'Hạng mục',
 '1차': 'Đợt 1', '2차': 'Đợt 2',
 '원서접수': 'Nhận hồ sơ',
 '서류심사': 'Xét hồ sơ',
 '면접심사': 'Phỏng vấn',
 '합격자 발표': 'Công bố\nkết quả',
 '등록금 납부': 'Nộp học phí',
 '표준입학허가서 발급': 'Cấp Giấy phép\nnhập học',
 '비자 신청': 'Xin visa',
 '개강': 'Khai giảng',
 '2026. 11. 11.(수) 10:00 ∼ 12. 4.(금) 17:00': '11/11/2026 (T4) 10:00 ~\n04/12 (T6) 17:00',
 '2026. 12. 14.(월) 10:00 ∼ 12. 31.(목) 17:00': '14/12/2026 (T2) 10:00 ~\n31/12 (T5) 17:00',
 '2026. 12. 7.(월) ∼ 12. 10.(목)': '07/12/2026 (T2) ~ 10/12 (T5)',
 '2027. 1. 4.(월) ∼ 1. 7.(목)': '04/01/2027 (T2) ~ 07/01 (T5)',
 '2026. 12. 15.(화) ∼ 12. 18.(금)': '15/12/2026 (T3) ~ 18/12 (T6)',
 '2027. 1. 12.(화) ∼ 1. 15.(금)': '12/01/2027 (T3) ~ 15/01 (T6)',
 '2026. 12. 23.(수)': '23/12/2026 (T4)',
 '2027. 1. 21.(목)': '21/01/2027 (T5)',
 '2027. 1. 4.(월) ∼ 1. 8.(금)': '04/01/2027 (T2) ~ 08/01 (T6)',
 '2027. 1. 25.(월) ∼ 1. 29.(금)': '25/01/2027 (T2) ~ 29/01 (T6)',
 '등록금 납부 및 제출서류 확인 후 발급': 'Cấp sau khi nộp học phí và kiểm tra hồ sơ đã nộp',
 '2027. 1월 ∼ 2월': 'Tháng 1 ~ tháng 2/2027',
 '2027. 3. 2.(화)': '02/3/2027 (T3)',
 '※ 모든 일정은 한국 시간(KST) 기준 ※ 원서 및 제출서류는 접수 마감일까지 본교에 도착한 것에 한하여 접수 ※ 아포스티유·영사확인 원본 서류는 합격 후 등록기간까지 제출 가능 ※ 면접 일시 및 방법은 지원자에게 개별 안내 ※ 세부일정은 전형 진행 상황에 따라 변동 및 추가모집 가능':
   '※ Mọi mốc thời gian theo giờ Hàn Quốc (KST)\n'
   '※ Hồ sơ chỉ được tiếp nhận nếu đến Nhà trường trước hạn chót nhận hồ sơ\n'
   '※ Bản gốc có xác nhận Apostille hoặc hợp pháp hóa lãnh sự có thể nộp đến hết thời hạn làm thủ tục đăng ký sau khi trúng tuyển\n'
   '※ Thời gian và hình thức phỏng vấn được thông báo riêng cho từng thí sinh\n'
   '※ Lịch chi tiết có thể thay đổi theo tiến độ tuyển sinh và có thể tuyển bổ sung',
 '전형방법': 'Phương thức tuyển sinh',
 '1. 전형절차': '1. Quy trình tuyển sinh',
 '입국 · 개강': 'Nhập cảnh ·\nKhai giảng',
 '2. 전형요소': '2. Tiêu chí tuyển chọn',
 '평가내용': 'Nội dung đánh giá',
 '배점': 'Điểm',
 '○ 지원자격 충족 여부, 학력·성적, 어학능력, 재정능력 확인 ○ 제출서류 진위 확인':
   '○ Kiểm tra điều kiện dự tuyển, học lực·điểm số, năng lực ngôn ngữ, năng lực tài chính\n'
   '○ Xác minh tính xác thực của hồ sơ',
 '적격 / 부적격': 'Đạt /\nKhông đạt',
 '○ 어학능력, 수학능력, 학업의지, 진로계획, 유학여건 등 종합 평가':
   '○ Đánh giá tổng hợp năng lực ngôn ngữ, năng lực học tập, ý chí học tập, kế hoạch nghề nghiệp, điều kiện du học',
 '100점': '100 điểm',
 '○ 서류심사 적격자 중 면접심사 70점 이상 득점자 선발':
   '○ Chọn trong số người đạt vòng hồ sơ và có điểm phỏng vấn từ 70 trở lên',
 '선발기준': 'Tiêu chuẩn\ntuyển chọn',
 '※ 전형료: 50,000원 (입금계좌: 광주은행 1127-020-252652 광주대학교)':
   '※ Lệ phí dự tuyển: 50.000 KRW (tài khoản: Ngân hàng Gwangju 1127-020-252652 Gwangju University)',

 # ── 15쪽 지원자격
 '지원자격': 'Điều kiện dự tuyển',
 '내용': 'Nội dung',
 '○ 부모가 모두 외국인인 외국인 ○ 이중 국적자 및 무국적자는 외국인으로 인정하지 않음':
   '○ Người nước ngoài có cha và mẹ đều là người nước ngoài\n'
   '○ Người hai quốc tịch và người không quốc tịch không được coi là người nước ngoài',
 '공통': 'Chung',
 '○ 국내외에서 우리나라 초·중등교육에 상응하는 교육과정을 전부 이수한 졸업자 및 졸업예정자':
   '○ Người đã hoàn thành toàn bộ chương trình tương đương giáo dục\n   tiểu học·trung học của Hàn Quốc, đã hoặc sắp tốt nghiệp',
 '신입학': 'Nhập học mới',
 '○ 국내외 4년제 정규대학 2년 이상 수료(예정)자 ○ 국내외 전문대학 졸업(예정)자':
   '○ Người đã (hoặc sắp) hoàn thành từ 2 năm trở lên tại đại học 4 năm\n'
   '○ Người đã (hoặc sắp) tốt nghiệp cao đẳng',
 '3학년': 'Năm 3', '4학년': 'Năm 4',
 '편입학': 'Chuyển tiếp',
 '○ 국내외 4년제 정규대학 3년 이상 수료(예정)자 ○ 국내외 전문대학 3년제 학과 졸업(예정)자':
   '○ Người đã (hoặc sắp) hoàn thành từ 3 năm trở lên tại đại học 4 năm\n'
   '○ Người đã (hoặc sắp) tốt nghiệp ngành cao đẳng hệ 3 năm',
 '○ TOPIK(TOPIK IBT 포함) 3급 이상 또는 동등 자격 취득자 (예체능 2급 이상) - 동등 자격: 세종학당 중급1 이상 수료, 사회통합프로그램 3단계 이상 이수(사전평가 61점 이상) ○ 본교 한국어 어학연수과정 1년 이상 수료 후 GU-TOPIK 3급 이상 취득자':
   '○ Có TOPIK (gồm TOPIK IBT) cấp 3 trở lên hoặc chứng chỉ tương đương\n'
   '   (khối nghệ thuật·thể dục: cấp 2 trở lên)\n'
   '   - Tương đương: hoàn thành Sejong Hakdang Trung cấp 1 trở lên,\n'
   '   hoàn thành KIIP bậc 3 trở lên (điểm sơ khảo từ 61)\n'
   '○ Người học khóa tiếng Hàn của trường từ 1 năm trở lên\n'
   '   và đạt GU-TOPIK cấp 3 trở lên',
 '한국어트랙 (자격 소지자)': 'Hệ tiếng Hàn\n(có chứng chỉ)',
 '○ 위 한국어능력 자격을 충족하지 못한 자는 이중언어과정으로 지원 가능 ○ 입학 후 본교가 지정하는 한국어 교육과정을 의무적으로 이수하여야 함 - 1년 이내에 200시간 이상의 한국어 연수를 이수하여야 함. 단, TOPIK 3급 이상 또는 이와 동등한 자격을 취득한 자는 제외 (예체능계열은 2급 이상)':
   '○ Người chưa đạt điều kiện tiếng Hàn nêu trên\n'
   '   có thể dự tuyển hệ song ngữ\n'
   '○ Sau khi nhập học bắt buộc học chương trình tiếng Hàn\n'
   '   do Nhà trường chỉ định\n'
   ' - Phải học từ 200 giờ tiếng Hàn trở lên trong vòng 1 năm.\n'
   '   Trừ người có TOPIK cấp 3 trở lên hoặc tương đương\n'
   '   (khối nghệ thuật·thể dục: cấp 2 trở lên)',
 '한국어트랙 (이중언어과정)': 'Hệ tiếng Hàn\n(song ngữ)',
 '언어능력': 'Năng lực\nngôn ngữ',
 '○ TOEFL PBT 530·CBT 210·iBT 80, IELTS 5.5, TEPS 600(NEW TEPS 330) 또는 이에 상응하는 국가공인 영어능력평가 성적 소지자 ○ 법무부 기준에 따라 영어를 모국어·공용어로 사용하는 국가의 국적자로서 해당 국가에서 중등·고등교육 이수 시 성적 제출 면제':
   '○ Có TOEFL PBT 530·CBT 210·iBT 80, IELTS 5.5,\n'
   '   TEPS 600 (NEW TEPS 330)\n'
   '   hoặc chứng chỉ tiếng Anh quốc gia tương đương\n'
   '○ Theo tiêu chuẩn Bộ Tư pháp, công dân nước dùng tiếng Anh\n'
   '   làm tiếng mẹ đẻ·ngôn ngữ chính thức và đã học trung học·\n'
   '   đại học tại nước đó được miễn nộp chứng chỉ',
 '영어트랙': 'Anh ngữ',
 '한국어트랙': 'Hàn ngữ',
 '○ TOPIK 4급 이상 또는 동등한 자격 취득 (예체능 3급 이상)':
   '○ Đạt TOPIK cấp 4 trở lên hoặc tương đương (nghệ thuật·thể dục: cấp 3 trở lên)',
 '졸업요건': 'Điều kiện\ntốt nghiệp',
 '○ 별도 어학 졸업요건 없음': '○ Không có yêu cầu ngôn ngữ riêng khi tốt nghiệp',
 '※ 어학 성적은 원서접수 마감일 기준 유효한 것만 인정 ※ 상세한 자격 요건은 본교 규정에 따름 ※ 영어트랙: 모집단위를 별도로 설정하고 입학 시 「영어능력」을 검증하여 선발하는 과정으로, 졸업을 위하여 이수하여야 하는 학점의 50% 이상이 영어로 진행되는 학사 단위를 의미':
   '※ Chỉ công nhận chứng chỉ ngôn ngữ còn hiệu lực tính đến hạn chót nhận hồ sơ\n'
   '※ Điều kiện chi tiết theo quy định của Nhà trường\n'
   '※ Hệ tiếng Anh: ngành được đặt riêng, tuyển chọn qua kiểm tra「năng lực tiếng Anh」khi nhập học;\n'
   '              từ 50% số tín chỉ tốt nghiệp trở lên được giảng dạy bằng tiếng Anh',

 # ── 16쪽 제출서류
 '제출서류': 'Hồ sơ dự tuyển',
 '순번': 'STT',
 '비고': 'Ghi chú',
 '○ 지원서, 유학계획서, 자기소개서, 유학경비 부담 서약서 ○ 개인정보 수집·이용·제공 동의서':
   '○ Đơn dự tuyển, kế hoạch học tập, bản giới thiệu bản thân, bản cam kết chi trả chi phí du học\n'
   '○ Giấy đồng ý thu thập·sử dụng·cung cấp thông tin cá nhân',
 '입학지원서 (본교 소정양식)': 'Đơn xin nhập học (mẫu của Nhà trường)',
 '여권 사본 및 여권용 사진 2매': 'Bản sao hộ chiếu và 2 ảnh thẻ',
 '○ 여권 유효기간 입학일 기준 6개월 이상': '○ Hộ chiếu còn hạn từ 6 tháng trở lên tính từ ngày nhập học',
 '본인 및 부모 신분증 사본': 'Bản sao CMND/CCCD bản thân và cha mẹ',
 '○ 본국 신분증 또는 시민권': '○ Giấy tờ tùy thân hoặc giấy chứng nhận quốc tịch nước sở tại',
 '○ 중국: 호구부 사본 (호구부 2개 이상인 경우 친족관계증명서 공증본) ○ 그 밖의 국가: 가족관계증명서 또는 출생증명서(영문)':
   '○ Trung Quốc: bản sao sổ hộ khẩu\n   (từ 2 sổ trở lên: thêm giấy chứng nhận quan hệ thân tộc công chứng)\n'
   '○ Nước khác: giấy chứng nhận quan hệ gia đình hoặc giấy khai sinh (tiếng Anh)',
 '가족관계 증명서류': 'Giấy tờ chứng minh quan hệ gia đình',
 '외국인등록증 사본': 'Bản sao thẻ cư trú (ARC)',
 '○ 국내 체류자에 한함': '○ Chỉ áp dụng với người đang cư trú tại Hàn Quốc',
 '○ (신입학) 고등학교 졸업(예정)증명서 및 전 학년 성적증명서 ○ (편입학) 전문대학 이상 졸업(학위)증명서 및 성적증명서, 4년제 대학 재학자는 수료증명서 포함 ○ 아포스티유 또는 재외공관 영사인증 원본, 중국은 학력인증보고서 ○ 접수 시 사본 제출, 원본은 합격 후 등록기간까지 제출 가능 ○ 베트남은 고등학교 졸업시험 응시 증명서로 졸업(예정)증명서 대체 가능 (졸업 후 졸업증명서 제출)':
   '○ (Nhập học mới) Bằng (hoặc giấy chứng nhận dự kiến) tốt nghiệp THPT và học bạ\n'
   '○ (Chuyển tiếp) Bằng tốt nghiệp/học vị từ cao đẳng trở lên và bảng điểm\n'
   '   (đang học đại học 4 năm: kèm giấy chứng nhận hoàn thành/quá trình học tập)\n'
   '○ Bản gốc có Apostille hoặc chứng nhận lãnh sự;\n'
   '   Trung Quốc nộp báo cáo xác minh học lực\n'
   '○ Nộp bản sao khi dự tuyển, bản gốc nộp đến hết thời hạn nhập học\n'
   '○ Việt Nam có thể thay bằng giấy chứng nhận dự thi tốt nghiệp THPT\n'
   '   (nộp bằng tốt nghiệp sau khi có)',
 '최종학교 졸업 및 성적증명서': 'Bằng tốt nghiệp và bảng điểm cấp học cao nhất',
 '○ 보증금액 16,000,000원 이상 ○ 본인 또는 부모 명의 은행 잔고증명서 (발급일로부터 30일 이내)':
   '○ Số dư bảo đảm từ 16.000.000 KRW trở lên\n○ Giấy xác nhận số dư ngân hàng đứng tên bản thân hoặc cha mẹ\n   (cấp trong vòng 30 ngày)',
 '재정보증 서류': 'Giấy tờ chứng minh tài chính',
 '○ 재직증명서: 근무처 발행 (자영업자는 사업자등록증 사본으로 갈음) ○ 수입증명서: 최근 1년간 소득금액 확인 서류 ○ 입학 지원일로부터 3개월 이내 발급분':
   '○ Giấy xác nhận công tác: do nơi làm việc cấp\n   (hộ kinh doanh: bản sao giấy phép kinh doanh)\n'
   '○ Giấy chứng minh thu nhập: tài liệu xác nhận thu nhập 1 năm gần nhất\n'
   '○ Bản cấp trong vòng 3 tháng tính từ ngày nộp hồ sơ dự tuyển',
 '부모 재직증명서 및 수입증명서': 'Giấy xác nhận công tác và thu nhập của cha mẹ',
 '○ 해당자에 한함 (TOPIK 성적증명서 등) ※ 지원하는 차수의 원서접수 시작일 기준으로 유효기간 이내여야 함':
   '○ Chỉ áp dụng với người có (chứng chỉ TOPIK...)\n※ Phải còn hiệu lực tính đến ngày bắt đầu\n   nhận hồ sơ của đợt dự tuyển',
 '어학능력 증명서': 'Chứng chỉ năng lực ngôn ngữ',
 '학력조회 동의서 (본교 양식)': 'Giấy đồng ý xác minh học lực (mẫu của trường)',
 '○ 제출서류 진위 확인용': '○ Dùng để xác minh tính xác thực của hồ sơ',
 '※ 한국어·영어 이외의 언어로 작성된 서류는 한국어 또는 영어 번역본 첨부 ※ 심사에 필요한 경우 본교가 추가 서류 요구 가능':
   '※ Giấy tờ bằng ngôn ngữ khác tiếng Hàn·tiếng Anh phải kèm bản dịch tiếng Hàn hoặc tiếng Anh\n'
   '※ Nhà trường có thể yêu cầu bổ sung giấy tờ nếu cần cho việc xét tuyển',

 # ── 17~18쪽 모집단위
 '모집단위': 'Ngành tuyển sinh',
 '1. 신입학(1학년)': '1. Nhập học mới (Năm 1)',
 '2. 편입학(3·4학년)': '2. Chuyển tiếp (Năm 3·4)',
 '대학': 'Khoa',
 '학부(과)': 'Ngành',
 '계열': 'Khối',
 '등록금(원)': 'Học phí (KRW)',
 '이중언어과정': 'Song ngữ',
 '자연': 'Tự nhiên',
 '인문사회': 'Nhân văn',
 '예체능': 'NT·Thể dục',
 '공학': 'Kỹ thuật',
 '보건 복지 대학': 'Khoa\nY tế\nPhúc lợi',
 '문화 산업 대학': 'Khoa\nCN\nVăn hóa',
 '인문 사회 과학 대학': 'Khoa\nKH\nNhân văn\nXã hội',
 'AI 앙트십대학': 'Khoa AI\nKhởi nghiệp',
 '보건행정학과': 'Quản trị Y tế',
 '식품영양학과': 'Dinh dưỡng thực phẩm',
 '스포츠과학부': 'Khoa học thể thao',
 '태권도학과': 'Taekwondo',
 '시각영상디자인학과': 'Thiết kế Thị giác',
 '인테리어디자인학과': 'Thiết kế Nội thất',
 '패션주얼리디자인학과': 'TK Thời trang - Trang sức',
 '뷰티미용학과': 'Làm đẹp',
 '사진영상미디어학과': 'Nhiếp ảnh - Truyền thông',
 '교육상담학과': 'Giáo dục - Tư vấn',
 '심리학과': 'Tâm lý học',
 '경찰행정학과': 'Hành chính Cảnh sát',
 '소방행정학과': 'Hành chính PCCC',
 '문헌정보학과': 'Thông tin - Thư viện',
 '경영학과': 'Quản trị kinh doanh',
 '회계세무학과': 'Kế toán - Thuế',
 '컴퓨터공학과': 'Kỹ thuật Máy tính',
 '전기공학과': 'Kỹ thuật Điện',
 '토목공학과': 'Kỹ thuật Xây dựng',
 '기계자동차공학부': 'Kỹ thuật Cơ khí - Ô tô',
 '보건행정학부': 'Quản trị Y tế',
 '산업디자인학과': 'Thiết kế Công nghiệp',
 '패션주얼리디자인학부': 'Thiết kế Thời trang - Trang sức',
 '사진영상학과': 'Nhiếp ảnh - Hình ảnh',
 '청소년상담·평생교육학과': 'Tư vấn TTN - GD thường xuyên',
 '건축학부': 'Kiến trúc',
 '※ 이중언어과정은 통번역기 사용 가능 ※ 등록금은 2026학년도 기준이며, 매 학년도 등록금 조정에 따라 변동 가능':
   '※ Hệ song ngữ được phép dùng máy phiên dịch\n'
   '※ Học phí theo năm học 2026, có thể thay đổi theo điều chỉnh hằng năm',

 # ── 19쪽 비자 신청·장학금
 '국내 체류자': 'Người đang ở Hàn Quốc',
 '국외 체류자': 'Người đang ở nước ngoài',
 '신청 기관': 'Nơi nộp',
 '본국 주재 대한민국 공관': 'ĐSQ/LSQ Hàn Quốc tại nước sở tại',
 '광주대학교 국제협력처': 'Phòng HTQT, ĐH Gwangju',
 '체류자격 변경 (D-2)': 'Chuyển đổi tư cách lưu trú (D-2)',
 '유학(D-2) 사증 발급': 'Cấp visa du học (D-2)',
 '신청 내용': 'Nội dung',
 '신청 시기': 'Thời điểm',
 '2027. 2월': 'Tháng 2/2027',
 '○ 등록금 납부·원본서류 확인 후 본교가 비자 서류 발송 ○ 서류 구비 후 본국 공관에 직접 신고':
   '○ Sau khi nộp học phí·xác minh bản gốc,\n   Nhà trường gửi hồ sơ xin visa\n'
   '○ Chuẩn bị đủ hồ sơ rồi nộp trực tiếp tại ĐSQ/LSQ',
 '○ 국제협력처 체류자격 변경 설명회 참석 ○ 안내에 따라 신청서류 준비':
   '○ Dự buổi hướng dẫn chuyển đổi tư cách lưu trú của Phòng HTQT\n○ Chuẩn bị hồ sơ theo hướng dẫn',
 '절차': 'Quy trình',
 '○ 체류기간 만료 전·개강 전 신청 ○ 변경 절차 완료 시까지 국내 체류':
   '○ Nộp trước khi hết hạn lưu trú·trước khai giảng\n○ Ở lại Hàn Quốc đến khi xong thủ tục',
 '유의사항': 'Lưu ý',
 '○ 입국 직후 외국인 등록': '○ Đăng ký người nước ngoài ngay sau khi nhập cảnh',
 '※ 등록금 납부자에 한하여 표준입학허가서 발급 ※ 사증(비자) 발급 지연·거부에 따른 불이익은 지원자 본인 부담':
   '※ Chỉ cấp Giấy phép nhập học cho người đã nộp học phí\n'
   '※ Thiệt hại do chậm trễ·bị từ chối cấp visa do người dự tuyển tự chịu',
 '장학금': 'Học bổng',
 '1. 신·편입생 장학금': '1. Học bổng SV mới·chuyển tiếp',
 '트랙': 'Hệ',
 '어학 성적': 'Chứng chỉ ngôn ngữ',
 '수업료 감면': 'Miễn giảm học phí',
 '한국어트랙 및 이중언어과정': 'Hệ tiếng Hàn\nvà\nhệ song ngữ',
 'TOPIK 3급': 'TOPIK cấp 3', 'TOPIK 4급': 'TOPIK cấp 4',
 'TOPIK 5급': 'TOPIK cấp 5', 'TOPIK 6급': 'TOPIK cấp 6',
 '※ 입학 학기 1회 지급': '※ Cấp 1 lần vào học kỳ nhập học',
 '2. 재학생 장학금': '2. Học bổng sinh viên đang học',
 '종류': 'Loại',
 '기준': 'Tiêu chuẩn',
 '혜택': 'Mức hưởng',
 '공인언어능력 장학금': 'HB năng lực\nngôn ngữ',
 '수업료 20% 감면': 'Giảm 20% học phí',
 '수업료 30% 감면': 'Giảm 30% học phí',
 '수업료 40% 감면': 'Giảm 40% học phí',
 '수업료 50% 감면': 'Giảm 50% học phí',
 '성적우수장학금': 'HB thành tích\nxuất sắc',
 '직전 학기 평점평균 4.00 ∼ 4.29': 'Điểm TB học kỳ trước 4.00 ~ 4.29',
 '직전 학기 평점평균 4.30 이상': 'Điểm TB học kỳ trước từ 4.30',
 '300,000원': '300.000 KRW',
 '500,000원': '500.000 KRW',
 '※ 성적우수장학금은 4.5 만점 기준, 학년 구분 없이 직전 학기 성적으로 지급 ※ 어학 성적은 등록금 고지서 발급일 기준 유효기간 이내의 것만 인정 ※ 선발기준 및 금액은 매 학년도 시행계획과 본교 「장학금 지급에 관한 시행세칙」에 따라 변동 가능':
   '※ Học bổng thành tích tính theo thang 4.5, không phân biệt năm học, dựa trên điểm học kỳ trước\n'
   '※ Chỉ công nhận chứng chỉ ngôn ngữ còn hiệu lực tính đến ngày phát hành phiếu thu học phí\n'
   '※ Tiêu chuẩn xét và mức học bổng có thể thay đổi theo kế hoạch từng năm học và\n'
   '  「Quy định chi tiết về cấp học bổng」của Nhà trường',

 # ── 20~21쪽 기숙사·기타사항
 '기숙사': 'Ký túc xá',
 '1. 안내': '1. Hướng dẫn chung',
 '○ 신·편입생은 기숙사 또는 외부 거주 중 선택 가능 ○ 입사 신청 시 「결핵검사확인서」 제출 ○ 신·편입생은 1일 1식 이상 의무식 (최소 1식 식비 반드시 납부) ○ 입사자는 사생수칙(기숙사 홈페이지 게시)을 준수하여야 하며, 위반 시 벌점 부과 및 강제퇴사 가능':
   '○ Sinh viên mới·chuyển tiếp có thể chọn ở ký túc xá hoặc ở ngoài\n'
   '○ Khi đăng ký ở phải nộp「Giấy xác nhận xét nghiệm lao」\n'
   '○ Bắt buộc ăn tối thiểu 1 bữa/ngày (phải nộp tiền ăn ít nhất 1 bữa)\n'
   '○ SV ở KTX phải tuân thủ nội quy KTX (đăng trên website KTX); vi phạm có thể bị trừ điểm phạt và buộc rời KTX',
 '2. 기간 및 비용': '2. Thời gian và chi phí',
 '○ 기간: 2027년 2월말 입국 시 ∼ 2027. 8. 27.(금)':
   '○ Thời gian: từ khi nhập cảnh cuối tháng 2/2027 ~ 27/8/2027 (T6)',
 '관리비 (180일 기준)': 'Phí quản lý (tính 180 ngày)',
 '식비 (130일 기준, 1식 4,500원)': 'Tiền ăn (tính 130 ngày, 4.500 KRW/bữa)',
 '2인실': 'Phòng 2', '3인실': 'Phòng 3', '4인실': 'Phòng 4',
 '1일 1식': '1 bữa/ngày', '1일 2식': '2 bữa/ngày', '1일 3식': '3 bữa/ngày',
 '585,000원': '585.000 KRW', '1,306,800원': '1.306.800 KRW',
 '1,119,600원': '1.119.600 KRW', '1,170,000원': '1.170.000 KRW',
 '889,200원': '889.200 KRW', '1,755,000원': '1.755.000 KRW',
 '※ 2인실·3인실은 잔여 객실 범위 내에서만 신청 가능하며, 초과 시 신청 불가 ※ 최소 1일 1식 식비(585,000원) 의무 납부, 식당 현장 구매 시 1식 5,500원 ※ 식당은 주말 및 명절 연휴 미운영 ※ 식수 변경은 개강 초 식수변경기간에만 가능하며, 이후 변경·환불 불가 (일정 추후 공지) ※ 기간은 학사일정에 따라 변경 가능하며, 이에 따라 관리비·식비도 변동 가능':
   '※ Phòng 2·3 người chỉ đăng ký được trong phạm vi phòng còn trống; vượt quá sẽ không nhận\n'
   '※ Bắt buộc nộp tiền ăn tối thiểu 1 bữa/ngày (585.000 KRW); mua trực tiếp tại nhà ăn là 5.500 KRW/bữa\n'
   '※ Nhà ăn không hoạt động vào cuối tuần và ngày lễ\n'
   '※ Chỉ được đổi số bữa ăn trong thời gian đổi bữa đầu học kỳ; sau đó không đổi·không hoàn tiền\n'
   '※ Thời gian có thể thay đổi theo lịch học, kéo theo phí quản lý·tiền ăn cũng có thể thay đổi',
 '3. 입사절차': '3. Quy trình vào ký túc xá',
 '기숙사 선택': 'Chọn KTX', '입사 신청': 'Đăng ký ở', '기숙사비 납부': 'Nộp phí KTX',
 '호실 발표': 'Công bố phòng', '입사': 'Vào ở',
 '○ 입사 신청: 기숙사 홈페이지 → 신·편입생 입사신청(생년월일 로그인) → 신청서 작성(결핵검사확인서 첨부) ○ 국외 체류 유학생은 국제협력처를 통하여 입사신청서를 작성·제출 ○ 1지망 인실 우선 배정, 미배정 시 잔여 객실에 한하여 2·3·4지망 순으로 배정 ○ 기숙사비 납부: 홈페이지에서 고지서 출력(우편 미발송) 후 광주은행 또는 가상계좌 입금 ○ 납부기간 내 미납 시 불합격 처리, 납부 후 인실 변경 불가 ○ 호실 발표 및 세부 일정은 기숙사 홈페이지 공지 및 합격자 개별 안내':
   '○ Đăng ký ở: trang web KTX → Đăng ký cho SV mới·chuyển tiếp (đăng nhập bằng ngày sinh)\n'
   '   → Điền đơn (kèm giấy xác nhận xét nghiệm lao)\n'
   '○ Du học sinh đang ở nước ngoài điền·nộp đơn qua Phòng Hợp tác Quốc tế\n'
   '○ Ưu tiên xếp theo nguyện vọng 1; nếu chưa được xếp thì xếp theo nguyện vọng 2·3·4 trong số phòng còn trống\n'
   '○ Nộp phí KTX: in phiếu thu từ trang web (không gửi bưu điện) rồi nộp qua Ngân hàng Gwangju hoặc tài khoản ảo\n'
   '○ Không nộp trong thời hạn sẽ bị loại; sau khi nộp không được đổi loại phòng\n'
   '○ Kết quả phòng và lịch chi tiết đăng trên trang web KTX và thông báo riêng cho người được chọn',
 '4. 생활 안내': '4. Hướng dẫn sinh hoạt',
 '○ 준비물: 신분증, 침구류, 세면도구, 개인 생활용품 ○ 반입 금지: TV, 전열 취사도구, 인화성 물질, 애완동물, 도박성 오락기구, 과도 등 ○ 생활수칙: 건물 내 흡연(전자담배 포함) 엄금, 22시 이후 정숙, 01:00 ∼ 05:00 출입 전면 폐쇄 ○ 중도퇴사: 퇴사 3일 전까지 포털시스템에서 퇴사신청서 작성 후 사감 확인 ○ 환불: 관리비는 기숙사 규정에 따라 차등 정산, 식비는 잔여일수 중 5일을 제외한 일수 기준 환불 ○ 중도퇴사자는 해당 학기 및 계절학기 재입사 불가 ○ 공동생활 에티켓 준수 (생활관 홈페이지 참조) ○ 객실 내 누전차단기 멀티콘센트 사용, 문어발식 콘센트 연결 금지 ○ 유학생 조리실 사용 후 정리정돈 및 위생·청결 유지 ○ 문의: 기숙사 행정실 062-670-2803 / https://dorm.gwangju.ac.kr':
   '○ Cần mang theo: giấy tờ tùy thân, chăn gối, đồ vệ sinh cá nhân, đồ dùng cá nhân\n'
   '○ Cấm mang vào: TV, dụng cụ nấu ăn bằng điện, vật dễ cháy, thú cưng, dụng cụ cờ bạc, dao gọt...\n'
   '○ Nội quy: nghiêm cấm hút thuốc (kể cả thuốc lá điện tử) trong tòa nhà, giữ yên lặng sau 22 giờ, đóng cửa 01:00 ~ 05:00\n'
   '○ Rời KTX giữa chừng: điền đơn trên hệ thống cổng thông tin trước 3 ngày và được quản lý KTX xác nhận\n'
   '○ Hoàn tiền: phí quản lý quyết toán theo quy định KTX; tiền ăn hoàn theo số ngày còn lại trừ đi 5 ngày\n'
   '○ Người rời KTX giữa chừng không được vào lại trong học kỳ đó và học kỳ hè/đông\n'
   '○ Tuân thủ phép ứng xử trong sinh hoạt tập thể (xem trang web KTX)\n'
   '○ Trong phòng phải dùng ổ cắm có cầu dao chống rò điện; cấm cắm nối nhiều ổ điện\n'
   '○ Sau khi dùng bếp dành cho du học sinh phải dọn dẹp và giữ vệ sinh·sạch sẽ\n'
   '○ Liên hệ: Văn phòng KTX 062-670-2803 / https://dorm.gwangju.ac.kr',
 '기타사항': 'Các vấn đề khác',
 '1. 학사 일정': '1. Lịch học',
 '○ 개강일: 2027. 3. 2.(화) ○ 신·편입생 오리엔테이션: 2027년 2월 말 (세부 일정 개별 안내)':
   '○ Ngày khai giảng: 02/3/2027 (T3)\n○ Định hướng SV mới·chuyển tiếp: cuối tháng 2/2027 (lịch chi tiết thông báo riêng)',
 '2. 수강신청': '2. Đăng ký môn học',
 '○ 상담: 오리엔테이션 이후 소속 학부(과) 상담을 거쳐 수강신청 ○ 방법: 광주대학교 포털시스템에서 온라인 신청 ○ 수강신청에 관련한 내용은 본교 학칙에 따름':
   '○ Tư vấn: sau buổi định hướng, đăng ký môn học sau khi tư vấn với ngành chủ quản\n'
   '○ Cách thức: đăng ký trực tuyến trên hệ thống cổng thông tin ĐH Gwangju\n'
   '○ Các nội dung liên quan đến đăng ký môn học theo học quy của Nhà trường',
 '3. 국민건강보험': '3. Bảo hiểm y tế quốc dân',
 '○ 가입: 국내에서 외국인등록을 마치면 국민건강보험 지역가입자로 자동 가입 ○ 보험료: 가입자는 매월 보험료를 납부하여야 하며, 체납 시 비자 연장 등 각종 체류허가가 제한됨 ○ 자격 유지: 유학생은 재학 기간 동안 국민건강보험과 민간보험 자격을 모두 유지하여야 함':
   '○ Tham gia: sau khi đăng ký người nước ngoài tại Hàn Quốc sẽ tự động tham gia BHYT quốc dân theo khu vực\n'
   '○ Phí bảo hiểm: phải đóng hằng tháng; nếu nợ phí sẽ bị hạn chế gia hạn visa và các loại phép lưu trú\n'
   '○ Duy trì: du học sinh phải duy trì cả BHYT quốc dân và bảo hiểm tư nhân trong suốt thời gian học',

 # ── 22쪽 유의사항
 '1. 지원자는 두 개 이상의 모집단위에 중복 지원 불가 2. 원서의 기재 사항은 모두 정확히 입력하여야 하며, 입력 착오·누락·오기 및 제출서류 미비로 발생하는 불이익은 지원자 본인 부담 3. 기재 사항이 사실과 다르거나 입학사정에 중대한 영향을 미칠 사항을 사전에 고지하지 않은 경우 합격 취소 4. 입학사정에 사용된 전형자료에 주요 사항의 누락·허위·부정이 확인될 경우 입학 전후를 불문하고 합격 및 입학 취소, 재학 중이라도 부정한 방법으로 입학한 사실이 드러나면 입학 허가 취소 5. 제4호에 따라 입학 허가가 취소된 경우 납부한 등록금은 반환하지 않음 6. 입학성적 및 평가 내용은 공개하지 않음 7. 제출한 원서 및 서류는 합격 여부와 관계없이 반환하지 않으므로, 비자 신청 등에 필요한 서류는 별도 준비 필요 8. 필수 제출서류를 기한 내 제출하지 않을 경우 면접 대상에서 제외하고 불합격 처리하며, 합격 후 확인된 경우 합격(입학) 무효 처리 9. 졸업예정증명서 제출자는 입학 전까지 졸업증명서를 제출하여야 함 10. 원서접수가 완료(전형료 결제 및 입금)된 후에는 지원을 취소할 수 없으며 전형료는 반환하지 않음 11. 등록기간 내 등록금 미납 시 합격 취소 12. 등록을 포기하려는 경우 학기 개시일 7일 전까지 국제협력처에 등록 포기 의사를 통보 13. 복수 대학 합격 시 1개 대학에만 등록하여야 하며, 이중학적은 금지되므로 학기 개시일(2027. 3. 2.) 이전에 타 대학 학적을 정리하여야 함 (위반 시 입학 취소) 14. 사증(비자) 발급 거부 또는 체류자격 변경 불허로 입국하지 못한 경우 입학 허가 취소, 등록금은 본교 규정에 따라 반환 15. 신입생은 입학 후 첫 학기 휴학 불가 16. 원서접수 후 TOPIK 급수 상승 시 면접심사 전까지 성적증명서를 제출하여야 장학금 산정에 반영 17. 번역공증·아포스티유·영사확인 등 인증 절차는 해당 발급기관에 문의 18. 등록금 및 장학금은 본교 규정에 따름 19. 연락처는 전형 기간 중 연락 가능한 것으로 정확히 기재하여야 하며, 연락처 오류로 인한 안내 미수신의 불이익은 지원자 본인 부담 20. 본 요강의 국문본과 다국어 번역본의 내용이 서로 다를 경우 국문본을 우선 적용 21. 본 요강에 명시되지 않은 사항은 본교 학사 관련 규정 및 「외국인 유학생 입학 시행세칙」에 따르며, 그 밖의 사항은 국제협력처가 정함 22. 문의: 062-670-2855(중국), 2779(베트남), 2569(몽골 및 기타 국가), 2858(영어)':
   '1. Thí sinh không được dự tuyển đồng thời từ hai đơn vị tuyển sinh trở lên\n'
   '2. Mọi thông tin trong đơn phải khai chính xác; thiệt hại do khai sai·thiếu sót·nhầm lẫn và hồ sơ\n'
   '    không đầy đủ do thí sinh tự chịu\n'
   '3. Nếu thông tin khai không đúng sự thật, hoặc không báo trước những điều ảnh hưởng lớn đến\n'
   '    việc xét tuyển, kết quả trúng tuyển sẽ bị hủy\n'
   '4. Nếu phát hiện hồ sơ xét tuyển có thiếu sót, khai man hoặc gian lận ở các nội dung trọng yếu\n'
   '    thì sẽ bị hủy kết quả trúng tuyển và hủy nhập học bất kể trước hay sau khi nhập học; kể cả khi\n'
   '    đang theo học, nếu phát hiện nhập học bằng phương thức gian lận thì sẽ bị hủy giấy phép nhập học\n'
   '5. Trường hợp bị hủy giấy phép nhập học theo khoản 4, học phí đã nộp không được hoàn lại\n'
   '6. Không công bố điểm xét tuyển và nội dung đánh giá\n'
   '7. Đơn và hồ sơ đã nộp không hoàn trả bất kể kết quả, vì vậy hãy chuẩn bị riêng giấy tờ cần\n'
   '    cho việc xin visa\n'
   '8. Không nộp hồ sơ bắt buộc đúng hạn sẽ bị loại khỏi danh sách phỏng vấn và coi như trượt;\n'
   '    nếu phát hiện sau khi trúng tuyển thì kết quả (nhập học) bị vô hiệu\n'
   '9. Người nộp giấy chứng nhận dự kiến tốt nghiệp phải nộp bằng tốt nghiệp trước khi nhập học\n'
   '10. Sau khi hoàn tất nộp hồ sơ (đã thanh toán lệ phí) thì không được hủy và lệ phí không hoàn lại\n'
   '11. Không nộp học phí trong thời hạn sẽ bị hủy trúng tuyển\n'
   '12. Nếu muốn từ bỏ đăng ký nhập học, phải báo cho Phòng HTQT trước ngày bắt đầu học kỳ 7 ngày\n'
   '13. Nếu trúng tuyển nhiều trường chỉ được nhập học 1 trường; cấm hai học tịch (học song song hai trường), phải xóa\n'
   '      ở trường khác trước ngày bắt đầu học kỳ (02/3/2027) (vi phạm sẽ bị hủy nhập học)\n'
   '14. Nếu không nhập cảnh được do bị từ chối cấp visa hoặc không được chuyển đổi tư cách lưu trú\n'
   '      thì hủy nhập học, học phí hoàn theo quy định của Nhà trường\n'
   '15. Sinh viên mới không được bảo lưu trong học kỳ đầu tiên\n'
   '16. Nếu TOPIK tăng cấp sau khi nộp hồ sơ, phải nộp chứng chỉ trước vòng phỏng vấn mới được xét học bổng\n'
   '17. Các thủ tục chứng thực như dịch công chứng·Apostille·hợp pháp hóa lãnh sự xin liên hệ cơ quan cấp\n'
   '18. Học phí và học bổng theo quy định của Nhà trường\n'
   '19. Thông tin liên lạc phải ghi chính xác và liên lạc được trong thời gian tuyển sinh; thiệt hại do\n'
   '      sai thông tin dẫn đến không nhận được thông báo do thí sinh tự chịu\n'
   '20. Nếu bản tiếng Hàn và bản dịch các ngôn ngữ khác khác nhau, áp dụng bản tiếng Hàn\n'
   '21. Những điều không nêu trong thông báo này theo các quy định liên quan đến học vụ của Nhà trường và「Quy định chi tiết\n'
   '      về nhập học của du học sinh」; các vấn đề khác do Phòng HTQT quyết định\n'
   '22. Liên hệ: 062-670-2855 (Trung Quốc), 2779 (Việt Nam), 2569 (Mông Cổ và các nước khác), 2858 (tiếng Anh)',

 # ── 23쪽 캠퍼스 안내
 '캠퍼스 안내': 'Giới thiệu khuôn viên trường',
 '※ 건물 위치 및 내부 VR 보기: https://www.gwangju.ac.kr/page/?site=pvr&mn=871 ※ 주소: (61743) 전남광주통합특별시 남구 효덕로 277 광주대학교 국제협력처':
   '※ Vị trí tòa nhà và xem VR bên trong: https://www.gwangju.ac.kr/page/?site=pvr&mn=871\n'
   '※ Địa chỉ: (61743) Phòng Hợp tác Quốc tế, ĐH Gwangju, 277 Hyodeok-ro, Nam-gu, Jeonnam-Gwangju',
 '문의처': 'Liên hệ',
 '언어 · 국가': 'Ngôn ngữ · Quốc gia',
 '전화번호': 'Số điện thoại',
 '중국': 'Tiếng Trung',
 '베트남': 'Tiếng Việt',
 '영어': 'Tiếng Anh',
 '몽골 및 기타 국가': 'Mông Cổ và các nước khác',
}

import vi_ug2
T.update(vi_ug2.T)
import vi_ug3
T.update(vi_ug3.T)
import vi_ug4
T.update(vi_ug4.T)
import vi_ug5
T.update(vi_ug5.T)

# ── 2026-12-02 보정: 표시·연락처 삭제와 이름 로마자 (fix_ug.py)
import fix_ug, kname
T.update(fix_ug.table('vi'))
T = {k: kname.fix(v) for k, v in T.items()}   # 값에 남은 한글 사람이름만 로마자로
# 광주은행의 영문 이름은 Kwangju Bank 다
T = {k: v.replace('Ngân hàng Gwangju', 'Ngân hàng Kwangju') for k, v in T.items()}


# ── 검수 메모(2026-12-07) 56번: 29쪽 4번 칸은 '수상 이력' 이 아니라 국제교류 내용이다.
#    국문 열쇠가 5번 칸과 똑같아 자리로 집어 따로 적는다.
OVER = {
 ('ug', 29, 17): 'Hợp tác quốc tế · Giao lưu',
 # 9쪽 'HAPPY' 자리는 오른쪽에서 장식 가로줄이 글자 한가운데로 들어온다 — 두 칸으로 나눠 적는다
 ('ug', 9, 0): 'Hạnh phúc',
 ('ug', 9, 1): 'tại Đại học Gwangju',
}
