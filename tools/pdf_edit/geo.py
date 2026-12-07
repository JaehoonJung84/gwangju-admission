import sys, fitz, collections
d=fitz.open(sys.argv[1]); p=d[int(sys.argv[2])-1]
y0,y1=float(sys.argv[3]),float(sys.argv[4])
o=open(sys.argv[5],'w',encoding='utf-8')
V=collections.defaultdict(list); Hh=collections.defaultdict(list); fills=[]
for dr in p.get_drawings():
    r=dr["rect"]
    if r.y1<y0 or r.y0>y1: continue
    if dr["type"]=="s":
        for it in dr["items"]:
            if it[0]!="l": continue
            (ax,ay),(bx,by)=it[1],it[2]
            if abs(ax-bx)<0.05: V[round(ax,2)].append((round(min(ay,by),2),round(max(ay,by),2),dr["width"]))
            elif abs(ay-by)<0.05: Hh[round(ay,2)].append((round(min(ax,bx),2),round(max(ax,bx),2),dr["width"]))
    else:
        fills.append((dr.get("fill"), [round(v,2) for v in r], len(dr["items"])))
o.write("VERTICAL x: %s\n"%sorted(V))
for x in sorted(V): o.write("   x=%7.2f  %s\n"%(x,sorted(V[x])))
o.write("HORIZ y: %s\n"%sorted(Hh))
for y in sorted(Hh): o.write("   y=%7.2f  %s\n"%(y,sorted(Hh[y])))
o.write("FILLS\n")
for f in fills: o.write("   %s %s n=%d\n"%f)
o.close()
