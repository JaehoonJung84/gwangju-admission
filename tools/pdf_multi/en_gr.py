# -*- coding: utf-8 -*-
"""대학원 모집요강(4단 리플렛) — 영문 대역.

en_gr_base.py(11월 영문본에서 가져온 274개)에 이번 판에서 새로 생긴 것들을 더한다.
용어는 11월 영문본을 그대로 따른다.
"""
import en_gr_base
import kname

T = dict(en_gr_base.T)

T.update({
 # ── 표지
 '2027학년도 전기 광주대학교': '2027 Spring Semester, Gwangju University',
 '외국인 신·편입생 특별전형 모집요강':
   'Special Admission for International\nFreshmen and Transfer Students',
 '대학원': 'Graduate',

 # ── 모집단위에서 빠져 있던 것
 '영어트랙': 'English Track',
 '식품영양,커피산업융합': 'Food & Nutrition,\nCoffee Industry Convergence',
 '보건의료관리, 의료경영': 'Health Care Mgmt.,\nMedical Management',
 '한국어교육': 'Korean Language Education',

 # ── 4. 사회복지전문대학원 (이번 판에 새로 들어간 표)
 '4. 사회복지전문대학원 석·박사과정':
   '4. Graduate School of Social Welfare - Master’s and Doctoral Programs',
 '모집인원': 'Quota',
 '과정': 'Program',
 '이중언어 과정': 'Bilingual\nProgram',
 '신입': 'New',
 '편입': 'Transfer',
 '사회복지학과': 'Social Welfare',
 '사회복지정책, 사회복지실천방법': 'Social Welfare Policy,\nSocial Work Practice',
 '사회복지정책·행정, 정신보건·의료복지, 노인·가족복지, 아동·청소년복지, 재활·장애인복지':
   'Social Welfare Policy & Administration, Mental Health & Medical Welfare,\n'
   'Welfare for Older Adults & Families, Child & Youth Welfare,\n'
   'Rehabilitation & Disability Welfare',
 '25명': '25', '11명': '11', '10명': '10', '3명': '3',

 # ── 비자 신청
 '○ 등록금 납부·원본서류 확인 후 본교가 비자 서류 발송 ○ 서류 구비 후 본국 공관에 직접 신청':
   '○ After tuition payment and verification of the originals, the University sends the visa documents\n'
   '○ Apply in person at the Korean mission in your country once the documents are ready',

 # ── 기숙사 (4단 리플렛은 글머리 ○ 가 벡터 점이라 열쇠에 없다)
 '기간: 2027년 2월말 입국 시 ∼ 2027. 8. 27.(금)':
   'Period: from arrival in late February 2027 to 2027. 8. 27.(Fri)',
 '국외 체류 유학생은 국제협력처를 통하여 입사신청서를 작성·제출 1지망 인실 우선 배정, 미배정 시 잔여 객실에 한하여 2·3·4지망 순으로 배정 기숙사비 납부: 홈페이지에서 고지서 출력(우편 미발송) 후 광주은행 또는 가상계좌 입금 납부기간 내 미납 시 불합격 처리, 납부 후 인실 변경 불가 호실 발표 및 세부 일정은 기숙사 홈페이지 공지 및 합격자 개별 안내':
   'Students residing abroad submit the application through the Office of International Affairs\n'
   'First-choice room types are assigned first; if unassigned, rooms are allocated in the order of second, third and fourth choice within the rooms available\n'
   'Payment: print the invoice from the website (it is not mailed) and pay at Gwangju Bank or to the virtual account\n'
   'Failure to pay within the payment period results in rejection; the room type cannot be changed after payment\n'
   'Room assignments and detailed dates are announced on the dormitory website and individually',
 '중도퇴사자는 해당 학기 및 계절학기 재입사 불가 공동생활 에티켓 준수 (생활관 홈페이지 참조) 객실 내 누전차단기 멀티콘센트 사용, 문어발식 콘센트 연결 금지 유학생 조리실 사용 후 정리정돈 및 위생·청결 유지':
   'Students who withdraw early may not move in again during the same semester or the seasonal session\n'
   'Observe the etiquette of communal living (see the dormitory website)\n'
   'Use power strips with earth-leakage breakers in the rooms; daisy-chaining outlets is prohibited\n'
   'Keep the international students’ kitchen tidy, hygienic and clean after use',
 '문의: 기숙사 행정실 062-670-2803 / https://dorm.gwangju.ac.kr':
   'Inquiries: Dormitory Office 062-670-2803 / https://dorm.gwangju.ac.kr',

 # ── 기타사항
 '개강일: 2027. 3. 2.(화)': 'First day of class: 2027. 3. 2.(Tue)',
 '신·편입생 오리엔테이션: 2027년 2월 말 (세부 일정 개별 안내)':
   'Orientation for entering students: late February 2027 (details announced individually)',
 '수업연한: 석사학위과정 2년(24학점), 박사학위과정 2년(36학점) 석사학위 취득 방법: 「석사학위논문작성」과 「학위청구논문대체제도」 중 선택':
   'Duration: Master’s 2 years (24 credits), Doctoral 2 years (36 credits)\n'
   'Master’s degree: choose between writing a thesis and the thesis-substitute coursework scheme',
 '졸업 어학요건: TOPIK 4급 이상 또는 동등한 자격 취득':
   'Graduation language requirement: TOPIK Level 4 or higher, or an equivalent qualification',
 '상담: 오리엔테이션 이후 소속 학과 주임교수 상담을 거쳐 수강신청 방법: 광주대학교 포털시스템에서 온라인 신청':
   'Advising: register for courses after consulting the chair of your department following the orientation\n'
   'Method: online through the Gwangju University portal system',
})

# ── 좁은 칸에 맞춘 줄임말. 영어는 한국어보다 길어 모집단위 표(칸 폭 57~86pt)에서
#    그대로 쓰면 5pt 아래로 줄어든다. 뜻이 상하지 않는 선에서 줄였다.
T.update({
 '이중언어과정': 'Bilingual',
 '이중언어 과정': 'Bilingual',
 '물류유통경영학과': 'Logistics Mgmt.',
 '물류유통경영': 'Logistics',
 '호텔관광경영학과': 'Hotel & Tourism',
 '호텔관광경영': 'Hotel Tourism',
 '호텔외식조리학과': 'Hotel Culinary Arts',
 '호텔외식조리': 'Hotel Culinary',
 '인문사회': 'Hum.·Soc.',
 '문헌정보학과': 'Library & Info.',
 '문헌정보': 'Library Info.',
 '도시재생·부동산학과': 'Urban & Real Estate',
 '도시재생, 부동산': 'Urban, Realty',
 '정보통신공학과': 'Info. & Comm. Eng.',
 '정보통신': 'Info. & Comm.',
 '미래융합기술공학과': 'Future Conv. Tech.',
 '방재안전공학과': 'Disaster Safety Eng.',
 '방재안전공학': 'Disaster Safety',
 '식품영양,커피산업융합': 'Food & Nutrition,\nCoffee Industry',
 '경영학과': 'Business Admin.',
 '회계, 세무': 'Accounting, Tax',
 '유아교육학과': 'Early Childhood',
 '유아교육': 'Early Childhood',
 '한국어문화교육콘텐츠학과': 'Korean Lang. Culture',
 '한국어문화교육, 문화교육콘텐츠': 'Korean Lang. Culture,\nCulture Edu. Contents',
 '에너지융합, 기계자동차융합': 'Energy Conv.,\nMech.·Auto Conv.',
 '경찰·사법·행정학과': 'Police, Law, Adm.',
 '경찰, 법, 행정': 'Police, Law,\nAdministration',
 '광·정보통신공학과': 'Photonics & ICT Eng.',
 '광통신, 정보통신': 'Photonics,\nICT',
 '임상언어치료학과': 'Speech Therapy',
 '몽골 및 기타 국가': 'Mongolian & Others',
 '산학협동재단장학': 'Industry Coop.',
 '석사': 'MA', '박사': 'PhD',
 '신입학': 'New', '편입학': 'Trans.',
 '신입': 'New', '편입': 'Tr.',
 '서류심사': 'Screening',
 '합격자 발표': 'Results',
 '표준입학허가서 발급': 'Admission Letter',
 '개강': 'Classes Begin',

 # ── 빽빽한 칸: 줄 수를 지키려면 줄마다 90자 안으로 줄여야 한다
 '○ 위 한국어능력 자격을 충족하지 못한 자는 이중언어과정으로 지원 가능 ○ 입학 후 본교가 지정하는 한국어 교육과정을 의무적으로 이수하여야 함 - 1년 이내에 200시간 이상의 한국어 연수를 이수하여야 함. 단, TOPIK 3급 이상 또는 이와 동등한 자격을 취득한 자는 제외(예체능계열은 2급 이상)':
   '○ Applicants not meeting the Korean requirement may apply for the Bilingual Program\n'
   '○ After admission, the Korean courses designated by the University are compulsory\n'
   '   - At least 200 hours within one year, except holders of TOPIK Level 3 or\n'
   '   equivalent (Level 2 for Arts & P.E.)',
 '입사 신청: 기숙사 홈페이지 → 신·편입생 입사신청(생년월일 로그인) → 신청서 작성(결핵검사확인서 첨부)':
   'Apply on the dormitory website (log in with date of birth); attach the TB test certificate',
 '국외 체류 유학생은 국제협력처를 통하여 입사신청서를 작성·제출 1지망 인실 우선 배정, 미배정 시 잔여 객실에 한하여 2·3·4지망 순으로 배정 기숙사비 납부: 홈페이지에서 고지서 출력(우편 미발송) 후 광주은행 또는 가상계좌 입금 납부기간 내 미납 시 불합격 처리, 납부 후 인실 변경 불가 호실 발표 및 세부 일정은 기숙사 홈페이지 공지 및 합격자 개별 안내':
   'Students abroad apply through the Office of International Affairs\n'
   'First-choice room type assigned first; otherwise 2nd/3rd/4th choice as rooms allow\n'
   'Payment: print the invoice from the website (not mailed) and pay at Gwangju Bank\n'
   'Late payment results in rejection; the room type cannot be changed after payment\n'
   'Room assignments and dates: dormitory website and individual notice',
 '준비물: 신분증, 침구류, 세면도구, 개인 생활용품 반입 금지: TV, 전열 취사도구, 인화성 물질, 애완동물, 도박성 오락기구, 과도 등 생활수칙: 건물 내 흡연(전자담배 포함) 엄금, 22시 이후 정숙, 01:00 ∼ 05:00 출입 전면 폐쇄 중도퇴사: 퇴사 3일 전까지 포털시스템에서 퇴사신청서 작성 후 사감 확인 환불: 관리비는 기숙사 규정에 따라 차등 정산, 식비는 잔여일수 중 5일을 제외한 일수 기준 환불':
   'What to bring: ID, bedding, toiletries, personal items\n'
   'Prohibited: TVs, electric cookers, flammables, pets, gambling devices, knives, etc.\n'
   'House rules: no smoking (incl. e-cigarettes); quiet after 22:00; doors shut 01:00-05:00\n'
   'Early withdrawal: file the form on the portal 3 days ahead, confirmed by the supervisor\n'
   'Refunds: fee settled per dormitory rules; meals refunded for remaining days less 5',
 '중도퇴사자는 해당 학기 및 계절학기 재입사 불가 공동생활 에티켓 준수 (생활관 홈페이지 참조) 객실 내 누전차단기 멀티콘센트 사용, 문어발식 콘센트 연결 금지 유학생 조리실 사용 후 정리정돈 및 위생·청결 유지':
   'Early leavers may not move in again that semester or the seasonal session\n'
   'Observe communal-living etiquette (see the dormitory website)\n'
   'Use power strips with earth-leakage breakers; no daisy-chaining\n'
   'Keep the international students\u2019 kitchen tidy and clean after use',
 '가입: 국내에서 외국인등록을 마치면 국민건강보험 지역가입자로 자동 가입 보험료: 가입자는 매월 보험료를 납부하여야 하며, 체납 시 비자 연장 등 각종 체류허가가 제한됨 자격 유지: 유학생은 재학 기간 동안 국민건강보험과 민간보험 자격을 모두 유지하여야 함':
   'Enrollment: after alien registration you join National Health Insurance automatically\n'
   'Premiums: pay monthly; arrears restrict visa extension and other residence permits\n'
   'Maintenance: keep both National Health Insurance and private insurance while enrolled',
})

# ── 제출서류 표의 이름 칸은 폭 102pt(24자)에 한 줄짜리 행이 많다. 짧게 쓴다.
T.update({
 '입학지원서 (본교 소정양식)': 'Application form',
 '여권 사본 및 여권용 사진 2매': 'Passport copy + 2 photos',
 '본인 및 부모 신분증 사본': 'Applicant & parents’ ID',
 '가족관계 증명서류': 'Family relationship docs',
 '외국인등록증 사본': 'Alien Registration Card',
 '전적 대학(원) 졸업(예정)증명서': 'Previous university\ndiploma',
 '전적 대학(원) 성적증명서': 'Previous university\ntranscript',
 '석사학위 논문 요약본': 'Master’s thesis summary',
 '재정보증 서류': 'Financial guarantee',
 '부모 재직증명서 및 수입증명서': 'Parents’ job & income',
 '공인 어학성적표': 'Language score report',
 # 표 칸 안에서 두 줄이 되면 아랫줄을 덮는다 — 한 줄로
 '식품영양,커피산업융합': 'Food & Nutrition, Coffee',
 '광통신, 정보통신': 'Photonics, ICT',
 '한국어문화교육, 문화교육콘텐츠': 'Korean Culture Edu.',
 '경영학과': 'Business Admin.',
 '문화콘텐츠학과': 'Cultural Contents',
 # 전형절차 흐름 상자(폭 50pt 안팎)
 '기숙사 선택': 'Select',
 '입사 신청': 'Apply',
 '기숙사비 납부': 'Pay fees',
 '호실 발표': 'Room',
 '입사': 'Move in',
})

T.update({
 '영어트랙': 'English',
 '자연과학': 'Nat. Science',
 '자연 과학': 'Nat.' + chr(10) + 'Science',
 '협동과정': 'Inter-disc.',
 '단독과정': 'Single Dept.',
})

# 2026-12-03: 한 줄짜리 칸에 두 줄로 들어가 괘선을 넘던 것 (대학원 2쪽)
T['경찰, 법, 행정'] = 'Police, Law, Adm.'

T = {k: kname.fix(v) for k, v in T.items()}
