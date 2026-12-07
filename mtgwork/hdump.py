import sys, os
sys.path.insert(0, r"C:\projects\tools\hwp")
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import hwpread

P = [
    r"C:\Users\user\Desktop\★국제협력처\0. 보고서\20260922 편입학 마감일 이후 합격 및 등록 인원 현황\20260922 편입학 마감일 이후 합격 및 등록 인원 현황(최종).hwp",
]
for p in P:
    print("####", os.path.basename(p))
    paras = hwpread.read(p)[0]
    for a in paras:
        t = a['text'].strip()
        if t:
            print(t)
