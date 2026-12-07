import json,os,sys,urllib.request as R
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit()
def P(p,b):
 q=R.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with R.urlopen(q) as x:return json.load(x)
 except Exception as e:sys.exit(str(e))
F="abcdefgh"
N=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;w=[]
 for a,b in ((1,1),(1,-1),(-1,1),(-1,-1)):
  u=r+a;v=f+b;s=-1 if u<0 or u>7 or v<0 or v>7 else u*4+(v-u%2)//2
  u=r+2*a;v=f+2*b;j=-1 if u<0 or u>7 or v<0 or v>7 else u*4+(v-u%2)//2
  w.append((s,j))
 N.append(w)
def G(b,s):
 C=[]
 def J(i,p,pa,ca):
  n=0
  for k in range(4):
   if p&1 and (k<2)==(p>2):continue
   t,j=N[i][k]
   if t<0 or j<0 or b[j] or not b[t] or (b[t]-1)//2==s:continue
   n=1;q=b[t];b[t]=0
   if p&1 and j//4==(7 if p<3 else 0):C.append((pa+(j,),ca+(t,),1))
   else:J(j,p,pa+(j,),ca+(t,))
   b[t]=q
  if not n and ca:C.append((pa,ca,0))
 for i,p in enumerate(b):
  if p and (p-1)//2==s:
   b[i]=0;J(i,p,(i,),());b[i]=p
 if C:return C
 M=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==s:
   for k in range(4):
    if p&1 and (k<2)==(p>2):continue
    t=N[i][k][0]
    if t>=0 and not b[t]:M.append(((i,t),(),1 if p&1 and t//4==(7 if p<3 else 0) else 0))
 return M
def MK(b,m):
 p=b[m[0][0]];b[m[0][0]]=0;t=[]
 for c in m[1]:t.append(b[c]);b[c]=0
 b[m[0][-1]]=p if not m[2] else (2 if p<3 else 4)
 return p,t
def UM(b,m,p,t):
 b[m[0][-1]]=0
 for c,q in zip(m[1],t):b[c]=q
 b[m[0][0]]=p
def V(b):
 v=0
 for i,p in enumerate(b):
  if p:
   f=(i%4)*2+(i//4)%2;c=6 if 1<f<6 else 0
   v+=((300 if p%2==0 else 100+((i//4) if p<3 else 7-i//4)*8+(6 if (i//4)==(0 if p<3 else 7) else 0)+(10 if (i//4)==(6 if p<3 else 1) else 0))+c)*(1 if p<3 else -1)
 return v
TT={};ND=[0];AB=[0];LIM=21000;K=[0]*26
def S(b,s,d,q,a,be):
 ND[0]+=1
 if AB[0] or ND[0]>LIM:AB[0]=1;return 0
 k=(bytes(b),s);e=TT.get(k);z=None
 if e and e[0]>=d:
  z=e[3]
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 mv=G(b,s)
 if not mv:return -9999-d
 cp=bool(mv[0][1])
 if d<=0 and (not cp or q>8):return (1-2*s)*V(b)
 mv.sort(key=lambda m:(-sum(3 if b[t]%2==0 else 1 for t in m[1]),-m[2],-(m[0][-1]//4 if s==0 else 7-m[0][-1]//4)))
 if z:
  for i,m in enumerate(mv):
   if m[0]==z:mv.insert(0,mv.pop(i));break
 for w in K[d*2:d*2+2]:
  if w:
   for i,m in enumerate(mv):
    if m[0]==w:mv.insert(0,mv.pop(i));break
 ao=a;f=0;bv=-99999
 for m in mv:
  p,t=MK(b,m);v=-S(b,1-s,d-1 if d>0 else 0,q+(d<=0),-be,-a);UM(b,m,p,t)
  if AB[0]:return 0
  if v>bv:bv=v;z=m[0]
  if v>a:a=v
  if a>=be:f=1;K[d*2+1]=K[d*2];K[d*2]=m[0];break
 if not f and bv<=ao:f=2
 if len(TT)>200000:TT.clear()
 TT[k]=(d,bv,f,z)
 return bv
def CH(pos,legal):
 try:
  f=pos.split();b=[0]*32
  for i,c in enumerate(f[0]):b[i]=".bBwW".index(c)
  s=0 if f[1]=="b" else 1
  mv=G(b,s)
  mv.sort(key=lambda m:(-sum(3 if b[t]%2==0 else 1 for t in m[1]),-m[2],-(m[0][-1]//4 if s==0 else 7-m[0][-1]//4)))
  ND[0]=0;AB[0]=0;best=mv[0]
  for d in range(2,13) if len(mv)>1 else ():
   bv=-99999;bm=None;a=-99999
   for m in mv:
    p,t=MK(b,m);v=-S(b,1-s,d-1,0,-99999,-a);UM(b,m,p,t)
    if AB[0]:break
    if v>bv:bv=v;bm=m
    if v>a:a=v
   if AB[0] or bm is None:break
   best=bm;mv.insert(0,mv.pop(mv.index(bm)))
  r="".join(F[(x%4)*2+(x//4)%2]+str(x//4+1) for x in best[0])
  return r if r in legal else legal[0]
 except Exception:
  return legal[0]
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":CH(g["position"],g["legal_moves"])})
 print("game "+str(g["game"])+": "+g["outcome"]+" by "+g["reason"],file=sys.stderr)
print("done: "+str(g.get("wins"))+" won, "+str(g.get("draws"))+" drawn, "+str(g.get("losses"))+" lost",file=sys.stderr)
