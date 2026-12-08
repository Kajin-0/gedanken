import numpy as np
from scipy.stats import binom
from scipy.linalg import eigvalsh
from math import sin

def affinity(m,n,tau):
    l=np.arange(min(m,n)+1)
    return np.sqrt(binom.pmf(l,m,1-tau)*binom.pmf(l,n,1-tau)).sum()

def check(m,n,d,tau,theta,beta):
    a=(m,n); b=(m-d,n+d)
    phase=theta*d*2*(m-n-d)
    fa=theta*(m*(m-1)+n*(n-1))+beta*(m+n)
    fb=theta*((m-d)*(m-d-1)+(n+d)*(n+d-1))+beta*((m-d)+(n+d))
    la=beta*(m+n); lb=beta*((m-d)+(n+d))
    # Independent loss counts, orthogonal retained one-photon branch tags.
    s=0.
    for l in range(m+1):
        for k in range(n+d+1):
            pa=binom.pmf(l,m,1-tau)*binom.pmf(k,n,1-tau)
            pb=binom.pmf(l,m-d,1-tau)*binom.pmf(k,n+d,1-tau)
            delta=np.sqrt(pa*pb)/2*(np.exp(-1j*(fa-fb))-np.exp(-1j*(la-lb)))
            s+=np.abs(eigvalsh([[0,delta],[delta.conjugate(),0]])).sum()/2
    pred=affinity(m,m-d,tau)*affinity(n,n+d,tau)*abs(sin(phase/2))
    assert abs(s-pred)<1e-12
    return s
for tau in [0.4,0.8,1.0]:
    for beta in [0.,1.234,5.1]:
        print('exact block',tau,beta,check(12,5,3,tau,.047,beta))
for N in [2**12,2**15,2**18,2**21]:
    m=round(2*N**(2/3)); n=round(N**(2/3)); d=round(.75*N**(1/3)); theta=.4/N
    D=affinity(m,m-d,.8)*affinity(n,n+d,.8)*abs(sin(theta*d*(m-n-d)))
    limit=np.exp(-.2*.75**2/(8*.8)*(1/2+1))*abs(sin(.4*.75))
    print('critical',N,m+n+1,d,D,limit)
    if N==2**21: assert abs(D-limit)<.005
print('PASS: 9 block checks, 4 critical diagnostics')
