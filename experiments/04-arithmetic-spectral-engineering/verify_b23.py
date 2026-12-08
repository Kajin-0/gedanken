import sys, numpy as np, scipy
from scipy.sparse import coo_matrix, eye, kron
from scipy.sparse.linalg import expm_multiply
from scipy.integrate import quad
from scipy.linalg import expm

def model(N,M,g,kappa,gamma):
    basis=[(a,s) for a in range(M+1) for s in range(2**N) if a+s.bit_count()<=M]
    index={x:i for i,x in enumerate(basis)}; d=len(basis)
    def lower(j):
        entries=[]
        for i,(a,s) in enumerate(basis):
            if j==-1 and a: entries.append((index[a-1,s],i,np.sqrt(a)))
            elif j>=0 and (s>>j)&1: entries.append((index[a,s^(1<<j)],i,1.))
        r,c,v=zip(*entries); return coo_matrix((v,(r,c)),shape=(d,d)).tocsr()
    a=lower(-1); bs=[lower(j) for j in range(N)]; b=sum(bs)/np.sqrt(N); H=g*(b.T@a+a.T@b); I=eye(d,format='csr')
    L=-1j*(kron(I,H)-kron(H.T,I))
    for op,rate in [(a,kappa)]+[(x,gamma) for x in bs]:
        z=op.T@op; L+=rate*(kron(op,op)-.5*kron(I,z)-.5*kron(z.T,I))
    return basis,index,L.tocsr()

def run(N,M,g,kappa,gamma,T):
    basis,ix,L=model(N,M,g,kappa,gamma); D=len(basis)
    x=np.zeros((D*D,M+1),complex)
    for n in range(M+1): x[ix[n,0]*(D+1),n]=1
    y=expm_multiply(T*L,x,traceA=T*L.diagonal().sum()); a=np.array([p[0] for p in basis]); diag=y[np.arange(D)*(D+1)].real
    assert np.max(np.abs(diag.sum(axis=0)-1))<1e-10 and diag.min()>-1e-10
    K=np.array([[-kappa/2,-1j*g],[-1j*g,-gamma/2]],complex)
    u=expm(K*T)[0,0]; integ=quad(lambda t:abs(expm(K*t)[0,1]),0,T,epsabs=1e-12)[0]
    for n in range(M+1):
        Q=max((j*np.sqrt(n-j) for j in range(min(n,N)+1)),default=0)
        bound=(abs(u)*np.sqrt(n)+2*g/N*Q*integ)**2
        actual=a@diag[:,n]; click=diag[a>0,n].sum()
        assert actual<=bound+1e-10 and click<=actual+1e-10
        if n<=1 and abs(u)<1e-12: assert actual<1e-10
        print(f'N={N} n={n} T={T:.9f} mean={actual:.12g} click={click:.12g} bound={bound:.12g}')
    return M+1
if __name__=='__main__':
    print(sys.version.split()[0],np.__version__,scipy.__version__)
    count=0
    for N in [2,3,4,6]:
        for T in [np.pi/2,.7]: count+=run(N,4,1.,.4,.4,T)
    print('PASS',count,'finite Fock-input mean and click inequalities; no optimized diamond calculation')
