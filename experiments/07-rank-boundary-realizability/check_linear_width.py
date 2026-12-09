import math, sys
from datetime import datetime, timezone
import numpy as np
from scipy.special import gammaln, logsumexp
from scipy.stats import poisson
import scipy
rng=np.random.default_rng(20261208)
# Relative Gaussian polynomial damping and small-t distortion.
checks=0; max_ratio=0.; min_slack=1.
for K in [1,2,4,8,16,32,64,128,256,1024,4096]:
    t=np.r_[np.linspace(-np.sqrt(K),np.sqrt(K),257),np.linspace(-1/6,1/6,101)]
    logratio=K*np.log1p(-t*t/(2*K))+t*t/2
    ratio=np.exp(logratio)
    assert np.max(ratio)<=1+1e-12
    small=abs(t)<=1/6
    slack=ratio[small]-(1-t[small]**2/2)
    assert np.min(slack)>=-1e-12
    max_ratio=max(max_ratio,np.max(ratio)); min_slack=min(min_slack,np.min(slack)); checks+=len(t)
print('Gaussian damping comparisons',checks,'max ratio',max_ratio,'min small-t slack',min_slack)
# Explicit two-mode signal + uniform reference, fixed total charge W. Compare full sector amplitudes to projected coherent state.
checks=0; max_rel=0.; max_prob_err=0.
for W in [0,1,2,4,8,16,32]:
    occ=np.array([(i,j) for i in range(W+1) for j in range(W+1-i)])
    ns=occ.sum(axis=1); k=W-ns
    ref=np.ones(W+1)/np.sqrt(W+1)
    for trial in range(30):
        v=rng.normal(size=2)*rng.uniform(.1,2.5)
        phi=rng.uniform(-np.pi,np.pi); mu=float(v@v)
        c=np.exp(-mu/2-.5*gammaln(occ+1).sum(axis=1))*np.prod(v[None,:]**occ,axis=1)
        joint=c*np.exp(1j*phi*ns)*ref[k]*np.exp(1j*phi*k)
        ideal=c*np.exp(1j*phi*W)/np.sqrt(W+1)
        rel=np.linalg.norm(joint-ideal)/max(np.linalg.norm(ideal),1e-300)
        pe=abs(np.vdot(joint,joint).real-poisson.cdf(W,mu)/(W+1))
        assert rel<1e-12 and pe<1e-12
        max_rel=max(max_rel,rel); max_prob_err=max(max_prob_err,pe); checks+=1
print('exact sector decoding cases',checks,'max relative amplitude error',max_rel,'max probability error',max_prob_err)
# Example scaling constants (not gate/target-independent performance guarantees).
A=3.; L=100.; alpha=.5; beta=.25; d=3; lam=.002
I0=2048/3003
assert L>4*A*A
rate=L*np.log(L/(4*A*A))-L+4*A*A
assert rate>8 and lam*L<alpha
for ell in [4,8,16,32,64,128,256,512]:
    W=math.ceil(L*ell); mu=4*A*A*ell; B=np.sqrt(beta*ell/d)
    logtail=poisson.logsf(W,mu)
    chernoff=-(W*np.log(W/mu)-W+mu)
    assert logtail<=chernoff+1e-9 and chernoff<=-8*ell
    log_pb=d*np.log(I0*B/np.sqrt(np.pi))-beta*ell
    log_amp_ratio=-alpha*ell-np.log(W+1)+log_pb-(np.log(4*A*A*ell)-ell)
    log_e_extra=-alpha*ell+logsumexp(lam*np.arange(W+1))-np.log(W+1)
    assert log_e_extra<=0
    print('log s',ell,'W',W,'log Chernoff tail bound',round(chernoff,6),'log success/target proxy',round(log_amp_ratio,6),'log rare exponential moment',round(log_e_extra,6))
# Finite block-band Cholesky: each column lies in a width-W charge interval.
max_fill=0.; max_rec=0.; checks=0
for W in [0,1,2,4,7]:
    for trial in range(30):
        charges=np.repeat(np.arange(9),rng.integers(1,4,size=9))
        n=len(charges); dif=charges[:,None]-charges[None,:]
        L=np.tril(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
        L[dif>W]=0; L[np.diag_indices(n)]=rng.uniform(.5,2.,n)
        rho=L@L.conj().T; rho/=np.trace(rho).real
        C=np.linalg.cholesky(rho)
        fill=np.linalg.norm(C[dif>W]); rec=np.linalg.norm(C@C.conj().T-rho)
        assert fill<1e-10 and rec<1e-12
        max_fill=max(max_fill,fill); max_rec=max(max_rec,rec); checks+=1
print('complex block-band Cholesky cases',checks,'max forbidden fill',max_fill,'max reconstruction error',max_rec)
print('completed UTC',datetime.now(timezone.utc).isoformat(),'Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
