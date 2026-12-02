# -*- coding: utf-8 -*-
"""학부 모집요강 — 영문: 자리에 안 맞아 줄여 쓴 것 2차(괘선·띠와 겹치지 않게)."""
NL = chr(10)

T = {
 # ══ 학과 쪽 머리말 따옴표 — 원본 줄 수(2줄) 안에 들어가야 '입학담당' 줄을 안 덮는다
 '“현장 실무능력을 갖춘 글로벌 항공서비스 전문가 양성”':
   '“Educating global aviation service' + NL + 'experts with hands-on skills”',
 '“인간의 본성을 헤아리는 것이 중요한': '“Educating counselling experts for the',
 '4차 산업혁명시대, 교육상담 전문가 양성”': 'Fourth Industrial Revolution”',
 '“미래를 주도할 맞춤형 소방전문인': '“Educating fire-service professionals',
 '(소방관리자, 소방기술인) 양성”': 'who will lead the future”',
 '“이론과 실무를 겸비한 건설 기술자 양성': '“Educating construction engineers strong in',
 '그리고 첨단 건축기술 학습”': 'theory, practice and advanced technology”',
 '“AI 전환(AX) 시대를 선도하는 실무형 SW 개발자 AI 융합 전문 인력 양성”':
   '“Educating hands-on software developers and' + NL + 'AI specialists for the age of AI”',
 '“도전과 성취의 첫걸음, 나의 전공과 꿈을 찾아가는 디딤돌 학부”':
   '“The first step to challenge and' + NL + 'achievement - find your major and dream”',
 # 24쪽 머리말 — 1줄과 2줄의 글자크기가 벌어지지 않게 줄여 쓴다
 '한국 병원의 행정과 의료정보 시스템을 배워,':
   'Learn hospital administration and health information systems,',
 '한국과 모국의 병원·헬스케어 분야에서 활약하는 글로벌 보건의료 전문가로!':
   'and become a global health-care professional in' + NL
   + 'hospitals and health care in Korea and at home!',
 # 43쪽 — 한 줄에 다 넣으려니 7.5pt 까지 줄어들던 것
 '“4차 산업혁명 시대를 선도할 창의적 경영 전문인 양성”':
   '“Creative business experts for the Fourth Industrial Revolution”',
 # 6쪽 학과 목록 — 왼쪽 단이 좁아 'Fire Service Administration' 은 두 줄로 접힌다
 '경찰행정학과 소방행정학과': 'Police Administration' + NL + 'Fire Administration',
 # 7쪽 단과대학 이름표 — 6쪽과 맞춰 'College of' 를 빼고 두 줄로
 'AI앙트십 대학': 'AI' + NL + 'Entrepreneurship',
 # 사진 설명 알약 — 알약이 재단선 밖까지 넓어졌으니 한 줄로 두고 크기를 엔진에 맡긴다
 '광주대학교 축제': 'Campus festival',
 '한국세무사회 현장견학': 'Visit: Korean Tax Accountants',
 '건축공학과 김권희 및 김건휘 학생 대상 수상': 'Grand Prize: Kim Gwon-hui and Kim Geon-hwi',
 '다양한 한국문화와 콘텐츠 체험': 'Korean culture experience',
 '기업가 연계 현장학습': 'With entrepreneurs',
}
