import json,os,urllib.request as U
ST=[];JP=[];VM=[];VK=[];DS=((0,1),(2,3),(0,1,2,3))
for s in range(32):
 r,f=s>>2,((s&3)<<1)|((s>>2)&1);v=100+(0,0,2,4,7,11,16,0)[r]
 for a in(1,-1):
  for b in(1,-1):
   for T in(ST,JP):
    x,y=r+a,f+b
    if T is JP:x,y=x+a,y+b
    z=-1 if x>>3|y>>3 else x*4+(y>>1)
    T.append(z)
 if 1<r<6 and 1<f<6:v+=3
 if not f%7:v-=1
 if r==0:v+=(0,8,4,8)[s]
 VM.append(v);VK.append(169+3*(min(f,7-f)+min(r,7-r)))
def G(B,W,K,y):
 u,e=(B,W)if y==0 else(W,B);o=u|e;R=[];m=u
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;k=(K>>s)&1;oo=o&~l
  for d in DS[2 if k else y]:
   x=JP[s*4+d]
   if x<0 or(oo>>x)&1:continue
   mm=ST[s*4+d]
   if not(e>>mm)&1:continue
   n=1<<mm
   if not k and(x>27 if y==0 else x<4):R.append((s|x<<5|1<<10,n))
   else:J(s,x,k,y,oo&~n,e&~n,n,R)
 if R:return R
 m=u
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;k=(K>>s)&1
  for d in DS[2 if k else y]:
   x=ST[s*4+d]
   if x>=0 and not(o>>x)&1:R.append((s|x<<5|(not k and(x>27 if y==0 else x<4))<<10,0))
 return R
def J(s0,s,k,y,o,e,tk,R):
 a=0
 for d in DS[2 if k else y]:
  x=JP[s*4+d]
  if x<0 or(o>>x)&1:continue
  m=ST[s*4+d]
  if not(e>>m)&1:continue
  a=1;n=tk|1<<m
  if not k and(x>27 if y==0 else x<4):R.append((s0|x<<5|1<<10,n))
  else:J(s0,x,k,y,o&~(1<<m),e&~(1<<m),n,R)
 if not a:R.append((s0|s<<5,tk))
def M(B,W,K,y,v,c):
 f,t=v&31,(v>>5)&31;fb=1<<f;tb=1<<t
 if y==0:B,W=B&~fb|tb,W&~c
 else:W,B=W&~fb|tb,B&~c
 K&=~c
 if K&fb:K=K&~fb|tb
 elif(v>>10)&1:K|=tb
 return B,W,K
def E(B,W,K,y):
 s=q=0
 for bb,g in((B,1),(W,-1)):
  m=bb
  while m:
   l=m&-m;i=l.bit_length()-1;m^=l;j=i if g>0 else 31-i
   if(K>>i)&1:s+=g*VK[j];q+=g*175
   else:s+=g*VM[j];q+=g*100
 s+=int(q*(24-(B|W).bit_count())/96)
 return s if y==0 else-s
TT={};ND=[0,0,0];KL=[0]*512;BG=20000
def O(R,K,pl,tm):
 kd=[]
 for v,c in R:
  if(v,c)==tm:k=4000000
  elif c:k=3000000+c.bit_count()*16+(c&K).bit_count()*8+((v>>10)&1)
  elif(v>>10)&1:k=2000000
  elif v==KL[pl]:k=1000000
  else:k=0
  kd.append((k,v,c))
 kd.sort(reverse=True)
 return[(v,c)for k,v,c in kd]
def S(B,W,K,y,q,d,a,b,pl,gp):
 ND[0]+=1
 if ND[1]and ND[0]>=ND[1]:ND[2]=1;return 0
 if q>=40:return 0
 R=G(B,W,K,y)
 if not R:return-10**9+pl
 if gp>=400:return 0
 if d<=0 and not R[0][1]:return E(B,W,K,y)
 ky=B|W<<32|K<<64|y<<96|q<<97;e=TT.get(ky);tm=e and(e[3],e[4])
 if e and e[0]>=d:
  x=e[1]
  if e[2]==1 or e[2]==2 and x>=b or e[2]==3 and x<=a:return x
 R=O(R,K,pl,tm);a0=a;bs=-10**9;bm=R[0];fi=1
 for v,c in R:
  B2,W2,K2=M(B,W,K,y,v,c);nq=0 if c else q+1
  if fi:sc=-S(B2,W2,K2,y^1,nq,d-1,-b,-a,pl+1,gp+1);fi=0
  else:
   sc=-S(B2,W2,K2,y^1,nq,d-1,-a-1,-a,pl+1,gp+1)
   if a<sc<b:sc=-S(B2,W2,K2,y^1,nq,d-1,-b,-a,pl+1,gp+1)
  if ND[2]:return 0
  if sc>bs:bs=sc;bm=(v,c)
  if sc>a:a=sc
  if a>=b:
   if not c and not(v>>10)&1:KL[pl]=v
   break
 TT[ky]=(d,bs,3 if bs<=a0 else 2 if bs>=b else 1,bm[0],bm[1])
 return bs
def choose(pos,legal,pl0):
 p=pos.split();B=W=K=0;y=p[1]!='b';q=int(p[2])
 for i,ch in enumerate(p[0]):
  if ch=='.':continue
  if ch in'bB':B|=1<<i
  else:W|=1<<i
  if ch.isupper():K|=1<<i
 if len(legal)==1:return legal[0]
 bk={}
 for tx in legal:
  ix=[(ord(n)-49)*4+((ord(f)-97)>>1)for f,n in zip(tx[::2],tx[1::2])];cp=0
  for a,b in zip(ix,ix[1:]):
   if a//4-b//4 in(2,-2):cp|=1<<((a+b)//2+((a>>2)&1))
  bk[(ix[0],ix[-1],cp)]=tx
 if len(TT)>4e5:TT.clear()
 ND[0]=0;ND[2]=0;od=O(G(B,W,K,y),K,0,None)
 for d in range(1,65):
  ND[1]=0 if d==1 else BG;al=-10**9;sc=[];ab=0
  for v,c in od:
   B2,W2,K2=M(B,W,K,y,v,c)
   x=-S(B2,W2,K2,y^1,0 if c else q+1,d-1,-10**9,-al,1,pl0+1)
   if ND[2]:ab=1;break
   sc.append((x,v,c))
   if x>al:al=x
  if ab:break
  sc.sort(key=lambda z:-z[0]);od=[(v,c)for x,v,c in sc];bv=od[0]
  if ND[0]>=BG:break
 return bk[(bv[0]&31,(bv[0]>>5)&31,bv[1])]
def main():
 u=os.getenv("MAKEFUN_ENV_URL")
 def P(pa,bo):
  return json.load(U.urlopen(U.Request(u+pa,data=json.dumps(bo).encode())))
 while 1:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=P("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"],g["plies"])})
if __name__=="__main__":main()
