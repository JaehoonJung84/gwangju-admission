import struct, sys
import hwpread as H
doc, secs, comp = H.sections(sys.argv[1])
ci=-1
for t,l,p,a,b in H.records(doc):
    if t==H.T_CHAR_SHAPE:
        ci+=1
        sz=struct.unpack_from('<i',p,42)[0]
        pr=struct.unpack_from('<I',p,46)[0]
        col=struct.unpack_from('<I',p,52)[0]
        f=struct.unpack_from('<7H',p,0)
        rat=struct.unpack_from('<7B',p,14)[0]
        spc=struct.unpack_from('<7b',p,28)[0]
        print('cs=%-3d %4dpt/100 italic=%d bold=%d prop=%08x color=%06x face=%d 장평=%d 자간=%d'%(ci,sz,pr&1,(pr>>1)&1,pr,col&0xffffff,f[0],rat,spc))
    elif t==H.TAG+1:
        pass
# 글꼴 이름
names=[]
for t,l,p,a,b in H.records(doc):
    if t==H.TAG+2:
        n=struct.unpack_from('<H',p,2)[0] if False else None
print('---faces---')
k=-1
for t,l,p,a,b in H.records(doc):
    if t==H.TAG+2:
        k+=1
        ln=struct.unpack_from('<H',p,1)[0]
        nm=p[3:3+ln*2].decode('utf-16-le')
        print(k,l,nm)
