# -*- coding: utf-8 -*-
"""대역문에 남은 한글 사람이름을 로마자로 바꾼다.

중문·베트남어 독자는 한글을 못 읽는다. 한자 표기는 확인된 자료가 없으면 지어내지 않는다
(memory: 고유명은 지어내지 말 것). 그래서 국어의 로마자 표기법으로 적되,
성(姓)은 널리 쓰는 관용 표기(김=Kim, 이=Lee, 박=Park …)를 따른다.
가려진 이름('김○○')은 ○를 그대로 두고 성만 바꾼다.
"""
import re

CHO = ['g', 'kk', 'n', 'd', 'tt', 'r', 'm', 'b', 'pp', 's', 'ss', '',
       'j', 'jj', 'ch', 'k', 't', 'p', 'h']
JUNG = ['a', 'ae', 'ya', 'yae', 'eo', 'e', 'yeo', 'ye', 'o', 'wa', 'wae', 'oe',
        'yo', 'u', 'wo', 'we', 'wi', 'yu', 'eu', 'ui', 'i']
JONG = ['', 'k', 'k', 'k', 'n', 'n', 'n', 't', 'l', 'k', 'm', 'p', 'l', 'l',
        'p', 'l', 'm', 'p', 'p', 't', 't', 'ng', 't', 't', 'k', 't', 'p', 't']

# 성은 관용 표기를 따른다
SURNAME = {
    '강': 'Kang', '고': 'Ko', '곽': 'Kwak', '구': 'Ku', '국': 'Kuk', '권': 'Kwon',
    '김': 'Kim', '나': 'Na', '남': 'Nam', '노': 'No', '류': 'Ryu', '문': 'Mun',
    '민': 'Min', '박': 'Park', '배': 'Bae', '백': 'Baek', '변': 'Byun', '서': 'Seo',
    '석': 'Seok', '선': 'Sun', '성': 'Seong', '손': 'Son', '송': 'Song', '신': 'Shin',
    '심': 'Shim', '안': 'An', '양': 'Yang', '엄': 'Eom', '오': 'Oh', '원': 'Won',
    '유': 'Yu', '윤': 'Yun', '이': 'Lee', '임': 'Im', '장': 'Jang', '전': 'Jeon',
    '정': 'Jeong', '조': 'Jo', '주': 'Ju', '지': 'Ji', '진': 'Jin', '차': 'Cha',
    '채': 'Chae', '천': 'Cheon', '최': 'Choi', '추': 'Chu', '표': 'Pyo', '하': 'Ha',
    '한': 'Han', '허': 'Heo', '홍': 'Hong', '황': 'Hwang', '시': 'Si',
}

RUN = re.compile(r'[가-힣○]*[가-힣][가-힣○]*')


def syl(ch):
    """한글 한 글자를 로마자로."""
    c = ord(ch) - 0xAC00
    return CHO[c // 588] + JUNG[(c % 588) // 28] + JONG[c % 28]


def name(run):
    """한글(과 ○)로 된 이름 한 덩이를 로마자로."""
    masked = '○' in run
    out, first = [], True
    given = []
    for ch in run:
        if ch == '○':
            out.append(ch)
            continue
        if first:
            out.append(SURNAME.get(ch, syl(ch).capitalize()))
            first = False
        elif masked:
            out.append(syl(ch))
        else:
            given.append(syl(ch))
    if given:
        out.append(' ' + '-'.join(given).capitalize())
    return ''.join(out)


def fix(text):
    if not text:
        return text
    return RUN.sub(lambda m: name(m.group(0)), text)


if __name__ == '__main__':
    import io, sys
    tests = ['백재성 교수', '김○○, 2021년 졸업', '안○웅', '서은지', '김권희 및 김건휘',
             '김인곤', '김혁종', '김동진', '송숙남', '오선아', '곽우섭', '신춘우']
    sys.stdout.buffer.write('\n'.join('%s -> %s' % (t, fix(t)) for t in tests).encode('utf-8'))
