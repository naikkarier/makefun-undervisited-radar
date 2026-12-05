import json as j,math,os;l,e=math.log,math.exp
W=[1/math.log2(i+1)for i in range(1,11)];T=sum(e(.14*t)for t in range(1,31))
def M(a):s=sorted(a);n=len(s);return s[n//2]if n%2 else(s[n//2-1]+s[n//2])/2
def S(x):return 1/(1+e(-max(-30,min(30,x))))
def F(v,x=None):
 y=[l(i+3)for i in v];n=len(y);x=[*range(n)]if x is None else x
 if n<2:return 0.,(l(v[0]+3)if v else 0.)
 a=sum(x)/n;b=sum(y)/n;d=sum((i-a)**2 for i in x);s=sum((i-a)*(q-b)for i,q in zip(x,y))/d if d else 0.;return s,b-s*a
def R(a):
 s,c=F(a);k=[*range(len(a))]
 for t in(.85,.6):
  n=[i for i in k if l(a[i]+3)-(c+s*i)<=t]
  if 4<=len(n)<len(k):k=n;s,c=F([a[i]for i in k],k)
 return s,max(e(c+s*(len(a)-1))-3,0.),any(i not in k for i in range(len(a)-3,len(a)))
def D(a):
 m=len(a)
 if m>=6:
  s=m-6;p=max(a[s:]);i=s+a[s:].index(p)
  if i>=3 and p>4*max(M(a[:i][-5:]),1)and(i==m-1 or a[-1]<p*.62):return a[:i],1
 return a,0
def P(v,g,r,c):
 f=u=0.;x=g-r
 for t in range(30):u+=r+x*c**t;f+=min(max(v,0.)*e(u),30000)
 return f
def A(g):d=g["daily_visits"];return d[len(d)-min(g["days_since_release"],len(d)):]
def Q(G):
 I=[g for g in G if g["visits"]>=25000];r=M([F(g["daily_visits"])[0]for g in I])if I else 0.;o=t=0
 for g in G:
  if g["visits"]<25000 and len(A(g))>=7:t+=1;o+=R(D(A(g))[0])[0]>.08
 x=r+.13*(o/max(t,1)-.2);m=max(.2,min(1.8,1+22*x));C=[]
 for g in G:
  V=g["visits"]
  if V>=25000:continue
  a=A(g);n=g["days_since_release"];f=max(g["favorites"]/max(V,1),.002);s=max(-1.3,min(1.3,.55*l(f/.05)+.45*l(max(g["avg_session_min"],.5)/13)));z=lambda q:S(l(max(V+q,1)/100000)/.44);d=max(.6,.9-.1*max(0.,-s))
  if len(a)>=6:
   b,k=D(a);h,v,u=R(b);q=len(a)-len(b)
   if q:v*=e(max(min(h,.2),-.05)*q)
   y=R(b[-7:])[0]if len(b)>=5 else h
   c=max(0.,min(1.3,y/max(h,.02)))if h>.02 else .5;w=.3 if y>=h-.08 else .75;j=max(-.08,min(.32,(w*y+(1-w)*h)*.96))
   if not k and not u:v=e(.65*l(max(v,1))+.35*l(max(M(a[-3:]),1)))
   q=S(-.6+3.*s+60*x+(c-.8));i=P(v,j,r,.97);o=P(v,j,r,d)
   if k:b=max(a[-1]-v,0)*1.4;i+=b;o+=b
   p=q*z(i)+(1-q)*z(o)
   if abs(j)<.05 and v>50 and n>=7:w=max(0.,min(1.,(x+.02)/.045));c=S(l(max(v*T/max(100000-V,1),1e-9))/.5);y=.1*w*max(.15,min(1.5,.6+.45*s))*c;p=1-(1-p)*(1-min(y,.3))
  else:
   y,c=F(a)if len(a)>=2 else(0.,0.);i=e(c+y*(len(a)-1))-3 if len(a)>=2 else(a[-1]if a else 0);o=a[-3:];v=max(.55*max(i,0)+.45*(sum(o)/len(o)if a else 0),0);b=min(o)if a else 0;w=(len(a)-1)/(len(a)+3);j=.11*m;h=j+w*(y-j)if len(a)>=2 else j
   if b>550 and s>-.2:h=max(h,j*.75)
   u=min(1.2,max(0.,l(max(b,1)/550)));q=S(-1.8+1.8*s+1.4*y*w+.35*l(max(v,1)/500)+55*x+.6*u);p=q*z(P(v,h,r,.97))+(1-q)*z(P(v,-.04,r,d))
   if v>1700:p*=.15
  C+=[(p,g["id"])]
 C.sort(key=lambda i:-i[0]);y=[c[0]for c in C];o=[(-.04,.1),(-.02,.4),(-.012,2.),(-.004,3.2),(0.,5.5),(.01,8.),(.026,14.),(.045,15.)];w=15.
 if x<=o[0][0]:w=o[0][1]
 else:
  for (a,b),(c,d) in zip(o,o[1:]):
   if x<=c:w=b+(d-b)*(x-a)/(c-a);break
 j=max(.35*sum(y)+.65*w,.01);u=[e(-j)]
 for k in range(1,25):u+=[u[-1]*j/k]
 s=sum(u);u=[i/s for i in u];b=0;v=u[0];c=0.
 for k in range(1,11):
  if k>len(y):break
  c+=y[k-1]*W[k-1];d=sum(p*sum(W[:max(k,min(t,10))])for t,p in enumerate(u));q=c/max(d,1e-9)
  if q>v+1e-9:v,b=q,k
 if r<-.016 and(not y or y[0]<.7):b=0
 return[c[1]for c in C[:b]]
def main():
 i=os.getenv("MAKEFUN_INPUT_DIR","/input");o=os.getenv("MAKEFUN_OUTPUT_DIR","/output");os.makedirs(o,exist_ok=True)
 for n in sorted(os.listdir(i)):
  if not n.endswith(".in"):continue
  try:
   with open(os.path.join(i,n),encoding="utf-8")as f:r=Q(j.load(f)["games"])
  except Exception:r=[]
  p=os.path.join(o,n[:-3]+".out")
  with open(p,"w",encoding="utf-8")as f:f.write(j.dumps({"ranked":r}))
  os.chmod(p,0o644)
if __name__=="__main__":main()
