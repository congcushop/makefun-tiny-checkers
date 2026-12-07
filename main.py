import json,os,sys
from urllib.request import Request,urlopen
F="abcdefgh"
N=["".join([F[(i%4)*2+i//4%2],str(i//4+1)])for i in range(32)]
S=[];J=[];M=[[-1]*32 for _ in range(32)]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;s=[];j=[]
 for d,e in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+d,f+e
  if 0<=a<8 and 0<=b<8:
   q=a*4+(b-a%2)//2;s.append((d,q));c,g=r+2*d,f+2*e
   if 0<=c<8 and 0<=g<8:
    w=c*4+(g-c%2)//2;j.append((d,q,w));M[i][w]=q
 S.append(s);J.append(j)
P=[0,0,0,0,2,2,2,2,4,4,6,4,6,8,8,6,10,12,12,10,14,16,16,14,18,20,20,18,0,0,0,0]
K=[0,0,0,0,1,2,2,1,2,4,4,2,2,4,6,4,4,6,6,4,2,4,4,2,1,2,2,1,0,0,0,0]
def Q(p):
 s=p.split()[0];return[0 if c=='.'else 1 if c=='b'else 2 if c=='B'else 3 if c=='w'else 4 for c in s]
def G(b,s):
 u=(1,2)if s==1 else(3,4);o=(3,4)if s==1 else(1,2);w=1 if s==1 else-1;C=[];T=[]
 for i in range(32):
  p=b[i]
  if p not in u:continue
  k=p in(2,4)
  for d,a,c in J[i]:
   if not k and d!=w:continue
   if b[a]in o and b[c]==0:R(b,i,a,c,(i,),C,u,o,w)
  if not C:
   for d,a in S[i]:
    if not k and d!=w:continue
    if b[a]==0:T.append((i,a))
 return C if C else T
def R(b,s,m,l,h,O,u,o,w):
 p=b[s];t=b[m];b[s]=0;b[m]=0;b[l]=p;h=h+(l,);r=l//4;z=(p==1 and r==7)or(p==3 and r==0);v=0
 if not z:
  k=p in(2,4)
  for d,a,c in J[l]:
   if not k and d!=w:continue
   if b[a]in o and b[c]==0:v=1;R(b,l,a,c,h,O,u,o,w)
 if not v:O.append(h)
 b[s]=p;b[m]=t;b[l]=0
def A(b,m):
 p=b[m[0]];C=[]
 for k in range(len(m)-1):
  a,c=m[k],m[k+1];x=M[a][c]
  if x>=0 and b[x]!=0:C.append((x,b[x]));b[x]=0
  b[a]=0
 r=m[-1]//4;z=(p==1 and r==7)or(p==3 and r==0);b[m[-1]]=(2 if p==1 else 4)if z else p;return C,p
def U(b,m,C,p):
 b[m[-1]]=0;b[m[0]]=p
 for x,q in C:b[x]=q
def E(b):
 s=0
 for i in range(32):
  p=b[i]
  if p==1:s+=100+P[i]
  elif p==2:s+=300+K[i]
  elif p==3:s-=100+P[31-i]
  elif p==4:s-=300+K[31-i]
 for i in range(4):
  if b[i]==1:s+=6
  if b[31-i]==3:s-=6
 return s
class T(Exception):pass
n=0;L=12000;D={}
def V(b,s,a,e,q):
 global n
 c=E(b)if s==1 else-E(b)
 if c>=e:return e
 if c>a:a=c
 if q<=0:return a
 v=G(b,s)
 if not v:return-100000
 v=[m for m in v if len(m)>2 or abs(m[1]-m[0])in(7,9)]
 if not v:return a
 v.sort(key=lambda m:-len(m))
 for m in v:
  if n>=L:raise T()
  n+=1;y,z=A(b,m);x=-V(b,4-s,-e,-a,q-1);U(b,m,y,z)
  if x>=e:return e
  if x>a:a=x
 return a
def H(b,s,d,a,e,y):
 global n
 if d<=0:return V(b,s,a,e,12)
 k=(tuple(b),s);t=D.get(k);g=None
 if t is not None and t[0]>=d:
  if t[2]==0:return t[1]
  if t[2]==1 and t[1]>=e:return t[1]
  if t[2]==2 and t[1]<=a:return t[1]
 if t is not None:g=t[3]
 v=G(b,s)
 if not v:return-100000+y
 def o(m):
  r=m[-1]//4;z=(s==1 and r==7)or(s==3 and r==0);return(0 if m==g else 1,-(len(m)-1),not z)
 v.sort(key=o);f=-1000000;w=v[0];a0=a
 for m in v:
  if n>=L:raise T()
  n+=1;y2,z=A(b,m);x=-H(b,4-s,d-1,-e,-a,y+1);U(b,m,y2,z)
  if x>f:f=x;w=m
  if f>a:a=f
  if a>=e:break
 D[k]=(d,f,2 if f<=a0 else 1 if f>=e else 0,w);return f
def O(b,s):
 global n
 v=G(b,s)
 if len(v)==1:return v[0]
 n=0;f=v[0];d=1
 while 1:
  try:
   a=-1000000;e=1000000;g=None;h=-1000000;o=[f]+[m for m in v if m!=f]
   for m in o:
    if n>=L:raise T()
    n+=1;y,z=A(b,m);x=-H(b,4-s,d-1,-e,-a,1);U(b,m,y,z)
    if x>h:h=x;g=m
    if x>a:a=x
   if g is not None:f=g
   d+=1
   if d>40:break
  except T:break
 return f
def W(m):return"".join(N[s]for s in m)
def main():
 global L
 E2=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
 def P2(u,y):
  q=Request(E2+u,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
  with urlopen(q)as r:return json.load(r)
 while 1:
  g=P2("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   b=Q(g["position"]);s=1 if g["position"].split()[1]=="b" else 3;c=g.get("clock_left_ms")or 360000
   L=14000 if c>120000 else 10000 if c>60000 else 6000 if c>30000 else 3000 if c>10000 else 1000
   g=P2("/move",{"game":g["game"],"move":W(O(b,s))})
main()
