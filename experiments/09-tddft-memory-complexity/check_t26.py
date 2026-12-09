import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh
from itertools import combinations
from fractions import Fraction as F
from math import prod, pi
import scipy, platform
print('versions',platform.python_version(),np.__version__,scipy.__version__)
# Ground state in translation-invariant sector, avoiding numerical mixing of the split Neel doublet.
count=0; max_identity=0
for L in (6,10,14):
    states=[sum(1<<i for i in co) for co in combinations(range(L),L//2)]
    n=len(states); idx={a:j for j,a in enumerate(states)}
    occ=np.array([[(a>>i)&1 for i in range(L)] for a in states],dtype=float)
    row=[];col=[]
    for j,a in enumerate(states):
        for i in range(L):
            k=(i+1)%L
            if ((a>>i)&1)!=((a>>k)&1):row.append(idx[a^(1<<i)^(1<<k)]);col.append(j)
    K=coo_matrix((-np.ones(len(row)),(row,col)),shape=(n,n)).tocsr()
    U=diags(np.sum(occ*np.roll(occ,1,axis=1),axis=1),format='csr')
    orbits=[]; done=set()
    for a in states:
        if a in done:continue
        orb=[]; b=a
        while b not in done:
            done.add(b);orb.append(idx[b]);b=((b<<1)&((1<<L)-1))|(b>>(L-1))
        orbits.append(orb)
    rr=[];cc=[];vv=[]
    for j,orb in enumerate(orbits):
        rr+=orb;cc += [j]*len(orb);vv += [len(orb)**-.5]*len(orb)
    P=coo_matrix((vv,(rr,cc)),shape=(n,len(orbits))).tocsr()
    for V in (8.,16.,32.,64.,128.,256.):
        H=K+V*U; h=P.T@H@P
        if h.shape[0]<5:
            E,W=np.linalg.eigh(h.toarray());E0=E[0];g=P@W[:,0]
        else:
            E,W=eigsh(h,k=1,which='SA',tol=1e-13,v0=np.ones(h.shape[0]));E0=E[0];g=P@W[:,0]
        c=-g@(K@g)/L; u=g@(U@g)/L
        errors=[]; vars=[]
        for qidx in range(1,L):
            q=2*pi*qidx/L; v=np.exp(1j*q*np.arange(L))/np.sqrt(L*4*np.sin(q/2)**2)
            Dg=(occ@v)*g
            # current commutator and its scaled energy moments
            Cg=1j*(H@Dg-E0*Dg); Z=H/V; E=E0/V
            W=(Z@Cg-E*Cg); M1=2*np.vdot(Cg,W).real
            WW=Z@W-E*W; WWW=Z@WW-E*WW; M2=2*np.vdot(Cg,WWW).real
            m1=M1/(c*V);m2=M2/(c*V); var=m2-2*m1+1
            assert var>=-1e-10
            errors.append(max(abs(m1-1),abs(m2-1)));vars.append(var);count+=1
        print(f'L={L:2} V={V:5.0f} cV={c*V:.10f} max_moment_error={max(errors):.8g} max_variance={max(vars):.8g} defect={u:.6g}')
print('channel cases',count)
# Verify continuum hidden mass formula directly with finite Fourier spectra, no interacting numerics.
freechecks=0; maxerr=0
for L in (130,258,514,1026):
    k=2*pi*np.arange(L)/L; e=-2*np.cos(k); f=(e<0).astype(float)
    err=[]
    for j in range(1,L//2+1):
        q=2*pi*j/L; s=np.sin(q/2); de=np.roll(e,-j)-e; w=de*(f-np.roll(f,-j))/L/(4*s*s); l=de**2; mass=w.sum(); assert abs(mass-2/(L*np.sin(pi/L)))<1e-11
        mean=w@l/mass;var=w@((l-mean)**2)/mass
        err.append(abs(var-1024*s**8/45));freechecks+=1
    print('free L',L,'max variance error',max(err));maxerr=max(maxerr,max(err))
print('free cases',freechecks)
# Geometric filters with ratios r, exact coefficient l1 norm tends to 2.
for r in (2,4,10,100,1000):
    y=[F(r**j) for j in range(5)];k=[prod(y)/prod(y[j]-y[i] for j in range(5) if j!=i) for i in range(5)];A=sum(abs(z) for z in k)
    assert all(sum(z*b**j for z,b in zip(k,y))==0 for j in range(4));assert sum(z/b for z,b in zip(k,y))==1
    print('ratio',r,'A',float(A))
print('Lambda',1024*pi**4/45,'lower',512*pi**4/45)
