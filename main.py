import os,json
from math import*
W=[1/log2(i+1)for i in range(1,11)];T=sum(exp(.14*t)for t in range(1,31))
def K(x,a,b):return max(a,min(b,x))
def M(a):s=sorted(a);n=len(s);return s[n//2]if n%2 else(s[n//2-1]+s[n//2])/2
def G(x):return 1/(1+exp(-K(x,-30,30)))
def F(v,x=None):
 y=[log(i+3)for i in v];n=len(y)
 if x is None:x=[*range(n)]
 if n<2:return 0.,log(v[0]+3)if v else 0.
 a=sum(x)/n;b=sum(y)/n;d=sum((i-a)**2 for i in x);s=sum((i-a)*(q-b)for i,q in zip(x,y))/d if d else 0.
 return s,b-s*a
def R(a):
 s,c=F(a);k=[*range(len(a))]
 for t in(.85,.6):
  n=[i for i in k if log(a[i]+3)-(c+s*i)<=t]
  if 4<=len(n)<len(k):k=n;s,c=F([a[i]for i in k],k)
 return s,max(exp(c+s*(len(a)-1))-3,0.),any(i not in k for i in range(len(a)-3,len(a)))
def S(a):
 m=len(a)
 if m>=6:
  s=m-6;p=max(a[s:]);i=s+a[s:].index(p)
  if i>=3 and p>4*max(M(a[:i][-5:]),1)and(i==m-1 or a[-1]<p*.62):return a[:i],1
 return a,0
def P(v,g,r,c):
 f=u=0.;x=g-r
 for t in range(30):u+=r+x*c**t;f+=min(max(v,0.)*exp(u),30000)
 return f
def A(g):d=g["daily_visits"];return d[len(d)-min(g["days_since_release"],len(d)):]
def Q(L):
 I=[g for g in L if g["visits"]>=25000];r=M([F(g["daily_visits"])[0]for g in I])if I else 0.;o=t=0
 for g in L:
  if g["visits"]<25000 and len(A(g))>=7:t+=1;o+=R(S(A(g))[0])[0]>.08
 x=r+.13*(o/max(t,1)-.2);m=K(1+22*x,.2,1.8);C=[]
 for g in L:
  V=g["visits"]
  if V>=25000:continue
  a=A(g);n=g["days_since_release"];s=K(.55*log(max(g["favorites"]/max(V,1),.002)/.05)+.45*log(max(g["avg_session_min"],.5)/13),-1.3,1.3)
  z=lambda q:G(log(max(V+q,1)/100000)/.44);d=max(.6,.9-.1*max(0.,-s))
  if len(a)>=6:
   b,k=S(a);h,v,u=R(b);q=len(a)-len(b)
   if q:v*=exp(K(h,-.05,.2)*q)
   y=R(b[-7:])[0]if len(b)>=5 else h;c=K(y/max(h,.02),0.,1.3)if h>.02 else .5;w=.3 if y>=h-.08 else .75;j=K((w*y+(1-w)*h)*.96,-.08,.32)
   if not k and not u:v=exp(.65*log(max(v,1))+.35*log(max(M(a[-3:]),1)))
   q=G(-.6+3.*s+60*x+(c-.8));up=P(v,j,r,.97);dn=P(v,j,r,d)
   if k:e=max(a[-1]-v,0)*1.4;up+=e;dn+=e
   p=q*z(up)+(1-q)*z(dn)
   if abs(j)<.05 and v>50 and n>=7:
    w2=K((x+.02)/.045,0.,1.);c2=G(log(max(v*T/max(100000-V,1),1e-9))/.5);y2=.1*w2*K(.6+.45*s,.15,1.5)*c2;p=1-(1-p)*(1-min(y2,.3))
  else:
   e=len(a);y,c=F(a)if e>=2 else(0.,0.);i=exp(c+y*(e-1))-3 if e>=2 else(a[-1]if a else 0);l=a[-3:];v=max(.55*max(i,0)+.45*(sum(l)/len(l)if a else 0),0);b=min(l)if a else 0;w=(e-1)/(e+3);j=.11*m;h=j+w*(y-j)if e>=2 else j
   if b>550 and s>-.2:h=max(h,j*.75)
   u=K(log(max(b,1)/550),0.,1.2);q=G(-1.8+1.8*s+1.4*y*w+.35*log(max(v,1)/500)+55*x+.6*u);p=q*z(P(v,h,r,.97))+(1-q)*z(P(v,-.04,r,d))
   if v>1700:p*=.15
  C.append((p,g["id"]))
 C.sort(key=lambda e:-e[0]);y=[e[0]for e in C]
 B=[(-.04,.1),(-.02,.4),(-.012,2.),(-.004,3.2),(0.,5.5),(.01,8.),(.026,14.),(.045,15.)];w=15.
 if x<=-.04:w=.1
 else:
  for(a1,b1),(c1,d1)in zip(B,B[1:]):
   if x<=c1:w=b1+(d1-b1)*(x-a1)/(c1-a1);break
 j=max(.35*sum(y)+.65*w,.01);u=[exp(-j)]
 for k in range(1,25):u.append(u[-1]*j/k)
 u=[e/sum(u)for e in u];b=0;z=u[0];c=0.
 for k in range(1,11):
  if k>len(y):break
  c+=y[k-1]*W[k-1];d=sum(pt*sum(W[:max(k,min(t,10))])for t,pt in enumerate(u));q=c/max(d,1e-9)
  if q>z+1e-9:z=q;b=k
 if r<-.016 and(not y or y[0]<.7):b=0
 return[e[1]for e in C[:b]]
i=os.getenv("MAKEFUN_INPUT_DIR","/input");o=os.getenv("MAKEFUN_OUTPUT_DIR","/output");os.makedirs(o,exist_ok=True)
for fn in sorted(os.listdir(i)):
 if fn.endswith(".in"):
  try:r=Q(json.load(open(os.path.join(i,fn)))["games"])
  except:r=[]
  p=os.path.join(o,fn[:-3]+".out");open(p,"w").write(json.dumps({"ranked":r}));os.chmod(p,0o644)
