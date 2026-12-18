import os
L=(1<<3240)//1023
H=L<<9
J=H-L
def _search(x,ans,rec,known=True,low=L,high=H,j=J,bl=int.bit_length):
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
   r=_search(x&k,ans,rec,False)
   if r is not None:
    return r
def main():
 allx=(1<<3240)-1
 p10=((1<<90)-1)//1023
 g=[0]*27
 uu=[0]*81
 off=[0]*81
 rcb=[]
 order=b'(\x1f\')1\x16\x1e &*02:\r\x15\x17\x1d!%+/39;C\x04\x0c\x0e\x14\x18\x1c"$,.48<BDL\x03\x05\x0b\x0f\x13\x19\x1b#-57=AEKM\x02\x06\n\x10\x12\x1a6>@FJN\x01\x07\t\x11?GIO\x00\x08HP'
 for s,i in enumerate(order):
  r,c=divmod(i,9)
  b=r//3*3+c//3
  rcb.append((r,c,b))
  u=(1<<(810+90*r+c))|(1<<(1620+90*c+r))|(1<<(2430+90*b+r%3*3+c%3))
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
  r,c,b=rcb[s]
  m=g[r]|g[9+c]|g[18+b]
  p=m&low
  q=m^p^uu[s]
  ss=10*s
  p^=1<<ss
  basek=allx^((1023<<ss)|uu[s]*p10)
  t=[]
  ta=t.append
  for ch in b'123456789':
   k=basek^p^q
   ka(k)
   ta((i,ch,k))
   p<<=1
   q<<=10
  rec[ss+1:ss+10]=t
  for z in(811+90*r+c,1621+90*c+r,2431+90*b+r%3*3+c%3):
   rec[z:z+81:10]=t
 eg=os.environ.get
 sd=eg("MAKEFUN_INPUT_DIR","/input")
 dd=eg("MAKEFUN_OUTPUT_DIR","/output")
 os.makedirs(dd,exist_ok=True)
 for fn in os.listdir(sd):
  if fn.endswith(".in"):
   pl=open(sd+"/"+fn,"rb").read().split()
   memo={}
   rows=[]
   push=rows.append
   for pz in pl[1:1+int(pl[0])]:
    cv=memo.get(pz)
    if cv is None:
     if 46 not in pz:
      cv=pz
     else:
      x=allx
      for i,ch in enumerate(pz):
       if ch!=46:
        x&=keep[off[i]+ch]
      cv=_search(x,bytearray(pz),rec)
     memo[pz]=cv
    push(cv)
   open(dd+"/"+fn[:-3]+".out","wb").write(b"\n".join(rows)+b"\n")
main()
_hard_exit=os._exit
_hard_exit(0)
