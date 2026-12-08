"""Deterministic B17 diagnostics; exact finite-sector matrices, not full Maxwell."""
import math, sys, itertools
import numpy as np
import scipy
from scipy.linalg import eigh_tridiagonal, expm
from scipy.integrate import quad
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
# Detuned Tavis-Cummings, rotating frame, collective coupling fixed.
g=1.; Delta=2.; Omega=math.hypot(Delta,2*g); T=2*math.pi/Omega
C=3*g**4*Delta*T/Omega**4
# Check phase coefficient by direct quadrature of the exact linear orbit.
def rate(t):
    u=np.cos(Omega*t/2)+1j*Delta/Omega*np.sin(Omega*t/2)
    v=-2j*g/Omega*np.sin(Omega*t/2)
    return -g*abs(v)**2*np.real(v.conjugate()*u)
assert abs(quad(rate,0,T)[0]-C)<1e-13
print(f'phase coefficient C={C:.12g}, return time={T:.12g}, critical M/sqrt(N)={math.sqrt(math.pi/C):.9g}')
def ret(N,M):
    assert M<=N
    k=np.arange(M+1,dtype=float)
    diag=Delta*k; off=g*np.sqrt((M-k[:-1])*(k[:-1]+1)*(1-k[:-1]/N))
    E,V=eigh_tridiagonal(diag,off)
    c=np.dot(V[0]**2,np.exp(-1j*T*E))
    lin=(-np.exp(-1j*Delta*T/2))**M
    z=c/lin
    phase=C*M*(M-1)/N
    # Compare optical channel using fixed-total-number cat and a free reference mode.
    # Q block: all nonzero material occupations leave a lower number of optical photons.
    block=np.array([[abs(z)**2-1,z-1],[z.conjugate()-1,0]],complex)/2
    D=(np.sum(abs(np.linalg.eigvalsh(block)))+(1-abs(z)**2)/2)/2
    return z,phase,D
for N in (256,1024,4096,16384,65536):
    M=round(math.sqrt(math.pi*N/C));z,phase,D=ret(N,M)
    err=abs(z-np.exp(-1j*phase))
    print(f'critical N={N} M={M} density={M/N:.9g} phase={phase:.9g} return_prob={abs(z)**2:.9g} D={D:.9g} asymptote_error={err:.9g}')
    if N==65536: assert D>.98 and err<.06
for N in (256,4096,65536):
    M=round(N**.25);z,phase,D=ret(N,M)
    bound=min(1,(M*T*g)**2/(2*N))
    assert D<=bound+1e-9
    print(f'subcritical N={N} M={M} D={D:.9g} bound={bound:.9g}')
# Critical-window phase interpolation, and a supercritical but sub-N^(2/3) case.
for N in (4096,65536):
    for scale in (1.,2.):
        M=round(scale*math.sqrt(N));z,phase,D=ret(N,M)
        target=abs(math.sin(phase/2))
        assert abs(D-target)<.025
        print(f'phase-window N={N} M={M} D={D:.9g} ideal_Kerr_D={target:.9g}')
    M=round(N**.6);z,phase,D=ret(N,M)
    err=abs(z-np.exp(-1j*phase))
    assert err<.15
    print(f'Kerr-window N={N} M={M} phase={phase:.9g} asymptote_error={err:.9g}')
# Fixed mean count mu=1: rare high-number coherences vs number-invariant mixtures.
# For the coherent input use vacuum + M photons in interacting mode, no bypass.
# Material return amplitude determines the off-diagonal optical coherence.
for N in (1024,4096,65536):
    M=round(math.sqrt(math.pi*N/C)); z,phase,Dcat=ret(N,M); prob=1/M
    # A two-outcome interference observable gives a rigorous lower bound on D.
    Dcoh_lower=math.sqrt(prob*(1-prob))*abs(z-1)
    Dnumber=prob*Dcat
    assert Dcoh_lower*N**.25>.85 and Dnumber*math.sqrt(N)>.24
    print(f'mean budget=1 N={N}: coherent_D_lower*N^1/4={Dcoh_lower*N**.25:.9g} number_D*sqrt(N)={Dnumber*math.sqrt(N):.9g}')
# General inhomogeneous, common two-mode field; compressed hard-core matrix.
# Include arbitrary reference by tensoring initial pure input, and test field-only bound.
rng=np.random.default_rng(1701)
for M in (1,2,3):
    n=3; nf=2
    basis=[v for v in itertools.product(range(M+1),repeat=n+nf) if sum(v)<=M]
    idx={v:i for i,v in enumerate(basis)}; P=np.array([i for i,v in enumerate(basis) if max(v[:n])<=1]); Q=np.setdiff1d(np.arange(len(basis)),P)
    G=.15*(rng.normal(size=(n,nf))+1j*rng.normal(size=(n,nf)))
    omega=np.array([1.2,1.4,1.6,1.3,1.5]); H=np.diag([np.dot(v,omega) for v in basis]).astype(complex)
    for k,v in enumerate(basis):
        for j,l in itertools.product(range(n),range(nf)):
            if v[n+l]:
                w=list(v); w[j]+=1;w[n+l]-=1; p=idx[tuple(w)]
                z=G[j,l]*np.sqrt((v[j]+1)*v[n+l]);H[p,k]+=z;H[k,p]+=z.conjugate()
    beta=np.max(np.linalg.norm(G,axis=1))*M/np.sqrt(2)
    actual=np.linalg.norm(H[np.ix_(Q,P)],2) if len(Q) else 0
    assert actual<=beta+1e-12
    vec=rng.normal(size=(len(P),2))+1j*rng.normal(size=(len(P),2));vec/=np.linalg.norm(vec)
    inp=np.zeros((len(basis),2),complex);inp[P]=vec
    t=.7; lin=expm(-1j*H*t)@inp; sp=np.zeros_like(inp);sp[P]=expm(-1j*H[np.ix_(P,P)]*t)@vec
    # Reduced field and reference by tracing the occupation tuple of the material.
    fbs=sorted(set(v[n:] for v in basis));mbs=sorted(set(v[:n] for v in basis));fi={v:i for i,v in enumerate(fbs)};mi={v:i for i,v in enumerate(mbs)}
    def red(v):
        A=np.zeros((len(fbs)*2,len(mbs)),complex)
        for i,b in enumerate(basis): A[2*fi[b[n:]]:2*fi[b[n:]]+2,mi[b[:n]]]=v[i]
        return A@A.conj().T
    D=np.linalg.norm(red(lin)-red(sp),ord='nuc')/2
    assert D<=beta**2*t*t+1e-11
    print(f'inhomogeneous M={M} leakage_norm={actual:.9g} beta={beta:.9g} field_D={D:.9g} bound={beta**2*t*t:.9g}')
# Double commutator with noncommuting nearest-neighbor matter and a common field.
# Exact spectral f sum and imaginary-frequency response (finite oscillator truncation).
X=np.array([[0,1],[1,0]],complex); Z=np.diag([1.,-1.]); I=np.eye(2);n=4;nc=5
A=np.diag(np.sqrt(np.arange(1,nc)),1); Qf=A+A.T
for a in (.5,.25,.125):
    d=a**3; J=1/a
    def op(terms,field=None):
        out=np.array([[1]],complex)
        for j in range(n): out=np.kron(out,terms.get(j,I))
        return np.kron(out,np.eye(nc) if field is None else field)
    P=sum(d*op({j:X}) for j in range(n));Hm=sum(J*.3*op({j:Z}) for j in range(n))+sum(J*.2*op({j:Z,j+1:Z}) for j in range(n-1))
    Hf=op({},np.diag(np.arange(nc)*2.));Hint=sum(d*op({j:X},Qf) for j in range(n));H=Hm+Hf+Hint+.5*P@P
    comm=lambda A,B:A@B-B@A
    F=comm(P,comm(H,P)); Fm=comm(P,comm(Hm,P)); assert np.max(abs(F-Fm))<1e-12
    E,V=np.linalg.eigh(H);w=E-E[0];weights=abs(V.conj().T@P@V[:,0])**2
    spectral=2*np.dot(w,weights);dc=np.vdot(V[:,0],F@V[:,0]).real
    bound=4*d*d*J*(.3*n+.2*4*(n-1));xi=.7; chi=2*np.dot(w/(w*w+xi*xi),weights)
    assert abs(dc-spectral)<1e-10 and 0<=spectral<=bound+1e-11 and chi<=spectral/xi**2+1e-11
    print(f'sum rule a={a:g} spectral={spectral:.9g} commutator={dc:.9g} bound={bound:.9g} chi_i={chi:.9g}')
print('PASS 5 critical, 3 subcritical, 6 Kerr-window, 3 mean-budget, 3 inhomogeneous and 3 sum-rule diagnostics')
