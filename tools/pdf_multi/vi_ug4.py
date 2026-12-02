# -*- coding: utf-8 -*-
"""학부 모집요강 — 베트남어: 자리에 안 맞아 줄여 쓴 것(괘선·아랫줄과 겹치지 않게)."""
T = {
 # 41쪽 머리말 따옴표 — 원본 2줄 안에 들어가야 아래 '입학담당' 줄을 안 덮는다
 '(소방관리자, 소방기술인) 양성”': '(quản lý, kỹ thuật viên) dẫn dắt tương lai”',
 # 10·12쪽 제목 — 첫 줄이 길면 오른쪽 가름줄을 뚫는다. 국문처럼 짧은 쪽을 앞에 둔다.
 '우리들의 Global Campus Life': 'Của ta' + chr(10) + 'Global Campus Life',
 '함께하는 Global Campus Story': 'Cùng nhau' + chr(10) + 'Global Campus Story',
}
