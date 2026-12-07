# -*- coding: utf-8 -*-
"""디자인 PDF 글월을 '원본 글꼴 그대로' 옮기고, 같은 글꼴로 새 글월을 더한다.

글꼴을 다시 만들 필요가 없다 — 쪽의 내용흐름(content stream)에서
  · 글자 찍는 자리(Tm)만 바꿔 옮기고
  · 새 글월은 그 쪽이 이미 쓰고 있는 글꼴 자원·글리프 번호로 찍는다.
쪽 본문뿐 아니라 그 안에 놓인 Form XObject 까지 함께 다룬다.
"""
import fitz, re

NUM=r"[-+]?[0-9]*\.?[0-9]+"

def _n(v):
    s=("%.4f"%v).rstrip("0").rstrip(".")
    return "0" if s in ("","-0") else s

def _resolve(doc, key):
    """'<<...>>' 또는 '123 0 R' 을 풀어 글꼴 이름->xref"""
    t,v=key
    if t=="xref": v=doc.xref_object(int(v.split()[0]))
    out={}
    for name,xr in re.findall(r"/([A-Za-z0-9_.#\-]+)\s+(\d+)\s+0\s+R", v):
        out[name]=int(xr)
    return out

def _tounicode(doc, xref):
    tu=doc.xref_get_key(xref,"ToUnicode")
    if tu[0]!="xref": return {}
    data=doc.xref_stream(int(tu[1].split()[0])).decode("latin-1"); m={}
    for blk in re.findall(r"beginbfchar(.*?)endbfchar", data, re.S):
        for src,dst in re.findall(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", blk):
            m[int(src,16)]="".join(chr(int(dst[i:i+4],16)) for i in range(0,len(dst),4))
    for blk in re.findall(r"beginbfrange(.*?)endbfrange", data, re.S):
        for lo,hi,dst in re.findall(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", blk):
            lo,hi,base=int(lo,16),int(hi,16),int(dst,16)
            for k in range(lo,hi+1): m[k]=chr(base+k-lo)
    return m

def _widths(doc, xref):
    o=" ".join(doc.xref_object(xref).split())
    if "/Type0" in o:
        m=re.search(r"/DescendantFonts\s*\[\s*(\d+) 0 R", o) or re.search(r"/DescendantFonts\s*(\d+) 0 R", o)
        dx=int(m.group(1))
        dobj=doc.xref_object(dx)
        if dobj.lstrip().startswith("["): dx=int(re.search(r"(\d+) 0 R", dobj).group(1))
        do=" ".join(doc.xref_object(dx).split())
        dm=re.search(r"/DW\s*("+NUM+")", do)
        dw=float(dm.group(1)) if dm else 1000.0
        W={}
        wsrc=None
        wr=re.search(r"/W\s*(\d+) 0 R", do)
        if wr: wsrc=doc.xref_object(int(wr.group(1))).strip().lstrip("[").rstrip("]")
        else:
            wm=re.search(r"/W\s*\[(.*)\]", do, re.S)
            wsrc=wm.group(1) if wm else None
        if wsrc:
            toks=re.findall(r"\[[^\]]*\]|"+NUM, wsrc); i=0
            while i<len(toks):
                if i+1<len(toks) and toks[i+1].startswith("["):
                    c=int(float(toks[i])); 
                    for j,v in enumerate(re.findall(NUM,toks[i+1])): W[c+j]=float(v)
                    i+=2
                elif i+2<len(toks):
                    c0,c1,v=int(float(toks[i])),int(float(toks[i+1])),float(toks[i+2])
                    if c1>=c0 and c1-c0<70000:
                        for c in range(c0,c1+1): W[c]=v
                    i+=3
                else: break
        return W,dw,2
    fm=re.search(r"/FirstChar\s*(\d+)", o)
    fc=int(fm.group(1)) if fm else 0
    W={}
    wm=re.search(r"/Widths\s*\[(.*?)\]", o, re.S)
    if wm:
        for j,v in enumerate(re.findall(NUM, wm.group(1))): W[fc+j]=float(v)
    return W,500.0,1

class Font:
    def __init__(self, doc, res, xref):
        self.res=res; self.xref=xref
        self.uni=_tounicode(doc,xref)
        self.W,self.dw,self.nb=_widths(doc,xref)
        self.rev={}
        for c,u in sorted(self.uni.items()):
            if len(u)==1: self.rev.setdefault(u,c)
    def w(self,c): return self.W.get(c,self.dw)/1000.0
    def has(self,text): return all(ch in self.rev for ch in text)
    def missing(self,text): return [ch for ch in text if ch not in self.rev]
    def hexstr(self,text):
        f="%%0%dX"%(2*self.nb)
        return "".join(f%self.rev[ch] for ch in text)
    def width(self,text,size,hs=1.0):
        return sum(self.w(self.rev[ch]) for ch in text)*size*hs

_ESC={"n":10,"r":13,"t":9,"b":8,"f":12,"(":40,")":41,"\\":92}
def _decode(blob, nb):
    """<hex> 와 (literal) 이 섞인 조각에서 글자 코드 뽑기"""
    codes=[]; i=0; n=len(blob)
    while i<n:
        ch=blob[i]
        if ch=="<":
            j=blob.index(">",i); h=blob[i+1:j]
            for k in range(0,len(h),nb*2): codes.append(int(h[k:k+nb*2].ljust(nb*2,"0"),16))
            i=j+1; continue
        if ch=="(":
            by=[]; i+=1
            while i<n and blob[i]!=")":
                if blob[i]=="\\":
                    i+=1; c=blob[i]
                    if c.isdigit():
                        o=""
                        while i<n and blob[i].isdigit() and len(o)<3: o+=blob[i]; i+=1
                        by.append(int(o,8)); continue
                    by.append(_ESC.get(c, ord(c))); i+=1; continue
                by.append(ord(blob[i])); i+=1
            i+=1
            for k in range(0,len(by),nb):
                v=0
                for q in range(nb): v=v*256+(by[k+q] if k+q<len(by) else 0)
                codes.append(v)
            continue
        i+=1
    return codes

class Item:
    __slots__=("font","size","hs","x","y","text","a","b","c","d","ms","me","te","tc","tw","st",
               "ts","tds","tdx","tdy","e0","f0")
    def __repr__(self):
        return "<%s %.1f,%.1f %s sz%.2f hs%.2f %r>"%(self.st.tag,self.x,self.y,self.font.res,self.size,self.hs,self.text)
    def width(self, text=None):
        """글자사이(Tc)까지 넣은 글월 폭.
           PDF 셈법: 한 글자 나아감 = (w0*Tf크기 + Tc) * 가로비율 * Tm세로값"""
        t=self.text if text is None else text
        return self.font.width(t,self.size,self.hs)+self.tc*len(t)*self.d*self.hs

class Stream:
    def __init__(self, doc, xref, fonts, tag):
        self.doc=doc; self.xref=xref; self.tag=tag
        self.src=doc.xref_stream(xref).decode("latin-1")
        self.fonts=fonts
        self.edits=[]; self.append=[]
    def parse(self):
        out=[]; cf=None; csz=1.0; cur=None; tc=0.0; tw=0.0; td=None; btpos=None
        STR=r"\((?:\\.|[^()\\])*\)"
        pat=re.compile(r"/([A-Za-z0-9_.#\-]+)\s+("+NUM+r")\s+Tf"
                       r"|("+NUM+r")\s+("+NUM+r")\s+("+NUM+r")\s+("+NUM+r")\s+("+NUM+r")\s+("+NUM+r")\s+Tm"
                       r"|(\[(?:"+STR+r"|<[0-9A-Fa-f]*>|[^\]])*\])\s*TJ"
                       r"|(<[0-9A-Fa-f]*>|"+STR+r")\s*Tj"
                       r"|("+NUM+r")\s+(Tc|Tw)"
                       r"|("+NUM+r")\s+("+NUM+r")\s+(Td|TD)"
                       r"|(BT)", re.S)
        for m in pat.finditer(self.src):
            if m.group(1) is not None:
                cf=self.fonts.get(m.group(1)); csz=float(m.group(2)); continue
            if m.group(3) is not None:
                cur=[float(m.group(i)) for i in range(3,9)]+[m.start(), m.end()]; td=None; continue
            if m.group(13) is not None:
                td=(float(m.group(13)), float(m.group(14)), m.start(), m.end()); continue
            if m.group(16) is not None:
                btpos=m.start(); continue
            if m.group(11) is not None:
                if m.group(12)=="Tc": tc=float(m.group(11))
                else: tw=float(m.group(11))
                continue
            if cur is None or cf is None: continue
            blob=m.group(9) if m.group(9) is not None else m.group(10)
            codes=_decode(blob, cf.nb)
            it=Item(); a,b,c,dd,e,f,ms,me=cur
            it.font=cf; it.a=a; it.b=b; it.c=c; it.d=dd
            it.size=dd*csz; it.hs=(a/dd if dd else 1.0)
            it.e0=e; it.f0=f
            if td is None:
                it.tds=None; it.tdx=0.0; it.tdy=0.0
                it.x=e; it.y=f
            else:
                tx,ty,ta,tb=td
                it.tds=(ta,tb); it.tdx=tx; it.tdy=ty
                it.x=a*tx+c*ty+e; it.y=b*tx+dd*ty+f
            it.ms=ms; it.me=me; it.ts=m.start(); it.te=m.end(); it.st=self
            it.tc=tc; it.tw=tw
            it.text="".join(cf.uni.get(k,"") for k in codes)
            out.append(it)
        return out
    def move(self, it, dx, dy=0.0):
        if abs(dx)<1e-9 and abs(dy)<1e-9: return
        if it.tds is None:
            span=(it.ms,it.me)
            new="%s %s %s %s %s %s Tm"%(_n(it.a),_n(it.b),_n(it.c),_n(it.d),_n(it.e0+dx),_n(it.f0+dy))
        else:
            span=it.tds
            sx=it.a if it.a else 1.0; sy=it.d if it.d else 1.0
            new="%s %s Td"%(_n(it.tdx+dx/sx),_n(it.tdy+dy/sy))
        for (a,b,old) in self.edits:
            if (a,b)==span:
                if old!=new: raise RuntimeError("한 자리를 두 값으로 옮기려 함")
                return
        self.edits.append((span[0],span[1],new))

    def drop(self, it):
        """글월 하나를 지운다 (글자 보이기 명령만 비운다)"""
        for (a,b,old) in self.edits:
            if (a,b)==(it.ts,it.te): return
        self.edits.append((it.ts,it.te,""))

    def settext(self, it, text):
        """같은 글꼴로 글월만 바꾼다"""
        miss=it.font.missing(text)
        if miss: raise RuntimeError("%s 글꼴에 없는 글자 %s"%(it.font.res,miss))
        self.edits.append((it.ts,it.te,"<%s>Tj"%it.font.hexstr(text)))

    def raw(self, a, b, new):
        self.edits.append((a,b,new))
    def clone(self, it, text, x, y, size=None, hs=None):
        """본보기 글월 바로 뒤에 같은 글꼴·같은 색으로 새 글월을 끼운다.
           (글꼴·색·오려내기 상태를 그대로 물려받으니 따로 맞출 필요가 없다)"""
        miss=it.font.missing(text)
        if miss: raise RuntimeError("%s 글꼴에 없는 글자 %s"%(it.font.res,miss))
        sz=it.size if size is None else size
        h=it.hs if hs is None else hs
        a=sz*h/(it.size/it.d) if it.d else sz*h      # Tf 크기가 1 이 아닐 수도
        dscale=sz/(it.size/it.d) if it.d else sz
        op=" %s 0 0 %s %s %s Tm <%s>Tj"%(_n(a),_n(dscale),_n(x),_n(y),it.font.hexstr(text))
        self.edits.append((it.te,it.te,op))
    def clone_runs(self, it, runs, x, y, size=None):
        """본보기 글월 뒤에 여러 글꼴을 섞어 한 줄을 끼운다(끝에 원래 글꼴로 되돌림)"""
        sz=it.size if size is None else size
        csz=it.size/it.d if it.d else it.size
        ops=[]; cx=x
        for f,t in runs:
            if not t: continue
            miss=f.missing(t)
            if miss: raise RuntimeError("%s 에 없는 글자 %s"%(f.res,miss))
            ops.append("/%s 1 Tf %s 0 0 %s %s %s Tm <%s>Tj"%(
                f.res,_n(sz*it.hs),_n(sz),_n(cx),_n(y),f.hexstr(t)))
            cx+=f.width(t,sz,it.hs)+it.tc*len(t)*it.d*it.hs
        ops.append("/%s %s Tf"%(it.font.res,_n(csz)))
        self.edits.append((it.te,it.te," "+" ".join(ops)+" "))
        return cx-x

    def flush(self):
        if not self.edits and not self.append: return False
        s=self.src; out=[]; last=0
        for a,b,new in sorted(self.edits):
            if a<last: raise RuntimeError("겹친 수정 %d<%d"%(a,last))
            out.append(s[last:a]); out.append(new); last=b
        out.append(s[last:])
        data="".join(out)
        if self.append: data+="\n"+"\n".join(self.append)+"\n"
        self.doc.update_stream(self.xref, data.encode("latin-1"))
        self.src=data; self.edits=[]; self.append=[]
        return True

class CS:
    """쪽 본문 + 그 안의 Form XObject 를 한꺼번에"""
    def __init__(self, doc, pno):
        self.doc=doc; self.pno=pno; self.page=doc[pno]
        self.H=self.page.rect.height
        self.streams=[]
        cached={}
        def fonts_of(resdict):
            out={}
            for name,xr in resdict.items():
                if xr not in cached:
                    try: cached[xr]=Font(doc,name,xr)
                    except Exception: cached[xr]=None
                f=cached[xr]
                if f is not None:
                    out[name]=Font.__new__(Font)
                    out[name].__dict__ if False else None
                    # 같은 글꼴이라도 자원 이름은 흐름마다 다르다
                    g=cached[xr]
                    nf=Font.__new__(Font)
                    nf.res=name; nf.xref=g.xref; nf.uni=g.uni; nf.W=g.W; nf.dw=g.dw; nf.nb=g.nb; nf.rev=g.rev
                    out[name]=nf
            return out
        pres=doc.xref_get_key(self.page.xref,"Resources")
        pf=fonts_of(_resolve(doc,_subkey(doc,pres,"Font")))
        for i,x in enumerate(self.page.get_contents()):
            self.streams.append(Stream(doc,x,pf,"page%d"%i))
        for xr,name,_,_ in [(a,b,c,dd) for a,b,c,dd in self.page.get_xobjects()]:
            o=doc.xref_object(xr)
            if "/Form" not in o: continue
            mt=re.search(r"/Matrix\s*\[([^\]]*)\]", o)
            if mt and [float(v) for v in re.findall(NUM,mt.group(1))]!=[1,0,0,1,0,0]: 
                print("  ! %s Matrix 가 단위행렬이 아님 — 건너뜀"%name); continue
            rk=doc.xref_get_key(xr,"Resources")
            xf=fonts_of(_resolve(doc,_subkey(doc,rk,"Font")))
            self.streams.append(Stream(doc,xr,xf,name))
        self.items=[]
        for st in self.streams: self.items+=st.parse()
    def top(self, it): return self.H-it.y            # 위에서 잰 y
    def flush(self):
        return sum(1 for st in self.streams if st.flush())

def _subkey(doc, key, sub):
    """Resources 값에서 /Font 항목만 꺼낸다"""
    t,v=key
    if t=="xref": v=doc.xref_object(int(v.split()[0]))
    m=re.search(r"/"+sub+r"\s*(<<.*?>>|\d+\s+0\s+R)", v, re.S)
    if not m: return ("dict","<<>>")
    g=m.group(1)
    if g.startswith("<<"):
        # 중첩 >> 까지 제대로 자르기
        i=v.index(g); depth=0; j=i
        while j<len(v):
            if v[j:j+2]=="<<": depth+=1; j+=2; continue
            if v[j:j+2]==">>":
                depth-=1; j+=2
                if depth==0: break
                continue
            j+=1
        return ("dict", v[i:j])
    return ("xref", g)
