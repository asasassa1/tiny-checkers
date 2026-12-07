import json,os,urllib.request as R
U=os.environ["MAKEFUN_ENV_URL"];SQ=[];NB=[];JP=[];VB=[]
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2;SQ.append("abcdefgh"[f]+str(r+1));nb=[];jp=[]
 for dr,df in((-1,-1),(-1,1),(1,-1),(1,1)):
  a,b=r+dr,f+df;nb.append(a*4+b//2 if 0<=a<8 and 0<=b<8 else-1)
  a,b=r+2*dr,f+2*df;jp.append(a*4+b//2 if 0<=a<8 and 0<=b<8 else-1)
 NB.append(nb);JP.append(jp)
 VB.append((100+r*7+6*(2<=f<=5)+4*(r==0)-3*(f in(0,7)),160-abs(2*r-7)-abs(2*f-7)))
TT={};D=[(2,3),(0,1),(0,1,2,3)]
def moves(bm,bk,wm,wk,sd,sc):
 own=(bm,bk)if sd==0 else(wm,wk);occ=bm|bk|wm|wk;out=[]
 for kg,src in enumerate(own):
  x=src
  while x:
   b=x&-x;i=b.bit_length()-1;x^=b;dirs=D[2]if kg else D[sd]
   st=[(bm,bk,wm,wk,i,(i,),sc)]
   while st:
    B,K,W,V,pos,path,s=st.pop();oc=B|K|W|V;foe=(W|V)if sd==0 else(B|K);fd=0
    for d in dirs:
     mid,land=NB[pos][d],JP[pos][d]
     if mid<0 or land<0 or not foe>>mid&1 or oc>>land&1:continue
     fd=1;nB,nK,nW,nV=B,K,W,V;ck=1 if(sd==0 and V>>mid&1)or(sd and K>>mid&1)else 0
     ds=VB[31-mid][ck]if sd==0 else-VB[mid][ck]
     if sd==0:
      if kg:nK=nK&~(1<<pos)|(1<<land);ds+=VB[land][1]-VB[pos][1]
      else:nB=nB&~(1<<pos)|(1<<land);ds+=VB[land][0]-VB[pos][0]
      nW&=~(1<<mid);nV&=~(1<<mid)
     else:
      if kg:nV=nV&~(1<<pos)|(1<<land);ds-=VB[31-land][1]-VB[31-pos][1]
      else:nW=nW&~(1<<pos)|(1<<land);ds-=VB[31-land][0]-VB[31-pos][0]
      nB&=~(1<<mid);nK&=~(1<<mid)
     if not kg and land//4==(7 if sd==0 else 0):
      if sd==0:nB&=~(1<<land);nK|=1<<land;ds+=VB[land][1]-VB[land][0]
      else:nW&=~(1<<land);nV|=1<<land;ds-=VB[31-land][1]-VB[31-land][0]
      out.append((path+(land,),nB,nK,nW,nV,1,s+ds))
     else:st.append((nB,nK,nW,nV,land,path+(land,),s+ds))
    if not fd and len(path)>1:out.append((path,B,K,W,V,1,s))
 if out:return out
 for kg,src in enumerate(own):
  x=src
  while x:
   b=x&-x;i=b.bit_length()-1;x^=b
   for d in(D[2]if kg else D[sd]):
    j=NB[i][d]
    if j<0 or occ>>j&1:continue
    nB,nK,nW,nV=bm,bk,wm,wk;cr=not kg and j//4==(7 if sd==0 else 0)
    if sd==0:
     if kg:nK=nK&~(1<<i)|(1<<j);ds=VB[j][1]-VB[i][1]
     elif cr:nB&=~(1<<i);nK|=1<<j;ds=VB[j][1]-VB[i][0]
     else:nB=nB&~(1<<i)|(1<<j);ds=VB[j][0]-VB[i][0]
    else:
     if kg:nV=nV&~(1<<i)|(1<<j);ds=-(VB[31-j][1]-VB[31-i][1])
     elif cr:nW&=~(1<<i);nV|=1<<j;ds=-(VB[31-j][1]-VB[31-i][0])
     else:nW=nW&~(1<<i)|(1<<j);ds=-(VB[31-j][0]-VB[31-i][0])
    out.append(((i,j),nB,nK,nW,nV,0,sc+ds))
 return out
def search(B,K,W,V,sd,dep,a,b,nc,sc):
 global ND;ND+=1
 if ND>LM:raise StopIteration
 if nc>=40:return 0
 ms=moves(B,K,W,V,sd,sc)
 if not ms:return-100000
 if dep<=0 and not ms[0][5]:return sc if sd==0 else-sc
 key=B|K<<32|W<<64|V<<96|sd<<128;h=TT.get(key)
 if h:
  if h[0]>=dep:
   if h[2]==0:return h[1]
   if h[2]==1:a=max(a,h[1])
   else:b=min(b,h[1])
   if a>=b:return h[1]
  ms.sort(key=lambda m:m[0]!=h[3])
 best=-10**9;bmv=ms[0][0];a0=a
 for path,nB,nK,nW,nV,cap,s in ms:
  v=-search(nB,nK,nW,nV,1-sd,dep-1,-b,-a,0 if cap else nc+1,s)
  if v>best:best,bmv=v,path
  a=max(a,v)
  if a>=b:break
 TT[key]=(dep,best,0 if a0<best<b else(1 if best>=b else 2),bmv);return best
def choose(pos):
 f=pos.split();M=[0,0,0,0];sc=0
 for i,ch in enumerate(f[0]):
  k="bBwW".find(ch)
  if k>=0:M[k]|=1<<i;sc+=(VB[i][k]if k<2 else-VB[31-i][k-2])
 B,K,W,V=M
 sd=f[1]=="w";nc=int(f[2]);ms=moves(B,K,W,V,sd,sc)
 if len(ms)==1:return"".join(SQ[i]for i in ms[0][0])
 global ND,LM;ND=0;best=ms[0][0];pc=bin(B|K|W|V).count("1")
 LM=16000+8000*(pc<=16)+12000*(pc<=8)
 for dep in range(1,18):
  try:
   a=-10**9;cur=best
   for path,nB,nK,nW,nV,cap,s in sorted(ms,key=lambda m:m[0]!=best):
    v=-search(nB,nK,nW,nV,1-sd,dep-1,-10**9,-a,0 if cap else nc+1,s)
    if v>a:a,cur=v,path
   best=cur
  except StopIteration:break
 return"".join(SQ[i]for i in best)
def post(p,b):return json.load(R.urlopen(R.Request(U+p,json.dumps(b).encode(),{"content-type":"application/json"})))
g=post("/game",{})
while g["status"]!="done":
 while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":choose(g["position"])})
 g=post("/game",{})