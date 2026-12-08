"""Finite diagnostics for outgoing-mode decoupling and rare-prefix bounds."""
import numpy as np, scipy, hashlib, sys, datetime, math
from scipy.fft import dst
from scipy.special import jv
from scipy.integrate import quad
rng=np.random.default_rng(20261208)
counts=dict(halfline_kernel=0,cook_bound=0,mode_factorization=0,mode_coupling=0,dyson_tail=0,plancherel=0)
def evolve(v,t,J=1.):
    N=len(v); E=2*J*np.cos(np.pi*np.arange(1,N+1)/(N+1))
    return dst(np.exp(-2j*np.pi*t*E)*dst(v,type=1,norm='ortho'),type=1,norm='ortho')
def amplitude(j,t):
    z=4*np.pi*t
    return (-1j)**(j-1)*(jv(j-1,z)+jv(j+1,z))
N=2048; e=np.zeros(N);e[0]=1
for t in (.1,1,5,10,20,40):
    psi=evolve(e,t)
    for j in (1,2,4,8,16,32):
        assert abs(psi[j-1]-amplitude(j,t))<2e-12;counts['halfline_kernel']+=1
for L in (1,2,4,8):
    for t,s in ((5,10),(10,20),(20,40)):
        g=evolve(evolve(e,t)[L:],-t); h=evolve(evolve(e,s)[L:],-s)
        integ=2*np.pi*quad(lambda x:abs(amplitude(L,x)),t,s,epsabs=1e-6,epsrel=1e-5,limit=4000)[0]
        assert np.linalg.norm(g-h)<=integ+1e-5;counts['cook_bound']+=1
# L=1: overlap = -i 2pi J integral |boundary amplitude|^2.
g=evolve(evolve(e,40)[1:],-40); integ=2*np.pi*quad(lambda t:abs(amplitude(1,t))**2,0,40,epsabs=1e-10,limit=4000)[0]
assert abs(g[0]+1j*integ)<2e-11
assert abs(integ-8/(3*np.pi))<2e-5;counts['plancherel']+=1
I=np.eye(2);Z=np.diag([1.,-1.]);sm=np.array([[0.,1.],[0.,0.]])
def kron(xs):
    a=np.array([[1.]])
    for x in xs:a=np.kron(a,x)
    return a
for m in range(2,6):
    cs=np.array([kron([Z if i<j else sm if i==j else I for i in range(m)]) for j in range(m)])
    for _ in range(15):
        V=np.linalg.qr(rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)))[0]
        ds=np.einsum('ij,ikl->jkl',V.conj(),cs)
        vac=np.eye(2**m)[:,0];B=[]
        for b in range(2**m):
            state=vac.astype(complex)
            for j in range(m-1,-1,-1):
                if (b>>(m-1-j))&1:state=ds[j].conj().T@state
            B.append(state)
        B=np.array(B).T;assert np.linalg.norm(B.conj().T@B-np.eye(2**m))<1e-11
        for j in range(m-1):
            assert np.linalg.norm(B.conj().T@ds[j]@B-cs[j])<1e-11
        counts['mode_factorization']+=1
        v=rng.normal(size=m)+1j*rng.normal(size=m);v/=np.linalg.norm(v)
        c=np.einsum('i,ikl->kl',v.conj(),cs);coef=np.vdot(v,V[:,-1]);c0=c-coef*ds[-1]
        assert abs(np.linalg.norm(c-c0,2)-abs(coef))<1e-12
        head=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2));head/=np.linalg.norm(head,2)
        interaction=np.kron(head,c-c0)+np.kron(head.conj().T,(c-c0).conj().T)
        assert np.linalg.norm(interaction,2)<=2*abs(coef)+1e-12;counts['mode_coupling']+=1
for _ in range(300):
    z=rng.uniform(.01,30);d=max(1,math.ceil(2*math.e*z))+int(rng.integers(0,10));term=math.exp(d*math.log(z)-math.lgamma(d+1));total=term
    for k in range(d+1,d+301):term*=z/k;total+=term
    assert total<=2.**(1-d)*(1+1e-12);counts['dyson_tail']+=1
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat())
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
print('L=1 overlap finite t=40',g[0], 'limit magnitude',8/(3*np.pi))
print('seed 20261208',counts,'total',sum(counts.values()),'PASS')
