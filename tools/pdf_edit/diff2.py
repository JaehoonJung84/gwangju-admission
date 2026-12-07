import sys, fitz, difflib, io
a=fitz.open(sys.argv[1]); b=fitz.open(sys.argv[2])
o=io.open(sys.argv[3],"w",encoding="utf-8")
for i in range(a.page_count):
    ta=[l for l in a[i].get_text().splitlines() if l.strip()]
    tb=[l for l in b[i].get_text().splitlines() if l.strip()]
    d=[x for x in difflib.unified_diff(ta,tb,lineterm="",n=0)]
    o.write("===== page %d  (%d -> %d lines)\n"%(i+1,len(ta),len(tb)))
    for x in d[2:]: o.write(x+"\n")
o.close()
