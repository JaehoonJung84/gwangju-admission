# -*- coding: utf-8 -*-
"""어학연수 모집요강 — 영문 대역.

mk_en_kl.py 가 만든다(열쇠는 keys_kl.txt 에서 그대로 가져온다).
용어는 검수 완료된 학부·대학원 영문본을 따른다.
"""

T = {
 '2027학년도 광주대학교':
   '2027 Academic Year, Gwangju University',
 '어학연수생 모집요강':
   'Admission Guide',
 '한국어 연수과정':
   'Korean Language',
 '과정 안내':
   'Program Overview',
 '광주대학교 한국어 연수과정은 한국어 교사 자격을 갖춘 강사진이 듣기·말하기·읽기·쓰기를 집중적으로 가르치는 과정입니다. 유학생의 실제 언어능력을 높여 한국어능력시험(TOPIK) 자격을 취득하고, 학부·대학원 진학을 위한 한국어 기초를 다지는 데 목적이 있습니다.':
   'The Korean Language Program of Gwangju University is taught by certified Korean language teachers, with intensive work on listening, speaking, reading and writing. It aims to raise practical language ability so that students can earn a TOPIK grade and build the Korean needed for undergraduate or graduate study.',
 '1. 운영 방식':
   '1. How the Program Runs',
 '1년 4학기제(봄·여름·가을·겨울), 학기당 10주 200시간 과정 주 5일(월∼금), 1일 4시간 수업 (1교시 50분 기준), 공휴일 휴무 수준별 반 편성 (초급 · 중급 · 고급) 읽기 · 쓰기 · 듣기 · 말하기 · 어휘 · 문법 등 종합 교육':
   'Four terms a year (spring · summer · autumn · winter), 10 weeks and 200 hours per term\n5 days a week (Mon-Fri), 4 hours a day (50 minutes per period), closed on public holidays\nClasses by level (beginner · intermediate · advanced)\nIntegrated teaching of reading · writing · listening · speaking · vocabulary · grammar',
 '2. 특징':
   '2. Features',
 '우수한 한국어 강사진 (한국어 교사 자격증 소지) 다양한 국가 출신 유학생이 함께 수학 교내 기숙사 입사 가능 문화체험 기회 제공 (유적지 답사, 한국 전통문화 체험, K-POP 배우기 등)':
   'Excellent Korean teaching staff (certified Korean language teachers)\nStudents from many different countries study together\nOn-campus dormitory available\nCultural experiences offered (heritage site visits, Korean traditional culture, K-POP, etc.)',
 '3. 시간표':
   '3. Timetable',
 '중급 · 고급':
   'Intermediate · Advanced',
 '교시':
   'Period',
 '시간':
   'Time',
 '월':
   'Mon',
 '화':
   'Tue',
 '수':
   'Wed',
 '목':
   'Thu',
 '금':
   'Fri',
 '어휘/문법':
   'Voc./Gram.',
 '듣기':
   'Listening',
 '1교시':
   '1st',
 '2교시':
   '2nd',
 '회화':
   'Speaking',
 '읽기':
   'Reading',
 '쓰기':
   'Writing',
 '3교시':
   '3rd',
 '상담':
   'Counseling',
 '4교시':
   '4th',
 '초급':
   'Beginner',
 '※ 시간표는 반 편성 및 강의 운영 사정에 따라 변경될 수 있음':
   '※ The timetable may change with class placement and teaching arrangements',
 '운영일정':
   'Academic Calendar',
 '학기':
   'Term',
 '운영기간':
   'Period',
 '수업시수':
   'Class hours',
 '2027. 3. 2.(화) ∼ 2027. 5. 11.(화)':
   '2027. 3. 2.(Tue) ~ 2027. 5. 11.(Tue)',
 '10주 (200시간)':
   '10 weeks (200 hours)',
 '봄학기':
   'Spring',
 '2027. 5. 25.(화) ∼ 2027. 8. 3.(화)':
   '2027. 5. 25.(Tue) ~ 2027. 8. 3.(Tue)',
 '여름학기':
   'Summer',
 '가을학기':
   'Autumn',
 '2027. 9. 1.(수) ∼ 2027. 11. 12.(금)':
   '2027. 9. 1.(Wed) ~ 2027. 11. 12.(Fri)',
 '2027. 11. 22.(월) ∼ 2028. 2. 1.(화)':
   '2027. 11. 22.(Mon) ~ 2028. 2. 1.(Tue)',
 '겨울학기':
   'Winter',
 '※ 운영기간은 예정이며 본교 학사일정에 따라 변경될 수 있고, 공휴일 및 휴업일은 수업하지 않음 ※ 어학연수생은 4학기(1년) 등록을 원칙으로 함':
   '※ The periods are provisional and may change with the academic calendar; no classes on holidays\n※ Language training students must, as a rule, register for four terms (one year)',
 '전형일정':
   'Admission Schedule',
 '구분':
   'Category',
 '일정':
   'Date',
 '비고':
   'Remarks',
 '입학원서 접수':
   'Application period',
 '2026. 11. 30.(월) ∼ 12. 11.(금)':
   '2026. 11. 30.(Mon) ~ 12. 11.(Fri)',
 '2026. 12. 14.(월) ∼ 12. 24.(목)':
   '2026. 12. 14.(Mon) ~ 12. 24.(Thu)',
 '서류 및 면접 심사':
   'Screening & interview',
 '합격자 발표':
   'Announcement of Results',
 '2026. 12. 28.(월)':
   '2026. 12. 28.(Mon)',
 '개별 통보':
   'Individual notice',
 '수업료 납부':
   'Tuition payment',
 '2027. 1. 4.(월) ∼ 1. 15.(금)':
   '2027. 1. 4.(Mon) ~ 1. 15.(Fri)',
 '2027. 1. 18.(월) ∼ 1. 22.(금)':
   '2027. 1. 18.(Mon) ~ 1. 22.(Fri)',
 '표준입학허가서 발급':
   'Standard Admission Letter',
 '2027. 2. 22.(월) ∼ 3. 5.(금)':
   '2027. 2. 22.(Mon) ~ 3. 5.(Fri)',
 '2027. 3. 8.(월) ∼ 3. 19.(금)':
   '2027. 3. 8.(Mon) ~ 3. 19.(Fri)',
 '2027. 3. 22.(월)':
   '2027. 3. 22.(Mon)',
 '2027. 3. 29.(월) ∼ 4. 9.(금)':
   '2027. 3. 29.(Mon) ~ 4. 9.(Fri)',
 '2027. 4. 12.(월) ∼ 4. 16.(금)':
   '2027. 4. 12.(Mon) ~ 4. 16.(Fri)',
 '2027. 5. 31.(월) ∼ 6. 11.(금)':
   '2027. 5. 31.(Mon) ~ 6. 11.(Fri)',
 '2027. 6. 14.(월) ∼ 6. 25.(금)':
   '2027. 6. 14.(Mon) ~ 6. 25.(Fri)',
 '2027. 6. 28.(월)':
   '2027. 6. 28.(Mon)',
 '2027. 7. 5.(월) ∼ 7. 16.(금)':
   '2027. 7. 5.(Mon) ~ 7. 16.(Fri)',
 '2027. 7. 19.(월) ∼ 7. 23.(금)':
   '2027. 7. 19.(Mon) ~ 7. 23.(Fri)',
 '2027. 8. 23.(월) ∼ 9. 3.(금)':
   '2027. 8. 23.(Mon) ~ 9. 3.(Fri)',
 '2027. 9. 6.(월) ∼ 9. 17.(금)':
   '2027. 9. 6.(Mon) ~ 9. 17.(Fri)',
 '2027. 9. 20.(월)':
   '2027. 9. 20.(Mon)',
 '2027. 9. 27.(월) ∼ 10. 8.(금)':
   '2027. 9. 27.(Mon) ~ 10. 8.(Fri)',
 '2027. 10. 11.(월) ∼ 10. 15.(금)':
   '2027. 10. 11.(Mon) ~ 10. 15.(Fri)',
 '※ 모든 일정은 한국 시간(KST) 기준이며, 수업료 납부는 개강 45일 전까지 완료 ※ 원서 및 제출서류는 접수 마감일까지 본교에 도착한 것에 한하여 접수 ※ 면접 일시·방법은 개별 안내하며, 세부일정은 전형 진행 상황에 따라 변동 및 추가모집 가능':
   '※ All dates are Korea Standard Time (KST); tuition must be paid 45 days before classes begin\n※ Applications and documents are accepted only if they reach the University by the closing date\n※ Interview dates are notified individually; details may change and extra rounds are possible',
 '전형방법':
   'Admission Procedures',
 '1. 전형절차':
   '1. Admission Process',
 '입학원서 교부':
   'Get the form',
 '서류 제출':
   'Submit documents',
 '서류심사':
   'Document Screening',
 '면접심사':
   'Interview',
 '비자 신청 · 입국':
   'Visa & entry',
 '※ 신청 방법: 방문 · 우편 · 이메일 ※ 한국어연수(D-4) 사증이 발급되지 않을 경우 합격 취소':
   '※ How to apply: in person · by post · by e-mail\n※ Admission is cancelled if the Korean language training (D-4) visa is not issued',
 '2. 전형요소':
   '2. Evaluation',
 '평가내용':
   'Evaluation Content',
 '결과':
   'Result',
 '○ 지원자격 충족 여부, 학력·성적, 재정능력 확인 ○ 제출서류 진위 확인':
   '○ Check of eligibility, academic record and financial capability\n○ Verification of the submitted documents',
 '적격 / 부적격':
   'Pass / Fail',
 '○ 한국어 학습 의지, 학업계획, 태도, 유학여건 등 종합 평가 ○ 현지 면접 또는 온라인(화상) 면접':
   '○ Motivation, study plan, attitude, study conditions\n○ On-site or online (video) interview',
 '○ 서류심사 및 면접심사 결과를 종합하여 선발 ○ 수학능력 또는 재정능력이 부족하다고 판단되는 경우 선발하지 않음':
   '○ Selection on the combined results of the document screening and the interview\n○ Applicants judged to lack academic or financial capability are not selected',
 '선발기준':
   'Selection Criteria',
 '지원자격':
   'Eligibility',
 '내용':
   'Requirements',
 '○ 부모가 모두 외국인인 외국인 ○ 이중 국적자 및 무국적자는 외국인으로 인정하지 않음':
   '○ Foreign nationals whose parents are both foreign nationals\n○ Dual nationals and stateless persons are not recognized as foreign nationals',
 '공통':
   'General',
 '○ 국내 또는 외국에서 고등학교 과정 이상을 졸업한 자 또는 이와 동등한 학력을 소지한 자 - 졸업예정자 포함 (입학 전까지 졸업증명서 제출)':
   '○ Graduates of high school or above in Korea or abroad, or an equivalent qualification\n- Prospective graduates included (certificate to be submitted before admission)',
 '학력':
   'School',
 '○ 한국어연수(D-4) 사증 발급이 가능한 자 - 국내 체류자는 한국어연수(D-4)로 체류자격 변경이 가능한 자':
   '○ Those eligible for a Korean language training (D-4) visa\n- Applicants already in Korea must be able to change their status to D-4',
 '체류자격':
   'Status',
 '등록기간':
   'Terms',
 '○ 어학연수생은 4학기(1년) 등록 필수':
   '○ Language training students must register for four terms (one year)',
 '※ 한국어능력은 입학 요건이 아니며, 반 편성을 위하여 입학 후 배치고사를 실시 ※ 상세한 자격 요건은 본교 규정 및 법무부 지침에 따름':
   '※ Korean proficiency is not an admission requirement; a placement test after admission assigns classes\n※ Detailed requirements follow University regulations and Ministry of Justice guidelines',
 '제출서류':
   'Required Documents',
 '순번':
   'No.',
 '○ 지원서, 유학계획서, 자기소개서, 유학경비 부담 서약서 ○ 개인정보 수집·이용·제공 동의서':
   '○ Application, study plan, self-introduction, financial affidavit\n○ Consent to collection and use of personal information',
 '입학지원서 (본교 소정양식)':
   'Application form\n(University format)',
 '여권 사본 및 여권용 사진 5매':
   'Copy of passport and\n5 passport photos',
 '○ 여권 유효기간 입학일 기준 6개월 이상':
   '○ Passport valid for at least six months from the date of admission',
 '본인 및 부모 신분증 사본':
   'Copies of the applicant’s\nand parents’ ID cards',
 '○ 본국 신분증 또는 시민권':
   '○ National ID card or certificate of citizenship',
 '○ 중국: 호구부 사본 (호구부 2개 이상인 경우 친족관계증명서 공증본) ○ 그 밖의 국가: 아래 「국가별 가족관계 입증서류」 참조':
   '○ China: household register copy (notarized kinship if two or more)\n○ Other countries: see the table below',
 '가족관계 증명서류':
   'Proof of family relationship',
 '외국인등록증 사본':
   'Copy of Alien\nRegistration Card',
 '○ 국내 체류자에 한함':
   '○ Only for applicants residing in Korea',
 '○ 고등학교 이상 졸업(예정)증명서 및 성적증명서 ○ 아포스티유 또는 재외공관 영사인증 원본, 중국은 학력인증보고서 ○ 접수 시 사본 제출, 원본은 합격 후 납부기간까지 제출 가능':
   '○ Graduation (or expected) certificate and transcript\n○ Apostille or consular authentication; China: credential report\n○ Copies at application; originals by the payment deadline',
 '최종학교 졸업 및 성적증명서':
   'Graduation certificate and\ntranscript (last school)',
 '○ 보증금액 8,000,000원 이상 ○ 본인 또는 부모 명의 은행 잔고증명서 (발급일로부터 30일 이내)':
   '○ Guaranteed amount of KRW 8,000,000 or more\n○ Bank balance of the applicant or a parent (within 30 days)',
 '재정보증 서류':
   'Financial guarantee\ndocuments',
 '○ 재직증명서: 근무처 발행 (자영업자는 사업자등록증 사본으로 갈음) ○ 수입증명서: 최근 1년간 소득금액 확인 서류 ○ 부동산 보유증명서 등 재산 관련 서류 첨부 가능':
   '○ Employment certificate (or a business registration)\n○ Income: documents showing income for the last year\n○ Property documents, such as real-estate holdings, may be added',
 '부모 재직증명서 및 수입증명서':
   'Parents’ employment and\nincome certificates',
 '한국어능력시험(TOPIK) 성적증명서':
   'TOPIK score report',
 '○ 해당자에 한함':
   '○ Only for those who have one',
 '※ 한국어·영어 이외의 언어로 작성된 서류는 한국어 또는 영어 번역공증본 첨부 ※ 심사에 필요한 경우 본교가 추가 서류 요구 가능 ※ 제출한 서류는 합격 여부와 관계없이 반환하지 않음':
   '※ Documents in a language other than Korean or English need a notarized Korean or English translation\n※ The University may request additional documents if they are needed for screening\n※ Submitted documents are not returned, whether or not the applicant is accepted',
 '국가별 가족관계 입증서류':
   'Family relationship documents by country',
 '국가':
   'Country',
 '호구부':
   'Household register (Hukou)',
 '중국':
   'China',
 '호적부(So Ho Khau) 또는 출생증명서(Giay Khai sinh)':
   'Household register (So Ho Khau) or birth certificate (Giay Khai sinh)',
 '베트남':
   'Vietnam',
 '몽골':
   'Mongolia',
 '친족관계증명서':
   'Certificate of kinship',
 '필리핀':
   'Philippines',
 'Family Certificate 전머덜타 (Janmadarta,जन्मदर्ता) 빠울러 서티피케이트':
   'Family Certificate\nJanmadarta\nPaula Certificate',
 '파키스탄':
   'Pakistan',
 '네팔':
   'Nepal',
 '스리랑카':
   'Sri Lanka',
 '가족관계증명서(잉타웅수사옌)':
   'Family certificate (Ein Thaung Su Sayin)',
 '미얀마':
   'Myanmar',
 '가족관계증명서(KARTU KELUARGA)':
   'Family certificate (KARTU KELUARGA)',
 '인도네시아':
   'Indonesia',
 '점머 까꺼즈 또는 점마 싸이드티켓':
   'Jonmo Kagoj or Jonmo Sheet Ticket',
 '방글라데시':
   'Bangladesh',
 '키르기스스탄 · 카자흐스탄 · 우즈베키스탄 ·우크라이나 · 태국':
   'Kyrgyzstan · Kazakhstan ·\nUzbekistan · Ukraine · Thailand',
 '출생증명서':
   'Birth certificate',
 '※ 위 표에 없는 국가는 해당 국가의 가족관계를 확인할 수 있는 공적 서류를 제출':
   '※ For a country not listed above, submit an official document proving the family relationship',
 '연수비':
   'Program Fees',
 '1. 납부 비용':
   '1. Fees Payable',
 '금액':
   'Amount',
 '수업료':
   'Tuition',
 '1,200,000원 (1학기)':
   'KRW 1,200,000 (one term)',
 '1년 4학기 기준 4,800,000원':
   'KRW 4,800,000 for four terms',
 '약 200,000원 (1년)':
   'About KRW 200,000 (one year)',
 '국민건강보험 가입 전 실비보험':
   'Before National Health Insurance',
 '보험료':
   'Insurance',
 '약 5,000,000원 (1년)':
   'About KRW 5,000,000 (one year)',
 '기숙사 비용 별도':
   'Dormitory costs not included',
 '합 계':
   'Total',
 '※ 수업료는 2026학년도 기준이며, 매 학년도 조정에 따라 변동 가능 ※ 기숙사 입사 시 관리비 및 식비는 별도 (「10. 기숙사」 참조)':
   '※ Tuition is based on the 2026 academic year and may change with yearly adjustments\n※ Dormitory accommodation and meal fees are separate (see “10. Dormitory”)',
 '2. 납부 및 환불':
   '2. Payment and Refund',
 '납부 방법: 합격자 발표 후 본교가 안내하는 계좌로 납부':
   'How to pay: to the account the University gives after the announcement of results',
 '납부기간 내 미납 시 합격 취소 수업료 납부자에 한하여 표준입학허가서 발급 사증(비자) 발급 거부로 입국하지 못한 경우 납부한 수업료는 본교 규정에 따라 반환 사증(비자) 발급 거부로 인한 환불 시, 송금(해외송금 포함)에 따른 은행 수수료는 환불 신청자 본인이 부담함 그 밖의 환불은 본교 규정에 따름':
   'Admission is cancelled if payment is not made within the payment period\nThe Standard Admission Letter is issued only to those who have paid the tuition\nIf the visa is refused and entry is impossible, the tuition is refunded by University rules\nBank charges for such a remittance (including overseas transfer) are borne by the applicant\nOther refunds follow University regulations',
 '비자 신청':
   'Visa Application',
 '국내 체류자':
   'Applicants in Korea',
 '국외 체류자':
   'Applicants Abroad',
 '신청 기관':
   'Agency',
 '광주대학교 국제협력처':
   'GU Office of International Affairs',
 '본국 주재 대한민국 공관':
   'Korean mission in the home country',
 '신청 내용':
   'Application',
 '체류자격 변경 (D-4)':
   'Change of status of stay (D-4)',
 '한국어연수(D-4) 사증 발급':
   'Korean language training (D-4) visa',
 '○ 수업료 납부·원본서류 확인 후 본교가 표준입학허가서 등 발송 ○ 서류 구비 후 본국 공관에 직접 신청':
   '○ After payment and checks of originals,\nthe University sends the admission papers\n○ Apply at the Korean mission at home',
 '○ 국제협력처 안내에 따라 신청서류 준비 ○ 관할 출입국·외국인청에 신청':
   '○ Prepare the documents as advised\n○ Apply at the immigration office',
 '절차':
   'Procedure',
 '○ 체류기간 만료 전·개강 전 신청 ○ 변경 절차 완료 시까지 국내 체류':
   '○ Apply before stay expiry/classes\n○ Remain in Korea until completed',
 '유의사항':
   'Important Notes',
 '○ 입국 후 90일 이내 외국인 등록':
   '○ Alien registration within 90 days of entry',
 '※ 수업료 납부자에 한하여 표준입학허가서 발급 ※ 한국어연수(D-4) 사증이 발급되지 않을 경우 합격 취소 ※ 사증(비자) 발급 지연·거부에 따른 불이익은 지원자 본인 부담':
   '※ The Standard Admission Letter is issued only to those who have paid the tuition\n※ Admission is cancelled if the Korean language training (D-4) visa is not issued\n※ Any disadvantage arising from delay or refusal of a visa is borne by the applicant',
 '지원 프로그램':
   'Support Programs',
 '1. 한국 적응 프로그램':
   '1. Settling into Korea',
 '한국인 학생과의 튜터링 활동 참가 기회 제공 (Language Exchange, 특별활동, 문화생활, 유학생활 적응) 매 학기 다양한 문화체험 진행 TOPIK 취득을 위한 특강반 운영':
   'Tutoring with Korean students (language exchange, activities, settling into student life)\nVarious cultural experiences every term\nSpecial classes to help students earn a TOPIK grade',
 '2. 안전교육':
   '2. Safety Education',
 '주기적인 안전교육 실시 (심폐소생술, 출입국 안전교육) 사례 중심 범죄 예방 교육 실시':
   'Regular safety training (CPR, immigration safety education)\nCase-based crime prevention education',
 '3. 생활 지원':
   '3. Living Support',
 '입국 후 생활 정착 지원 (생활관 입사, 외국인 등록, 통장 개설, 캠퍼스 투어, 도서관 등록증 발급 등) 동아리 활동 참여 (축구, 농구, 배구, 댄스 등)':
   'Settling-in help after arrival (dormitory, alien registration, bank account, library card)\nClub activities (football, basketball, volleyball, dance, etc.)',
 '4. 장학':
   '4. Scholarships',
 '출석·학업성취 등 본교가 정하는 기준에 따라 장학금을 지급할 수 있음 선발기준 및 금액은 본교 「장학금 지급에 관한 시행세칙」에 따르며 별도 안내':
   'Scholarships may be awarded on criteria the University sets, such as attendance and grades\nCriteria and amounts follow the University’s scholarship rules and are announced separately',
 '기숙사':
   'Dormitory',
 '1. 안내':
   '1. General Information',
 '연수생은 기숙사 또는 외부 거주 중 선택 가능 입사 신청 시 「결핵검사확인서」 제출 1일 1식 이상 의무식 (최소 1식 식비 반드시 납부)':
   'Students may choose between the dormitory and housing outside the campus\nA tuberculosis test certificate must be submitted with the move-in application\nAt least one meal a day is compulsory (the fee for at least one meal must be paid)',
 '한국에 가족 또는 친인척이 있는 경우를 제외하고 6개월 단위로 입사하여야 하며, 6개월마다 납부 금액은 변동될 수 있음 입사자는 사생수칙(기숙사 홈페이지 게시)을 준수하여야 하며, 위반 시 벌점 부과 및 강제퇴사 가능':
   'Except for those with family or relatives in Korea, move-in is in six-month blocks\nThe amount payable may change every six months\nResidents must observe the dormitory rules; breaches bring penalty points or eviction',
 '2. 비용 (6개월 기준)':
   '2. Costs (per six months)',
 '관리비 (180일 기준)':
   'Accommodation fee (180 days)',
 '식비 (130일 기준, 1식 4,500원)':
   'Meal fee (130 days, KRW 4,500 per meal)',
 '1,306,800원':
   'KRW 1,306,800',
 '585,000원':
   'KRW 585,000',
 '2인실':
   'Double room',
 '1일 1식':
   '1 meal\na day',
 '3인실':
   'Triple room',
 '1,119,600원':
   'KRW 1,119,600',
 '1일 2식':
   '2 meals\na day',
 '1,170,000원':
   'KRW 1,170,000',
 '889,200원':
   'KRW 889,200',
 '1,755,000원':
   'KRW 1,755,000',
 '4인실':
   'Quad room',
 '1일 3식':
   '3 meals\na day',
 '※ 2인실·3인실은 잔여 객실 범위 내에서만 신청 가능하며, 초과 시 신청 불가 ※ 최소 1일 1식 식비(585,000원) 의무 납부, 식당 현장 구매 시 1식 5,500원 ※ 식당은 주말 및 명절 연휴 미운영 ※ 식수 변경은 개강 초 식수변경기간에만 가능하며, 이후 변경·환불 불가 (일정 추후 공지) ※ 기간은 학사일정에 따라 변경 가능하며, 이에 따라 관리비·식비도 변동 가능':
   '※ Double and triple rooms may be applied for only within the number of rooms available\n※ The fee for at least one meal a day (KRW 585,000) is compulsory; meals bought on site cost KRW 5,500 each\n※ The cafeteria is closed on weekends and during national holidays\n※ The number of meals may be changed only during the meal-change period at the start of the semester; no change or refund is possible afterwards (dates to be announced)\n※ The period may change with the academic calendar, and the fees may change accordingly',
 '3. 입사절차':
   '3. Move-in Procedure',
 '기숙사 선택':
   'Choose dormitory',
 '입사 신청':
   'Apply',
 '기숙사비 납부':
   'Pay fees',
 '호실 발표':
   'Room assignment',
 '입사':
   'Move in',
 '입사 신청: 기숙사 홈페이지 → 입사신청(생년월일 로그인) → 신청서 작성(결핵검사확인서 첨부)':
   'Move-in: dormitory website → Apply (log in with date of birth) → fill in the form',
 '국외 체류 유학생은 국제협력처를 통하여 입사신청서를 작성·제출 1지망 인실 우선 배정, 미배정 시 잔여 객실에 한하여 2·3·4지망 순으로 배정':
   'Students abroad apply through the Office of International Affairs\nThe first choice is assigned first; otherwise second, third or fourth, if rooms remain',
 '기숙사비 납부: 홈페이지에서 고지서 출력(우편 미발송) 후 광주은행 또는 가상계좌 입금':
   'Fees: print the bill from the website and pay at Kwangju Bank or a virtual account',
 '납부기간 내 미납 시 불합격 처리, 납부 후 인실 변경 불가 호실 발표 및 세부 일정은 기숙사 홈페이지 공지 및 합격자 개별 안내':
   'Failure to pay in time counts as rejection; the room type cannot be changed after payment\nRoom assignments and dates are posted on the dormitory website and notified individually',
 '4. 생활 안내':
   '4. Living Information',
 '준비물: 신분증, 침구류, 세면도구, 개인 생활용품 반입 금지: TV, 전열 취사도구, 인화성 물질, 애완동물, 도박성 오락기구, 과도 등 생활수칙: 건물 내 흡연(전자담배 포함) 엄금, 22시 이후 정숙, 01:00 ∼ 05:00 출입 전면 폐쇄 중도퇴사: 퇴사 3일 전까지 포털시스템에서 퇴사신청서 작성 후 사감 확인 환불: 관리비는 기숙사 규정에 따라 차등 정산, 식비는 잔여일수 중 5일을 제외한 일수 기준 환불':
   'What to bring: ID, bedding, toiletries, personal items\nProhibited: TVs, electric cookers, flammables, pets, gambling devices, knives, etc.\nHouse rules: no smoking (incl. e-cigarettes); quiet after 22:00; doors shut 01:00-05:00\nEarly withdrawal: file the form on the portal 3 days ahead, confirmed by the supervisor\nRefunds: fee settled per dormitory rules; meals refunded for remaining days less 5',
 '중도퇴사자는 해당 학기 및 계절학기 재입사 불가 공동생활 에티켓 준수 (생활관 홈페이지 참조) 객실 내 누전차단기 멀티콘센트 사용, 문어발식 콘센트 연결 금지 유학생 조리실 사용 후 정리정돈 및 위생·청결 유지':
   'Early leavers may not move in again that semester or the seasonal session\nObserve communal-living etiquette (see the dormitory website)\nUse power strips with earth-leakage breakers; no daisy-chaining\nKeep the international students’ kitchen tidy and clean after use',
 '문의: 기숙사 행정실 062-670-2803 / https://dorm.gwangju.ac.kr':
   'Inquiries: Dormitory Office 062-670-2803 / https://dorm.gwangju.ac.kr',
 '① 모든 지원 서류는 원본으로 제출하여야 하며, 이메일로 지원한 경우에도 원본 서류를 아래 주소로 우편 제출하여야 함 (61743) 전남광주통합특별시 남구 효덕로 277 광주대학교 호심관 6층 국제협력처 ② 어학연수생은 4학기(1년) 등록 필수 ③ 구비서류 미비, 신청서 기재 착오·누락, 모집요강 요구사항 불이행, 주소 불명확, 연락처 기재 오류 등으로 인한 연락두절 및 입국수속 절차 불이행으로 발생하는 불이익(합격 취소 등)은 전적으로 지원자 본인부담 ④ 제출 서류만으로 사실 확인이 어려운 경우 추가 서류를 요구할 수 있으며, 사실 확인에 필요한 서류가 부족한 경우 전형 대상에서 제외될 수 있음 ⑤ 지원자는 전형기간 중 광주대학교 국제협력처의 연락을 반드시 확인하고 제반 지시에 따라야 하며, 연락두절로 발생하는 불이익은 지원자 본인 부담 ⑥ 서류 위조·대리 면접 등 부정한 방법으로 합격(입학)한 사실이 확인될 경우 합격·입학 취소 ⑦ 전형별 성적 및 불합격 사유는 공개하지 않음 ⑧ 제출한 서류는 합격 여부와 관계없이 반환하지 않으므로, 비자 신청 등에 필요한 서류는 별도 준비 ⑨ 입학전형 종료 후에도 사증 발급 및 체류자격 변경을 위한 추가 서류를 요구할 수 있음 ⑩ 입학 허가 후에도 지원 자격에 결격사유가 있거나 사증 발급이 거부되는 등 입국이 허가되지 아니한 경우 입학 취소 ⑪ 수업료 납부기간 내 미납 시 합격 취소 ⑫ 졸업예정증명서 제출자는 입학 전까지 졸업증명서를 제출하여야 함 ⑬ 번역공증·아포스티유·영사확인 등 인증 절차는 해당 발급기관에 문의 ⑭ 출석률이 본교 및 법무부가 정하는 기준에 미달할 경우 수료가 인정되지 않으며, 체류자격 관련 불이익이 발생할 수 있음 ⑮ 연락처는 전형 기간 중 연락 가능한 것으로 정확히 기재하여야 하며, 연락처 오류로 인한 안내 미수신의 불이익은 지원자 본인 부담':
   '① All documents must be submitted as originals; those applying by e-mail must also post the originals to the address below\n   Office of International Affairs, 6th floor, Hosim Hall, Gwangju University, 277 Hyodeok-ro, Nam-gu, Jeonnam-Gwangju 61743, Republic of Korea\n② Language training students must register for four terms (one year)\n③ The applicant alone bears any disadvantage (cancellation of admission, etc.) caused by missing documents, errors or omissions on the application, failure to meet the requirements of this guide, an unclear address or wrong contact details, loss of contact, or entry formalities left undone\n④ If the documents are not enough to verify the facts, the University may ask for more, and an applicant may be excluded if they remain insufficient\n⑤ Applicants must check messages from the Office of International Affairs during the admission period and follow all instructions; loss of contact is at the applicant’s risk\n⑥ Admission is cancelled if acceptance was obtained dishonestly, such as by forged documents or an interview sat by someone else\n⑦ Scores for each stage and reasons for rejection are not disclosed\n⑧ Submitted documents are not returned, so prepare separately any documents needed for the visa\n⑨ Further documents for the visa or a change of status may be asked for after the process ends\n⑩ Admission is cancelled if the applicant proves ineligible or entry is not permitted, for example if the visa is refused\n⑪ Admission is cancelled if the tuition is not paid within the payment period\n⑫ Those submitting a certificate of prospective graduation must submit the graduation certificate before admission\n⑬ For notarized translation, apostille and consular confirmation, enquire at the issuing body\n⑭ If attendance falls below the standard set by the University and the Ministry of Justice, completion is not recognized and the status of stay may be affected\n⑮ Contact details must be accurate and reachable during the admission period; missed notices caused by wrong details are at the applicant’s risk',
 '⑯ 본 요강의 국문본과 다국어 번역본의 내용이 서로 다를 경우 국문본을 우선 적용 ⑰ 본 요강에 명시되지 않은 사항은 본교 학사 관련 규정에 따르며, 그 밖의 사항은 국제협력처가 정함 ⑱ 문의: 062-670-2855(중국), 2779(베트남), 2569(몽골 및 기타 국가), 2858(영어)':
   '⑯ Where the Korean text of this guide and a translation differ, the Korean text prevails\n⑰ Matters not in this guide follow the University’s academic rules; others are decided by the Office of International Affairs\n⑱ Inquiries: +82-62-670-2855 (Chinese), 2779 (Vietnamese), 2569 (Mongolian/others), 2858 (English)',
 '캠퍼스 안내':
   'Campus Guide',
 '※ 건물 위치 및 내부 VR 보기: https://www.gwangju.ac.kr/page/?site=pvr&mn=871 ※ 주소: (61743) 전남광주통합특별시 남구 효덕로 277 광주대학교 호심관 6층 국제협력처':
   '※ Building locations and interior VR tour: https://www.gwangju.ac.kr/page/?site=pvr&mn=871\n※ Address: Office of International Affairs, 6th floor, Hosim Hall, Gwangju University, 277 Hyodeok-ro, Nam-gu, Jeonnam-Gwangju Integrated Special City 61743, Republic of Korea',
 '문의처':
   'Contact',
 '담당 국가':
   'Country in charge',
 '전화번호':
   'Telephone',
 '영어권':
   'English-speaking',
 '기타 국가':
   'Other countries',
 '※ 국제협력처 홈페이지: https://ie.gwangju.ac.kr':
   '※ Office of International Affairs: https://ie.gwangju.ac.kr',
}

OVER = {
 ('kl', 3, 59): 'Submit',
 ('kl', 3, 62): 'Results',
 ('kl', 3, 63): 'Pay tuition',
 ('kl', 3, 64): 'Admission letter',
 ('kl', 5, 58): 'Notes',
 ('kl', 7, 1): 'Choose',
 ('kl', 7, 4): 'Room',
}
