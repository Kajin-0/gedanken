import numpy as np
from scipy.linalg import eigh, null_space
from scipy.optimize import brentq
import platform, scipy

# All matrices are real reciprocal references; h is the one-particle Hamiltonian.
def checks(h, target=None, atol=3e-10):
    L=len(h); e,U=eigh(h); N=L//2; mu=(e[N-1]+e[N])/2
    P=U[:,:N]@U[:,:N].T; B=h-mu*np.eye(L)
    absB=(U*abs(e-mu))@U.T
    W=-2*h*P; np.fill_diagonal(W,0); M=np.diag(W.sum(axis=1))-W
    d=np.diag(absB); err=np.max(abs(d-np.diag(M)))
    assert np.max(abs(np.diag(P)-.5))<atol
    assert err<atol
    assert np.max(abs(B)-np.sqrt(np.outer(d,d)))<atol
    degree=np.max(np.sum(abs(h-np.diag(np.diag(h)))>1e-13,axis=1))
    assert np.max(abs(e-mu))<=np.max(d)*(degree+1)+atol
    if target is not None:assert np.max(abs(M-target))<atol
    return err,degree,np.max(abs(e-mu)),d.max(),P,e,U,mu,M

def hidden_test(h,P,e,U,mu,M):
    L=len(h); N=L//2; d=L-1
    Q=null_space(np.ones((1,L))); E,R=eigh(Q.T@M@Q)
    if E.min()<1e-10:return None
    T=(Q@R)/np.sqrt(E)
    W=[];lam=[]
    for a in range(N):
        for b in range(N,L):
            de=e[b]-e[a]
            W.append(np.sqrt(2*de)*(U[:,a]*U[:,b])@T);lam.append(de*de)
    W=np.array(W);lam=np.array(lam); A=np.diag(lam); J=W.T@(A@A)@W-(W.T@A@W)@(W.T@A@W)
    masserr=np.max(abs(W.T@W-np.eye(d))); assert masserr<1e-8
    a=(e[-1]-e[0])**2; assert np.linalg.eigvalsh(J).max()<=a*a/4+1e-8
    return masserr

rng=np.random.default_rng(20261208)
maxerr=0.; maxmass=0.; cases=0; matched=0; ratios=[]; dense=0
for L in [6,10,18,34,66]:
    n=L//2; k=2*np.pi*np.arange(L)/L; c=2/(L*np.sin(np.pi/L)); G=2*np.eye(L)-np.roll(np.eye(L),1,axis=0)-np.roll(np.eye(L),-1,axis=0)
    for t2 in [-.49,-.25,0.,.25,.49]:
        h=-np.roll(np.eye(L),1,axis=0)-np.roll(np.eye(L),-1,axis=0)-t2*(np.roll(np.eye(L),2,axis=0)+np.roll(np.eye(L),-2,axis=0));h*=.03125
        err,deg,norm,d,P,e,U,mu,M=checks(h,.03125*c*G);maxerr=max(maxerr,err);cases+=1;matched+=1;ratios.append(norm/(d*(deg+1)))
        if L<=18:maxmass=max(maxmass,hidden_test(h,P,e,U,mu,M))
    # Nontranslation-invariant, same occupied projector: add same-sublattice blocks
    # commuting with P. This deliberately uses a dense perturbation; choose its
    # strength below the finite ring gap. f-sum is unchanged because P_{ij}=0
    # for distinct sites on the same sublattice.
    h0=-(np.roll(np.eye(L),1,axis=0)+np.roll(np.eye(L),-1,axis=0))*.03125
    e,U=eigh(h0);P=U[:,:n]@U[:,:n].T;S=np.eye(L)-2*P;O=S[::2,1::2];
    A=np.diag(rng.uniform(-1,1,n))*(e[n]-e[n-1])/8
    h=h0.copy();h[::2,::2]+=A;h[1::2,1::2]+=O.T@A@O
    err,deg,norm,d,P,e,U,mu,M=checks(h,.03125*c*G);maxerr=max(maxerr,err);cases+=1;matched+=1;dense+=1
    if L<=18:maxmass=max(maxmass,hidden_test(h,P,e,U,mu,M))
# Arbitrary nonuniform chiral connected hopping matrices: exact half density,
# arbitrary weighted f-sum, same identity. No claim of matching the ring target.
for L in [6,10,18,34]:
    n=L//2
    for trial in range(10):
        T=np.diag(rng.uniform(.4,2,n))+np.roll(np.diag(rng.uniform(-.3,.3,n)),1,axis=0)
        h=np.block([[np.zeros((n,n)),T],[T.T,np.zeros((n,n))]])
        err,deg,norm,d,P,e,U,mu,M=checks(h);maxerr=max(maxerr,err);cases+=1
        if L<=18:
            x=hidden_test(h,P,e,U,mu,M)
            if x is not None:maxmass=max(maxmass,x)
# Explicit fixed-error bound recomputation
D=lambda H:(np.sqrt(1+4*H)-1-np.sqrt(25+4*H)+5)/2
S=(1+np.sqrt(17)+5+np.sqrt(41))/2
H=brentq(lambda H:D(H)-S*.05/.95,0,4)
print('versions',platform.python_version(),np.__version__,scipy.__version__)
print('cases',cases,'exact ring fsum cases',matched,'nonuniform dense matched cases',dense,'max absolute identity error',maxerr,'max mass whitening error',maxmass,'max norm bound ratio on translational references',max(ratios))
print('positive tolerance',D(4)/(S+D(4)),'5% density',2/np.pi*np.arccos(np.sqrt(H/4)))

# Matrix-valued augmentation: synthetic oscillator measures, deliberately
# noncommuting reference and target, including an almost-soft target channel.
# The construction preserves exact target moments 0,1,2 in exact arithmetic.
def inverse_data(lam,prob):
    v=np.sqrt(prob); Q=null_space(v[None,:]); A=np.dot(prob,lam)
    C=Q.T@(lam[:,None]*Q); e,U=eigh(C); b=U.T@(Q.T@(lam*v))
    return A,e,b*b # hidden residue times c

def mat_test(V,d):
    c=2/V
    # Target scaled response: normalized probability per channel.
    A=[]; JT=[]; et=[]; bt=[]; lams=[]; ps=[]
    for j in range(d):
        if j==0:
            p=np.array([.2/V**2,.5,.5-.2/V**2]); lam=np.array([1e-6,V**2-2*V,V**2+2*V])
        else:
            y=0.1+2*np.cos(np.pi*j/d); p=np.array([.25,.5,.25]); lam=V**2+2*V*np.array([-y,0.,y])
        m,e,r=inverse_data(lam,p); A.append(m); JT.append(r.sum()); et.append(e);bt.append(r);lams.append(lam);ps.append(p)
    A=np.array(A);JT=np.diag(JT); mmin=A.min()
    # Reference with O(V^-2) support, orthogonal mixing in retained channel space.
    O=np.linalg.qr(rng.normal(size=(d,d)))[0]; ar=[]; er=[]; br=[]; a=15/V**2
    for j in range(d):
        lam=np.array([1.,5.+j/d,15.])/V**2; p=np.array([.2,.3,.5]);m,e,r=inverse_data(lam,p);ar.append(m);er.append(e);br.append(r)
    JS=O@np.diag([r.sum() for r in br])@O.T
    delta=max(4*a/mmin,np.linalg.norm(JS,2)/np.linalg.eigvalsh(JT).min()); assert 0<delta<1
    JE=delta*JT-JS; assert np.linalg.eigvalsh(JE).min()>=-1e-12
    B=V**2; assert np.linalg.norm(JT,2)/B<=mmin/4
    # Work with c times inverse matrices, to reduce cancellation.
    KT0=np.diag([np.sum(r/e) for r,e in zip(bt,et)])
    KS0=O@np.diag([np.sum(r/e) for r,e in zip(br,er)])@O.T
    S0=np.diag(A)-KT0; Snew=np.diag(A)-(1-delta)*KT0-KS0-JE/B
    assert np.linalg.eigvalsh(Snew).min()>=delta*mmin/2-1e-9
    assert np.linalg.norm((1-delta)*JT+JS+JE-JT,2)/max(1,np.linalg.norm(JT,2))<1e-12
    zz=np.r_[V+np.linspace(-8,8,81)+1j,np.linspace(0,3*V,121)+1j,1j*np.geomspace(1,4*V,21)]
    maxrel=0.; maxnoncommute=np.linalg.norm(JT@JS-JS@JT,2)
    for z in zz:
        x=z*z
        # evaluate D_t directly by inverse response to avoid static cancellation
        gt=np.array([np.sum(p/(x-lam)) for p,lam in zip(ps,lams)])
        dt=np.diag(1/gt)
        kt=np.diag([np.sum(r/(e-x)) for r,e in zip(bt,et)])
        ks=O@np.diag([np.sum(r/(e-x)) for r,e in zip(br,er)])@O.T
        Dout=dt-delta*kt+ks+JE/(B-x)
        E=np.linalg.solve(Dout,dt)-np.eye(d)
        maxrel=max(maxrel,np.linalg.norm(E,2))
    return len(zz),delta,maxrel,np.linalg.eigvalsh(Snew).min(),maxnoncommute,np.linalg.eigvalsh(S0).min()
rows=[mat_test(V,d) for V in [32.,64.,128.,256.] for d in [5,9,17]]
print('matrix augmentation cases',len(rows),'samples',sum(r[0] for r in rows),'max delta',max(r[1] for r in rows),'max sampled relative error',max(r[2] for r in rows),'min static margin',min(r[3] for r in rows),'max noncommutator',max(r[4] for r in rows),'min original static margin',min(r[5] for r in rows))
