import json,os
from urllib.request import Request,urlopen
U=os.environ.get('MAKEFUN_ENV_URL')or exit()
C='bw';M=1e5;D=((1,-1),(1,1),(-1,-1),(-1,1))
def q(r,f):return r*4+f//2 if 0<=r<8 and 0<=f<8 else -1
N=tuple('abcdefgh'[(i&3)*2+(i>>2&1)]+str((i>>2)+1) for i in range(32))
S=tuple(tuple(q((i>>2)+r,(i&3)*2+(i>>2&1)+f)for r,f in D)for i in range(32));J=tuple(tuple(q((i>>2)+2*r,(i&3)*2+(i>>2&1)+2*f)for r,f in D)for i in range(32))
T=lambda m:''.join(N[i]for i in m[0])
def gen(b,s):
 o=[]
 def j(x,p,a,c):
  h=0
  for d in range(4):
   if p.islower()and d>>1!=s:continue
   y=J[x][d];z=S[x][d]
   if y<0 or b[y]!='.' or b[z]=='.' or b[z].lower()==C[s]:continue
   h=1;e=b[z];b[z]='.';A=a+(y,);E=c+(z,)
   if p.islower()and(s==0 and y>27 or s and y<4):o.append((A,E,1))
   else:j(y,p,A,E)
   b[z]=e
  if not h and c:o.append((a,c,0))
 for i,p in enumerate(b):
  if p!='.' and p.lower()==C[s]:b[i]='.';j(i,p,(i,),());b[i]=p
 if o:return o
 for i,p in enumerate(b):
  if p!='.' and p.lower()==C[s]:
   for d in range(4):
    if p.islower()and d>>1!=s:continue
    y=S[i][d]
    if y>=0 and b[y]=='.':o.append(((i,y),(),int(p.islower()and(s==0 and y>27 or s and y<4))))
 return o
def move(b,m):
 x=list(b);p=x[m[0][0]];x[m[0][0]]='.'
 for i in m[1]:x[i]='.'
 x[m[0][-1]]=p.upper()if m[2]else p;return x
def val(b,s):
 v=n=0
 for i,p in enumerate(b):
  if p=='.':continue
  sg=1 if p.lower()=='b'else-1;r=i>>2;k=280 if p.isupper()else 100
  if p.islower():k+=(r if sg>0 else 7-r)*5
  v+=sg*k;n+=1
 return(v+v*(24-n)//24)*(1 if s==0 else-1)
class Search:
 def __init__(self,b,s,lim):self.b=b;self.s=s;self.lim=lim;self.n=0;self.stop=0;self.tt={};self.ki={};self.hi={}
 def order(self,a,s,p,b,tm=''):
  k=self.ki.get(p,[]);a.sort(key=lambda m:(-sum(280 if b[i].isupper()else 100 for i in m[1]),-len(m[1]),-m[2],-self.hi.get((s,m[0][0],m[0][-1]),0)-int(T(m)==tm or T(m)in k)*10000,T(m)))
 def ab(self,b,s,c,d,a,z,p):
  self.n+=1
  if self.n>=self.lim:self.stop=1;return 0
  if c>=40:return 0
  ms=gen(b,s)
  if not ms:return-M
  if d<=0 and not ms[0][1]:return val(b,s)
  key=(tuple(b),s,c);tm=self.tt.get(key,'');best=-M;bm='';self.order(ms,s,p,b,tm)
  for i,m in enumerate(ms):
   bb=move(b,m);cc=0 if m[1]else c+1;dd=d-2 if i and d>2 and not m[1]else d-1
   x=-self.ab(bb,s^1,cc,dd,-a-1 if i else-z,-a,p+1)
   if not self.stop and i and x>a:x=-self.ab(bb,s^1,cc,d-1,-z,-a,p+1)
   if self.stop:return 0
   t=T(m)
   if x>best:best=x;bm=t
   if x>a:a=x
   if a>=z:
    if not m[1]:self.ki[p]=[t]+self.ki.get(p,[])[:1];self.hi[s,m[0][0],m[0][-1]]=self.hi.get((s,m[0][0],m[0][-1]),0)+d*d
    break
  if len(self.tt)>4096:self.tt.clear()
  self.tt[key]=bm;return best
 def root(self,ms,d,a,z):
  ms.sort(key=T);best=-M;bm=''
  for i,m in enumerate(ms):
   bb=move(self.b,m);c=0 if m[1]else self.c+1
   x=-self.ab(bb,self.s^1,c,d-1,-a-1 if i else-z,-a,1)
   if not self.stop and i and x>a:x=-self.ab(bb,self.s^1,c,d-1,-z,-a,1)
   if self.stop:return
   t=T(m)
   if x>best or x==best and(not bm or t<bm):best,bm=x,t
   if x>a:a=x
   if a>=z:break
  return best,bm
 def go(self,ms,c):
  self.c=c;best=min(map(T,ms))
  for d in range(1,40):
   self.stop=0;r=self.root(ms,d,-M,M)
   if self.stop:return best
   best=r[1]
  return best
def choose(pos,legal,rating):
 if len(legal)<2:return legal[0]
 w=pos.split();b=list(w[0]);s=C.index(w[1]);c=int(w[2]);d={T(m):m for m in gen(b,s)}
 lim=4000 if rating<700 else 6000 if rating<1100 else 9000 if rating<1300 else 12000
 try:
  x=Search(b,s,lim).go([d[x]for x in legal],c);return x if x in legal else legal[0]
 except:return min(legal,key=lambda m:(-len(m),m[-1]!=('8'if s==0 else'1'),m))
def post(path,body):
 r=Request(U+path,data=json.dumps(body).encode(),headers={'content-type':'application/json'})
 with urlopen(r)as x:return json.loads(x.read())
g=post('/game',{})
while g.get('status')!='done':
 while g.get('status')=='your_move':g=post('/move',{'game':g['game'],'move':choose(g['position'],g['legal_moves'],int(g.get('opponent_rating',0)))})
 g=post('/game',{})
