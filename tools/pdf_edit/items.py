import sys, fitz, csedit
d=fitz.open(sys.argv[1]); pno=int(sys.argv[2])
o=open(sys.argv[3],'w',encoding='utf-8')
cs=csedit.CS(d,pno-1)
for i,it in enumerate(cs.items):
    o.write("%3d %-7s %-8s sz%.2f hs%.2f tc%.3f  x=%8.3f y=%8.3f top=%8.3f  %r\n"%(
        i,it.st.tag,it.font.res,it.size,it.hs,it.tc,it.x,it.y,cs.H-it.y,it.text))
o.close()
