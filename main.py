import json,os,sys,urllib.request as U
def R(i):
 r=i//4
 return r,(i%4)*2+r%2
def Q(r,f):
 return r*4+(f>>1)if 0<=r<8 and 0<=f<8 and (r+f)%2==0 else-1
def O(a,c):
 ra,fa=R(a);rc,fc=R(c);return Q((ra+rc)//2,(fa+fc)//2)
def DS(p,k):
 return(0,1,2,3)if p%2==0 else((0,1)if k else(2,3))
ST=[];JP=[];PM=[];PK=[]
for i in range(32):
 r,f=R(i);s=[];j=[]
 for a,c in((1,-1),(1,1),(-1,-1),(-1,1)):
  o=Q(r+a,f+c);l=Q(r+2*a,f+2*c);s.append(o);j.append((o,l)if o>=0 and l>=0 else None)
 ST.append(s);JP.append(j);v=r*8
 if r==0:v+=12
 if r==6:v+=10
 if r==7:v+=4
 if 1<f<6:v+=7
 if f%7<1:v-=3
 PM.append(v);PK.append((3-abs(3.5-f))*2+3-abs(3.5-r))
V=[[0]*32 for _ in range(5)]
for i in range(32):
 V[1][i]=100+PM[i];V[2][i]=275+PK[i];V[3][i]=-100-PM[31-i];V[4][i]=-275-PK[i]
SC=[0];TT={};ND=[0];CAP=10000
def CD(b,s,pt,k,ds,o):
 pc=b[s];g=0
 for d in ds:
  j=JP[s][d]
  if j:
   x,l=j;v=b[x]
   if v and(v>2)==k and b[l]==0:
    b[s]=0;b[x]=0;b[l]=pc;g=1
    if pc%2==1 and((k and l>27)or(not k and l<4)):o.append(pt+(l,))
    else:CD(b,l,pt+(l,),k,ds,o)
    b[s]=pc;b[x]=v;b[l]=0
 if not g and len(pt)>1:o.append(pt)
def GC(b,k):
 o=[];m,n=(1,2)if k else(3,4)
 for i in range(32):
  p=b[i]
  if p in(m,n):CD(b,i,(i,),k,DS(p,k),o)
 return o
def GQ(b,k):
 o=[];m,n=(1,2)if k else(3,4)
 for i in range(32):
  p=b[i]
  if p in(m,n):
   for d in DS(p,k):
    t=ST[i][d]
    if t>=0 and b[t]==0:o.append((i,t))
 return o
def AP(b,mv):
 pc=b[mv[0]];cp=[];SC[0]-=V[pc][mv[0]];b[mv[0]]=0
 for a,c in zip(mv,mv[1:]):
  if abs(a//4-c//4)==2:
   o=O(a,c);cp.append((o,b[o]));SC[0]-=V[b[o]][o];b[o]=0
 cr=0;z=mv[-1]
 if pc==1 and z>27:pc=2;cr=1
 elif pc==3 and z<4:pc=4;cr=1
 b[z]=pc;SC[0]+=V[pc][z]
 return cp,cr
def UN(b,mv,cp,cr):
 pc=b[mv[-1]];SC[0]-=V[pc][mv[-1]]
 if cr:pc=1 if pc==2 else 3
 b[mv[-1]]=0;b[mv[0]]=pc;SC[0]+=V[pc][mv[0]]
 for s,p in cp:b[s]=p;SC[0]+=V[p][s]
def EV(b):
 m=0
 for i in range(32):
  p=b[i];t=ST[i]
  if p==1:m+=(b[t[0]]==0)+(b[t[1]]==0)
  elif p==2:m+=sum(b[x]==0 for x in t)
  elif p==3:m-=(b[t[2]]==0)+(b[t[3]]==0)
  elif p==4:m-=sum(b[x]==0 for x in t)
 return SC[0]+6*m
def E2(b,k):
 return EV(b)if k else-EV(b)
def OM(b,ms,tm):
 def ky(mv):
  s=0
  if mv==tm:s+=100000
  if len(mv)>1 and abs(mv[0]//4-mv[1]//4)==2:
   v=b[O(mv[0],mv[1])];s+=1000+(300 if v%2==0 else 100)+100*(len(mv)-2)
  return-s
 ms.sort(key=ky)
def S(b,k,d,al,be,pl,nc):
 ND[0]+=1
 if ND[0]>=CAP:return E2(b,k)
 if nc>=40:return 0
 key=(bytes(b),k);e=TT.get(key);tm=None
 if e:
  ed,ev,ef,em=e
  if ed>=d and pl>0:
   if ef==0:return ev
   if ef==1:al=max(al,ev)
   else:be=min(be,ev)
   if al>=be:return ev
  tm=em
 cp=GC(b,k)
 if cp:
  ms=cp;nd=d
  if pl>60:return E2(b,k)
 elif d<=0:return E2(b,k)
 else:ms=GQ(b,k);nd=d-1
 if not ms:return-100000+pl
 if len(ms)>1:OM(b,ms,tm)
 bs=-10**6;bm=ms[0];fl=2;f1=1
 for mv in ms:
  c1,c2=AP(b,mv);nn=0 if c1 else nc+1
  if f1:v=-S(b,not k,nd,-be,-al,pl+1,nn);f1=0
  else:
   v=-S(b,not k,nd,-al-1,-al,pl+1,nn)
   if al<v<be:v=-S(b,not k,nd,-be,-al,pl+1,nn)
  UN(b,mv,c1,c2)
  if v>bs:bs=v;bm=mv
  if v>al:al=v;fl=0
  if al>=be:fl=1;break
 if len(TT)<4e5:TT[key]=(d,bs,fl,bm)
 return bs
def CM(b,k,nc):
 ms=GC(b,k)or GQ(b,k)
 if len(ms)==1:return ms[0]
 SC[0]=sum(V[p][i]for i,p in enumerate(b)if p);ND[0]=4000 if nc>23 else 0;bm=ms[0]
 for d in range(2,40):
  al=-10**6;cur=bm;od=ms[:];OM(b,od,bm);f1=1
  for mv in od:
   c1,c2=AP(b,mv);nn=0 if c1 else nc+1
   if f1:v=-S(b,not k,d-1,-10**6,-al,1,nn);f1=0
   else:
    v=-S(b,not k,d-1,-al-1,-al,1,nn)
    if v>al:v=-S(b,not k,d-1,-10**6,-al,1,nn)
   UN(b,mv,c1,c2)
   if v>al:al=v;cur=mv
  if ND[0]>=CAP and d>2:break
  bm=cur
 return bm
NM=[chr(97+R(i)[1])+str(R(i)[0]+1)for i in range(32)]
E=os.environ['MAKEFUN_ENV_URL']
def P(p,y):
 q=U.Request(E+p,data=json.dumps(y).encode())
 return json.load(U.urlopen(q))
while 1:
 g=P('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  z=g['position'].split();b=['.bBwW'.index(c)for c in z[0]];mv=CM(b,z[1]=='b',int(z[2]));g=P('/move',{'game':g['game'],'move':''.join(NM[i]for i in mv)})
 print(g['game'],g['outcome'],file=sys.stderr)
