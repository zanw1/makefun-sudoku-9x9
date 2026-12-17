import os
ALL=(1<<3240)-1
L=ALL//1023
H=L<<9
J=H-L
def _build():
    p10=((1<<90)-1)//1023
    g=[0]*27
    uu=[0]*81
    off=[0]*81
    order = b'(\x1f\')1\x16\x1e &*02:\r\x15\x17\x1d!%+/39;C\x04\x0c\x0e\x14\x18\x1c"$,.48<BDL\x03\x05\x0b\x0f\x13\x19\x1b#-57=AEKM\x02\x06\n\x10\x12\x1a6>@FJN\x01\x07\t\x11?GIO\x00\x08HP'
    for s,i in enumerate(order):
        r,c=divmod(i,9)
        b=r//3*3+c//3
        u=(1<<(810+90*r+c))|(1<<(1620+90*c+r))\
|(1<<(2430+90*b+r%3*3+c%3))
        uu[s]=u
        off[i]=9*s-49
        m=(1<<(10*s))|u
        g[r]|=m
        g[9+c]|=m
        g[18+b]|=m
    for r in range(9):
        g[r]|=1<<(819+90*r)
        g[9+r]|=1<<(1629+90*r)
        g[18+r]|=1<<(2439+90*r)
    low=(1<<810)-1
    keep=[]
    rec=[None]*3241
    ka=keep.append
    for s,i in enumerate(order):
        r,c=divmod(i,9)
        b=r//3*3+c//3
        m=g[r]|g[9+c]|g[18+b]
        p=m&low
        q=m^p^uu[s]
        ss=10*s
        p^=1<<ss
        basek=ALL^((1023<<ss)|uu[s]*p10)
        t=[]
        ta=t.append
        for d in range(9):
            k=basek^p^q
            ka(k)
            ta((i,49+d,k))
            p<<=1
            q<<=10
        rec[ss+1:ss+10]=t
        for z in(811+90*r+c,1621+90*c+r,
                  2431+90*b+r%3*3+c%3):
            rec[z:z+81:10]=t
    return keep,rec,tuple(off)
KEEP,REC,OFF=_build()
def _search(x,ans,known=True,rec=REC,low=L,high=H,j=J,bl=int.bit_length):
    while True:
        while True:
            if not x:
                return ans
            d=(x^high)-low
            if not known and d&high:
                return None
            y=x&d
            e=y+j
            singles=(x^e)&high
            if not singles:
                break
            m=x&((singles>>9)*511)
            while m:
                i,ch,k=rec[bl(m)]
                ans[i]=ch
                x&=k
                m&=k
        cur=y
        dn=e
        while True:
            cur&=dn
            dn=cur+j
            found=(x^dn)&high
            if found:
                break
        base=bl(found&-found)-10
        cand=(x>>base)&511
        while cand:
            lsb=cand&-cand
            cand^=lsb
            i,ch,k=rec[base+bl(lsb)]
            ans[i]=ch
            if not cand:
                x&=k
                break
            r=_search(x&k,ans,False)
            if r is not None:
                return r
def solve(p,keep=KEEP,allx=ALL,off=OFF):
    if 46 not in p:
        return p
    x=allx
    for i,ch in enumerate(p):
        if ch!=46:
            x&=keep[off[i]+ch]
    return _search(x,bytearray(p))
def main():
    e=os.environ.get
    inp, out = e("MAKEFUN_INPUT_DIR", "/input"), e("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out,exist_ok=True)
    for name in os.listdir(inp):
        if name[-3:] == ".in":
            data = open(inp + "/" + name, "rb").read().split()
            cache,res={},[]
            ra=res.append
            for p in data[1:1+int(data[0])]:
                r=cache.get(p)
                if r is None:
                    r=solve(p)
                    cache[p]=r
                ra(r)
            open(out + "/" + name[:-3] + ".out", "wb").write(
                b"\n".join(res) + b"\n")
main()
