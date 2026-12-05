import json as j,math,os;l,e=math.log,math.exp;B,L,U,X,N=range,len,sum,max,min;Y,E,H="visits","daily_visits","days_since_release";K=25000;O=os.path.join;G,Z=os.getenv,sorted;C="utf-8"
W=[1/math.log2(i+1)for i in B(1,11)];T=U(e(.14*t)for t in B(1,31))
def M(a):s=Z(a);n=L(s);return s[n//2]if n%2 else(s[n//2-1]+s[n//2])/2
def S(x):return 1/(1+e(-X(-30,N(30,x))))
def F(v,x=None):
 y=[l(i+3)for i in v];n=L(y);x=x or[*B(n)]
 if n<2:return 0.,(l(v[0]+3)if v else 0.)
 a=U(x)/n;b=U(y)/n;d=U((i-a)**2 for i in x);s=U((i-a)*(q-b)for i,q in zip(x,y))/d if d else 0.;return s,b-s*a
def R(a):
 s,c=F(a);k=[*B(L(a))]
 for t in(.85,.6):
  n=[i for i in k if l(a[i]+3)-(c+s*i)<=t]
  if 4<=L(n)<L(k):k=n;s,c=F([a[i]for i in k],k)
 return s,X(e(c+s*(L(a)-1))-3,0.),any(i not in k for i in B(L(a)-3,L(a)))
def D(a):
 m=L(a)
 if m>=6:
  s=m-6;p=X(a[s:]);i=s+a[s:].index(p)
  if i>=3 and p>4*X(M(a[:i][-5:]),1)and(i==m-1 or a[-1]<p*.62):return a[:i],1
 return a,0
def P(v,g,r,c):
 f=u=0.;x=g-r
 for t in B(30):u+=r+x*c**t;f+=N(X(v,0.)*e(u),30000)
 return f
def A(g):d=g[E];return d[L(d)-N(g[H],L(d)):]
def Q(G):
 I=[g for g in G if g[Y]>=K];r=M([F(g[E])[0]for g in I])if I else 0.;o=t=0
 for g in G:
  if g[Y]<K and L(A(g))>=7:t+=1;o+=R(D(A(g))[0])[0]>.08
 x=r+.13*(o/X(t,1)-.2);m=X(.2,N(1.8,1+22*x));C=[]
 for g in G:
  V=g[Y]
  if V>=K:continue
  a=A(g);n=g[H];q=L(a);f=X(g["favorites"]/X(V,1),.002);s=X(-1.3,N(1.3,.55*l(f/.05)+.45*l(X(g["avg_session_min"],.5)/13)));z=lambda q:S(l(X(V+q,1)/100000)/.44);d=X(.6,.9-.1*X(0.,-s))
  if q>=6:
   b,k=D(a);h,v,u=R(b);q=q-L(b)
   if q:v*=e(X(N(h,.2),-.05)*q)
   y=R(b[-7:])[0]if L(b)>=5 else h
   c=X(0.,N(1.3,y/X(h,.02)))if h>.02 else .5;w=.3 if y>=h-.08 else .75;j=X(-.08,N(.32,(w*y+(1-w)*h)*.96))
   if not k and not u:v=e(.65*l(X(v,1))+.35*l(X(M(a[-3:]),1)))
   q=S(-.6+3.*s+60*x+(c-.8));i=P(v,j,r,.97);o=P(v,j,r,d)
   if k:b=X(a[-1]-v,0)*1.4;i+=b;o+=b
   p=q*z(i)+(1-q)*z(o)
   if abs(j)<.05 and v>50 and n>=7:w=X(0.,N(1.,(x+.02)/.045));c=S(l(X(v*T/X(100000-V,1),1e-9))/.5);y=.1*w*X(.15,N(1.5,.6+.45*s))*c;p=1-(1-p)*(1-N(y,.3))
  else:
   y,c=F(a)if q>=2 else(0.,0.);i=e(c+y*(q-1))-3 if q>=2 else(a[-1]if a else 0);o=a[-3:];v=X(.55*X(i,0)+.45*(U(o)/L(o)if a else 0),0);b=N(o)if a else 0;w=(q-1)/(q+3);j=.11*m;h=j+w*(y-j)if q>=2 else j
   if b>550 and s>-.2:h=X(h,j*.75)
   u=N(1.2,X(0.,l(X(b,1)/550)));q=S(-1.8+1.8*s+1.4*y*w+.35*l(X(v,1)/500)+55*x+.6*u);p=q*z(P(v,h,r,.97))+(1-q)*z(P(v,-.04,r,d))
   if v>1700:p*=.15
  C+=[(p,g["id"])]
 C.sort(key=lambda i:-i[0]);y=[c[0]for c in C];o=[(-.04,.1),(-.02,.4),(-.012,2.),(-.004,3.2),(0.,5.5),(.01,8.),(.026,14.),(.045,15.)];w=15.
 if x<=o[0][0]:w=o[0][1]
 else:
  for (a,b),(c,d) in zip(o,o[1:]):
   if x<=c:w=b+(d-b)*(x-a)/(c-a);break
 j=X(.35*U(y)+.65*w,.01);u=[e(-j)]
 for k in B(1,25):u+=[u[-1]*j/k]
 s=U(u);u=[i/s for i in u];b=0;v=u[0];c=0.
 for k in B(1,11):
  if k>L(y):break
  c+=y[k-1]*W[k-1];d=U(p*U(W[:X(k,N(t,10))])for t,p in enumerate(u));q=c/X(d,1e-9)
  if q>v+1e-9:v,b=q,k
 if r<-.016 and(not y or y[0]<.7):b=0
 return[c[1]for c in C[:b]]
def main():
 i=G("MAKEFUN_INPUT_DIR","/input");o=G("MAKEFUN_OUTPUT_DIR","/output");os.makedirs(o,exist_ok=True)
 for n in Z(os.listdir(i)):
  if n[-3:]!=".in":continue
  try:
   with open(O(i,n),encoding=C)as f:r=Q(j.load(f)["games"])
  except Exception:r=[]
  p=O(o,n[:-3]+".out")
  with open(p,"w",encoding=C)as f:f.write(j.dumps({"ranked":r}))
  os.chmod(p,0o644)
if __name__=="__main__":main()
