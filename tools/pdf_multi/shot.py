import fitz, sys
doc = fitz.open(sys.argv[1])
for a in sys.argv[2:]:
    if ':' in a:
        p, box = a.split(':'); x0,y0,x1,y1 = [float(v) for v in box.split(',')]
        clip = fitz.Rect(x0,y0,x1,y1)
    else:
        p, clip = a, None
    pg = doc[int(p)-1]
    pg.get_pixmap(dpi=170, clip=clip).save('s_%s.png' % p)
    print('s_%s.png' % p)
