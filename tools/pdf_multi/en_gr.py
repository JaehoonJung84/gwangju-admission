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

T = {k: kname.fix(v) for k, v in T.items()}
