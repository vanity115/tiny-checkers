import json as js,os,sys,urllib.request as U
def W(i):
 q=i//4
 return q,(i%4)*2+q%2
def Y(r,f):return r*4+(f>>1)if 0<=r<8 and 0<=f<8 and (r+f)%2==0 else-1
def Z(a,c):
 u,v=W(a);w,x=W(c)
 return Y((u+w)//2,(v+x)//2)
def J(p,k):return(0,1,2,3)if p%2==0 else((0,1)if k else(2,3))
H=[];K=[];M=[];N=[]
for i in range(32):
 r,f=W(i);s=[];j=[]
 for a,c in((1,-1),(1,1),(-1,-1),(-1,1)):
  o=Y(r+a,f+c);l=Y(r+2*a,f+2*c);s.append(o);j.append((o,l)if o>=0 and l>=0 else None)
 H.append(s);K.append(j);v=r*8
 if 0==r:v+=12
 if 6==r:v+=10
 if 7==r:v+=4
 if 6>f>1:v+=7
 if 1>f%7:v-=3
 M.append(v);N.append((3-abs(3.5-f))*2+3-abs(3.5-r))
L=[[0]*32 for _ in range(5)]
for i in range(32):
 L[4][i]=-275-N[i];L[3][i]=-100-M[31-i];L[2][i]=275+N[i];L[1][i]=100+M[i]
A=[0];B={};C=[0];F=10**4
def T(b,s,pt,k,ds,o):
 pc=b[s];g=0
 for d in ds:
  j=K[s][d]
  if j!=None:
   x,l=j;v=b[x]
   if b[l]==0 and v and(v>2)==k:
    b[s]=0;b[x]=0;b[l]=pc;g=1
    if (k and l>27 or(not k and l<4))and pc%2==1:o.append(pt+(l,))
    else:T(b,l,pt+(l,),k,ds,o)
    b[s]=pc;b[x]=v;b[l]=0
 if len(pt)>1 and not g:o.append(pt)
def G(b,k):
 o=[];m,n=(1,2)if k else(3,4)
 for i in range(32):
  p=b[i]
  if p==m or p==n:T(b,i,(i,),k,J(p,k),o)
 return o
def I(b,k):
 o=[];m,n=(1,2)if k else(3,4)
 for i in range(32):
  p=b[i]
  if p==m or p==n:
   for d in J(p,k):
    t=H[i][d]
    if b[t]==0 and t>=0:o.append((i,t))
 return o
def X(b,mv):
 pc=b[mv[0]];cp=[];A[0]+=(-L[pc][mv[0]]);b[mv[0]]=0
 for a,c in zip(mv,mv[1:]):
  if abs(a//4-c//4)==2:
   o=Z(a,c);cp.append((o,b[o]));A[0]+=(-L[b[o]][o]);b[o]=0
 cr=0;z=mv[-1]
 if z>27 and pc==1:pc=2;cr=1
 elif z<4 and pc==3:pc=4;cr=1
 b[z]=pc;A[0]+=L[pc][z]
 return cp,cr
def D(b,mv,cp,cr):
 pc=b[mv[-1]];A[0]+=(-L[pc][mv[-1]])
 if cr:pc=1 if pc==2 else 3
 b[mv[-1]]=0;b[mv[0]]=pc;A[0]+=L[pc][mv[0]]
 for s,p in cp:b[s]=p;A[0]+=L[p][s]
def E1(b):
 m=0
 for i in range(32):
  p=b[i];t=H[i]
  if p==1:m+=(b[t[0]]==0)+(b[t[1]]==0)
  elif p==2:m+=sum(b[x]==0 for x in t)
  elif p==3:m-=(b[t[2]]==0)+(b[t[3]]==0)
  elif p==4:m-=sum(b[x]==0 for x in t)
 return 6*m+A[0]
def E3(b,k):return -E1(b)if not k else E1(b)
def O(b,ms,tm):
 def ky(mv):
  s=0
  if mv==tm:s+=100000
  if len(mv)>1 and abs(mv[0]//4-mv[1]//4)==2:
   v=b[Z(mv[0],mv[1])];s+=1000+(300 if v%2==0 else 100)+100*(len(mv)-2)
  return-s
 ms.sort(key=ky)
def S(b,k,d,al,be,pl,nc):
 C[0]+=1
 if F<=C[0]:return E3(b,k)
 if 40<=nc:return 0
 tm=None;key=(bytes(b),k);e=B.get(key)
 if e is not None:
  ed,ev,ef,em=e
  if pl>0 and d<=ed:
   if 0==ef:return ev
   if 1==ef:al=max(al,ev)
   else:be=min(be,ev)
   if be<=al:return ev
  tm=em
 cp=G(b,k)
 if cp!=[]:
  ms=cp;nd=d
  if 60<pl:return E3(b,k)
 elif 0>=d:return E3(b,k)
 else:ms=I(b,k);nd=d-1
 if ms==[]:return pl-100000
 if 1<len(ms):O(b,ms,tm)
 f1=1;fl=2;bm=ms[0];bs=-10**6
 for mv in ms:
  c1,c2=X(b,mv);nn=nc+1 if c1==[] else 0
  if f1==1:v=-S(b,not k,nd,-be,-al,pl+1,nn);f1=0
  else:
   v=-S(b,not k,nd,-al-1,-al,pl+1,nn)
   if al<v and v<be:v=-S(b,not k,nd,-be,-al,pl+1,nn)
  D(b,mv,c1,c2)
  if bs<v:bs=v;bm=mv
  if al<v:al=v;fl=0
  if be<=al:fl=1;break
 if 4e5>len(B):B[key]=(d,bs,fl,bm)
 return bs
def C8(b,k,nc):
 ms=G(b,k)or I(b,k)
 if 1==len(ms):return ms[0]
 A[0]=sum(L[p][i]for i,p in enumerate(b)if p);C[0]=4000 if nc>28 else 0;bm=ms[0]
 for d in range(2,40):
  od=ms[:];cur=bm;al=-10**6;O(b,od,bm);f1=1
  for mv in od:
   c1,c2=X(b,mv);nn=nc+1 if c1==[] else 0
   if f1==1:v=-S(b,not k,d-1,-10**6,-al,1,nn);f1=0
   else:
    v=-S(b,not k,d-1,-1-al,-al,1,nn)
    if al<v:v=-S(b,not k,d-1,-10**6,-al,1,nn)
   D(b,mv,c1,c2)
   if al<v:al=v;cur=mv
  if d>2 and F<=C[0]:break
  bm=cur
 return bm
N9=[chr(97+W(i)[1])+str(1+W(i)[0])for i in range(32)]
E=os.environ['MAKEFUN_ENV_URL']
def P9(p,y):q=U.Request(E+p,data=js.dumps(y).encode());return js.load(U.urlopen(q))
while 1:
 g=P9('/game',{})
 if 'done'==g['status']:break
 while 'your_move'==g['status']:
  z=g['position'].split();b=['.bBwW'.index(c) for c in z[0]];mv=C8(b,z[1]=='b',int(z[2]));g=P9('/move',{'game':g['game'],'move':''.join(N9[i]for i in mv)})
 print(g['game'],g.get('level'),g['outcome'],file=sys.stderr)
