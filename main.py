import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
S=[];J=[];D=[0,0,2,4,7,11,16,0];M=[];K=[]
for z in range(32):
 r=z>>2;f=(z&3)*2+(r&1)
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b;S+=[x*4+(y>>1) if 0<=x<8 and 0<=y<8 and (x+y)%2==0 else -1]
  x,y=r+2*a,f+2*b;J+=[x*4+(y>>1) if 0<=x<8 and 0<=y<8 and (x+y)%2==0 else -1]
 M+=[D[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f==0 or f==7)+(r==0)*(8 if f in(2,6) else 4 if f==4 else 0)]
 K+=[3*(min(f,7-f)+min(r,7-r))-6]
N=L=T=0;H={};Y=[0]*2048;A=[0]*128;W=((0,1),(2,3),(0,1,2,3))
class X(Exception):pass
def n(z):
 r=z>>2;return F[(z&3)*2+(r&1)]+str(r+1)
def g(b,w,k,s):
 u=(b,w)[s];t=(w,b)[s];o=b|w;c=15<<28 if s==0 else 15;v=[];R=[]
 m=u
 while m:
  p=m&-m;z=p.bit_length()-1;m^=p;e=(k>>z)&1;a=W[2 if e else s];h=[(z,o&~p,t,0,z)];B=z*4
  for i in a:
   l=S[B+i]
   if l>=0 and not o>>l&1:R.append((z,l,0,1 if not e and c>>l&1 else 0))
  while h:
   z,Q,U,A,f=h.pop();C=0;B=z*4
   for i in a:
    l=J[B+i]
    if l<0 or Q>>l&1:continue
    j=S[B+i]
    if not U>>j&1:continue
    C=1;G=A|1<<j
    if not e and c>>l&1:v.append((f,l,G,1))
    else:h.append((l,Q&~(1<<j),U&~(1<<j),G,f))
   if not C and A:v.append((f,z,A,0))
 return v or R
def v(b,w,k,s,n=0):
 a=b.bit_count();e=w.bit_count();h=(k&b).bit_count();j=(k&w).bit_count()
 y=100*(a-e)+130*(h-j);p=0
 for m,g in((b,1),(w,-1)):
  while m:
   t=m&-m;z=t.bit_length()-1;m^=t;q=31-z if g<0 else z;p+=g*(K[q] if k>>z&1 else M[q])
 y+=p+int(y*(24-a-e)/96)+3*n+4
 return y if s==0 else -y
def m(b,w,k,s,V):
 f,t,c,r=V;u=(k&~(1<<f)&~c)|(1<<t if r or k>>f&1 else 0)
 return ((b&~(1<<f))|(1<<t),w&~c,u) if s==0 else (b&~c,(w&~(1<<f))|(1<<t),u)
def r(b,w,k,s,d,a,e,p,q):
 global N
 N+=1
 if L and N>L:raise X
 if q>=40:return 0
 y=(b,w,k,s);t=H.get(y);z=None
 if t and t[0]>=d:
  o,f,z=t[1],t[2],t[3]
  if o>99800:o-=p
  elif o<-99800:o+=p
  if f==0:return o
  if f==1 and o>=e:return o
  if f==2 and o<=a:return o
 elif t:z=t[3]
 V=g(b,w,k,s)
 if not V:return -100000+p
 if p>=120 or d<=0 and V[0][2]==0:return v(b,w,k,s,len(V))
 a0=a
 if len(V)==1 and d>0:
  nb,nw,nk=m(b,w,k,s,V[0]);o=-r(nb,nw,nk,1-s,d,-e,-a,p+1,0 if V[0][2] else q+1)
  f=0 if o>a0 and o<e else 1 if o>=e else 2
  H[y]=(d,o+p if o>99800 else o-p if o<-99800 else o,f,V[0])
  return o
 def O(u):
  return -10**9 if u==z else (-(130*(u[2]&k).bit_count()+100*(u[2]&~k).bit_count()) if u[2] else -(1e8*(u[0]*32+u[1]==A[p]) or Y[s*1024+u[0]*32+u[1]]))
 if len(V)>1:V.sort(key=O)
 B=-100001;Z=V[0]
 for mv in V:
  nb,nw,nk=m(b,w,k,s,mv)
  o=-r(nb,nw,nk,1-s,d-1,-e,-a,p+1,0 if mv[2] else q+1)
  if o>B:B=o;Z=mv
  if o>a:a=o
  if a>=e:
   if not mv[2] and not mv[3]:Y[s*1024+mv[0]*32+mv[1]]+=d*d+1;A[p]=mv[0]*32+mv[1]
   break
 f=0 if B>a0 and B<e else 1 if B>=e else 2
 H[y]=(d,B+p if B>99800 else B-p if B<-99800 else B,f,Z)
 return B
def s(b,w,k,s,q):
 global N,L,T
 V=g(b,w,k,s)
 if len(V)==1:return V[0]
 B=20000 if T<12e6 else 8000 if T<16e6 else 3000
 O=[(0,x) for x in V];N=0
 for d in range(1,33):
  L=0 if d==1 else B;a=-100001;n=[];O.sort(key=lambda c:-c[0])
  try:
   for _,x in O:
    nb,nw,nk=m(b,w,k,s,x)
    o=-r(nb,nw,nk,1-s,d-1,-100001,-a,1,0 if x[2] else q+1)
    n.append((o,x))
    if o>a:a=o
  except X:break
  n.sort(key=lambda c:-c[0]);O=n;Z=n[0][1]
  if n[0][0]>=99880:break
 T+=N
 return Z
def y(V,l):
 f,t,c,_=V
 if not c:return n(f)+n(t)
 a=n(f);b=n(t);m=c;e=set()
 while m:
  h=m&-m;e.add(n(h.bit_length()-1));m^=h
 for s in l:
  p=[s[i:i+2] for i in range(0,len(s),2)]
  if p[0]==a and p[-1]==b:
   x=set()
   for u,z in zip(p,p[1:]):x.add(chr((ord(u[0])+ord(z[0]))//2)+str((int(u[1])+int(z[1]))//2))
   if x==e:return s
 return a+b
def p(a,b):
 z=u.Request(E+a,data=json.dumps(b).encode())
 with u.urlopen(z) as r:return json.load(r)
while 1:
 G=p("/game",{})
 if G["status"]=="done":break
 while G["status"]=="your_move":
  P=G["position"].split();b=w=k=0
  for i,ch in enumerate(P[0]):
   j="bBwW".find(ch)
   if j>=0:
    if j<2:b|=1<<i
    else:w|=1<<i
    if j%2:k|=1<<i
  o=P[1]!="b"
  G=p("/move",{"game":G["game"],"move":y(s(b,w,k,o,int(P[2])),G["legal_moves"])})
