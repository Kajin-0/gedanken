import numpy as np
from scipy.optimize import linprog
from scipy.special import logsumexp
from scipy.linalg import eigh
k=8.617333262145e-5
rows=[('HSE',1687,[.0024,-.5955,-.0150],-.5724,1.067,1.542),('SCAN',1687,[-.0012,-.6117,-.0005],-.5699,1.070,1.542),('PBE',1450,[-.0018,-.4764,-.0135],-.4919,.878,1.291)]
for name,T,sol,liq,TSs,TSl in rows:
 gap=liq-sum(sol); s=(TSl-TSs)/T
 print('Si',name,T,sum(sol),gap,s/k,T+gap/s,1000*s*10)

def bounds(a,b,v,beta): # centered support [-a,b]
 p=v/(v+a*a); r=v/(v+b*b)
 maxlog=np.logaddexp(np.log(p)+beta*a,np.log1p(-p)-beta*v/a)
 minlog=np.logaddexp(np.log(r)-beta*b,np.log1p(-r)+beta*v/b)
 return -maxlog/beta,-minlog/beta
maxerr=0.
for a,b in [(.5,1.),(1.,.5),(1.,1.)]:
 for v in [.1,.25]:
  for beta in [.5,3.]:
   x=np.unique(np.r_[np.linspace(-a,b,1001),v/a,-v/b]);f=np.exp(-beta*x)
   A=np.array([np.ones_like(x),x,x*x]); rhs=[1.,0.,v]
   lo=linprog(f,A_eq=A,b_eq=rhs,bounds=(0,None),method='highs');hi=linprog(-f,A_eq=A,b_eq=rhs,bounds=(0,None),method='highs')
   assert lo.success and hi.success
   exact=bounds(a,b,v,beta);got=(-np.log(-hi.fun)/beta,-np.log(lo.fun)/beta)
   err=max(abs(np.array(exact)-got));maxerr=max(err,maxerr);print('LP',a,b,v,beta,*exact,err)
print('max LP absolute error',maxerr)
rng=np.random.default_rng(20261207)
minmargin=1e9; maxgtgap=0.
for i in range(512):
 d=8;A=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));H=(A+A.conj().T)/2
 A=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));W=(A+A.conj().T)/4
 beta=float(rng.uniform(.1,4));E,V=eigh(H);prob=np.exp(-beta*E-logsumexp(-beta*E));rho=(V*prob)@V.conj().T
 e,U=eigh(W);pw=np.real(np.diag(U.conj().T@rho@U));mu=pw@e;v=pw@((e-mu)**2)
 l,u=bounds(mu-e[0],e[-1]-mu,v,beta);l+=mu;u+=mu
 exact=-(logsumexp(-beta*eigh(H+W,eigvals_only=True))-logsumexp(-beta*E))/beta
 gt=-logsumexp(np.log(pw)-beta*e)/beta
 assert l-1e-10<=gt<=u+1e-10 and gt-1e-10<=exact<=mu+1e-10
 minmargin=min(minmargin,exact-l,mu-exact);maxgtgap=max(maxgtgap,exact-gt)
print('quantum 512 minimum bound margin',minmargin,'max noncommuting correction',maxgtgap)
# Stipulated residual moments, NOT measured Si data
T=1687;beta=1/(k*T);N=64;v=.1**2;s=.475/T
for a in [.1,.2,.5,1.,2.,4.]:
 lo,hi=bounds(a,a,v,beta);print('synthetic',a,1000*lo/N,1000*hi/N,(hi-lo)/N/s)
# finite-size extensive rare-tail example: W/N=-r with probability exp(-cN), otherwise positive balancing mean
r=.02;c=.08
for N in [32,64,128,256,512,1024]:
 p=np.exp(-c*N);w=N*r;other=p*w/(1-p);var=p*w*w/(1-p)
 df=-np.logaddexp(-c*N+beta*w,np.log1p(-p)-beta*other)/beta/N
 print('rare',N,p,var/N,1000*df)
print('rare limit meV/atom',-1000*max(r-c/beta,0))
