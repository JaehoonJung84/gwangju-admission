# -*- coding: utf-8 -*-
"""글월 한 줄이 어느 굵기·크기에서 몇 pt 인지 잰다.  python w.py vi 400 8 "글월" ...

  python w.py vi 400 8 --file cand.txt   (줄마다 재서 한도와 견준다)
"""
import sys, io, os
import fitz

lang, w, size = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
args = sys.argv[4:]
lim = None
if args and args[0] == '--lim':
    lim = float(args[1]); args = args[2:]
if args and args[0] == '--file':
    args = [l.rstrip('\n') for l in io.open(args[1], encoding='utf-8') if l.strip()]
f = fitz.Font(fontfile=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                    'fonts', 'Noto-%s-%d.ttf' % (lang, w)))
for t in args:
    x = f.text_length(t, size)
    mark = '' if lim is None else ('  OK' if x <= lim else '  넘침 %+.1f' % (x - lim))
    print('%7.1f%s  %s' % (x, mark, t))
