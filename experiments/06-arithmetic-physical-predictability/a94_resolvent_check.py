import numpy as np
from itertools import product
from numpy.linalg import eigh, inv, norm, svd, det
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1])
def qwz(x,y,chir=1): return np.sin(x)*sx+chir*np.sin(y)*sy+(-1+np.cos(x)+np.cos(y))*sz

def chern(vec):
    u=np.linalg.det(vec.conj().swapaxes(-1,-2)@np.roll(vec,-1,axis=0)); v=np.linalg.det(vec.conj().swapaxes(-1,-2)@np.roll(vec,-1,axis=1));
    assert min(abs(u).min(),abs(v).min())>1e-6
    u/=abs(u);v/=abs(v)
    return np.angle(u*np.roll(v,-1,axis=0)*np.roll(u,-1,axis=1).conj()*v.conj()).sum()/(2*np.pi)

# Resonant and nonresonant static hidden mode. Start with QWZ plus a visible
# level at +2 coupled to a hidden level at d. d=0 has an exact visible zero at z=0.
# Small dispersive coupling to QWZ preserves full gap; bound by Weyl.
for d in [0.,-.7,.8]:
    n=48; z=-.05; ranks=[];full=[]; sch=[]; min_gap=np.inf;maxres=0.; min_sv=np.inf
    for x,y in product(2*np.pi*np.arange(n)/n,repeat=2):
        A=np.zeros((3,3),complex);A[:2,:2]=qwz(x,y);A[2,2]=2
        B=np.array([[.03*np.exp(1j*x)],[.03*np.exp(1j*y)],[1.]])
        H=np.block([[A,B],[B.conj().T,np.array([[d]])]])
        E,U=eigh(H);min_gap=min(min_gap,min(abs(E)));full.append(U[:,E<0]);
        G=inv(z*np.eye(4)-H)[:3,:3];S=A-z*np.eye(3)-B@B.conj().T/(d-z)
        maxres=max(maxres,norm(S+inv(G),2));min_sv=min(min_sv,svd(G,compute_uv=False)[-1]);e,v=eigh(S);sch.append(v[:,e<0]);
    C=chern(np.array(full).reshape(n,n,4,-1));Cs=chern(np.array(sch).reshape(n,n,3,-1));assert abs(C-Cs)<1e-9
    print('static D',d,'Chern',C,'compressed Chern',Cs,'sample min abs eig',min_gap,'max Schur residual',maxres,'min G singular',min_sv)
# Dispersive hidden block, coupled (not a decoupled spectator), scalar visible resolvent equal.
n=48; full=[[],[]];maxdiff=0.;gap=np.inf; minG=np.inf
for x,y in product(2*np.pi*np.arange(n)/n,repeat=2):
    Hs=[]
    for i,ch in enumerate([1,-1]):
        D=qwz(x,y,ch); B=np.array([[.2,0.]])
        H=np.block([[np.array([[2.]]),B],[B.conj().T,D]]);Hs.append(H);E,U=eigh(H);gap=min(gap,min(abs(E)));full[i].append(U[:,E<0])
    for z in [.13+1j,.4+.2j,-.2,.8j]:
        G=[inv(z*np.eye(3)-H)[0,0] for H in Hs];maxdiff=max(maxdiff,abs(G[0]-G[1]))
C=[chern(np.array(v).reshape(n,n,3,-1)) for v in full]; assert abs(C[0]+C[1])<1e-9 and abs(C[0])>.99 and maxdiff<1e-12
print('dispersive D','Chern',C,'sample min abs eig',gap,'max scalar resolvent difference',maxdiff)
# Random exact block identity and uniform separation bound constants; no topology inference from random samples.
rng=np.random.default_rng(94);res=0;rat=0;cases=0
for _ in range(100):
    p=3;d=2
    H=rng.normal(size=(p+d,p+d))+1j*rng.normal(size=(p+d,p+d));H=(H+H.conj().T)/2
    g=min(abs(eigh(H)[0])); J=norm(H,2);D=H[p:,p:]; poles=eigh(D)[0];l=-g/2;r=g/2
    grid=np.sort(np.r_[l,poles[(poles>l)&(poles<r)],r]);i=np.argmax(np.diff(grid));z=(grid[i]+grid[i+1])/2
    G=inv(z*np.eye(p+d)-H)[:p,:p];S=H[:p,:p]-z*np.eye(p)-H[:p,p:]@inv(D-z*np.eye(d))@H[p:,:p]
    bound=J+g/2+2*(d+1)*J**2/g
    res=max(res,norm(S+inv(G),2));rat=max(rat,norm(inv(G),2)/bound);assert norm(inv(G),2)<=bound*(1+1e-10);cases+=1
print('random block cases',cases,'max residual',res,'max bound ratio',rat)
