# -*- coding: utf-8 -*-
"""학부 대역 보정 (2026-12-02 사용자 요청).

① 쪽마다 있는 카카오플러스친구 줄 삭제(빈 값 = 지우기)
② 6쪽 학과명 옆 ★·♣ 표시와 그 범례 상자 삭제
③ 학과 쪽 교수 연락처 — 이름은 로마자, 전화번호는 교수가 낸 그대로 두되
   국가번호를 붙인다(2026-12-07 사용자 지시: 010 이든 062 든 +82- 꼴로 살린다)
④ 설립자·총장·이사장 이름도 로마자 (한자 표기를 확인할 수 없어 지어내지 않는다)
"""
import re

# ── ① 카카오 줄 삭제 (아이콘은 post_ug.py 가 지운다)
KAKAO = {'카카오플러스친구 @광주대학교입학상담': ''}

# ── ② 6쪽 표시 삭제
MARKS_CN = {
    '보건행정학과★': '保健行政系',
    '뷰티미용학과 사진영상미디어학과': '美容系@摄影影像媒体系',
    '시각영상디자인학과 인테리어디자인학과 패션주얼리디자인학과':
        '视觉影像设计系@室内设计系@时尚珠宝设计系',
    '뷰티미용학과★ 사진영상미디어학과 ♣': '美容系\n摄影影像媒体系',
    '시각영상디자인학과 ♣ 인테리어디자인학과 패션주얼리디자인학과':
        '视觉影像设计系\n室内设计系\n时尚珠宝设计系',
    '문헌정보학과★': '文献信息系',
    '★ 표시: 교육인증 학과 ★ 표시: 교직 이수 가능 학과 ♣ 문화예술교육사 취득 가능 학과 AI앙트십대학: 유학생, 제복공무원, 성인학습자 교육대학': '',
}
MARKS_VI = {
    '보건행정학과★': 'Quản trị Y tế',
    '뷰티미용학과 사진영상미디어학과': 'Làm đẹp@Nhiếp ảnh - Truyền thông',
    '시각영상디자인학과 인테리어디자인학과 패션주얼리디자인학과':
        'Thiết kế Thị giác@Thiết kế Nội thất@Thiết kế Thời trang - Trang sức',
    '뷰티미용학과★ 사진영상미디어학과 ♣': 'Làm đẹp\nNhiếp ảnh - Truyền thông',
    '시각영상디자인학과 ♣ 인테리어디자인학과 패션주얼리디자인학과':
        'Thiết kế Thị giác\nThiết kế Nội thất\nThiết kế Thời trang - Trang sức',
    '문헌정보학과★': 'Thông tin - Thư viện',
    '★ 표시: 교육인증 학과 ★ 표시: 교직 이수 가능 학과 ♣ 문화예술교육사 취득 가능 학과 AI앙트십대학: 유학생, 제복공무원, 성인학습자 교육대학': '',
}

# ── ③ 교수 연락처: (열쇠, 로마자 이름 묶음, 뒤에 남길 것)
PROF = [
    # 전화번호를 살리면서부터 열쇠에 적힌 이메일도 그대로 따라온다 — 뒤에 또 붙이지 않는다
    ('백재성 교수 | 062-670-2282 | baekis@gwangju.ac.kr', ['Baek Jae-seong'], ''),
    ('김소정 교수 | 010-4271-2189', ['Kim So-jeong'], ''),
    ('서동주 교수 | 010-9533-2473', ['Seo Dong-ju'], ''),
    ('박지성 교수 | 062-670-2325 / 최혁 교수ㅣ 062-670-2634', ['Park Ji-seong', 'Choi Hyeok'], ''),
    ('이지환 교수 | 010-9394-7440', ['Lee Ji-hwan'], ''),
    ('강경도 교수 | 010 9483 5948', ['Kang Gyeong-do'], ''),
    ('안혜현 교수ㅣ062-670-2589', ['An Hye-hyeon'], ''),
    ('김민경 교수ㅣ062-670-2838', ['Kim Min-gyeong'], ''),
    ('곽우섭 교수ㅣ062-670-2535', ['Kwak U-seop'], ''),
    ('황예진 교수 l 010-3185-3450', ['Hwang Ye-jin'], ''),
    ('박혜선 교수ㅣ010-9212-3414', ['Park Hye-seon'], ''),
    ('김미정 교수ㅣ010-7764-0218', ['Kim Mi-jeong'], ''),
    ('강경구 교수ㅣ062-670-2359', ['Kang Gyeong-gu'], ''),
    ('박진영 교수ㅣ010-6495-0201', ['Park Jin-yeong'], ''),
    ('김동원 교수ㅣ062-670-2045', ['Kim Dong-won'], ''),
    ('정보성 교수ㅣ062-670-2068', ['Jeong Bo-seong'], ''),
    ('홍성운 교수님 | 062-670-2448 / 나욱정 교수님 | 062-670-2354', ['Hong Seong-un', 'Na Uk-jeong'], ''),
    ('정대근 교수 l 062-670-2330', ['Jeong Dae-geun'], ''),
    ('김정훈 교수ㅣ062-670-2371 / 남아영 교수ㅣ062-670-2879', ['Kim Jeong-hun', 'Nam A-yeong'], ''),
    ('신춘우 교수ㅣ010-7174-8163', ['Shin Chun-u'], ''),
    ('김현종ㅣ062-670-2352, 010-5602-0007', ['Kim Hyeon-jong'], ''),
    ('강현욱 교수 | 010-5594-2009', ['Kang Hyeon-uk'], ''),
    ('이익훈 교수 | 010-4271-2189', ['Lee Ik-hun'], ''),
    ('서재현 교수 | 010-2030-3660', ['Seo Jae-hyeon'], ''),
    ('정성인 교수', ['Jeong Seong-in'], ''),
    ('강경오 교수 | 010-7194-4751', ['Kang Gyeong-o'], ''),
    ('박창규 교수 | 010-7535-7091-0007', ['Park Chang-gyu'], ''),
    ('오선아 교수', ['Oh Seon-a'], ''),
]

# ── ④ 설립자·총장·이사장
HEAD_CN = {
    '김인곤 설립자': 'Kim In-gon 创办人',
    '김혁종 총장님 취임식': 'Kim Hyeok-jong 校长就任仪式',
    '제5대 총장 김혁종 박사 취임': '第5任校长 Kim Hyeok-jong 博士就任',
    '김동진 총장님 취임식': 'Kim Dong-jin 校长就任仪式',
    '송숙남 이사장님 취임식': 'Song Suk-nam 理事长就任仪式',
    '제10대 총장 김동진 박사 취임': '第10任校长 Kim Dong-jin 博士就任',
    '제5대 이사장 송숙남 교수 취임': '第5任理事长 Song Suk-nam 教授就任',
}
HEAD_VI = {
    '김인곤 설립자': 'Người sáng lập Kim In-gon',
    '김혁종 총장님 취임식': 'Lễ nhậm chức Hiệu trưởng Kim Hyeok-jong',
    '제5대 총장 김혁종 박사 취임': 'TS. Kim Hyeok-jong nhậm chức Hiệu trưởng thứ 5',
    '김동진 총장님 취임식': 'Lễ nhậm chức Hiệu trưởng Kim Dong-jin',
    '송숙남 이사장님 취임식': 'Lễ nhậm chức Chủ tịch HĐQT Song Suk-nam',
    '제10대 총장 김동진 박사 취임': 'TS. Kim Dong-jin nhậm chức Hiệu trưởng thứ 10',
    '제5대 이사장 송숙남 교수 취임': 'GS. Song Suk-nam nhậm chức Chủ tịch HĐQT thứ 5',
}


TITLE = {'cn': '%s 教授', 'vi': 'GS. %s', 'en': 'Prof. %s'}


# 이름 자리 — 열쇠에 적힌 '백재성 교수' 를 'GS. Baek Jae-seong' 으로 갈아끼운다.
# 뒤에 붙는 전화번호·이메일은 적힌 차례 그대로 둔다.
_NAME = re.compile(r'[가-힣]{2,4}\s*교수님|[가-힣]{2,4}\s*교수|[가-힣]{2,4}')
# 010 9483 5948 처럼 빈칸으로 띄어 적은 것도 함께 잡는다.
_TEL = re.compile(r'(?<![\d+\-])0(\d{1,2})[-\s](\d{3,4})[-\s](\d{4})(?![\d\-])')

# 국문 원본에 자릿수가 틀리게 적힌 번호 — 사용자가 알려 준 바른 번호로 갈아끼운다.
# (2026-12-07 지시: 박창규 교수 010-7535-7019)
TELFIX = {'010-7535-7091-0007': '010-7535-7019'}


def profs(lang):
    out = {}
    for key, names, tail in PROF:
        s = key
        for bad, good in TELFIX.items():
            s = s.replace(bad, good)
        s = _TEL.sub(lambda m: '+82-%s-%s-%s' % m.groups(), s)
        it = iter(names)
        s = _NAME.sub(lambda m: TITLE[lang] % next(it), s)
        s = s.replace('ㅣ', ' | ')            # 한글 'ㅣ' 로 적은 가름줄
        s = re.sub(r'\s+l\s+', ' | ', s)          # 알파벳 l 로 적은 가름줄
        s = re.sub(r'\s*\|\s*', ' | ', s)
        out[key] = re.sub(r'\s{2,}', ' ', s).strip() + tail
    return out


MARKS_EN = {
    '보건행정학과★': 'Health Administration',
    '뷰티미용학과 사진영상미디어학과': 'Beauty Science@Photography & Media',
    '시각영상디자인학과 인테리어디자인학과 패션주얼리디자인학과':
        'Visual & Media Design@Interior Design@Fashion & Jewelry Design',
    '뷰티미용학과★ 사진영상미디어학과 ♣': 'Beauty Science@Photography & Media',
    '시각영상디자인학과 ♣ 인테리어디자인학과 패션주얼리디자인학과':
        'Visual & Media Design@Interior Design@Fashion & Jewelry Design',
    '문헌정보학과★': 'Library & Information Science',
    '★ 표시: 교육인증 학과 ★ 표시: 교직 이수 가능 학과 ♣ 문화예술교육사 취득 가능 학과 AI앙트십대학: 유학생, 제복공무원, 성인학습자 교육대학': '',
}
_N = chr(10)
HEAD_EN = {
    '김인곤 설립자': 'Founder' + _N + 'Kim In-gon',
    '김혁종 총장님 취임식': 'Inauguration of President' + _N + 'Kim Hyeok-jong',
    '제5대 총장 김혁종 박사 취임': '5th President Kim Hyeok-jong',
    '김동진 총장님 취임식': 'Inauguration of President' + _N + 'Kim Dong-jin',
    '송숙남 이사장님 취임식': 'Inauguration of' + _N + 'Chair Song Suk-nam',
    '제10대 총장 김동진 박사 취임': '10th President Kim Dong-jin',
    '제5대 이사장 송숙남 교수 취임': '5th Chair Song Suk-nam',
}
MARKS = {'cn': MARKS_CN, 'vi': MARKS_VI, 'en': MARKS_EN}
HEADS = {'cn': HEAD_CN, 'vi': HEAD_VI, 'en': HEAD_EN}


def table(lang):
    t = dict(KAKAO)
    t.update({k: v.replace('@', chr(10)) for k, v in MARKS[lang].items()})
    t.update(profs(lang))
    t.update(HEADS[lang])
    return t
