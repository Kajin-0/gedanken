"""Concurrent Kerr/loss: exact trajectory formula vs independent ODE and scaling."""
import math
import numpy as np
from scipy.special import gammaln
from scipy.linalg import expm


def code(m,n,theta,r):
    d=m-n
    lam=-math.log1p(-r)
    if r==0:
        return abs(math.sin(theta*d*(m+n-1)/2))
    l=np.arange(n+1,dtype=float)
    def logp(k):
        return gammaln(k+1)-gammaln(l+1)-gammaln(k-l+1)+l*math.log(r)+(k-l)*math.log1p(-r)
    w=np.exp((logp(m)+logp(n))/2)
    c=2j*theta*d
    # Conditional E exp(c*(1-U)) given loss at U<=1.
    Z=np.exp(c)*lam*(-np.expm1(-(lam+c)))/(r*(lam+c))
    z=np.exp(-1j*theta*d*(m+n-1)+l*np.log(Z))
    return .5*np.dot(w,np.abs(z-1))


def ode(m,n,theta,r):
    lam=-math.log1p(-r)
    l=np.arange(n+1); a=m-l; b=n-l
    G=np.diag(-1j*theta*(a*(a-1)-b*(b-1))-lam*(a+b)/2)
    G+=np.diag(lam*np.sqrt(a[:-1]*b[:-1]),-1)
    G0=np.diag(-lam*(a+b)/2)+np.diag(lam*np.sqrt(a[:-1]*b[:-1]),-1)
    return .5*np.sum(np.abs(expm(G)[:,0]-expm(G0)[:,0]))


if __name__=='__main__':
    err=0.; count=0
    for m,n in [(1,0),(2,0),(4,1),(8,5),(18,12)]:
        for theta in [-.35,.001,.4]:
            for r in [0.,.0001,.2,.7]:
                a,b=code(m,n,theta,r),ode(m,n,theta,r)
                err=max(err,abs(a-b)); assert abs(a-b)<2e-12; count+=1
    print(f'{count} independent Lindblad matrix comparisons; max abs error {err:.3e}')
    C=.4; r=.2; tau=1-r; A1=r/(-math.log(tau)); s=1.4; h=1.1
    target=math.exp(-r*h*h/(8*tau))*abs(math.sin(C*A1*h*s**1.5))
    print(f'fixed-loss critical limit {target:.10f}')
    for N in [1024,8192,65536,524288,4194304]:
        m=round(s*N**(2/3)); n=m-round(h*math.sqrt(m)); D=code(m,n,C/N,r)
        print(f'N={N:8d} m={m:6d} n={n:6d} D={D:.10f} error={abs(D-target):.3e}')
    assert abs(D-target)<.004
    print('PASS critical limit')
