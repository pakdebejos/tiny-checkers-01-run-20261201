import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
A=0xFEFEFEFEFEFEFEFE;H=0x7F7F7F7F7F7F7F7F;F=(1<<64)-1;M=100000;N=[0];T={}
P=[0]*64;K=[0]*64
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);s=r*8+f;v=[0,0,2,4,7,11,16,0][r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f in(0,7):v-=1
 if r==0:v+=8 if f in(2,6)else(4 if f==4 else 0)
 P[s]=v;K[s]=3*(min(f,7-f)+min(r,7-r))-6
class Z(Exception):pass
def Y(p,d):
 m=A if d in(7,-9)else H
 return((p&m)<<d)if d>0 else((p&m)>>-d)
def J(p,o,e,k,b,a,c,R):
 z=0
 for d in((7,9,-7,-9)if k else((7,9)if b else(-7,-9))):
  m=Y(p,d)&e
  if not m:continue
  l=Y(m,d)&F&~o
  if not l:continue
  z=1;t=l.bit_length()-1
  if not k and((b and t>55)or(not b and t<8)):R.append((a+(t,),c|m))
  else:J(l,(o&~m)|l,e&~m,k,b,a+(t,),c|m,R)
 if not z and c:R.append((a,c))
def G(a,b,c,d,e):
 u=(a|b)if e else(c|d);n=(c|d)if e else(a|b);o=a|b|c|d;Q=[];m=u
 while m:
  p=m&-m;m^=p;r=[];J(p,o&~p,n,bool((b if e else d)&p),e,(p.bit_length()-1,),0,r);Q+=r
 if Q:return Q,1
 q=~o&F;w=a if e else c;v=b if e else d
 for s in((7,9)if e else(-7,-9)):
  t=Y(w,s)&q
  while t:
   g=t&-t;t^=g;x=g.bit_length()-1;Q.append(((x-s,x),0))
 for s in(7,9,-7,-9):
  t=Y(v,s)&q
  while t:
   g=t&-t;t^=g;x=g.bit_length()-1;Q.append(((x-s,x),0))
 return Q,0
def W(a,b,c,d,e,h,j):
 f=1<<h[0];t=1<<h[-1]
 if e:
  if b&f:return a,(b&~f)|t,c&~j,d&~j
  if h[-1]>55:return a&~f,b|t,c&~j,d&~j
  return(a&~f)|t,b,c&~j,d&~j
 if d&f:return a&~j,b&~j,c,(d&~f)|t
 if h[-1]<8:return a&~j,b&~j,c&~f,d|t
 return a&~j,b&~j,(c&~f)|t,d
def E(a,b,c,d):
 s=0;g=0;n=0
 for q,v,D in((a,100,0),(b,130,0),(c,100,1),(d,130,1)):
  m=q
  while m:
   z=m&-m;m^=z;x=z.bit_length()-1
   if D:s-=v+(P[x^56]if v==100 else K[x^56]);g-=v
   else:s+=v+(P[x]if v==100 else K[x]);g+=v
   n+=1
 return s+g*(24-n)//96
def S(a,b,c,d,e,f,g,h,i):
 N[0]+=1
 if N[0]>=12000:raise Z
 j,k=G(a,b,c,d,e)
 if not j:return-M+i
 if f<=0 and not k:return E(a,b,c,d)*(1 if e else-1)
 l=(a,b,c,d,e);o=T.get(l);v=None
 if o and o[0]>=f:
  if o[2]==0:return o[1]
  if o[2]==1 and o[1]>=h:return o[1]
  if o[2]==2 and o[1]<=g:return o[1]
  v=o[3]
 j.sort(key=lambda m:-m[1].bit_count())
 if v:
  for q in range(len(j)):
   if j[q][0]==v:j.insert(0,j.pop(q));break
 p=g;B=-M-1;w=j[0][0]
 for x,y in j:
  z=W(a,b,c,d,e,x,y);s=-S(z[0],z[1],z[2],z[3],not e,f-1,-h,-g,i+1)
  if s>B:B=s;w=x
  if s>g:g=s
  if g>=h:break
 if len(T)>300000:T.clear()
 T[l]=(f,B,0 if B>p and B<h else(1 if B>=h else 2),w)
 return B
def R(a,b,c,d,e):
 j,k=G(a,b,c,d,e)
 if len(j)==1:return j[0][0]
 B=j[0][0];N[0]=0;T.clear()
 for f in range(1,12+1):
  try:
   g=-M-1;C=B
   for x,y in j:
    z=W(a,b,c,d,e,x,y);s=-S(z[0],z[1],z[2],z[3],not e,f-1,-M-1,-g,1)
    if s>g:g=s;C=x
   B=C
  except Z:break
 return B
def C(p,L):
 q=p.split();a=b=c=d=0
 for i,t in enumerate(q[0]):
  if t=='.':continue
  r=i//4;s=1<<(r*8+(i%4)*2+(r&1))
  if t=='b':a|=s
  elif t=='B':b|=s
  elif t=='w':c|=s
  else:d|=s
 v=''.join('abcdefgh'[s&7]+str((s>>3)+1)for s in R(a,b,c,d,q[1]=='b'))
 return v if v in L else L[0]
def O(p,b):
 r=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 with urllib.request.urlopen(r)as z:return json.load(z)
if __name__=='__main__':
 while 1:
  g=O('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':g=O('/move',{'game':g['game'],'move':C(g['position'],g['legal_moves'])})
