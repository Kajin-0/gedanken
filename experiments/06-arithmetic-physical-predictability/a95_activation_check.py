import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import binom, poisson
rng=np.random.default_rng(95)
# Work with the excitation-scaled log partition functions to avoid cancellation.
errs=[]; fs=[]; cases=0
for trial in range(30):
    a,b=trial%4,(trial//4)%4
    if a==b==0:b=1
    U=np.linalg.qr(rng.normal(size=(5,5))+1j*rng.normal(size=(5,5)))[0]
    W=abs(U)**2; E=1.5
    x=np.r_[np.zeros(a),np.linspace(.6,1.4,5-a)]
    y=np.r_[np.zeros(b),np.linspace(.7,1.5,5-b)]
    t=W[:a,:b].sum(); target=(max(a,b)-t)/2
    ftarget=((a+b)/2-np.linalg.svd(U[:a,:b],compute_uv=False).sum())/2
    for beta in [8.,16.,32.,64.,256.]:
        q=np.exp(-beta*E); Zc=2+np.exp(-beta*.4)
        X=np.exp(-beta*x);Y=np.exp(-beta*y)
        lx=np.log1p(q*sum(X)/Zc);ly=np.log1p(q*sum(Y)/Zc)
        def value(s):
            c=np.sum(W*np.exp(-beta*(s*x[:,None]+(1-s)*y[None,:])))
            return (s*lx+(1-s)*ly-np.log1p(q*c/Zc))/q
        opt=minimize_scalar(lambda s:-value(s),bounds=(0,1),method='bounded',options={'xatol':1e-13})
        z=-opt.fun
        h=np.linalg.svd(np.sqrt(X)[:,None]*U*np.sqrt(Y)[None,:],compute_uv=False).sum()
        f=(.5*(lx+ly)-np.log1p(q*h/Zc))/q
        assert z>=-1e-12 and f>=-1e-12
        if beta==256:errs.append(abs(z/target-1));fs.append(abs(f/ftarget-1))
        cases+=1
print('spectral cases',cases,'max relative Chernoff error beta256',max(errs),'max relative root-fidelity log error beta256',max(fs))
# Exact block-count testing, equal rare probabilities and pure marks with overlap .6.
for n in [20,100,500,2500]:
    lam=2.;p=lam/n;k=np.arange(n+1);g=np.sqrt(1-.6**(2*k));D=np.dot(binom.pmf(k,n,p),g);Dl=np.dot(poisson.pmf(k,lam),g)
    assert abs(D-Dl)<=n*p*p+1e-12
    print('Poisson',n,'error',abs(D-Dl),'bound',n*p*p)
# Bell ground: same first excited state, then exchanged |01>,|10>.
# Stable logs for global and local root fidelity.
for beta in [2.,4.,8.,12.,16.]:
    q=np.exp(-1.5*beta);r=np.exp(-2.2*beta);Z=1+np.exp(-.4*beta)+q+r
    glob=-np.log1p(-((np.sqrt(q)-np.sqrt(r))**2)/Z)
    loc=-.5*np.log1p(-((q-r)/Z)**2)
    print('Bell',beta,'global scaled',glob/q,'local scaled',loc/q**2)
# For commuting swapped levels, exact binomial/multinomial Helstrom not needed for sample scaling.
# Check single-system fidelity bounds with n identical cells, stable at large volume.
beta=12.;q=np.exp(-1.5*beta);r=np.exp(-2.2*beta);Z=1+np.exp(-.4*beta)+q+r
c=-np.log1p(-((np.sqrt(q)-np.sqrt(r))**2)/Z)
for m in [1,100,10000,100000000]:
    # sufficient N from P_error <= F^N/2, necessary from FvDG
    lo=max(1,int(np.ceil(-np.log(2*np.sqrt(.1*.9))/(m*c))))
    hi=max(1,int(np.ceil(-np.log(.2)/(m*c))))
    print('volume',m,'N lower',lo,'N upper',hi)
