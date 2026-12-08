"""Finite-band Hamiltonian transfer diagnostics; quadrature discretization, not spatial Maxwell."""
import math
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import expm, svdvals
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply

# Fixed finite band, flat form factors, one two-level emitter.
# Use units with dimensionless reference time=1. Coupling Lambda=sum |v_j|^2.
for n in (12,48):
    nodes,weights=leggauss(n); B=8.; w=nodes*B/2; weights=weights*B/2
    ks,kr=.7,1.3; vs=np.sqrt(ks*weights/(2*np.pi)); vr=np.sqrt(kr*weights/(2*np.pi))
    Ls,Lr=vs@vs,vr@vr
    H=np.diag(np.r_[0,w,w]); H[0,1:n+1]=vs;H[1:n+1,0]=vs;H[0,n+1:]=vr;H[n+1:,0]=vr
    coeff=Ls*Lr/4; times=np.array([.04,.02,.01,.005]); counts=[]
    for t in times:
        T=expm(-1j*t*H)[n+1:,1:n+1]; p=svdvals(T)[0]**2; counts.append(p)
        assert p<=coeff*t**4*(1+1e-9)
        lead=-.5*t*t*np.outer(vr,vs)
        assert np.linalg.norm(T-lead,'fro')<=.05*np.linalg.norm(lead,'fro')
    slope=np.polyfit(np.log(times),np.log(counts),1)[0]; ratio=counts[-1]/(coeff*times[-1]**4)
    assert abs(slope-4)<.02 and abs(ratio-1)<.001
    print(f'finite band quadrature n={n}, coefficient={coeff:.9g}, exponent={slope:.9g}, smallest-time ratio={ratio:.9g}')
# Many photons with true material saturation, discrete source and receiver reservoirs.
# A single mode per port is enough for equality of leading coefficient; include detunings.
M=3; gs=.8;gr=1.1; Ls=gs**2;Lr=gr**2
states=[(q,s,M-q-s) for q in (0,1) for s in range(M-q+1)]
idx={v:i for i,v in enumerate(states)};rows=[];cols=[];vals=[]
for i,(q,s,r) in enumerate(states):
    rows.append(i);cols.append(i);vals.append(.2*q-.4*s+.7*r)
    if q==0:
        for k,g in [(s,gs),(r,gr)]:
            if k:
                v=(1,s-1,r) if g==gs else (1,s,r-1); j=idx[v]; val=g*math.sqrt(k)
                rows.extend([i,j]);cols.extend([j,i]);vals.extend([val,val])
H=coo_matrix((vals,(rows,cols)),shape=(len(states),)*2).tocsr(); v=np.zeros(len(states));v[idx[0,M,0]]=1
counts=[];times=np.array([.08,.04,.02,.01]); coeff=M*Ls*Lr/4
for t in times:
    out=expm_multiply(-1j*t*H,v); n=sum(r*abs(out[i])**2 for i,(_,_,r) in enumerate(states));counts.append(n)
    assert n<=coeff*t**4*(1+1e-10)
slope=np.polyfit(np.log(times),np.log(counts),1)[0];ratio=counts[-1]/(coeff*times[-1]**4)
assert abs(slope-4)<.03 and abs(ratio-1)<.001
print(f'hard cap M={M}, material K=1, discrete reservoirs exponent={slope:.9g}, smallest-time ratio={ratio:.9g}')
print('PASS 12 finite-band/discrete-reservoir time points; no physical detector propagation simulated')
