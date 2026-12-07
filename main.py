import json,os,urllib.request as u
E=os.getenv("MAKEFUN_ENV_URL");ST=[];PM=[];PK=[]
T=lambda x,y:x*4+(y>>1)if 0<=x<8 and 0<=y<8 and (x+y)&1<1 else -1
for z in range(32):
 r,f=z>>2,(z&3)*2+(z>>2&1)
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):ST.append((T(r+a,f+b),T(r+2*a,f+2*b)))
 PM.append(100+r*(r+3)//2+3*(1<r<6)*(1<f<6)-2*(f in(0,7))+(6 if r<1 and f in(2,6) else 3 if r<1 and f==4 else 0));PK.append(222+4*(min(f,7-f)+min(r,7-r)))
N=L=0;I=-100001;TT={};HI=[0]*2048;KI=[0]*256
def g(b,w,k,s):
 ow,fo=(w,b)if s else(b,w);oc=b|w;cr=15<<28-28*s;cp=[];qt=[];ca,qa=cp.append,qt.append;m=ow
 while m:
  p=m&-m;z=p.bit_length()-1;m^=p;kg=k>>z&1;ds=range(4)if kg else(s*2,s*2+1)
  for i in ds:
   st,jm=ST[z*4+i]
   if st>=0 and not(oc>>st&1 or cp):qa(z|st<<5|(1<<10 if not kg and cr>>st&1 else 0))
   if jm>=0 and not oc>>jm&1 and fo>>st&1:
    cap=1<<st
    if not kg and cr>>jm&1:ca(z|jm<<5|cap<<11|1<<10);continue
    h=[(jm,oc&~p&~cap,fo&~cap,cap)]
    while h:
     cz,co,cf,cap=h.pop();C2=0
     for j in ds:
      st2,jm2=ST[cz*4+j]
      if jm2<0 or co>>jm2&1 or not cf>>st2&1:continue
      C2=1;nc=cap|1<<st2
      if not kg and cr>>jm2&1:ca(z|jm2<<5|nc<<11|1<<10)
      else:h.append((jm2,co&~(1<<st2),cf&~(1<<st2),nc))
     if not C2:ca(z|cz<<5|cap<<11)
 return cp or qt
def v(b,w,k,s,nm):
 e=0
 for m,sg in((b,1),(w,-1)):
  while m:
   p=m&-m;z=p.bit_length()-1;m^=p;q=z if sg>0 else 31-z;e+=sg*(PK[q]if k>>z&1 else PM[q])
 return (e if s<1 else -e)+2*nm-14
def m(b,w,k,s,mv):
 f,t,cap=mv&31,mv>>5&31,mv>>11;fb,tb=1<<f,1<<t;nk=(k&~fb&~cap)|(tb if mv>>10&1 or k&fb else 0)
 return ((b&~fb)|tb,w&~cap,nk) if s<1 else (b&~cap,(w&~fb)|tb,nk)
def r(b,w,k,s,d,a,e,ply,q):
 global N;N+=1
 if N>L:raise Exception
 if q>39:return 0
 key=b|w<<32|k<<64|s<<96;en=TT.get(key);Z=0
 if en:
  fl,o,Z=en>>6&3,(en>>8&0x3FFFF)-131072,en>>26
  if en&63>=d and ply:
   o-=ply*((o>99800)-(o<-99800))
   if fl<1 or fl==1 and o>=e or fl>1 and o<=a:return o
 V=g(b,w,k,s)
 if not V:return -100000+ply
 if d<1 and not V[0]>>11:return v(b,w,k,s,len(V))
 V.sort(key=lambda mv:-10**9 if mv==Z else -10**8-((mv>>11)&k).bit_count()*300-((mv>>11)&~k).bit_count()*100 if mv>>11 else -10**7 if mv==KI[ply] else -HI[s*1024+(mv&1023)]);B=I;Z=V[0];a0=a
 for i,mv in enumerate(V):
  nb,nw,nk=m(b,w,k,s,mv);nq=0 if mv>>11 else q+1
  if len(V)==1:o=-r(nb,nw,nk,1-s,d,-e,-a,ply+1,nq)
  elif i==0:o=-r(nb,nw,nk,1-s,d-1,-e,-a,ply+1,nq)
  else:
   o=-r(nb,nw,nk,1-s,d-1,-a-1,-a,ply+1,nq)
   if o>a and o<e:o=-r(nb,nw,nk,1-s,d-1,-e,-a,ply+1,nq)
  if o>B:B,Z=o,mv
  if o>a:a=o
  if a>=e:
   if not mv>>11:HI[s*1024+(mv&1023)]+=d*d;KI[ply]=mv
   break
 TT[key]=max(d,0)|((B>=e)or(B<=a0)*2)<<6|(B+ply*((B>99800)-(B<-99800))+131072)<<8|Z<<26
 return B
def s(b,w,k,s,q):
 global N,L;V=g(b,w,k,s)
 if len(V)==1:
  mv=V[0];return mv&31,mv>>5&31,mv>>11,mv>>10&1
 N=0;O=V;Z=V[0]
 for d in range(1,40):
  L=BUD*(d>1)or 1<<60;a=I;res=[]
  try:
   for mv in O:
    nb,nw,nk=m(b,w,k,s,mv);nq=0 if mv>>11 else q+1
    if res:
     o=-r(nb,nw,nk,1-s,d-1,-a-1,-a,1,nq)
     if o>a:o=-r(nb,nw,nk,1-s,d-1,I,-a,1,nq)
    else:o=-r(nb,nw,nk,1-s,d-1,I,-a,1,nq)
    res.append((o,mv));a=max(a,o)
  except Exception:break
  res.sort(key=lambda x:-x[0]);O=[mv for _,mv in res];Z,sc=O[0],res[0][0]
  if N>BUD*.6 or sc>99879:break
 return Z&31,Z>>5&31,Z>>11,Z>>10&1
n=lambda z:"abcdefgh"[(z&3)*2+(z>>2&1)]+str(z//4+1)
def y(mv,lg):
 f,t,cap,crown=mv
 if not cap:return n(f)+n(t)
 for x in lg:
  if x[:2]==n(f) and x[-2:]==n(t) and len(x)==2*cap.bit_count()+2:return x
 return n(f)+n(t)
p=lambda path,obj:json.load(u.urlopen(u.Request(E+path,data=json.dumps(obj).encode())))
sp=gm=0
while 1:
 G=p("/game",{})
 if G["status"]=="done":break
 wt=2**((G.get("opponent_rating",1250)-1250)/350)
 while G["status"]=="your_move":
  P=G["position"].split();b=w=k=0
  for i,ch in enumerate(P[0]):
   if ch in"bB":b|=1<<i
   if ch in"wW":w|=1<<i
   if ch in"BW":k|=1<<i
  BUD=min(12e4,max(8e2,(13e6-sp)/(24-gm)/32*wt));mv=s(b,w,k,P[1]!="b",int(P[2]));sp+=N
  if len(TT)>6e5:TT.clear()
  G=p("/move",{"game":G["game"],"move":y(mv,G["legal_moves"])})
 gm+=1
