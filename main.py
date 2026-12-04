import json,os,urllib.request
U=os.getenv("MAKEFUN_ENV_URL","")
Q=[];S,J,W=([[],[],[]]for _ in'123');V=[[[0]*32,[0]*32],[[0]*32,[0]*32]]
A=[0,2,5,9,15,24,40,0];F=range(28,32),range(4)
for s in range(32):
 r,k=divmod(s,4);f=2*k+r%2;Q+=["abcdefgh"[f]+str(r+1)];c=min(f,7-f);u=3+r%2;dn=u-8
 nb=tuple((s+o if 0<=f+df<8 else-1,s+l if 0<=f+2*df<8 else-1)
  for o,l,df in((u,7,-1),(u+1,9,1),(dn,-9,-1),(dn+1,-7,1)))
 for t,sl in enumerate((nb[:2],nb[2:],nb)):
  S[t]+=[tuple(a for a,b in sl if 0<=a<32)];J[t]+=[tuple((a,b)for a,b in sl if 0<=b<32)];W[t]+=[sum(1<<a for a,b in J[t][-1])]
 for sd in(0,1):
  rr=7-r if sd else r
  V[sd][0][s]=100+A[rr]+2*c+(rr==0)*6;V[sd][1][s]=160+3*(c+min(r,7-r))
T={};H=[[0]*1024,[0]*1024];N=0;G=0;I=10**9;C=2**32-1
def jm(t,fr,pos,oc,op,cp,pa,out,pt):
 ex=0
 for md,ld in J[t][pos]:
  if op>>md&1 and not oc>>ld&1:
   ex=1;nc=cp|1<<md;np=pa+Q[ld]if pt else None
   if t<2 and ld in F[t]:
    m=fr|ld<<5|nc<<10|1<<42;out+=[(m,np)if pt else m]
   else:jm(t,fr,ld,oc^(1<<pos)^(1<<md)|1<<ld,op&~(1<<md),nc,np,out,pt)
 if not ex and cp:
  m=fr|pos<<5|cp<<10;out+=[(m,pa)if pt else m]
def gn(bm,bk,wm,wk,sd,pt=False,q=0):
 om,ok,pm,pk=(wm,wk,bm,bk)if sd else(bm,bk,wm,wk)
 oc=bm|bk|wm|wk;op=pm|pk;out=[];pr=((sd,om),(2,ok))
 for t,bt in pr:
  x=bt
  while x:
   l=x&-x;s=l.bit_length()-1;x^=l
   if op&W[t][s]:jm(t,s,s,oc,op,0,Q[s]if pt else None,out,pt)
 if out or q:return out
 for t,bt in pr:
  x=bt
  while x:
   l=x&-x;s=l.bit_length()-1;x^=l
   for d in S[t][s]:
    if not oc>>d&1:
     m=s|d<<5|(1<<42 if t<2 and d in F[t]else 0);out+=[(m,Q[s]+Q[d])if pt else m]
 return out
def ap(bm,bk,wm,wk,sd,m,B,nc):
 fr=m&31;to=m>>5&31;cp=m>>10&C;pr=m>>42
 om,ok,pm,pk=(wm,wk,bm,bk)if sd else(bm,bk,wm,wk);kg=ok>>fr&1
 om&=~(1<<fr);ok&=~(1<<fr)
 if kg|pr:ok|=1<<to
 else:om|=1<<to
 cv=0;c=cp
 while c:
  l=c&-c;s=l.bit_length()-1;c^=l;cv+=V[1-sd][pk>>s&1][s]
 pm&=~cp;pk&=~cp;dl=V[sd][kg|pr][to]-V[sd][kg][fr]+cv
 B+=dl*(1-2*sd)
 return((om,ok,pm,pk)if sd==0 else(pm,pk,om,ok))+(1-sd,B,nc)
def sr(bm,bk,wm,wk,sd,B,nc,d,al,be,ply):
 global N;N+=1
 if N>G:raise TimeoutError
 if nc>=40:return 0
 key=bm,bk,wm,wk,sd,nc;tt=T.get(key);tm=0
 if tt:
  td,tf,tv,tm=tt
  if td>=d and ply:
   if tf==0:return tv
   if tf==1:al=max(al,tv)
   else:be=min(be,tv)
   if al>=be:return tv
 ms=gn(bm,bk,wm,wk,sd,False,d<=0)
 if not ms and d>0:return-100000+ply
 cap=ms[0]>>10&C if ms else 0
 if d<=0 and not cap:
  e=B*(1-2*sd);return e+e*(24-(bm|bk|wm|wk).bit_count())//96
 h=H[sd];ms.sort(key=lambda m:-(m==tm)*99999-((m>>10&C).bit_count()*1000+h[m&1023]))
 bs=-I;bmv=ms[0];a0=al;nd=max(d-1,0);nc2=(nc+1)*(not cap)
 for i,m in enumerate(ms):
  cb=ap(bm,bk,wm,wk,sd,m,B,nc2)
  if i==0:v=-sr(*cb,nd,-be,-al,ply+1)
  else:
   rd=nd-1 if d>=3 and i>=3 and not cap and not m>>42 else nd
   v=-sr(*cb,rd,-al-1,-al,ply+1)
   if al<v<be:v=-sr(*cb,nd,-be,-al,ply+1)
  if v>bs:
   bs=v;bmv=m
   if v>al:
    al=v
    if al>=be:
     if not cap:H[sd][m&1023]=min(H[sd][m&1023]+d*d,900)
     break
 T[key]=(d,2 if bs<=a0 else 1 if bs>=be else 0,bs,bmv);return bs
def ch(pos,lg):
 if len(lg)==1:return lg[0]
 f=pos.split();sd=f[1]=="w";nc=int(f[2]);bd=[0]*4;B=0
 for i,x in enumerate(f[0]):
  if(j:="bBwW".find(x))>=0:bd[j]|=1<<i;B+=(1 if j<2 else-1)*V[j>>1][j&1][i]
 bm,bk,wm,wk=bd;rev={m:p for m,p in gn(bm,bk,wm,wk,sd,True)};global N,G
 G=12000+425*(24-(bm|bk|wm|wk).bit_count());N=0;bs=None;len(T)>300000 and T.clear()
 for d in range(1,32):
  try:v=sr(bm,bk,wm,wk,sd,B,nc,d,-I,I,0)
  except TimeoutError:break
  tt=T.get((bm,bk,wm,wk,sd,nc))
  if tt and tt[3]in rev:bs=tt[3]
  if abs(v)>350 and d>6:break
 return rev.get(bs,lg[0])
def ps(p,b):return json.load(urllib.request.urlopen(urllib.request.Request(U+p,data=json.dumps(b).encode())))
if __name__=="__main__":
 while 1:
  g=ps("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   L=g["legal_moves"]
   try:mv=ch(g["position"],L)
   except Exception:mv=L[0]
   g=ps("/move",{"game":g["game"],"move":mv if mv in L else L[0]})
