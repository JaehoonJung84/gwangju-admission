import struct, sys
import hwpread as H
doc, secs, comp = H.sections(sys.argv[1])
recs=[p for t,l,p,a,b in H.records(doc) if t==H.T_CHAR_SHAPE]
print('n=',len(recs),'len=',len(recs[0]))
for off in range(0,len(recs[0])-4):
    vals=[struct.unpack_from('<i',r,off)[0] for r in recs]
    if all(400<=v<=4000 and v%50==0 for v in vals):
        print('off',off,vals)
