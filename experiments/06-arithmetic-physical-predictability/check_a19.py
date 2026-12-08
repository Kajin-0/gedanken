"""A19 finite/exact diagnostics, not an infinite-volume proof."""
from fractions import Fraction as F
import datetime, hashlib, sys, math
import numpy as np
import scipy
from scipy.linalg import eigh
rng=np.random.default_rng(20261208)
counts=dict(clark_identity=0,haar_atom_formula=0,polynomial_limit=0,finite_capture=0,shift_intertwining=0,resolvent=0,ordered_limits=0)
# Exact Haar + atom model on circle, spectral U=conjugate coordinate.
# B_r of Laurent polynomial has sqrt(1-r^2) times a finite numerator / (1-a*z).
def exact_capture(p,r,coeff):
    a=1-p+r*p; f1=sum(coeff.values()); num={0:p*f1}
    for k,c in coeff.items():
        if k>=1:
            num[k-1]=num.get(k-1,0)+(1-p)*c
            num[k]=num.get(k,0)-(1-p)*c
    n=max(num); x=F(0); total=F(0)
    for j in range(n+1):
        x=a*x+num.get(j,0); total+=x*x
    total+=x*x*a*a/(1-a*a)
    return (1-r*r)*total
for p in map(F,['1/10','1/4','1/2','3/4','9/10']):
    for r in map(F,['0','1/2','9/10','99/100','999/1000']):
        q=exact_capture(p,r,{0:F(1)})
        assert q==(1+r)*p/(2-(1-r)*p);counts['haar_atom_formula']+=1
        # Haar+atom q_N = q_inf*(1-a^(2N)), fixed N weak limit vanishes.
        a=1-p+r*p
        for N in (1,3,12):
            qn=(1-r*r)*p*p*sum(a**(2*j) for j in range(N))
            assert qn==q*(1-a**(2*N)) and qn<=N*(1-r*r);counts['ordered_limits']+=1
    for _ in range(20):
        coeff={j:F(int(rng.integers(-3,4))) for j in range(-3,4)}
        target=p*sum(coeff.values())**2
        r=1-F(1,10**8)
        q=exact_capture(p,r,coeff)
        assert abs(q-target)<F(1,10000);counts['polynomial_limit']+=1
# Rational algebraic Herglotz decomposition and domination identity, b inside disk.
for _ in range(300):
    x,y=(F(int(v),1000) for v in rng.integers(-600,601,2));r=F(int(rng.integers(1,1000)),1000)
    b2=x*x+y*y;den=1-2*r*x+r*r*b2;raw=1-2*x+b2
    assert (1-r*r*b2)/den==(1-r*r)*b2/den+(1-b2)/den
    assert den==r*raw+(1-r)*(1-r*b2) and r*raw<=den
    counts['clark_identity']+=1
# Actual finite Jacobi dynamics: finite capture is a contraction; generating
# function equals rank-one resolvent expression; shift error controlled.
for n in range(2,9):
    for _ in range(20):
        H=np.diag(rng.uniform(-3,3,n));J=rng.uniform(.4,1.5,n-1);H+=np.diag(J,1)+np.diag(J,-1)
        E,V=eigh(H);U=(V*np.exp(-.2j*E))@V.T;P=np.eye(n)[0];r=rng.uniform(0,.99);kappa=1-r*r;K=U.copy();K[0,:]*=r
        v=rng.normal(size=n)+1j*rng.normal(size=n);v/=np.linalg.norm(v);N=40
        def capture(v,N):
            v=v.copy();out=[]
            for j in range(N):
                z=U@v;out.append(np.sqrt(kappa)*z[0]);z[0]*=r;v=z
            return np.array(out),v
        b,res=capture(v,N);assert abs(np.vdot(b,b).real+np.vdot(res,res).real-1)<1e-11;counts['finite_capture']+=1
        b1,_=capture(U@v,N);b2,_=capture(v,N+1);be,_=capture(P,N)
        assert np.linalg.norm(b1-b2[1:]-(1-r)*(U@v)[0]*be)<1e-11;counts['shift_intertwining']+=1
        z=rng.uniform(.05,.85)*np.exp(1j*rng.uniform(-np.pi,np.pi));I=np.eye(n)
        exact=np.sqrt(kappa)*(U@np.linalg.solve(I-z*K,v))[0]
        Fz=np.linalg.solve(I-z*U,P)[0]; num=(U@np.linalg.solve(I-z*U,v))[0]
        assert abs(exact-np.sqrt(kappa)*num/(r+(1-r)*Fz))<1e-11;counts['resolvent']+=1
print('Exact Haar+atom demonstration p=1/2:')
for r in map(F,['0','1/2','9/10','99/100','999/1000']):
    print('r',str(r),'capture',float(exact_capture(F(1,2),r,{0:F(1)})))
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat())
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
print('seed 20261208',counts,'total',sum(counts.values()),'PASS')
