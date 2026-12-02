# -*- coding: utf-8 -*-
"""학부 영문판 칸 맞추기 — tight.py 가 6pt 아래로 줄어든다고 알려준 칸만 줄여 쓴다.

줄바꿈을 직접 넣은 것은 칸 너비에 맞춰 줄을 고정하기 위한 것이다.
"""
NL = chr(10)

T = {
 # ── 4~6쪽
 '대학의 문을 열다!': 'A full university!',
 '일반종합 대학으로 도약!': 'Now a comprehensive university!',
 '2027학년도 1학기 외국인 학부 신·편입생 특별전형 모집요강':
   '2027 Spring International Undergraduate Admission',

 # ── 5쪽 표어 (두 줄이 겹치지 않게)
 '꿈 미래를,': 'Your dream,',
 '너의 멋진 모습을!': 'your finest self!',

 '1. 지원자는 두 개 이상의 모집단위에 중복 지원 불가 2. 원서의 기재 사항은 모두 정확히 입력하여야 하며, 입력 착오·누락·오기 및 제출서류 미비로 발생하는 불이익은 지원자 본인 부담 3. 기재 사항이 사실과 다르거나 입학사정에 중대한 영향을 미칠 사항을 사전에 고지하지 않은 경우 합격 취소 4. 입학사정에 사용된 전형자료에 주요 사항의 누락·허위·부정이 확인될 경우 입학 전후를 불문하고 합격 및 입학 취소, 재학 중이라도 부정한 방법으로 입학한 사실이 드러나면 입학 허가 취소 5. 제4호에 따라 입학 허가가 취소된 경우 납부한 등록금은 반환하지 않음 6. 입학성적 및 평가 내용은 공개하지 않음 7. 제출한 원서 및 서류는 합격 여부와 관계없이 반환하지 않으므로, 비자 신청 등에 필요한 서류는 별도 준비 필요 8. 필수 제출서류를 기한 내 제출하지 않을 경우 면접 대상에서 제외하고 불합격 처리하며, 합격 후 확인된 경우 합격(입학) 무효 처리 9. 졸업예정증명서 제출자는 입학 전까지 졸업증명서를 제출하여야 함 10. 원서접수가 완료(전형료 결제 및 입금)된 후에는 지원을 취소할 수 없으며 전형료는 반환하지 않음 11. 등록기간 내 등록금 미납 시 합격 취소 12. 등록을 포기하려는 경우 학기 개시일 7일 전까지 국제협력처에 등록 포기 의사를 통보 13. 복수 대학 합격 시 1개 대학에만 등록하여야 하며, 이중학적은 금지되므로 학기 개시일(2027. 3. 2.) 이전에 타 대학 학적을 정리하여야 함 (위반 시 입학 취소) 14. 사증(비자) 발급 거부 또는 체류자격 변경 불허로 입국하지 못한 경우 입학 허가 취소, 등록금은 본교 규정에 따라 반환 15. 신입생은 입학 후 첫 학기 휴학 불가 16. 원서접수 후 TOPIK 급수 상승 시 면접심사 전까지 성적증명서를 제출하여야 장학금 산정에 반영 17. 번역공증·아포스티유·영사확인 등 인증 절차는 해당 발급기관에 문의 18. 등록금 및 장학금은 본교 규정에 따름 19. 연락처는 전형 기간 중 연락 가능한 것으로 정확히 기재하여야 하며, 연락처 오류로 인한 안내 미수신의 불이익은 지원자 본인 부담 20. 본 요강의 국문본과 다국어 번역본의 내용이 서로 다를 경우 국문본을 우선 적용 21. 본 요강에 명시되지 않은 사항은 본교 학사 관련 규정 및 「외국인 유학생 입학 시행세칙」에 따르며, 그 밖의 사항은 국제협력처가 정함 22. 문의: 062-670-2855(중국), 2779(베트남), 2569(몽골 및 기타 국가), 2858(영어)':
   "1. Applicants may not apply to more than one program." + NL +
   "2. Entries must be accurate; errors or missing papers are the applicant’s loss." + NL +
   "3. Admission is cancelled for false entries or undisclosed material matters." + NL +
   "4. If the documents used for the decision contain omission, falsehood or fraud, admission is cancelled, before or after enrolment, and the permit revoked." + NL +
   "5. Tuition already paid is not refunded where the permit is revoked under 4." + NL +
   "6. Admission scores and evaluation details are not disclosed." + NL +
   "7. Documents submitted are not returned; prepare visa documents separately." + NL +
   "8. Missing the document deadline means rejection; if found later, void." + NL +
   "9. A certificate of expected graduation must be followed by the graduation one." + NL +
   "10. Once the fee is paid, neither the application nor the fee can be withdrawn." + NL +
   "11. Admission is cancelled if tuition is not paid within the period." + NL +
   "12. To give up a place, notify the Office of International Affairs 7 days ahead." + NL +
   "13. Those admitted to more than one university may enrol at only one; dual enrolment is banned, so close any other record before 2027. 3. 2." + NL +
   "14. If a visa is refused or a change of status not permitted, the permit is revoked and tuition is refunded under University regulations." + NL +
   "15. New students may not take a leave of absence in their first semester." + NL +
   "16. If a TOPIK level rises after application, submit the score report before the interview for it to count towards the scholarship." + NL +
   "17. For notarization, apostille or consular authentication, ask the issuer." + NL +
   "18. Tuition and scholarships follow University regulations." + NL +
   "19. Contact details must be accurate and reachable throughout the admission period; applicants bear any loss from notices not received." + NL +
   "20. Where the Korean text and a translation differ, the Korean text prevails." + NL +
   "21. Matters not specified here follow the University’s academic regulations and the Rules on Admission of International Students; the OIA decides the rest." + NL +
   "22. Inquiries: 062-670-2855 (Chinese), 2779 (Vietnamese), 2569 (Mongolian and other countries), 2858 (English)",


 # ── 6~7쪽 단과대학 칸(w91)은 두 줄뿐이라 'College of'를 뺀다
 '보건복지 대학': 'Health &' + NL + 'Welfare',
 '문화산업 대학': 'Culture' + NL + 'Industry',
 '인문사회 과학대학': 'Humanities' + NL + '& Soc. Sci.',
 '공과 대학': 'Engineering',
 'AI앝트십 대학': 'AI' + NL + 'Entrepreneurship',

 # ── 11쪽 사진 설명
 '광주대학교 축제': 'Campus' + NL + 'festival',

 # ── 15쪽 편입 자격
 '○ 국내외 4년제 정규대학 2년 이상 수료(예정)자 ○ 국내외 전문대학 졸업(예정)자':
   '○ Completed 2+ years at a 4-year university' + NL
   + '○ Junior college graduate (or expected)',
 '○ 국내외 4년제 정규대학 3년 이상 수료(예정)자 ○ 국내외 전문대학 3년제 학과 졸업(예정)자':
   '○ Completed 3+ years at a 4-year university' + NL
   + '○ Graduate of a 3-year junior college program',

 # ── 17~18쪽 모집단위 표
 'AI 앙트십대학': 'AI' + NL + 'Entrepre-' + NL + 'neurship',
 '인문사회': 'Hum.·Soc.',
 '공학': 'Eng.',
 '이중언어과정': 'Bilingual',

 # ── 19쪽 비자·장학
 '○ 등록금 납부·원본서류 확인 후 본교가 비자 서류 발송 ○ 서류 구비 후 본국 공관에 직접 신고':
   '○ GU sends visa papers after' + NL
   + '   tuition payment & doc check' + NL
   + '○ Apply at the Korean embassy',
 '○ 체류기간 만료 전·개강 전 신청 ○ 변경 절차 완료 시까지 국내 체류':
   '○ Apply before stay expiry/classes' + NL
   + '○ Remain in Korea until completed',
 '성적우수장학금': 'Merit' + NL + 'Scholarship',

 # ── 24쪽 보건행정
 '국가시험에 응시할 수 있으며, 학과에서 국가시험 대비 특강을 운영합니다.':
   'students, may sit the national licensing exam; the department runs a prep course.',
 '③ 세계 어디서나 통하는 국제 표준 교육 : WHO 국제질병분류(ICD), 국제 표준 임상용어체계(SNOMED CT) 등':
   '③ Global standards: you learn disease classification and terminology to',
 '코디네이터, 병원 원무·보험심사 부서,외국인 환자 유치업체, 보건의료 IT·데이터 기업':
   'patient coordinators, billing and insurance' + NL
   + 'review teams, medical tourism, health IT',

 # ── 26쪽 식품영양
 '- 영양사 취업 : CJ 프레시웨어, 신세계푸드, 풀무원 FNC, 푸디스트, 한방병원, 대한요양병원, 구림공업':
   '- Dietitians: CJ Freshway, Shinsegae Food, Pulmuone FNC, Foodist, hospitals,',

 # ── 27쪽 반려동물
 '- 동물병원 진료보조 및 동물관리 업무 - 반려동물 미용실 및 애견미용 전문업체 취업 - 반려견 훈련소 및 행동교정 전문업체 취업 - 반려동물 유치원 및 호텔 취업 - 반려동물용품 제조·유통·판매업체 취업 - 펫푸드 및 동물사료 제조·판매업체 취업':
   '- Veterinary assistance and animal care' + NL
   + '- Pet grooming salons and businesses' + NL
   + '- Dog training and behaviour correction' + NL
   + '- Pet day-care centres and hotels' + NL
   + '- Pet product making and distribution' + NL
   + '- Pet food manufacture and sales',

 # ── 30쪽 시각영상디자인
 '2026 G-Star 게임 및 디지털콘텐츠 박람회': 'G-Star 2026 content expo',

 # ── 31쪽 인테리어디자인
 'Trimble SketchUp Certification(국제기술자격), ATC 캐드마스터1급(한국ATC센터), CAT CAD실무능력평가 (한국생산성본부), GTQ/GTQi(포토샵/일러스트/ 인디자인그래픽기술자격), ACP Photoshop/Illustrator (어도비 국제공인자격), KOSID 실내디자이너 자격시험 등':
   'Trimble SketchUp Certification,' + NL
   + 'ATC CAD Master L1, CAT CAD assessment,' + NL
   + 'GTQ/GTQi (Photoshop, Illustrator,' + NL
   + 'InDesign), ACP Photoshop/Illustrator,' + NL
   + 'KOSID Interior Designer examination',

 # ── 32쪽 패션주얼리 (아래 칸과 겹치지 않게 3줄로)
 '디자인론, 패션테크니컬디자인, 라이노CAD, 패션액세서리디자인, IT융합제품개발, 메타버스 3D패션쇼, 패션마케팅, 귀금속창업실무':
   'Design Theory, Technical Design, Rhino CAD,' + NL
   + 'Accessory Design, IT Convergence Products,' + NL
   + 'Metaverse 3D Show, Marketing, Jewellery',

 'GTQ그래픽기술자격(포토샵, 일러스트, 인디자인)':
   'GTQ (Photoshop/Illustrator/InDesign)',

 # ── 34쪽 사진영상미디어
 '호리존·자연광 스튜디오, 흑백 암실, iMac·Mac Studio 편집실과 시네마 카메라·조명·3D 스캐너를 활용해 제작 경험을 넓힙니다. 재학생 전용 예약 시스템으로 실습실과 기자재를 이용합니다.':
   'Cyclorama and daylight studios, a darkroom, Mac editing rooms, cinema cameras,' + NL
   + 'lighting and a 3D scanner; students book rooms and gear themselves.',
 '디지털영상사진편집실': 'Digital editing room',

 # ── 35쪽 항공서비스
 '1학년: 승무원이미지메이킹, 항공영어1·2, 서비스롤플레이, 항공관광학원론, 항공객실서비스론,':
   'Year 1: Image Making, Aviation English 1·2, Service Role Play,',
 '항공여행지리, 항공객실서비스실무':
   'Aviation & Tourism, Cabin Service Theory, Geography, Cabin Practice',
 '2학년: 항공식음료론, 항공중국어, 항공식음료실무, 항공일본어, 글로벌서비스매너, 항공사경영론,':
   'Year 2: Inflight F&B, Aviation Chinese, F&B Practice, Aviation Japanese,',
 '서비스롤플레이, 항공예약, 항공영어3·4':
   'Global Manners, Airline Mgmt., Role Play, Reservation, Aviation English 3·4',
 '로열브루나이항공 승무원 체험교육': 'Royal Brunei crew training',
 '광주공항 항공기 사고수습 훈련': 'Airport accident drill',

 # ── 36쪽 호텔조리
 '국제요리대회 우승': 'Culinary contest win',

 # ── 38쪽 교육상담
 '필수 국가자격증 : 3급청소년상담사, 2급청소년지도사, 2급평생교육사 추천 민간자격증 : 1급상담심리지도사, 2급모래상자상담사, 진로상담사, 1급레크레이션지도사,':
   'Required: Youth Counselor L3, Youth Worker L2, Lifelong Educator L2' + NL
   + 'Recommended: Counseling Psych. L1, Sandtray L2, Career Counselor,',

 # ── 39쪽 심리학
 '1학년: 심리학개론,성격심리학,발달심리학,미술치료, (진로탐색, 진로설계) 2학년: 이상심리학, 상담심리학, 상담실습, 학습심리학, 사회심리학, 직업심리학, 심리통계1,':
   'Year 1: Intro to Psychology, Personality, Development, Art Therapy' + NL
   + 'Year 2: Abnormal, Counseling, Learning, Social, Vocational Psych., Stats 1,',
 '3학년: 심리치료및실습, 심리검사, 임상심리학, 임상현장실습1, 집단상담1, 집단상담2, 가족상담,':
   'Year 3: Psychotherapy, Testing, Clinical Psych., Practicum 1, Group Couns. 1·2,',

 # ── 41쪽 소방행정
 '- 소방시설 점검·유지관리 업체 - 소방설비 설계·시공·감리 업체 - 기업·공장·대형 건물의 소방·안전관리 부서':
   '- Fire facility inspection firms' + NL
   + '- Fire system design & supervision' + NL
   + '- Fire safety teams in companies',
 '소방학교, 소방안전 체험관 현장 실습': 'Fire academy practice',

 # ── 42쪽 문헌정보
 '입학담당': 'Contact' + NL + 'Info',

 # ── 44쪽 회계세무
 '한국세무사회 현장견학': 'Visit to the Korean Tax' + NL + 'Accountants Association',

 # ── 45쪽 무역유통
 '- 국가공인 : 물류관리사, 유통관리사, 관세사(전문직), 국제무역사 - 실무인증 : 국제무역사, 무역영어, 전자상거래관리사, 원산지관리사, 보세사 - IT/언어 : 컴퓨터활용능력, ERP정보관리사, TOEIC/오픽(OPIc)':
   '- National: Logistics, Distribution, Customs Broker, Trade Specialist' + NL
   + '- Practice: Trade Specialist, Trade English, E-commerce, Origin, Bonded Goods' + NL
   + '- IT/Language: Computer Proficiency, ERP Information Manager, TOEIC/OPIc',
 '- 대기업 및 유통사 : CJ대한통운, 쿠팡(로지스틱스), BGF리테일(CU), GS리테일, ㈜하림, SPC그룹 등 - 무역 및 물류 전문기업 : 올리브영, 현대글로비즈, 롯대글로벌로지스(주), 영원무역, 동원F&B, 세방(주),':
   '- Retail: CJ Logistics, Coupang, BGF Retail, GS Retail, Harim, SPC Group' + NL
   + '- Trade/logistics: Olive Young, Hyundai Glovis, Lotte Logistics, Youngone,',

 # ── 46쪽 건축공학
 '- 건축구조 및 설계 : 건축구조학, 철골구조설계, 건축재료역학, 건축구조역학 - 건축시공 및 건설관리 : 건축시공, 건축공정관리, 건설관리, 건설안전관리 - 건축설비 및 환경 : 건축전기설비, 건축기계설비, 건축환경공학, 친환경건축':
   '- Structures: Building Structures, Steel Design, Mechanics of Materials' + NL
   + '- Construction: Building Construction, Scheduling, Construction & Safety Mgmt.' + NL
   + '- Services: Electrical & Mechanical, Building Environment, Green Building',
 '건축공학과 김권희 및 김건휘 학생 대상 수상':
   'Grand Prize: Kim Gwon-hui and' + NL + 'Kim Geon-hwi',

 # ── 48쪽 전기공학
 '국가 기술 자격증 취득 프로그램': 'Certificate program',

 # ── 49쪽 토목공학
 '한국산업인력공단의 기사시험과목(상하수도공학, 수리수문학, 응용역학, 철콘 및 PSC강구조, 측량학, 토질및기초, 토목시공학)과 건설기본수학(수학을 처음부터), 토목공학개론(건설산업 이해하기)을 통한 기초 교육':
   'Foundations in the HRDK engineer exam subjects (Water Supply & Sewerage,' + NL
   + 'Hydraulics, Applied Mechanics, RC & PSC Structures, Surveying, Soil Mechanics,' + NL
   + 'Construction) plus Basic Construction Maths and Intro to Civil Engineering',
 '베트남 교통 통신 대학 교류회': 'UTC Vietnam exchange',
 '히로시마대학 교류회': 'Hiroshima Univ. exchange',

 # ── 50쪽 기계자동차
 '[기계·제조·설계 분야]': '[Mechanical & design]',
 '[측정·품질·안전 분야]': '[Quality & safety]',
 '- 일반기계기사/산업기사 - 기계설계기사/산업기사 - 금형기사/산업기사 - 용접기사/산업기사 - 정밀측정기사/산업기사 - 생산자동화기사/산업기사 - 설비보전기사/산업기사 - 품질경영기사/산업기사 - 컴퓨터응용가공기사/산업기사':
   '- General Machinery' + NL
   + '- Machine Design' + NL
   + '- Mould Engineer' + NL
   + '- Welding Engineer' + NL
   + '- Precision Measurement' + NL
   + '- Production Automation' + NL
   + '- Equipment Maintenance' + NL
   + '- Quality Management' + NL
   + '- Computer-Aided Machining',

 # ── 52쪽 글로벌콘텐츠
 '다양한 한국문화와 콘텐츠 체험': 'Korean culture and' + NL + 'content experience',
 '기업가 연계 현장학습': 'Learning with' + NL + 'entrepreneurs',
 '전공 소개 세미나': 'Major seminar',
}
