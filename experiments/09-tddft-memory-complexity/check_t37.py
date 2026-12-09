import numpy as np
from scipy.linalg import null_space, eigh
from scipy.optimize import brentq
from itertools import combinations
from scipy.sparse import coo_matrix
import platform, scipy

# Three-node positive moment quadrature on a finite bin, in detuning coordinates.
def compress(y,p,B,h):
    n=int(np.ceil(2*B/h)); ids=np.where(y < -B,-1,np.where(y>B,n,np.minimum(n-1,np.floor((y+B)/h)))).astype(int)
    ys=[]; ps=[]
    for k in np.unique(ids):
        a=y[ids==k]; w=p[ids==k]; mass=w.sum(); w=w/mass
        lo,hi=a.min(),a.max()
        if hi==lo:
            ys.append(lo);ps.append(mass);continue
        t=(a-lo)/(hi-lo); reverse=np.dot(w,t)>.5
        if reverse:t=1-t
        m=np.dot(w,t); v=np.dot(w,(t-m)**2);cap=m*(1-m)
        if cap==0 or v==0:
            ys.append(hi-(hi-lo)*m if reverse else lo+(hi-lo)*m);ps.append(mass);continue
        assert v<=cap*(1+1e-10)
        r=min(1.,v/cap)
        ys.extend([hi if reverse else lo,hi-(hi-lo)*m if reverse else lo+(hi-lo)*m,lo if reverse else hi]);ps.extend(mass*np.array([r*(1-m),1-r,r*m]))
    ys=np.array(ys);ps=np.array(ps); mask=ps>0
    return ys[mask],ps[mask]

def hidden(lam,p,c):
    v=np.sqrt(p); Q=null_space(v[None,:]); m=np.dot(p,lam)
    if Q.shape[1]==0:return m,np.array([]),np.array([])
    C=Q.T@(lam[:,None]*Q); e,W=eigh(C); b=W.T@(Q.T@(lam*v)); return m,e,b*b/c

# Uniform-positive-passive augmentation and exact hidden mass transfer.
def evaluate(y,p,V,gamma=1.,B=5.,h=.2*(.025/10)**(1/3)):
    c=2/V; yc,pc=compress(y,p,B,h)
    K=np.dot(p,y*y); assert K<=5.0+1e-10
    moment_err=max(abs(np.dot(p,y**k)-np.dot(pc,yc**k))/max(1.,abs(np.dot(p,y**k))) for k in range(3))
    assert moment_err<1e-10 and np.all(pc>0) and len(pc)<=3*(int(np.ceil(2*B/h))+2)
    lam=V*V+2*V*y; lc=V*V+2*V*yc
    assert lam.min()>=V*V/16 and lc.min()>=V*V/16
    # Sample full upper-half-plane; include tail resonances.
    zz=np.concatenate([V+np.linspace(-8,8,161)+1j*gamma,np.linspace(0,3*V,181)+1j*gamma,1j*np.geomspace(gamma,4*V,41),np.sqrt(lam[np.linspace(0,len(lam)-1,min(40,len(lam))).astype(int)])+1j*gamma])
    w=(zz*zz-V*V)/(2*V); gt=np.sum(p[None,:]/(w[:,None]-y),axis=1);gc=np.sum(pc[None,:]/(w[:,None]-yc),axis=1)
    err=np.max(abs((gc-gt)/gt))
    # Bound in near-resonance region; far region separately derived analytically.
    delta=gamma/5; H=h/delta; p_tail=p[abs(y)>B].sum(); pt_tail=pc[abs(yc)>B].sum()
    a_tail=np.dot(p[abs(y)>B],abs(y[abs(y)>B]))+np.dot(pc[abs(yc)>B],abs(yc[abs(yc)>B]))
    b_tail=p_tail+pt_tail
    theory=H**3*(1+H)*(1+(1+H)**2)+(a_tail+(np.sqrt(K)+K/delta)*b_tail)/delta
    near=zz.real>=V/5
    assert np.max(abs((gc[near]-gt[near])/gt[near]))<=theory+1e-10
    # Synthetic reference with exactly matched mass and O(V^-2) support.
    ls=np.linspace(1.,15.,11)/V**2; ps=np.full(11,1/11)
    ms,es,rs=hidden(ls,ps,c); mt,et,rt=hidden(lc,pc,c)
    if rt.sum()<rs.sum():
        print("reserve failed in diagnostic",V,"target",rt.sum(),"reference",rs.sum(),flush=True)
        return len(pc),moment_err,err,float("nan"),theory,float("nan"),len(zz)
    rho=rs.sum()/rt.sum()
    # Output squared-frequency oscillator matrix: first coordinate is visible.
    e=np.r_[et,es]; coupling=np.sqrt(c*np.r_[(1-rho)*rt,rs]); A=np.diag(np.r_[mt,e]); A[0,1:]=coupling;A[1:,0]=coupling
    # Positive via Schur complement, without relying on resolving tiny eigenvalues
    # against the large V^2 block in a dense eigensolver.
    schur=mt-np.sum(coupling**2/e); assert schur>0 and np.all(e>0)
    m2=mt**2+np.dot(coupling,coupling); expected=np.dot(p,lam**2)
    assert abs(m2-expected)/expected<1e-10
    x=zz*zz;dt=1/(c/(2*V)*gt); dc=1/(c/(2*V)*gc)
    invout=dc-rho*np.sum(rt[None,:]/(et[None,:]-x[:,None]),axis=1)+np.sum(rs[None,:]/(es[None,:]-x[:,None]),axis=1)
    err_out=np.max(abs(dt/invout-1))
    return len(pc),moment_err,err,err_out,theory,schur,len(zz)

rng=np.random.default_rng(20261208)
print('versions',platform.python_version(),np.__version__,scipy.__version__)
Vlist=[32.,128.,512.,2048.]; rows=[]
# Positive semicircle samples with weak far-band contamination, deliberately
# not exact interacting-chain spectra. Rare satellites keep the second moment bounded.
for V in Vlist:
    for H in [.25,1.,4.]:
        n=600; theta=np.pi*(np.arange(n)+.5)/n; y=2*np.sqrt(H)*np.cos(theta); p=np.sin(theta)**2; p=p/p.sum()
        tail=np.array([-.35*V,.5*V,1.5*V]); weights=np.array([.3,.2,.1])/V**2
        y=np.r_[y,tail]; p=np.r_[p*(1-weights.sum()),weights]
        rows.append(evaluate(y,p,V))
# Actual finite t-V ring response, nonexceptional q only.
for L in [6,10]:
    basis=[sum(1<<i for i in c) for c in combinations(range(L),L//2)];ix={x:i for i,x in enumerate(basis)}
    occ=np.array([[(x>>i)&1 for i in range(L)] for x in basis]);u=np.sum(occ*np.roll(occ,-1,axis=1),axis=1);row=[];col=[]
    for j,x in enumerate(basis):
        for i in range(L):
            k=(i+1)%L
            if occ[j,i]!=occ[j,k]:row.append(ix[x^(1<<i)^(1<<k)]);col.append(j)
    Kmat=coo_matrix((np.ones(len(row)),(row,col)),shape=(len(basis),len(basis))).toarray()
    for V in [64.,128.]:
        e,Q=eigh(V*np.diag(u)-Kmat);g=Q[:,0];omega=e-e[0];c=g@(Kmat@g)/L
        for m in range(1,L//2):
            q=2*np.pi*m/L;w=(occ@np.exp(1j*q*np.arange(L)))*g/np.sqrt(L*4*np.sin(q/2)**2)
            p=2*omega*abs(Q.T@w)**2/c;mask=(omega>=V/4)&(p>1e-18)
            assert abs(p[mask].sum()-1)<1e-9
            p=p[mask];p/=p.sum();y=(omega[mask]**2-V*V)/(2*V)
            # evaluate compression on actual normalized measure; c in evaluate is
            # 2/V and the reference is synthetic, so only compression is microscopic.
            rows.append(evaluate(y,p,V))
print('cases',len(rows),'samples',sum(r[-1] for r in rows),'max nodes',max(r[0] for r in rows),'max moment err',max(r[1] for r in rows),'max compression err',max(r[2] for r in rows),'max augmented err',np.nanmax([r[3] for r in rows]),'reserve failures',sum(np.isnan(r[3]) for r in rows),'max relative near-region bound',max(r[4] for r in rows),'min Schur',np.nanmin([r[5] for r in rows]))
a,b=1.,5.;S=(a+np.sqrt(a*a+16)+b+np.sqrt(b*b+16))/2
D=lambda H:(np.sqrt(a*a+4*H)-a-np.sqrt(b*b+4*H)+b)/2
H=brentq(lambda H:D(H)-S*.05/.95,0,4)
print('T36 5% density',2/np.pi*np.arccos(np.sqrt(H/4)),'positive threshold',D(4)/(S+D(4)))
h=.2*(.025/10)**(1/3); print('h',h,'bound nodes',3*(int(np.ceil(10/h))+2))
