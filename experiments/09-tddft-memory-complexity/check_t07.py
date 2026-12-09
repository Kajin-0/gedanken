import numpy as np
from scipy.optimize import brentq
from scipy.linalg import eigh
import platform

def canon_occ(e,p):
    w=np.exp(-e); L=len(e)
    def part(skip):
        z=np.zeros(p+1); z[0]=1
        for i in range(L):
            if i!=skip: z[1:]+=w[i]*z[:-1]
        return z
    Z=part(-1)[p]
    return np.array([w[i]*part(i)[p-1]/Z for i in range(L)])

def flat(L):
    m=L//2
    def layer(offset):
        R=np.zeros((m,m)); c=2**-.5
        for a in range(offset,m+offset,2):
            i,j=a%m,(a+1)%m;R[np.ix_([i,j],[i,j])]=[[c,-c],[c,c]]
        return R
    O=layer(0)@layer(1); H=np.zeros((L,L));H[::2,1::2]=O;H[1::2,::2]=O.T
    return H

print(platform.python_version(),np.__version__)
for L in (16,32,64,128):
    p=L//2; k=2*np.pi*np.arange(L)/L;e=-2*np.cos(k);f=canon_occ(e,p); assert abs(f.sum()-p)<1e-10
    H=flat(L); assert np.linalg.norm(H@H-np.eye(L),2)<1e-12
    assert np.min(np.abs(H[np.arange(L),(np.arange(L)+1)%L]))>=.499999999
    ef=np.r_[-np.ones(p),np.ones(p)];ff=canon_occ(ef,p);delta=ff[0]-ff[-1]; R=np.diag(np.sum(H**2,axis=1))-H**2
    G=2*np.eye(L)-np.roll(np.eye(L),1,axis=0)-np.roll(np.eye(L),-1,axis=0)
    assert np.linalg.eigvalsh(delta*R-delta*G/4).min()>-1e-12
    total=0; mx=0; minmass=np.inf; mincurv=np.inf; count=0; maxid=0
    for q in range(L//4,3*L//4+1):
        D=np.roll(e,-q)-e; w=D*(f-np.roll(f,-q))/L; lam=D**2; g=4*np.sin(np.pi*q/L)**2
        assert w.min()>-1e-13
        # exact degeneracies from trigonometric grid; round only for grouping
        _, inv=np.unique(np.round(lam,11),return_inverse=True); a=np.bincount(inv,weights=w)/g; l=np.bincount(inv,weights=lam)/np.bincount(inv); sel=a>1e-14; a=a[sel];l=l[sel]
        M=a.sum(); J=np.sum(a*(l-np.dot(a,l)/M)**2)/M**2; residues=[]; poles=[]
        for lo,hi in zip(l[:-1],l[1:]):
            mu=brentq(lambda x:np.sum(a/(x-l)),lo+1e-13,hi-1e-13,xtol=1e-13);res=1/np.sum(a/(mu-l)**2);residues.append(res);poles.append(mu)
        res=np.array(residues);mu=np.array(poles);maxid=max(maxid,abs(res.sum()-J)); assert abs(res.sum()-J)<1e-8
        total+=len(res);mx=max(mx,res.max(initial=0));minmass=min(minmass,J);mincurv=min(mincurv,np.sum(2*res/((mu+1)*(mu+2)*(mu+3))));count+=1
    print(f'L={L} channels={count} hidden_rank={total} L*max_residue={L*mx:.9g} min_J={minmass:.9g} min_curvature={mincurv:.9g} target_delta={delta:.9g} max_sum_error={maxid:.3g}')
