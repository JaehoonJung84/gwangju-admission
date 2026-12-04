# -*- coding: utf-8 -*-
"""en_kl.py 를 만든다 — 열쇠(한글)는 keys_kl.txt 에서 그대로 가져오고,
영문 대역은 아래 EN 목록(문서 차례대로)에서 짝지어 넣는다.

한글을 손으로 옮겨 적다 생기는 오타를 막기 위한 방법이다.
자리가 어긋나면 GUARD 가 걸려 멈춘다.
"""
import io, sys
import en_ug, en_gr

NL = chr(10)

blks = io.open('keys_kl.txt', encoding='utf-8').read().split(NL + NL)
KS = [b.strip().split(NL)[-1] for b in blks if len(b.strip().split(NL)) >= 2]

# 자리 맞춤 검사 — 아스키가 섞인 열쇠로 앞·중간·뒤를 짚는다
GUARD = {34: '2027. 3. 2.', 49: '2026. 11. 30.', 132: 'Family Certificate',
         149: '1,200,000', 193: '1,306,800', 219: '062-670-2803',
         223: 'site=pvr'}
assert len(KS) == 230, len(KS)
for i, pre in GUARD.items():
    assert pre in KS[i], (i, KS[i][:40])

OVER = {
 # 3쪽 전형절차 흐름 상자 — 표의 긴 이름을 그대로 넣으면 두 줄로 접힌다
 ('kl', 3, 59): 'Submit',
 ('kl', 3, 62): 'Results',
 ('kl', 3, 63): 'Pay tuition',
 ('kl', 3, 64): 'Admission letter',
 # 5쪽 비자 표의 칸 이름표(11쪽 큰제목과 같은 열쇠라 여기서만 줄인다)
 ('kl', 5, 58): 'Notes',
 # 7쪽 입사절차 흐름 상자
 ('kl', 7, 1): 'Choose',
 ('kl', 7, 4): 'Room',
}

# ─────────────────────────────────────────────────────────────────────
# 영문 대역 — None 이면 학부·대학원 영문본에서 그대로 가져온다
EN = [None] * 230

EN[0] = '2027 Academic Year, Gwangju University'
# 표지 제목은 한 줄로 — 두 줄로 흘리면 오른쪽 '한국어 연수과정' 배지를 물고 들어간다
EN[1] = 'Admission Guide'
EN[2] = 'Korean Language'

# ══ 1. 과정 안내
EN[3] = 'Program Overview'
EN[4] = ('The Korean Language Program of Gwangju University is taught by certified Korean '
         'language teachers, with intensive work on listening, speaking, reading and '
         'writing. It aims to raise practical language ability so that students can earn '
         'a TOPIK grade and build the Korean needed for undergraduate or graduate study.')
EN[5] = '1. How the Program Runs'
EN[6] = ('Four terms a year (spring · summer · autumn · winter), 10 weeks and 200 hours per term' + NL
         + '5 days a week (Mon-Fri), 4 hours a day (50 minutes per period), closed on public holidays' + NL
         + 'Classes by level (beginner · intermediate · advanced)' + NL
         + 'Integrated teaching of reading · writing · listening · speaking · vocabulary · grammar')
EN[7] = '2. Features'
EN[8] = ('Excellent Korean teaching staff (certified Korean language teachers)' + NL
         + 'Students from many different countries study together' + NL
         + 'On-campus dormitory available' + NL
         + 'Cultural experiences offered (heritage site visits, Korean traditional culture, K-POP, etc.)')
EN[9] = '3. Timetable'
EN[10] = 'Intermediate · Advanced'
EN[11] = 'Period'
EN[12] = 'Time'
EN[13] = 'Mon'
EN[14] = 'Tue'
EN[15] = 'Wed'
EN[16] = 'Thu'
EN[17] = 'Fri'
# 시간표 칸은 폭 48pt 뿐이라 9pt 로 들어가는 말만 쓴다 — 한 칸이라도 넘치면
# 그 열 전체가 줄어들어 표가 들쭉날쭉해진다(듣기·말하기·읽기·쓰기 짜임도 살린다)
EN[18] = 'Voc./Gram.'
EN[19] = 'Listening'
EN[20] = '1st'
EN[21] = '2nd'
EN[22] = 'Speaking'
EN[23] = 'Reading'
EN[24] = 'Writing'
EN[25] = '3rd'
EN[26] = 'Counseling'
EN[27] = '4th'
EN[28] = 'Beginner'
EN[29] = '※ The timetable may change with class placement and teaching arrangements'

# ══ 2. 운영일정
EN[30] = 'Academic Calendar'
EN[31] = 'Term'
EN[32] = 'Period'
EN[33] = 'Class hours'
EN[34] = '2027. 3. 2.(Tue) ~ 2027. 5. 11.(Tue)'
EN[35] = '10 weeks (200 hours)'
EN[36] = 'Spring'
EN[37] = '2027. 5. 25.(Tue) ~ 2027. 8. 3.(Tue)'
EN[38] = 'Summer'
EN[39] = 'Autumn'
EN[40] = '2027. 9. 1.(Wed) ~ 2027. 11. 12.(Fri)'
EN[41] = '2027. 11. 22.(Mon) ~ 2028. 2. 1.(Tue)'
EN[42] = 'Winter'
EN[43] = ('※ The periods are provisional and may change with the academic calendar; no classes on holidays' + NL
          + '※ Language training students must, as a rule, register for four terms (one year)')

# ══ 3. 전형일정
EN[46] = 'Date'
EN[48] = 'Application period'
EN[49] = '2026. 11. 30.(Mon) ~ 12. 11.(Fri)'
EN[50] = '2026. 12. 14.(Mon) ~ 12. 24.(Thu)'
EN[51] = 'Screening & interview'
EN[53] = '2026. 12. 28.(Mon)'
EN[54] = 'Individual notice'
EN[55] = 'Tuition payment'
EN[56] = '2027. 1. 4.(Mon) ~ 1. 15.(Fri)'
EN[57] = '2027. 1. 18.(Mon) ~ 1. 22.(Fri)'
EN[58] = 'Standard Admission Letter'
EN[59] = '2027. 2. 22.(Mon) ~ 3. 5.(Fri)'
EN[60] = '2027. 3. 8.(Mon) ~ 3. 19.(Fri)'
EN[61] = '2027. 3. 22.(Mon)'
EN[62] = '2027. 3. 29.(Mon) ~ 4. 9.(Fri)'
EN[63] = '2027. 4. 12.(Mon) ~ 4. 16.(Fri)'
EN[64] = '2027. 5. 31.(Mon) ~ 6. 11.(Fri)'
EN[65] = '2027. 6. 14.(Mon) ~ 6. 25.(Fri)'
EN[66] = '2027. 6. 28.(Mon)'
EN[67] = '2027. 7. 5.(Mon) ~ 7. 16.(Fri)'
EN[68] = '2027. 7. 19.(Mon) ~ 7. 23.(Fri)'
EN[69] = '2027. 8. 23.(Mon) ~ 9. 3.(Fri)'
EN[70] = '2027. 9. 6.(Mon) ~ 9. 17.(Fri)'
EN[71] = '2027. 9. 20.(Mon)'
EN[72] = '2027. 9. 27.(Mon) ~ 10. 8.(Fri)'
EN[73] = '2027. 10. 11.(Mon) ~ 10. 15.(Fri)'
EN[74] = ('※ All dates are Korea Standard Time (KST); tuition must be paid 45 days before classes begin' + NL
          + '※ Applications and documents are accepted only if they reach the University by the closing date' + NL
          + '※ Interview dates are notified individually; details may change and extra rounds are possible')

# ══ 4. 전형방법
EN[77] = 'Get the form'
EN[78] = 'Submit documents'
EN[81] = 'Visa & entry'
EN[82] = ('※ How to apply: in person · by post · by e-mail' + NL
          + '※ Admission is cancelled if the Korean language training (D-4) visa is not issued')
EN[85] = 'Result'
EN[86] = ('○ Check of eligibility, academic record and financial capability' + NL
          + '○ Verification of the submitted documents')
EN[88] = ('○ Motivation, study plan, attitude, study conditions' + NL
          + '○ On-site or online (video) interview')
EN[89] = ('○ Selection on the combined results of the document screening and the interview' + NL
          + '○ Applicants judged to lack academic or financial capability are not selected')

# ══ 5. 지원자격
EN[95] = ('○ Graduates of high school or above in Korea or abroad, or an equivalent qualification' + NL
          + '- Prospective graduates included (certificate to be submitted before admission)')
# 4쪽 '구분' 열은 왼쪽 세로 괘선이 없어 쓸 수 있는 폭이 32pt 뿐이다 — 짧은 말로 적는다
EN[94] = 'General'
EN[96] = 'School'
EN[97] = ('○ Those eligible for a Korean language training (D-4) visa' + NL
          + '- Applicants already in Korea must be able to change their status to D-4')
EN[98] = 'Status'
EN[99] = 'Terms'
EN[100] = '○ Language training students must register for four terms (one year)'
EN[101] = ('※ Korean proficiency is not an admission requirement; a placement test after admission assigns classes' + NL
           + '※ Detailed requirements follow University regulations and Ministry of Justice guidelines')

# ══ 6. 제출서류
EN[106] = 'Copy of passport and' + NL + '5 passport photos'
EN[110] = ('○ China: household register copy (notarized kinship if two or more)' + NL
           + '○ Other countries: see the table below')
EN[114] = ('○ Graduation (or expected) certificate and transcript' + NL
           + '○ Apostille or consular authentication; China: credential report' + NL
           + '○ Copies at application; originals by the payment deadline')
EN[116] = ('○ Guaranteed amount of KRW 8,000,000 or more' + NL
           + '○ Bank balance of the applicant or a parent (within 30 days)')
EN[118] = ('○ Employment certificate (or a business registration)' + NL
           + '○ Income: documents showing income for the last year' + NL
           + '○ Property documents, such as real-estate holdings, may be added')
EN[119] = 'Parents’ employment and' + NL + 'income certificates'
EN[120] = 'TOPIK score report'
EN[121] = '○ Only for those who have one'
EN[122] = ('※ Documents in a language other than Korean or English need a notarized Korean or English translation' + NL
           + '※ The University may request additional documents if they are needed for screening' + NL
           + '※ Submitted documents are not returned, whether or not the applicant is accepted')

# ══ 국가별 가족관계 입증서류
EN[123] = 'Family relationship documents by country'
EN[124] = 'Country'
EN[125] = 'Household register (Hukou)'
EN[126] = 'China'
EN[127] = 'Household register (So Ho Khau) or birth certificate (Giay Khai sinh)'
EN[128] = 'Vietnam'
EN[129] = 'Mongolia'
EN[130] = 'Certificate of kinship'
EN[131] = 'Philippines'
EN[132] = 'Family Certificate' + NL + 'Janmadarta' + NL + 'Paula Certificate'
EN[133] = 'Pakistan'
EN[134] = 'Nepal'
EN[135] = 'Sri Lanka'
EN[136] = 'Family certificate (Ein Thaung Su Sayin)'
EN[137] = 'Myanmar'
EN[138] = 'Family certificate (KARTU KELUARGA)'
EN[139] = 'Indonesia'
EN[140] = 'Jonmo Kagoj or Jonmo Sheet Ticket'
EN[141] = 'Bangladesh'
EN[142] = 'Kyrgyzstan · Kazakhstan ·' + NL + 'Uzbekistan · Ukraine · Thailand'
EN[143] = 'Birth certificate'
EN[144] = '※ For a country not listed above, submit an official document proving the family relationship'

# ══ 7. 연수비
EN[145] = 'Program Fees'
EN[146] = '1. Fees Payable'
EN[147] = 'Amount'
EN[148] = 'Tuition'
EN[149] = 'KRW 1,200,000 (one term)'
EN[150] = 'KRW 4,800,000 for four terms'
EN[151] = 'About KRW 200,000 (one year)'
EN[152] = 'Before National Health Insurance'
EN[153] = 'Insurance'
EN[154] = 'About KRW 5,000,000 (one year)'
EN[155] = 'Dormitory costs not included'
EN[156] = 'Total'
EN[157] = ('※ Tuition is based on the 2026 academic year and may change with yearly adjustments' + NL
           + '※ Dormitory accommodation and meal fees are separate (see “10. Dormitory”)')
EN[158] = '2. Payment and Refund'
EN[159] = 'How to pay: to the account the University gives after the announcement of results'
EN[160] = ('Admission is cancelled if payment is not made within the payment period' + NL
           + 'The Standard Admission Letter is issued only to those who have paid the tuition' + NL
           + 'If the visa is refused and entry is impossible, the tuition is refunded by University rules' + NL
           + 'Bank charges for such a remittance (including overseas transfer) are borne by the applicant' + NL
           + 'Other refunds follow University regulations')

# ══ 8. 비자 신청
EN[164] = 'Agency'
EN[167] = 'Application'
EN[168] = 'Change of status of stay (D-4)'
EN[169] = 'Korean language training (D-4) visa'
EN[170] = ('○ After payment and checks of originals,' + NL
           + 'the University sends the admission papers' + NL
           + '○ Apply at the Korean mission at home')
EN[171] = ('○ Prepare the documents as advised' + NL
           + '○ Apply at the immigration office')
EN[175] = '○ Alien registration within 90 days of entry'
EN[176] = ('※ The Standard Admission Letter is issued only to those who have paid the tuition' + NL
           + '※ Admission is cancelled if the Korean language training (D-4) visa is not issued' + NL
           + '※ Any disadvantage arising from delay or refusal of a visa is borne by the applicant')

# ══ 9. 지원 프로그램
EN[177] = 'Support Programs'
EN[178] = '1. Settling into Korea'
EN[179] = ('Tutoring with Korean students (language exchange, activities, settling into student life)' + NL
           + 'Various cultural experiences every term' + NL
           + 'Special classes to help students earn a TOPIK grade')
EN[180] = '2. Safety Education'
EN[181] = ('Regular safety training (CPR, immigration safety education)' + NL
           + 'Case-based crime prevention education')
EN[182] = '3. Living Support'
EN[183] = ('Settling-in help after arrival (dormitory, alien registration, bank account, library card)' + NL
           + 'Club activities (football, basketball, volleyball, dance, etc.)')
EN[184] = '4. Scholarships'
EN[185] = ('Scholarships may be awarded on criteria the University sets, such as attendance and grades' + NL
           + 'Criteria and amounts follow the University’s scholarship rules and are announced separately')

# ══ 10. 기숙사
EN[188] = ('Students may choose between the dormitory and housing outside the campus' + NL
           + 'A tuberculosis test certificate must be submitted with the move-in application' + NL
           + 'At least one meal a day is compulsory (the fee for at least one meal must be paid)')
EN[189] = ('Except for those with family or relatives in Korea, move-in is in six-month blocks' + NL
           + 'The amount payable may change every six months' + NL
           + 'Residents must observe the dormitory rules; breaches bring penalty points or eviction')
EN[190] = '2. Costs (per six months)'
EN[212] = 'Move-in: dormitory website → Apply (log in with date of birth) → fill in the form'
EN[213] = ('Students abroad apply through the Office of International Affairs' + NL
           + 'The first choice is assigned first; otherwise second, third or fourth, if rooms remain')
EN[214] = 'Fees: print the bill from the website and pay at Kwangju Bank or a virtual account'
EN[215] = ('Failure to pay in time counts as rejection; the room type cannot be changed after payment' + NL
           + 'Room assignments and dates are posted on the dormitory website and notified individually')

# ══ 유의사항 ①∼⑱
EN[220] = ('① All documents must be submitted as originals; those applying by e-mail must also post the originals to the address below' + NL
           + '   Office of International Affairs, 6th floor, Hosim Hall, Gwangju University, 277 Hyodeok-ro, Nam-gu, Jeonnam-Gwangju 61743, Republic of Korea' + NL
           + '② Language training students must register for four terms (one year)' + NL
           + '③ The applicant alone bears any disadvantage (cancellation of admission, etc.) caused by missing documents, errors or omissions on the application, failure to meet the requirements of this guide, an unclear address or wrong contact details, loss of contact, or entry formalities left undone' + NL
           + '④ If the documents are not enough to verify the facts, the University may ask for more, and an applicant may be excluded if they remain insufficient' + NL
           + '⑤ Applicants must check messages from the Office of International Affairs during the admission period and follow all instructions; loss of contact is at the applicant’s risk' + NL
           + '⑥ Admission is cancelled if acceptance was obtained dishonestly, such as by forged documents or an interview sat by someone else' + NL
           + '⑦ Scores for each stage and reasons for rejection are not disclosed' + NL
           + '⑧ Submitted documents are not returned, so prepare separately any documents needed for the visa' + NL
           + '⑨ Further documents for the visa or a change of status may be asked for after the process ends' + NL
           + '⑩ Admission is cancelled if the applicant proves ineligible or entry is not permitted, for example if the visa is refused' + NL
           + '⑪ Admission is cancelled if the tuition is not paid within the payment period' + NL
           + '⑫ Those submitting a certificate of prospective graduation must submit the graduation certificate before admission' + NL
           + '⑬ For notarized translation, apostille and consular confirmation, enquire at the issuing body' + NL
           + '⑭ If attendance falls below the standard set by the University and the Ministry of Justice, completion is not recognized and the status of stay may be affected' + NL
           + '⑮ Contact details must be accurate and reachable during the admission period; missed notices caused by wrong details are at the applicant’s risk')

EN[221] = ('⑯ Where the Korean text of this guide and a translation differ, the Korean text prevails' + NL
           + '⑰ Matters not in this guide follow the University’s academic rules; others are decided by the Office of International Affairs' + NL
           + '⑱ Inquiries: +82-62-670-2855 (Chinese), 2779 (Vietnamese), 2569 (Mongolian/others), 2858 (English)')

# ══ 캠퍼스 안내
EN[223] = ('※ Building locations and interior VR tour: https://www.gwangju.ac.kr/page/?site=pvr&mn=871' + NL
           + '※ Address: Office of International Affairs, 6th floor, Hosim Hall, Gwangju University, '
           '277 Hyodeok-ro, Nam-gu, Jeonnam-Gwangju Integrated Special City 61743, Republic of Korea')
EN[225] = 'Country in charge'
EN[227] = 'English-speaking'
EN[228] = 'Other countries'

# ─────────────────────────────────────────────────────────────────────
lack = []
rows = []
for i, k in enumerate(KS):
    v = EN[i]
    if v is None:
        v = en_ug.T.get(k) or en_gr.T.get(k)
        src = 'ug/gr'
    else:
        src = 'new'
    if v is None:
        lack.append((i, k))
        continue
    rows.append((k, v, src))

if lack:
    for i, k in lack:
        print('LACK %3d %s' % (i, k[:60]))
    sys.exit('대역이 빈 열쇠가 %d 개 있다' % len(lack))

f = io.open('en_kl.py', 'w', encoding='utf-8')
f.write('# -*- coding: utf-8 -*-' + NL
        + '"""어학연수 모집요강 — 영문 대역.' + NL + NL
        + 'mk_en_kl.py 가 만든다(열쇠는 keys_kl.txt 에서 그대로 가져온다).' + NL
        + '용어는 검수 완료된 학부·대학원 영문본을 따른다.' + NL + '"""' + NL + NL
        + 'T = {' + NL)
for k, v, src in rows:
    f.write(' %r:%s   %r,%s' % (k, NL, v, NL))
f.write('}' + NL + NL + 'OVER = {' + NL)
for k, v in OVER.items():
    f.write(' %r: %r,%s' % (k, v, NL))
f.write('}' + NL)
f.close()
print('en_kl.py  %d keys (새로 쓴 것 %d, 학부·대학원에서 가져온 것 %d)'
      % (len(rows), sum(1 for r in rows if r[2] == 'new'),
         sum(1 for r in rows if r[2] == 'ug/gr')))
