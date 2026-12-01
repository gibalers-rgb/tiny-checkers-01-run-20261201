import json as J,os as O,sys as S,urllib.request as U
D=[(1,-1),(1,1),(-1,-1),(-1,1)]
def q(r,f):return r*4+f//2 if 0<=r<8 and 0<=f<8 and(r+f)%2==0 else-1
N=[[(q(r+a,f+b),q(r+2*a,f+2*b))for a,b in D]for i in range(32)for r,f in[(i//4,(i%4)*2+(i//4)%2)]]
A=(8,6,12,18,24,30,36,42)
def R(p):return['.bBwW'.find(c)for c in p[:32]]
def T(P):return''.join(chr(97+(x%4)*2+(x//4)%2)+str(x//4+1)for x in P)
def P(m):return[(int(m[i+1])-1)*4+(ord(m[i])-97)//2 for i in range(0,len(m),2)]
def I(p,s):return range(4)if p%2==0 else(0,1)if s==0 else(2,3)
def C(b,i,p,s,A,o):
 for d in I(p,s):
  j,t=N[i][d]
  if j>=0 and t>=0 and b[j] and(b[j]-1)//2!=s and b[t]==0:
   z=b[j];b[j]=0;b[i]=0;b[t]=p
   if p%2 and t//4==7*(1-s):o.append(A+[t])
   else:
    n=len(o);C(b,t,p,s,A+[t],o)
    if len(o)==n:o.append(A+[t])
   b[j]=z;b[i]=p;b[t]=0
def L(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and(p-1)//2==s:C(b,i,p,s,[i],o)
 return o
def G(b,s):
 o=L(b,s)
 if o:return o
 for i,p in enumerate(b):
  if p and(p-1)//2==s:
   for d in I(p,s):
    j,_=N[i][d]
    if j>=0 and b[j]==0:o.append([i,j])
 return o
def Y(b,A):
 p=b[A[0]];c=[]
 for a,z in zip(A,A[1:]):
  if abs(z//4-a//4)==2:
   j=(a+z)//2+(a//4&1);c.append((j,b[j]));b[j]=0
 b[A[0]]=0;w=0
 if p%2 and A[-1]//4==7*(1-(p-1)//2):p+=1;w=1
 b[A[-1]]=p;return c,w
def Z(b,A,c,w):
 p=b[A[-1]]
 if w:p=1 if p==2 else 3
 b[A[-1]]=0;b[A[0]]=p
 for j,v in c:b[j]=v
def V(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+A[i//4]
  elif p==2:s+=175
  elif p==3:s-=100+A[7-i//4]
  elif p==4:s-=175
 return s
class X(Exception):pass
class H:
 def __init__(s):s.n=0;s.t={};s.k={};s.h={}
 def O(s,b,m,t,pl=0):
  def f(x):
   v=0
   if t is not None and x==t:v+=10000
   if s.k.get(pl)==x:v+=5000
   if len(x)==2:v+=min(s.h.get((x[0],x[1]),0),4000)
   if len(x)>2 or(len(x)==2 and abs(x[1]//4-x[0]//4)==2):v+=100*(len(x)-1)
   p=b[x[0]]
   if(p==1 and x[-1]//4==7)or(p==3 and x[-1]//4==0):v+=50
   return-v
  m.sort(key=f)
 def F(s,b,side,d,a,e,pl):
  s.n+=1
  if s.n>s.b:raise X
  if d<=0:
   v=V(b)*(1,-1)[side]
   if v>=e:return e
   if v>a:a=v
   if d==0:return a
   m=L(b,side)
   if not m:return a
   s.O(b,m,None)
   for x in m:
    j,w=Y(b,x)
    try:v=-s.F(b,1-side,d+1,-e,-a,pl+1)
    finally:Z(b,x,j,w)
    if v>=e:return e
    if v>a:a=v
   return a
  y=(bytes(b),side);t=s.t.get(y);u=None
  if t and t[0]>=d:
   _,v,g,u=t
   if g==0 or(g==1 and v>=e)or(g==2 and v<=a):return v
  m=G(b,side)
  if not m:return-100000+pl
  s.O(b,m,u,pl)
  B=-10**9;z=m[0];c=a
  for x in m:
   j,w=Y(b,x)
   try:
    k=bytes(b)+bytes((1-side,))
    if k in s.r or k in s.p:v=0
    else:
     s.p.add(k)
     try:v=-s.F(b,1-side,d-1 or-16,-e,-c,pl+1)
     finally:s.p.discard(k)
   finally:Z(b,x,j,w)
   if v>B:B,z=v,x
   if v>c:c=v
   if c>=e:
    if len(x)==2 and abs(x[1]//4-x[0]//4)==1:
     s.k[pl]=x;s.h[(x[0],x[1])]=s.h.get((x[0],x[1]),0)+d*d
    break
  s.t[y]=(d,B,(B<=a)*2+(B>=e),z)
  return B
 def B(s,b,side,L,R=None):
  l=[P(x)for x in L]
  if len(l)==1:return L[0]
  s.n=0;s.t={};s.r=R or set();s.p=set();s.b=35000 if b.count(0)>=22 else 15000
  o=l[0];pb=None
  try:
   for d in range(1,13):
    cb=None;cv=-10**9;aa=-10**9
    w=list(l);s.O(b,w,pb)
    for x in w:
     j,y=Y(b,x)
     try:v=-s.F(b,1-side,d-1 or-16,-10**9,-aa,1)
     finally:Z(b,x,j,y)
     if v>cv:cv,cb=v,x
     if v>aa:aa=v
    o=cb;pb=cb
  except X:pass
  return T(o)
E=O.environ.get('MAKEFUN_ENV_URL')or S.exit(1)
def W(p,y):
 try:
  with U.urlopen(U.Request(E+p,data=J.dumps(y).encode()),timeout=30)as r:return J.load(r)
 except:S.exit(1)
def K(g):
 b=R(g['start_position']);s=0;k={bytes(b)+bytes((0,))}
 for m in g['moves'][:-1]:
  Y(b,P(m));s=1-s;k.add(bytes(b)+bytes((s,)))
 return k
h=H()
while 1:
 g=W('/game',{})
 if g['status'][0]=='d':break
 while g['status'][0]=='y':
  b=R(g['position']);s=g['position'].split()[1]=='w'
  try:m=h.B(b,s,g['legal_moves'],K(g))
  except Exception:m=g['legal_moves'][0]
  g=W('/move',{'game':g['game'],'move':m})
 print('game',g['game'],g.get('outcome'),file=S.stderr)
