import numpy as np
import mpmath as mp
from math import e
mp.mp.dps=120
cases=0; worst_identity=mp.mpf(0); min_ratio=mp.inf
for gamma in map(mp.mpf,['.1','1','5']):
    a=gamma+1
    fmin=2/(a+1+mp.sqrt((a+1)**2+16)); b=fmin/mp.sqrt((a+1)**2+16)
    m0=fmin+(a+2)/4
    D=max(mp.mpf(1),1/a+(a+3+mp.sqrt((a+3)**2+16))/2)
    Q=D**2*32*mp.e**2/b
    for h in map(mp.mpf,['1','1.25','1.5','1.75','2']):
      for k in range(2,9):
        al=[a+mp.mpf(i)/(k-1) for i in range(k)]; be=[a+2+mp.mpf(j)/(k-1) for j in range(k)]
        f=lambda x: 2/(x+mp.sqrt(x*x+4*h*h))
        x=list(map(f,al)); t=list(map(f,be)); u=[1/(h*h*z) for z in t]
        L=mp.matrix([[(x[i]-t[j])/(be[j]-al[i]) for j in range(k)] for i in range(k)])
        C=mp.matrix([[x[i]/(h*h*(x[i]+u[j])) for j in range(k)] for i in range(k)])
        err=max(abs(z) for z in L-C);worst_identity=max(worst_identity,err);assert err<mp.mpf('1e-105')
        invC=(mp.matrix([[1/(xx+yy) for yy in u] for xx in x]))**-1
        for i in range(k):
          for j in range(k):
            exact=mp.fprod(x[i]+uu for uu in u)*mp.fprod(xx+u[j] for xx in x)/((x[i]+u[j])*mp.fprod(abs(x[i]-x[m]) for m in range(k) if m!=i)*mp.fprod(abs(u[j]-u[m]) for m in range(k) if m!=j))
            assert abs(abs(invC[j,i])/exact-1)<mp.mpf('1e-75')
        sv=mp.svd(C,compute_uv=False);lower=fmin*m0/(4*k*D**2)*Q**(-(k-1))
        smallest=sv[k-1];assert smallest>lower;min_ratio=min(min_ratio,smallest/lower);cases+=1
print('semicircle cases',cases,'identity max',mp.nstr(worst_identity,10),'min ratio',mp.nstr(min_ratio,12))
# Arbitrary complex, nonreciprocal rational transfer matrix.
rng=np.random.default_rng(50); worst=0.; max_rank=0; cases=0
for d in [2,4,7]:
  for k in [2,4,6]:
    for r in [1,3,5,9]:
      A=np.diag(rng.uniform(-4,4,r)+1j*rng.uniform(-2,0,r));B=rng.normal(size=(r,d))+1j*rng.normal(size=(r,d));C=rng.normal(size=(d,r))+1j*rng.normal(size=(d,r));D=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
      left=np.r_[20+1j*np.linspace(2,3,k),-20+1j*np.linspace(2,3,k)]
      right=np.r_[20+1j*np.linspace(4,5,k),-20+1j*np.linspace(4,5,k)]
      inv=lambda z:np.linalg.inv(z*np.eye(r)-A)
      f=lambda z:D+C@inv(z)@B
      L=np.block([[(f(z)-f(w))/(z-w) for w in right] for z in left]);F=-np.vstack([C@inv(z) for z in left])@np.hstack([inv(w)@B for w in right]);err=np.linalg.norm(L-F,2);worst=max(worst,err);assert err<1e-12
      rank=np.linalg.matrix_rank(L,tol=1e-10);assert rank<=r;max_rank=max(max_rank,rank);cases+=1
print('mixed complex cases',cases,'max discrepancy',worst,'max rank',max_rank)
# Synthetic semicircle, two separated physical resonances.
worst=[]
for V in [32.,128.,512.,2048.]:
  errs=[]
  for h in [1.,1.5,2.]:
    theta=np.pi*(np.arange(2048)+.5)/2048;y=2*h*np.cos(theta);p=np.sin(theta)**2;p/=p.sum();lam=V**2+2*V*y
    k=4; al=np.linspace(2,3,k);be=np.linspace(4,5,k);l=np.r_[V+1j*al,-V+1j*al];r=np.r_[V+1j*be,-V+1j*be]
    f=lambda z:2*V*np.sum(p/(z*z-lam))
    actual=np.array([[(f(z)-f(w))/(z-w) for w in r] for z in l]);a=2/(al+np.sqrt(al*al+4*h*h));b=2/(be+np.sqrt(be*be+4*h*h));C=a[:,None]*b[None,:]/(1+h*h*a[:,None]*b[None,:]);target=np.block([[C,np.zeros_like(C)],[np.zeros_like(C),-C]])
    errs.append(np.linalg.norm(actual-target,2))
  worst.append(max(errs));print('V',V,'paired block max error',worst[-1])
assert all(x>y for x,y in zip(worst,worst[1:]))
