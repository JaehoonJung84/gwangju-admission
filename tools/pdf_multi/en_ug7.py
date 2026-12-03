# -*- coding: utf-8 -*-
"""학부 영문 — 2026-12-03 새 원본(디자인 교체분)과 사용자 지적 사항 반영.

① 6쪽 학과 묶음·26쪽 식품영양학과·49쪽 사진 이름표 — 원본이 바뀌어 새로 생긴 글월
② 17·18쪽 '학부(과)'·'계열' 열 — 한 줄에 들어가게 이름을 줄인다
③ 이름이 두 줄로 쪼개지던 사진 이름표 — 줄나눔을 직접 적어 성·이름을 붙여 둔다
"""
NL = chr(10)

T = {
 # ══ 6쪽 단과대학 — 새 원본에서 ★·♣ 가 빠진 열쇠는 fix_ug.py 에 있다

 # ══ 26쪽 식품영양학과 (새로 쓰인 쪽)
 '“사람에 맞는 식단 설계부터 안전한 식품 제조까지”':
   '“From diets designed for each person' + NL + 'to safe food manufacturing”',
 '- 기초영양학 : 영양소의 역할과 섭취 기준을 배웁니다. - 영양생화학 : 몸속에서 영양소가 어떻게 쓰이는지 배웁니다. '
 '- 식사요법 : 건강 상태에 맞는 식단을 구성합니다. - 식품위생학 : 식중독 예방과 식품 위생관리 방법을 배웁니다. '
 '- 식품학 : 식품의 성분과 특성을 배웁니다. - 식품미생물학 : 미생물이 식품의 발효와 변질에 미치는 영향을 배웁니다. '
 '- 단체급식관리 : 급식 식단을 짜고 급식 운영을 관리하는 법을 배웁니다. '
 '- 실험조리 : 재료와 조리 조건에 따른 맛과 질감의 차이를 비교합니다.':
   '- Basic Nutrition: the role of nutrients and intake standards' + NL
   + '- Nutritional Biochemistry: how nutrients are used in the body' + NL
   + '- Diet Therapy: planning diets that suit a person’s state of health' + NL
   + '- Food Hygiene: preventing food poisoning and managing food safety' + NL
   + '- Food Science: the composition and properties of foods' + NL
   + '- Food Microbiology: how microbes drive fermentation and spoilage' + NL
   + '- Foodservice Management: planning menus and running foodservice' + NL
   + '- Experimental Cookery: comparing taste and texture by ingredient and method',
 '실습 및 현장학습 사례': 'Practice and field learning',
 '- 전공 실습 : 직접 조리해 보며 재료와 조리 조건에 따라 맛과 질감이 어떻게 달라지는지 비교합니다. '
 '- 식품산업 현장학습 : 식품업체를 견학하며 제품 생산 과정과 HACCP(식품안전관리인증기준) 적용 사례를 살펴봅니다. '
 '- 기업 연계 캡스톤디자인 : 식품기업과 함께 현장의 과제를 살펴보고, 전공에서 배운 내용을 바탕으로 해결 방안을 찾아봅니다. '
 '- AI 역량강화 캠프 : 팀별로 생성형 AI를 활용해 디지털 헬스케어 서비스 아이디어와 홍보 콘텐츠를 학습을 통해 만들어봅니다.':
   '- Practice in the major: cook for yourself and compare how taste and texture'
   ' change with the ingredients and the cooking conditions' + NL
   + '- Food industry field learning: visit food companies to see how products are'
   ' made and how HACCP is applied' + NL
   + '- Industry-linked capstone design: take up a real problem with a food company'
   ' and work out a solution from what you have learnt' + NL
   + '- AI skills camp: in teams, use generative AI to create digital health-care'
   ' service ideas and promotional content',
 '관련 면허 및 국가기술자격': 'Licences and national technical qualifications',
 '- 면허 : 영양사, 위생사 - 국가기술자격 : 식품안전기사, 식품산업기사, 조리 분야 기능사, 제과기능사, 제빵기능사':
   '- Licences: Dietitian, Sanitarian' + NL
   + '- National technical qualifications: Food Safety Engineer, Food Industry'
   ' Industrial Engineer, Craftsman Cook, Confectionery Craftsman, Bread Craftsman',
 '- 급식·영양관리 : CJ프레시웨이, 신세계푸드, 풀무원푸드앤컬처, 아워홈 등 (학교·병원·급식관리지원센터에서 식단과 급식 운영 관리) '
 '- 영양상담 : 금호스타약국, 그린스토어 등 (식생활과 영양 관련 상담 업무) '
 '- 식품산업 : 체리부로, 동원F&B, 매일유업 상하농원, 해태제과 등 (생산관리, 품질관리, 식품안전 업무)':
   '- Foodservice and nutrition management: CJ Freshway, Shinsegae Food, Pulmuone'
   ' Food&Culture, Ourhome and others (planning menus and running foodservice at'
   ' schools, hospitals and foodservice support centres)' + NL
   + '- Nutrition counselling: Kumho Star Pharmacy, Green Store and others'
   ' (counselling on diet and nutrition)' + NL
   + '- Food industry: Cherrybro, Dongwon F&B, Maeil Dairy Sangha Farm, Haitai'
   ' Confectionery and others (production, quality control, food safety)',
 '취업캠프': 'Job camp',
 '현장견학-1': 'Field visit 1',
 '현장견학-2': 'Field visit 2',

 # ══ 49쪽 토목공학과 사진 이름표
 '토목공학과-수상(1)': 'Civil Engineering award (1)',
 '토목공학과-수상(2)': 'Civil Engineering award (2)',
 '현장견학 수업': 'Field visit class',

 # ══ 17·18쪽 모집단위 표 — 한 줄에 들어가게 줄인 이름
 '예체능': 'Arts·P.E.',
 '사진영상미디어학과': 'Photography & Media',
 '호텔조리제과제빵학과': 'Hotel Culinary & Baking',
 '문헌정보학과': 'Library & Info. Science',
 '기계자동차공학부': 'Mechanical & Auto. Eng.',
 '청소년상담·평생교육학과': 'Youth & Lifelong Education',

 # ══ 20쪽 기숙사 식수 — '1 meal / a day' 로 끊는다
 '1일 1식': '1 meal' + NL + 'a day',
 '1일 2식': '2 meals' + NL + 'a day',
 '1일 3식': '3 meals' + NL + 'a day',

 # ══ 10쪽 사진 이름표 — 뜻 덩이로 끊는다
 '2025 기회균형 프로그램(K-역사속으로)':
   '2025 Equal Opportunity Program' + NL + '(Into Korean history)',
 '2026 전남 기업 탐방 및 지역 사회공헌 플로깅 봉사활동':
   '2026 Jeonnam company visit' + NL + 'and plogging volunteer activity',

 # ══ 8쪽 국가지원사업 — 두 줄로 흘러 가름줄을 물던 것을 한 줄로 줄인다
 '대학혁신지원사업 A등급': 'Univ. Innovation Support - Grade A',
 '지역혁신중심대학 지원사업': 'Regional Innovation Support (RISE)',
 '국가장학금지원대학': 'National Scholarship university',
 '창의융합형공학인재 양성사업': 'Creative Convergence Eng. Project',

 # ══ 학과 쪽 연락처 이름표
 '입학담당': 'Head of' + NL + 'Dept.',
}

# 쪽마다 다르게 가야 하는 것 — (문서, 쪽, 칸번호)
# 42쪽 제목은 줄임말이 아니라 온이름으로 (표에서만 줄여 쓴다)
OVER = {
 ('ug', 42, 0): 'Library & Information Science',
}
