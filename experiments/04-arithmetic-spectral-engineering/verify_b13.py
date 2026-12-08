"""B13: flat-band Hamiltonian quadrature and broadband convergence diagnostics.
Finite-dimensional discretization, not a proof of continuum or spatial causality.
"""
import numpy as np
from scipy.linalg import eigh, svdvals
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from scipy.special import sici
import scipy, sys, math


def band(B):
    n=max(24, math.ceil(B/3)+12)
    v,w=leggauss(n)
    return v*B/2,w*B/2


def transfer(Bs,Br,ks,kr,loss=None):
    bands=[band(Bs),band(Br)]
    rates=[ks,kr]
    if loss is not None:
        B,k=loss; bands.append(band(B));rates.append(k)
    ws=np.concatenate([p[0] for p in bands]); gs=np.concatenate([np.sqrt(k*p[1]/(2*np.pi)) for p,k in zip(bands,rates)])
    H=np.diag(np.r_[0.,ws]);H[0,1:]=gs;H[1:,0]=gs
    ev,U=eigh(H); ns=len(bands[0][0]);nr=len(bands[1][0]);rr=slice(1+ns,1+ns+nr);ss=slice(1,1+ns)
    # Receiver interaction picture, removing only final free propagation.
    T=np.exp(1j*bands[1][0])[:,None]*((U[rr]*np.exp(-1j*ev))@U[ss].T)
    t=np.linspace(0,1,501); c=np.exp(-1j*t[:,None]*ev)@(U[0]**2)
    return T,c,t,bands


def phi(z):
    o=np.ones_like(z,dtype=complex); good=np.abs(z)>1e-12;o[good]=np.expm1(z[good])/z[good];return o


def projected_markov(bands,ks,kr,G):
    ws,ds=bands[0];wr,dr=bands[1];a=G/2
    k=(phi(1j*(wr[:,None]-ws[None,:]))-phi(-a+1j*wr[:,None]))/(a-1j*ws[None,:])
    return -np.sqrt(ks*kr)/(2*np.pi)*np.sqrt(dr[:,None]*ds[None,:])*k


print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
ks,kr=.003,.007
rat=[]
for Bs,Br in [(0.01,0.01),(.1,.1),(1.,1.),(10.,10.),(100.,100.),(.01,100.),(.1,100.),(1.,100.),(100.,.01),(100.,1.)]:
    T,c,t,bands=transfer(Bs,Br,ks,kr)
    p=svdvals(T)[0]**2; hs=np.linalg.norm(T,'fro')**2
    scale=ks*kr*min(1,Bs/(2*np.pi))*min(1,Br/(2*np.pi))
    assert p<=hs<=scale/2*(1+1e-8)
    assert p>=scale/500
    assert np.max(abs(c-1))<=2*(ks+kr)
    rat.append(p/scale)
    print(f'weak Bs={Bs:g} Br={Br:g} p/scale={p/scale:.9g} HS2/scale={hs/scale:.9g}')
print(f'PASS 10 weak crossover cases; min p/scale={min(rat):.9g}')

# Fixed bandwidths, varying observation duration, represented by dimensionless
# rates and widths at L=1 after rescaling. Mixed regime requires Bwide*L>>1.
for mode in ('both-narrow','source-narrow','receiver-narrow','both-wide'):
    Ls=np.array([.125,.25,.5,1.]); ps=[]
    for L in Ls:
        Bs0=0.02 if mode in ('both-narrow','source-narrow') else 2400.
        Br0=0.02 if mode in ('both-narrow','receiver-narrow') else 2400.
        # Weak rates make the leading weak-coupling coefficients directly visible.
        T,_,_,_=transfer(Bs0*L,Br0*L,ks*L,kr*L)
        ps.append(svdvals(T)[0]**2)
    slope=np.polyfit(np.log(Ls),np.log(ps),1)[0];target={'both-narrow':4,'source-narrow':3,'receiver-narrow':3,'both-wide':2}[mode]
    assert abs(slope-target)<.035
    L=Ls[-1]
    coeff={'both-narrow':ks*kr*.02**2/(16*np.pi**2),'source-narrow':ks*kr*.02/(6*np.pi),'receiver-narrow':ks*kr*.02/(6*np.pi),'both-wide':ks*kr*4/np.pi**2}[mode]
    ratio=ps[-1]/coeff
    assert abs(ratio-1)<.035
    print(f'{mode}: exponent={slope:.9g} expected={target} coefficient_ratio_at_L1={ratio:.9g}')
print('PASS 16 latency cases with three distinct exponents')

# Markov comparison at non-infinitesimal decay over the retained window.
ks,kr,gamma=.3,.5,.2;G=ks+kr+gamma;a=G/2
full_hs2=ks*kr*(1/G-(1-np.exp(-G))/G**2)
th=brentq(lambda th:th*np.cos(th)+a*np.sin(th),np.pi/2,np.pi)
markov_p=ks*kr/(a*a+th*th)
errors=[]
for B in (10.,40.,160.,640.):
    T,c,t,bands=transfer(B,B,ks,kr,(B,gamma));TM=projected_markov(bands,ks,kr,G)
    mem=np.max(abs(c-np.exp(-a*t))); proj=np.linalg.norm(T-TM,'fro')
    # Orthogonal spectral projection of zero-extended Markov kernel.
    omitted=max(0,full_hs2-np.linalg.norm(TM,'fro')**2)
    total=np.sqrt(proj**2+omitted)
    p=svdvals(T)[0]**2
    # Primitive-tail error bound from exact continuum Si kernel.
    assert mem<=8*G/B*np.log1p(B)+1e-9
    assert proj<=np.sqrt(ks*kr/2)*mem+1e-9
    assert abs(np.sqrt(p)-np.sqrt(markov_p))<=total+1e-9
    errors.append(total)
    print(f'B={B:g} survival_sup_error={mem:.9g} projected_HS_error={proj:.9g} full_HS_error={total:.9g} gain_ratio={p/markov_p:.9g}')
assert errors[-1]<errors[0]/5
print('PASS 4 finite-band to Markov comparisons')
