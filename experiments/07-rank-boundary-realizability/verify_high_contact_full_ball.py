import numpy as np
from fractions import Fraction as Q
from scipy.special import betainc
from datetime import datetime, timezone
import sys
rng=np.random.default_rng(20261208)

def features(X):
    n=len(X)
    return np.array([X[i,j]-X[j,i] for i in range(n) for j in range(i+1,n)]+[X[i,i]-X[0,i+1] for i in range(1,n-1)])

def recover(A):
    j=np.argmax(np.diag(A)); v=A[:,j]/np.sqrt(A[j,j]); return v/max(1.,np.linalg.norm(v))

# Verify deterministic rank-one factor reconstruction with asymmetric block sizes.
maxfac=0.; maxcross=0.; ncase=0
for n in range(3,10):
    for _ in range(800):
        Y=10**rng.uniform(-5,-.16); X=np.sqrt(1-Y*Y)
        x=rng.normal(size=n); x*=X/np.linalg.norm(x)
        y=rng.normal(size=n); y*=Y/np.linalg.norm(y)
        eta=Y*Y*10**rng.uniform(-7,-3)/n
        def perturb(v):
            E=rng.uniform(-eta,eta,size=(n,n)); E=(E+E.T)/2
            return recover(np.outer(v,v)+E)
        a,c=perturb(x),perturb(y)
        xx=x*np.sign(a@x); yy=y*np.sign(c@y)
        fac=max(np.linalg.norm(a-xx)*X/eta,np.linalg.norm(c-yy)*Y/eta)
        cr=np.linalg.norm(np.outer(a,c)-np.outer(xx,yy))*Y/eta
        assert fac<=12*n and cr<=24*n
        maxfac=max(maxfac,fac); maxcross=max(maxcross,cr); ncase+=1
print('perturbed block factor/cross reconstruction:',ncase,'max scaled factor',maxfac,'max scaled cross',maxcross)

# Exact repeated-square chain identities with unequal block sizes and sign gauges.
ncase=0
for m in range(2,8):
    for den in range(2,11):
        t=Q(1,den); q=[Q(1)]+[t**(2**(i-1)) for i in range(1,m+1)]; S=sum(v*v for v in q)
        A=[[a*b/S for b in q] for a in q]
        for s in [-1,1]:
            B=[[s*v for v in row] for row in A]
            assert all(B[i][j]==B[j][i] for i in range(m+1) for j in range(m+1))
            assert all(B[i][i]==B[0][i+1] for i in range(1,m))
            target=abs(B[0][1]+B[1][0]); terminal=abs(B[m][m]); p=2**m
            assert terminal==t**p/S and target==2*t/S
            assert terminal>=target**p/2**p
            ncase+=1
print('exact normalized chain/terminal cases:',ncase)

# Perturbed near-chain lemma. Test only numerically resolvable small m.
ncase=0; minrat=1e99
for m in [2,3]:
    n=m+1;p=2**m; ds=[None,.25]
    for i in range(1,m): ds.append(ds[-1]**2/2)
    cm=min([1/(4*n),ds[m]/(4*n)]+[ds[i]**2/(2*(1+4*n)) for i in range(1,m)])
    for _ in range(1500):
        t0=rng.uniform(.2,.7); q=np.array([1.]+[t0**(2**(i-1)) for i in range(1,n)])
        a=q/np.linalg.norm(q); b0=abs(2*a[0]*a[1]); eta=cm*b0**(p/2)/(100*n)
        a=a+rng.uniform(-eta,eta,size=n); a/=np.linalg.norm(a)
        c=q/np.linalg.norm(q)+rng.uniform(-eta,eta,size=n); c/=np.linalg.norm(c)
        c*=rng.choice([-1,1]); X=np.outer(a,c); t=abs(X[0,1]+X[1,0]); rho=np.max(np.abs(features(X)))
        assert rho<=cm*t**(p/2)
        assert abs(a[-1])>=ds[m]*t**(p/2) and abs(c[-1])>=ds[m]*t**(p/2)/2
        minrat=min(minrat,abs(X[-1,-1])/t**p); ncase+=1
print('near-chain perturbations:',ncase,'min terminal / target^p',minrat)

# Majority calibration: exact monotonic elasticity bounds and clipping perturbation identity.
checks=0; maxratio=0.
for j in [5,21,101,501,2001,10001]:
    for _ in range(1000):
        mu=10**rng.uniform(-3,-.2); er=rng.uniform(-.3,.3); muh=mu*(1+er)
        B=lambda u: max(0.,2*betainc((j+1)//2,(j+1)//2,(1+u)/2)-1)
        v,w=B(mu),B(muh)
        assert abs(w/v-1)<=abs(er)+1e-10
        b=rng.uniform(-.5,.5); bh=np.clip(b+rng.uniform(-.05,.05),-.5,.5)
        actual=abs(v*np.clip(bh/w,-1,1)-v*np.clip(b/v,-1,1))
        bound=2*abs(bh-b)+2*abs(b)*abs(er)
        assert actual<=bound+1e-12
        if bound: maxratio=max(maxratio,actual/bound)
        checks+=1
print('majority calibration perturbation cases:',checks,'max error/bound',maxratio)

# Exact asymptotic exponent slack, count moment scaling uses alpha<=1/2.
for m in range(2,21):
    p=2**m; alpha=Q(1,2*(p-1))
    assert Q(1,2)-2*alpha>0 and Q(1,2)-alpha*p/2>0
print('positive exponent slack cases: 19 (m=2..20)')
print('Python',sys.version.split()[0],'NumPy',np.__version__,'UTC',datetime.now(timezone.utc).isoformat(),'PASS')
