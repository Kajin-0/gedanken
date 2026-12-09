import numpy as np
from scipy.linalg import expm, eigh
import sys
rng=np.random.default_rng(20261208)
counts=dict(car=0,cut=0,prepared=0,retime=0,clock=0)
maxerr=0.
I=np.eye(2); Z=np.diag([1.,-1.]); sm=np.array([[0,1],[0,0.]])
def kronall(ops):
    a=np.array([[1.]])
    for x in ops:a=np.kron(a,x)
    return a
def norm(x):return np.linalg.norm(x,2)
def annih(n,j):return kronall([Z if i<j else sm if i==j else I for i in range(n)])
for n in range(2,6):
    cs=[annih(n,j) for j in range(n)]
    for k in range(12):
        x=rng.uniform(4,8,n); J=rng.uniform(1,1.25); t=rng.uniform(.01,1.2)
        T=np.diag(x)+J*(np.eye(n,k=1)+np.eye(n,k=-1)); U=expm(-2j*np.pi*t*T)
        K=sum(T[i,j]*(cs[i].T@cs[j]) for i in range(n) for j in range(n) if T[i,j]!=0)
        W=expm(-2j*np.pi*t*K); row=sum(U[0,j]*cs[j] for j in range(n)); target=W.conj().T@cs[0]@W
        err=norm(row-target);maxerr=max(maxerr,err);assert err<1e-11
        d=row-cs[0];rho=np.linalg.norm(U[0]-np.eye(n)[0]);assert abs(norm(d)-rho)<1e-11 and abs(norm(d+d.conj().T)-rho)<1e-11
        counts['car']+=1
        for ell in range(1,n):
            cut=T.copy();cut[ell-1,ell]=cut[ell,ell-1]=0
            rc=expm(-2j*np.pi*t*cut)[0]
            a=4*np.pi*J*t; bound=2*np.exp(a)*a**ell/float(__import__('math').factorial(ell))
            assert np.linalg.norm(U[0]-rc)<=bound+1e-12
            counts['cut']+=1
for k in range(300):
    m=int(rng.integers(2,7)); sectors=int(rng.integers(1,6)); w=rng.dirichlet(np.ones(sectors)); lams=rng.uniform(1.5,10.5,(sectors,m)); s=rng.dirichlet(np.ones(m),size=sectors)
    def fq(t):
        f=np.sum(s*np.exp(-2j*np.pi*t*lams),axis=1)
        return w@f,w@(np.abs(f)**2)
    t=rng.uniform(0,10); z,q=fq(t)
    a=rng.normal(size=4)+1j*rng.normal(size=4);a/=np.linalg.norm(a); state=np.outer(a,a.conj()); A,B,D=state[:2,:2],state[:2,2:],state[2:,2:]; out=np.block([[A+(1-q)*D,z.conj()*B],[z*B.conj().T,q*D]])
    dist=np.sum(np.abs(np.linalg.eigvalsh(out-state)))/2
    assert dist<=1-q+abs(1-z)/2+1e-12 and 1-q<=2*(1-z.real)+1e-12
    counts['prepared']+=1
    dt=rng.uniform(-.005,.005);z1,q1=fq(t+dt)
    assert abs(q1-q)+abs(z1-z)/2<=5*np.pi*10.5*abs(dt)+1e-12;counts['clock']+=1
    R=rng.uniform(1e-5,.015);res=rng.uniform(-R,R,(sectors,m));l,u=lams.min(),lams.max();
    def zz(v):return np.sum(w[:,None]*s*np.exp(-2j*np.pi*(res+v*lams)))
    lo,hi=-R/l,R/l;assert zz(lo).imag>=-1e-14 and zz(hi).imag<=1e-14
    for _ in range(45):
        mid=(lo+hi)/2
        if zz(mid).imag>0:lo=mid
        else:hi=mid
    z0=zz((lo+hi)/2);assert abs(z0.imag)<1e-12 and 1-z0.real<=2*np.pi**2*(1+u/l)**2*R**2+1e-12;counts['retime']+=1
print('Python',sys.version.split()[0], 'NumPy',np.__version__)
print('seed 20261208',counts,'total',sum(counts.values()),'PASS')
print('max full-spin Heisenberg row discrepancy',maxerr)
