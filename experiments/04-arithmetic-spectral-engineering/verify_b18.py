"""B18: exact finite-sector spin return and subsequent pure loss; no intra-interaction loss."""
import math, sys
import numpy as np
import scipy
from scipy.linalg import eigh_tridiagonal
from scipy.stats import binom
from scipy.integrate import quad
from scipy.special import factorial

print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
# Unbiased estimator of n(n-1) from lost count L, exact binomial variance.
for n in (2,7,31,128):
    for tau in (.2,.8,.99):
        r=1-tau; l=np.arange(n+1); p=binom.pmf(l,n,r)
        f=n*(n-1); est=l*(l-1)/r**2
        v=4*n*(n-1)*(n-2)*tau/r+2*n*(n-1)*(1/r**2-1)
        assert abs(np.dot(p,est)-f)<1e-9*max(1,f)
        assert abs(np.dot(p,(est-f)**2)-v)<1e-9*max(1,v)
print('PASS 12 loss-count estimator moment checks')

def lost(n,tau,m):
    p=np.zeros(m+1); p[:n+1]=binom.pmf(np.arange(n+1),n,1-tau); return p

def affinity(m,n,tau):
    return np.dot(np.sqrt(lost(m,tau,m)),np.sqrt(lost(n,tau,m)))
for tau in (.35,.8):
    for h in (1.,2.):
        m=65536; n=m-round(h*math.sqrt(m)); B=affinity(m,n,tau); lim=math.exp(-(1-tau)*h*h/(8*tau))
        assert abs(B-lim)<.003
        print(f'affinity tau={tau:g} h={h:g}: B={B:.9g}, CLT={lim:.9g}')
print('PASS 4 binomial affinity asymptotic checks')

g=1.; delta=2.; Om=math.hypot(delta,2*g); T=2*math.pi/Om
C=3*g**4*delta*T/Om**4; lam=-np.exp(-1j*delta*T/2)
# Leading displaced-material amplitude in fluctuation limit (m ~ s N^(2/3)).
def lin_coeff(t):
    ph=np.exp(-1j*delta*t/2); x=Om*t/2
    u=ph*(np.cos(x)+1j*delta/Om*np.sin(x)); v=-1j*ph*2*g/Om*np.sin(x)
    z=ph*(np.cos(x)-1j*delta/Om*np.sin(x)); w=v
    return -g/2*(2*v.conjugate()*z.conjugate()*v*u+(w.conjugate()*v.conjugate()+u.conjugate()*z.conjugate())*v*v)
def displacement(s):
    x=quad(lambda t:lin_coeff(t).real,0,T,epsabs=1e-12)[0]
    y=quad(lambda t:lin_coeff(t).imag,0,T,epsabs=1e-12)[0]
    return -1j*s**1.5*(x+1j*y)

def ret(N,m):
    k=np.arange(m+1,dtype=float)
    E,V=eigh_tridiagonal(delta*k,g*np.sqrt((m-k[:-1])*(k[:-1]+1)*(1-k[:-1]/N)))
    # Divide the common linear phase; optical-only correction adds lam^k which cancels between branches.
    return V@(V[0]*np.exp(-1j*T*E))/lam**m

def compare(N,m,n,tau):
    a,b=ret(N,m),ret(N,n); k=np.arange(m+1)
    p,q=lost(m,tau,m),lost(n,tau,m); p1=np.zeros_like(p);q1=np.zeros_like(q); x=np.zeros(m+1,complex)
    # Aggregate by TOTAL missing photons L = material occupation + beam-splitter loss.
    # Orthogonal blocks because the bypass retains its exact occupation.
    for j in range(m+1):
        if abs(a[j])<1e-12 and (j>n or abs(b[j])<1e-12): continue
        pa=lost(m-j,tau,m-j); p1[j:]+=abs(a[j])**2*pa
        if j<=n:
            pb=lost(n-j,tau,m-j); q1[j:]+=abs(b[j])**2*pb
            x[j:]+=a[j]*b[j].conjugate()*np.sqrt(pa*pb)
    assert abs(p1.sum()-1)<1e-8 and abs(q1.sum()-1)<1e-8
    off0=np.sqrt(p*q); phi=C*(m*(m-1)-n*(n-1))/N; offK=np.exp(-1j*phi)*off0
    def blockdist(off):
        aa=(p1-p)/2; bb=(q1-q)/2; cc=(x-off)/2
        return .5*np.maximum(abs(aa+bb),np.sqrt((aa-bb)**2+4*abs(cc)**2)).sum()
    D=blockdist(off0); err=blockdist(offK); Dk=abs(math.sin(phi/2))*off0.sum()
    overlap=np.vdot(b*np.exp(1j*C*n*(n-1)/N),a[:n+1]*np.exp(1j*C*m*(m-1)/N))
    s=m/N**(2/3); alpha=displacement(s); pois=np.exp(-abs(alpha)**2)*abs(alpha)**(2*np.arange(12))/factorial(np.arange(12))
    poperr=np.sum(abs(abs(a[:12])**2-pois))
    assert abs(D-Dk)<=err+1e-9
    return D,Dk,err,overlap,poperr,abs(a[0])**2,abs(alpha)**2

# m chosen O(N^(2/3)), d O(sqrt m), total input m includes bypass.
s=1.; h=2.; tau=.8
lim=math.exp(-(1-tau)*h*h/(8*tau))*abs(math.sin(C*h*s**1.5))
errs=[]
for N in (512,4096,32768,131072):
    m=round(s*N**(2/3)); n=m-round(h*math.sqrt(m))
    D,Dk,err,overlap,poperr,p0,alpha2=compare(N,m,n,tau); errs.append(err)
    print(f'critical N={N} m={m} n={n} D={D:.9g} ideal_Kerr={Dk:.9g} spin_Kerr_error={err:.9g} aligned_overlap={overlap.real:.9g}{overlap.imag:+.9g}j material_p0={p0:.9g} limit_mean_b={alpha2:.9g} population_L1={poperr:.9g} asymptotic_D={lim:.9g}')
assert errs[-1]<errs[0] and errs[-1]<.04 and abs(D-lim)<.04 and abs(overlap-1)<.04 and poperr<.025
print('PASS 4 critical exact spin/attenuator checks (including material displacement limit)')

# Nonasymptotic overlap lower bound and joint loss-resource crossover.
for m in (16,100,2000):
    for tau in (.35,.8,.999):
        r=1-tau; d=max(1,min(m//2,round(math.sqrt(tau*m/r)))); n=m-d
        B=affinity(m,n,tau); lower=math.exp(-r*d*(d+1)/(4*tau*(n+1)))
        assert B>=lower-1e-12,(m,tau,B,lower)
print('PASS 9 nonasymptotic binomial affinity lower bounds')
for r_exp in (0.,.25,.5,.75):
    N=2**20; r=.2*N**(-r_exp); tau=1-r
    scale=max(math.sqrt(N),(r*N*N)**(1/3)); m=round(scale)
    d=max(1,round(.4*min(m,math.sqrt(m/r)))); n=m-d
    phi=C*(m*(m-1)-n*(n-1))/N
    D=affinity(m,n,tau)*abs(math.sin(phi/2))
    # D is a particular hard-number code, not a numerically optimized diamond norm.
    assert D>.025
    print(f'joint loss r={r:.9g} r*sqrtN={r*math.sqrt(N):.9g} m={m} d={d} ideal_code_D={D:.9g}')
print('PASS 4 joint loss-resource crossover code checks')
