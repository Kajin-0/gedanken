import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.linalg import eigh, null_space
from itertools import combinations
from math import pi
import platform, scipy
print('versions',platform.python_version(),np.__version__,scipy.__version__)
# Exact finite-ring momentum blocks; no response-weight threshold on target.
# Continuum analytic taper is diagnostic, not the finite rational grid.
counts=0;max_mass_err=0.
for L in (6,10,14):
    states=[sum(1<<i for i in co) for co in combinations(range(L),L//2)];n=len(states);idx={a:j for j,a in enumerate(states)}
    occ=np.array([[(a>>i)&1 for i in range(L)] for a in states],dtype=float)
    row=[];col=[]
    for j,a in enumerate(states):
        for i in range(L):
            k=(i+1)%L
            if ((a>>i)&1)!=((a>>k)&1):row.append(idx[a^(1<<i)^(1<<k)]);col.append(j)
    K=coo_matrix((-np.ones(len(row)),(row,col)),shape=(n,n)).tocsr();U=diags(np.sum(occ*np.roll(occ,1,axis=1),axis=1),format='csr')
    orbits=[];done=set()
    for a in states:
        if a in done:continue
        orb=[];b=a
        while b not in done:
            done.add(b);orb.append(idx[b]);b=((b<<1)&((1<<L)-1))|(b>>(L-1))
        orbits.append(orb)
    def basis(j):
        rr=[];cc=[];vv=[];a=0
        for orb in orbits:
            m=len(orb)
            if (j*m)%L:continue
            rr+=orb;cc += [a]*m;vv += list(np.exp(2j*pi*j*np.arange(m)/L)/np.sqrt(m));a+=1
        return coo_matrix((vv,(rr,cc)),shape=(n,a)).tocsr()
    P0=basis(0);ps={j:basis(j) for j in range(1,L//2)}
    es=-2*np.cos(2*pi*np.arange(L)/L);fs=(es<0).astype(float)
    for V in (16.,32.,64.,128.):
        H=K+V*U;E,W=eigh((P0.conj().T@H@P0).toarray(),subset_by_index=[0,0]);E0=E[0];g=P0@W[:,0];c=float((-np.vdot(g,K@g)/L).real);t=c/(2/(L*np.sin(pi/L)))
        max_err=0;max_no=0;max_A=0;min_gap=np.inf;max_compact=0
        for j,P in ps.items():
            q=2*pi*j/L;G=4*np.sin(q/2)**2;v=np.exp(1j*q*np.arange(L))/np.sqrt(L*G)
            Dg=(occ@v)*g;Pg=P.conj().T@Dg
            if np.linalg.norm(Pg)<.1*np.linalg.norm(Dg):Pg=P.T@Dg;P=P.conj()
            assert np.linalg.norm(Dg-P@Pg)<1e-10
            E,Z=eigh((P.conj().T@H@P).toarray());O=E-E0;lam=O**2;m=2*O*abs(Z.conj().T@Pg)**2
            assert min(O)>V/4
            min_gap=min(min_gap,min(O)/V);mass_err=abs(sum(m)-c);max_mass_err=max(max_mass_err,mass_err);assert mass_err<1e-10
            de=np.roll(es,-j)-es;ww=de*(fs-np.roll(fs,-j))/(L*G)*t;ll=(t*de)**2;mask=ww>0;ww=ww[mask];ll=ll[mask];assert abs(sum(ww)-c)<1e-12
            vis=np.sqrt(ww/c);Q=null_space(vis.reshape(1,-1));B=Q.T@(ll*vis);C=Q.T@(ll[:,None]*Q);mu,Uc=eigh(C);res=abs(Uc.T@B)**2/c;J=sum(res);A=V**4*c*J;max_A=max(max_A,A)
            B0=2*max(max(lam),V**2);center=11*B0;rad=10*B0
            def taper(x):
                w=center-x;root=np.sqrt(w-rad+0j)*np.sqrt(w+rad+0j)
                return (center+np.sqrt(center**2-rad**2))/(w+root)
            z=np.r_[np.linspace(0,8,801)+1j,np.linspace(0,3*V,1001)+1j,np.sqrt(lam)+1j,np.sqrt(B0*np.linspace(1,21,501))+1j,1/np.sqrt(3)+1j]
            x=z*z;chi=(m/(x[:,None]-lam)).sum(axis=1);Ts=(res/(x[:,None]-mu)).sum(axis=1);eta=3*c*J/(8*V**2)
            f=taper(x);assert max(abs(f))<=(11+np.sqrt(21))/10+1e-10
            perturb=eta*f-chi*Ts;rel=abs(perturb/(1+perturb));r0=abs(chi*Ts/(1-chi*Ts));max_err=max(max_err,V**6*max(rel));max_no=max(max_no,V**6*max(r0))
            compact=abs(z)<=8;max_compact=max(max_compact,np.max(abs(V**6*perturb[compact]-A*(1/x[compact]+3/8))))
            counts+=len(z)
        print('L',L,'V',int(V),'cV',round(c*V,8),'min gap/V',round(min_gap,6),'max A',round(max_A,6),'max scaled rel',round(max_err,6),'untapered',round(max_no,6),'compact discrepancy',round(max_compact,6),flush=True)
print('sample evaluations',counts,'max fsum abs discrepancy',max_mass_err,'kappa*',128*np.sqrt(3)*pi**4/15)
