import hashlib, datetime, sys
import numpy as np
from scipy.linalg import expm
import scipy
rng=np.random.default_rng(20261208)
I=np.eye(2); X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1.,-1.]); P=np.diag([0.,1.]); sm=np.array([[0,1],[0,0]],complex)
def kron(xs):
    a=np.array([[1.]])
    for x in xs:a=np.kron(a,x)
    return a
def op(m,i,A):return kron([A if k==i else I for k in range(m)])
def spin(x,j):
    m=len(x); H=sum(x[i]*op(m,i,P) for i in range(m)).astype(complex)
    for i in range(m-1):
        b=op(m,i,sm.conj().T)@op(m,i+1,sm);H+=j[i]*(b+b.conj().T)
    return H
counts=dict(tail_CAR=0,controlled_cut=0,ancilla_output=0,storage=0)
for m in range(3,7):
    for _ in range(12):
        l=int(rng.integers(1,m-1)); n=int(rng.integers(l+1,m)); x=rng.uniform(4,8,m); j=rng.uniform(1,1.25,m-1); r=float(rng.uniform(.01,.8));
        H=spin(x,j); jc=j.copy();jc[n-1]=0;Hc=spin(x,jc)
        tail=x[l:];jt=j[l:];jtc=jc[l:]; A=spin(tail,jt); Ac=spin(tail,jtc); c=op(len(tail),0,sm)
        u=np.linspace(0,r,5)[1:]; T=np.diag(tail)+np.diag(jt,1)+np.diag(jt,-1); Tc=np.diag(tail)+np.diag(jtc,1)+np.diag(jtc,-1)
        for s in u:
            U=expm(-2j*np.pi*s*A); Uc=expm(-2j*np.pi*s*Ac); opdiff=np.linalg.norm(U.conj().T@c@U-Uc.conj().T@c@Uc,2); rowdiff=np.linalg.norm((expm(-2j*np.pi*s*T)-expm(-2j*np.pi*s*Tc))[0]);assert abs(opdiff-rowdiff)<2e-10;counts['tail_CAR']+=1
        E,V=np.linalg.eigh(Tc[:n-l,:n-l]); Q=np.sum(abs(V[0]*V[-1]));bound=(2*np.pi)**2*j[l-1]*j[n-1]*r*r*Q
        W=np.eye(2**m,dtype=complex); Wc=W.copy(); headsize=2**l
        for _ in range(3):
            h=rng.normal(size=(headsize,headsize))+1j*rng.normal(size=(headsize,headsize));h=h+h.conj().T;h*=rng.uniform(0,20)/np.linalg.norm(h,2); Vh=np.kron(h,np.eye(2**(m-l)))
            W=expm(-2j*np.pi*r/3*(H+Vh))@W;Wc=expm(-2j*np.pi*r/3*(Hc+Vh))@Wc
        # Remove tail-only evolution: exact interaction-frame unitary norm comparison.
        Wip=np.kron(np.eye(headsize),expm(2j*np.pi*r*A))@W;Wcip=np.kron(np.eye(headsize),expm(2j*np.pi*r*Ac))@Wc
        assert np.linalg.norm(Wip-Wcip,2)<=bound+1e-9;counts['controlled_cut']+=1
        psi=rng.normal(size=(2**m,2))+1j*rng.normal(size=(2**m,2));psi/=np.linalg.norm(psi)
        v=(W@psi).reshape(headsize,2**(m-l),2).transpose(0,2,1).reshape(2*headsize,-1); vc=(Wc@psi).reshape(headsize,2**(m-l),2).transpose(0,2,1).reshape(2*headsize,-1)
        dist=np.sum(abs(np.linalg.eigvalsh(v@v.conj().T-vc@vc.conj().T)))/2;assert dist<=min(1,bound)+1e-9;counts['ancilla_output']+=1
        # Pauli toggling on first spin, arbitrary complete input; compare with tail-only target.
        total=.1; N=int(rng.integers(1,6)); dt=total/(4*N); gs=[op(m,0,g) for g in (I,X,Y,Z)]; K=[2*np.pi*g.conj().T@H@g for g in gs];cycle=np.eye(2**m,dtype=complex)
        for k in K:cycle=expm(-1j*dt*k)@cycle
        actual=np.linalg.matrix_power(cycle,N); ideal=expm(-1j*total*sum(K)/4); csum=sum(np.linalg.norm(K[i]@K[k]-K[k]@K[i],2) for i in range(4) for k in range(i));assert np.linalg.norm(actual-ideal,2)<=N*dt*dt*csum/2+1e-10;counts['storage']+=1
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat());print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__);print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest());print('seed 20261208',counts,'total',sum(counts.values()),'PASS')
