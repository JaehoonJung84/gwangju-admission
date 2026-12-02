# -*- coding: utf-8 -*-
"""학부 모집요강 — 영문 대역 2부: 표지~유의사항(3~22쪽)에서 11월 영문본에 없던 것.

용어는 11월 영문본(en_ug_base.py)을 그대로 따른다.
"""

T = {
 # ══ 3쪽 CONTENTS
 'HELLO 광주대학교': 'HELLO Gwangju University',
 'CHALLENGE 광주대학교': 'CHALLENGE Gwangju University',
 'HAPPY 광주대학교': 'HAPPY Gwangju University',
 'ⅩⅡ. 학과소개': 'ⅩⅡ. Departments',

 # ══ 4~5쪽 연혁
 '광주대학교': 'Gwangju University',
 '대학의 문을 열다!': 'Opening the door to higher education!',
 '“광주경상전무대학 개교”': '',
 '“광주경상전문대학 개교”': '“Gwangju Business College opens”',
 '4년제 대학으로 도약!': 'A leap to a four-year university!',
 '“광주개방대학 승격”': '“Promoted to Gwangju Open University”',
 '일반종합 대학으로 도약!': 'A leap to a comprehensive university!',
 '“광주대학교 탄생”': '“Gwangju University is born”',
 '“취업·창업중심 교육명문대학으로 도약”':
   '“A leap to a leading university centred on employment and start-ups”',
 '꿈 미래를,': 'Your dream, your future,',
 '너의 멋진 모습을!': 'and the best of you!',
 '미래를 품은 당신의 빛, 기업가정신 광주대학교':
   'Your light that holds the future - entrepreneurship, Gwangju University',
 '개교 45주년': '45th anniversary',
 '“기업가정신으로 세상을 바꿀 인재 양성”':
   '“Educating people who will change the world with an entrepreneurial spirit”',

 # ══ 6~7쪽 단과대학 및 학과소개
 '단과대학 및 학과소개': 'Colleges and Departments',
 '보건복지 대학': 'College of\nHealth & Welfare',
 '문화산업 대학': 'College of\nCulture Industry',
 '인문사회 과학대학': 'College of\nHumanities &\nSocial Sciences',
 'AI앙트십 대학': 'College of\nAI Entrepreneurship',
 '식품영양학과 응급구조학과': 'Food Science & Nutrition\nEmergency Medical Services',
 '스포츠과학부 태권도학과': 'Sport Science\nTaekwondo',
 '교육상담학과 심리학과': 'Education & Counseling\nPsychology',
 '경영학과 회계세무학과': 'Business Administration\nAccounting & Taxation',
 '경찰행정학과 소방행정학과': 'Police Administration\nFire Service Administration',
 '기계자동차공학과': 'Mechanical & Automotive Engineering',
 '컴퓨터공학과 전기공학과 토목공학과':
   'Computer Engineering\nElectrical Engineering\nCivil Engineering',

 # ══ 8쪽 국가지원사업
 '국가지원사업 실적': 'Government-funded projects',
 '국가지원으로': 'A university growing',
 '성장하는 대학!': 'with national support!',
 '고용노동부': 'Ministry of Employment and Labor',
 '대학일자리 플러스사업': 'University Employment PLUS Project',
 '사회적기업가육성사업': 'Social Entrepreneur Incubating Project',
 '광주청년일자리스테이션': 'Gwangju Youth Job Station',
 '교육부': 'Ministry of Education',
 '대학혁신지원사업 A등급': 'University Innovation Support Project - Grade A',
 '지역혁신중심대학 지원사업': 'Regional Innovation System & Education (RISE)',
 '대학기관평가인증대학': 'Institutionally accredited university',
 '국가장학금지원대학': 'National Scholarship participating university',
 '첨단산업 인재양성 부트캠프': 'Advanced Industry Talent Bootcamp',
 '산업통상자원부': 'Ministry of Trade, Industry and Energy',
 '창의융합형공학인재 양성사업': 'Creative Convergence' + chr(10) + 'Engineering Project',
 '중소벤처기업부': 'Ministry of SMEs and Startups',
 '창업보육센터운영 지원사업': 'Business Incubator Support Project',
 '소상공인디지털특성화 대학사업': 'Digital Specialization University Project for Small Business',

 # ══ 9~12쪽 캠퍼스 라이프
 '강진 2025 향교·서원국가유산 활용사업':
   'Gangjin 2025 Hyanggyo & Seowon National Heritage Program',
 '함께라서 더 즐겁고, 매일매일이 새로운 우리들의': 'More fun together, new every day -',
 '캠퍼스 라이프!': 'our campus life!',
 '2025 외국인 유학생 제주도 문화탐방': '2025 Jeju Island cultural tour for international students',
 '우리들의 Global Campus Life': 'Our\nGlobal Campus Life',
 '2025 기회균형 프로그램(K-역사속으로)': '2025 Equal Opportunity Program (Into Korean history)',
 '2026 전남 기업 탐방 및 지역 사회공헌 플로깅 봉사활동':
   '2026 Jeonnam company visit and plogging volunteer activity',
 '함께라서 더 즐겁고, 특별해지는 순간들!': 'Moments made happier and more special together!',
 '광주대학교 축제': 'Gwangju University festival',
 '2025 후기 외국인 유학생 학위수여식':
   '2025 fall commencement for international students',
 '함께하는 Global Campus Story': 'Our shared\nGlobal Campus Story',
 '순창 2026 외국인 유학생 발효캠프 행사':
   'Sunchang 2026 fermentation camp for international students',
 '우리의 청춘이 빛나는 순간, 바로 광주대학교!':
   'Where our youth shines - Gwangju University!',
 '2025 외국인 태권도 경연축제': '2025 Taekwondo festival for international students',

 # ══ 13쪽 교내 주요시설
 '광주대에서': 'At Gwangju University,',
 '너의 꿈을 펼쳐봐!': 'unfold your dream!',
 '교내 주요시설': 'Main campus facilities',
 '호심도서관': 'Hosim Library',
 '호심기념관': 'Hosim Memorial Hall',
 '호심미술관': 'Hosim Art Museum',
 '스마트 강의실': 'Smart classroom',
 '라이티 라운지': 'Lighty Lounge',
 '셀프 스터디 공간': 'Self-study space',

 # ══ 17~18쪽 모집단위 제목
 '1. 신입학(1학년)': '1. Freshman Admission (Year 1)',
 '2. 편입학(3·4학년)': '2. Transfer Admission (Year 3 · 4)',

 # ══ 22쪽 유의사항
 '1. 지원자는 두 개 이상의 모집단위에 중복 지원 불가 2. 원서의 기재 사항은 모두 정확히 입력하여야 하며, 입력 착오·누락·오기 및 제출서류 미비로 발생하는 불이익은 지원자 본인 부담 3. 기재 사항이 사실과 다르거나 입학사정에 중대한 영향을 미칠 사항을 사전에 고지하지 않은 경우 합격 취소 4. 입학사정에 사용된 전형자료에 주요 사항의 누락·허위·부정이 확인될 경우 입학 전후를 불문하고 합격 및 입학 취소, 재학 중이라도 부정한 방법으로 입학한 사실이 드러나면 입학 허가 취소 5. 제4호에 따라 입학 허가가 취소된 경우 납부한 등록금은 반환하지 않음 6. 입학성적 및 평가 내용은 공개하지 않음 7. 제출한 원서 및 서류는 합격 여부와 관계없이 반환하지 않으므로, 비자 신청 등에 필요한 서류는 별도 준비 필요 8. 필수 제출서류를 기한 내 제출하지 않을 경우 면접 대상에서 제외하고 불합격 처리하며, 합격 후 확인된 경우 합격(입학) 무효 처리 9. 졸업예정증명서 제출자는 입학 전까지 졸업증명서를 제출하여야 함 10. 원서접수가 완료(전형료 결제 및 입금)된 후에는 지원을 취소할 수 없으며 전형료는 반환하지 않음 11. 등록기간 내 등록금 미납 시 합격 취소 12. 등록을 포기하려는 경우 학기 개시일 7일 전까지 국제협력처에 등록 포기 의사를 통보 13. 복수 대학 합격 시 1개 대학에만 등록하여야 하며, 이중학적은 금지되므로 학기 개시일(2027. 3. 2.) 이전에 타 대학 학적을 정리하여야 함 (위반 시 입학 취소) 14. 사증(비자) 발급 거부 또는 체류자격 변경 불허로 입국하지 못한 경우 입학 허가 취소, 등록금은 본교 규정에 따라 반환 15. 신입생은 입학 후 첫 학기 휴학 불가 16. 원서접수 후 TOPIK 급수 상승 시 면접심사 전까지 성적증명서를 제출하여야 장학금 산정에 반영 17. 번역공증·아포스티유·영사확인 등 인증 절차는 해당 발급기관에 문의 18. 등록금 및 장학금은 본교 규정에 따름 19. 연락처는 전형 기간 중 연락 가능한 것으로 정확히 기재하여야 하며, 연락처 오류로 인한 안내 미수신의 불이익은 지원자 본인 부담 20. 본 요강의 국문본과 다국어 번역본의 내용이 서로 다를 경우 국문본을 우선 적용 21. 본 요강에 명시되지 않은 사항은 본교 학사 관련 규정 및 「외국인 유학생 입학 시행세칙」에 따르며, 그 밖의 사항은 국제협력처가 정함 22. 문의: 062-670-2855(중국), 2779(베트남), 2569(몽골 및 기타 국가), 2858(영어)':
   '1. Applicants may not apply to more than one program\n'
   '2. All entries on the application must be accurate; applicants bear any disadvantage arising from\n'
   '    mistaken, omitted or incorrect entries or from incomplete documents\n'
   '3. Admission is cancelled if the entries differ from the facts or if a matter materially affecting\n'
   '    the admission decision was not disclosed in advance\n'
   '4. If omission, falsehood or fraud in material respects is found in the documents used for the admission\n'
   '    decision, admission is cancelled before or after enrolment; if it emerges, even while enrolled, that\n'
   '    admission was obtained by fraud, the admission permit is revoked\n'
   '5. Where the admission permit is revoked under item 4, tuition already paid is not refunded\n'
   '6. Admission scores and evaluation details are not disclosed\n'
   '7. Applications and documents submitted are not returned, whether or not the applicant is admitted;\n'
   '    documents needed for a visa application should be prepared separately\n'
   '8. Applicants who fail to submit the required documents by the deadline are excluded from the interview\n'
   '    and rejected; if this is found after admission, the admission is void\n'
   '9. Applicants who submit a certificate of expected graduation must submit the graduation certificate\n'
   '    before enrolment\n'
   '10. Once the application is complete (application fee paid), it cannot be withdrawn and the fee is not refunded\n'
   '11. Admission is cancelled if tuition is not paid within the registration period\n'
   '12. Applicants who wish to give up their place must notify the Office of International Affairs at least\n'
   '      seven days before the first day of the semester\n'
   '13. Applicants admitted to more than one university may enrol at only one; dual enrolment is prohibited,\n'
   '      so any record at another university must be closed before the first day of the semester (2027. 3. 2.)\n'
   '      (otherwise admission is cancelled)\n'
   '14. Where an applicant cannot enter Korea because a visa is refused or a change of status is not permitted,\n'
   '      the admission permit is revoked and tuition is refunded under the regulations of the University\n'
   '15. New students may not take a leave of absence in their first semester\n'
   '16. If a TOPIK level rises after the application is submitted, the score report must be submitted before\n'
   '      the interview for it to count towards the scholarship\n'
   '17. For notarized translation, apostille and consular authentication, enquire at the issuing authority\n'
   '18. Tuition and scholarships follow the regulations of the University\n'
   '19. Contact details must be accurate and reachable throughout the admission period; applicants bear any\n'
   '      disadvantage from not receiving notices because of incorrect details\n'
   '20. Where the Korean text of these guidelines and a translation differ, the Korean text prevails\n'
   '21. Matters not specified here follow the academic regulations of the University and the Detailed Rules on\n'
   '      the Admission of International Students; other matters are decided by the Office of International Affairs\n'
   '22. Inquiries: 062-670-2855 (Chinese), 2779 (Vietnamese), 2569 (Mongolian and other countries), 2858 (English)',
}
T.pop('“광주경상전무대학 개교”', None)
