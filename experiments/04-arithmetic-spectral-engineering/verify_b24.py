import numpy as np
import scipy, sys
from scipy.sparse import coo_matrix, eye, kron, diags
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import expm
from scipy.integrate import quad, solve_ivp
from itertools import product
from math import pi
# Equal transverse damping: kappa/2=gamma/2+2*phi.
g=1.; gamma=.2; phi=.1; kappa=gamma+4*phi; T=pi/(2*g)
A=np.array([[-kappa/2,-1j*g],[-1j*g,-gamma/2-2*phi]],complex)
c=lambda t: abs(expm(A*t)[0,1])
I1=quad(c,0,T)[0]; I2=quad(lambda t:c(t)**2,0,T)[0]

def solve(N,M,spin):
    basis=[(a,*b) for b in product(range(2 if spin else M+1),repeat=N) if sum(b)<=M for a in range(M-sum(b)+1)]
    ix={x:i for i,x in enumerate(basis)}; d=len(basis)
    ops=[]
    for j in range(N+1):
        row=[]; col=[]; val=[]
        for i,x in enumerate(basis):
            if x[j]:
                y=list(x);y[j]-=1;row.append(ix[tuple(y)]);col.append(i);val.append(np.sqrt(x[j]))
        ops.append(coo_matrix((val,(row,col)),shape=(d,d)).tocsr())
    a=ops[0]; B=sum(ops[1:])/np.sqrt(N); H=g*(B.T@a+a.T@B); I=eye(d,format='csr')
    L=-1j*(kron(I,H)-kron(H.T,I))
    for op,rate in [(a,kappa)]+[(b,gamma) for b in ops[1:]]+[(b.T@b,4*phi) for b in ops[1:]]:
        z=op.T@op;L+=rate*(kron(op,op)-.5*kron(I,z)-.5*kron(z.T,I))
    X=np.zeros((d*d,M+1),complex)
    for n in range(M+1): X[ix[(n,)+(0,)*N]*(d+1),n]=1
    Y=expm_multiply(L*T,X,traceA=L.diagonal().sum()*T)
    p=Y[np.arange(d)*(d+1)].real; counts=np.array([b[0] for b in basis]); assert np.max(abs(p.sum(0)-1))<1e-10 and p.min()>-1e-10
    means=counts@p
    for n in range(M+1):
        noise=4*phi*n/N*I2
        sat=2*g/N*max((j*np.sqrt(n-j) for j in range(min(n,N)+1)),default=0)*I1 if spin else 0
        bound=(sat+np.sqrt(noise))**2
        assert means[n]<=bound+1e-10,(N,n,spin,means[n],bound)
    return means
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
print('params',g,kappa,gamma,phi,'T',T,'I1',I1,'I2',I2)
for N in [2,3,4,6]:
    s=solve(N,3,True); b=solve(N,3,False)
    assert abs(s[1]-b[1])<1e-10
    print('N',N,'spin',s.tolist(),'boson',b.tolist(),'one-photon matched',abs(s[1]-b[1]))
# cubic response at equal transverse damping
# P0 obeys P0'= -gamma P0+2g*u*y, u=exp(-kappa t/2)cos(gt), y=exp(-kappa t/2)sin(gt)
def rhs(t,z):
    u,v,P,w,zeta=z
    return [-kappa*u/2-1j*g*v,(-gamma/2-2*phi)*v-1j*g*u,-gamma*P+2*g*np.imag(u*np.conj(v)),-kappa*w/2-1j*g*zeta,(-gamma/2-2*phi)*zeta-1j*g*w+2j*g*u*P.real]
z=solve_ivp(rhs,[0,T],np.array([1,0,0,0,0],complex),rtol=1e-11,atol=1e-13).y[:,-1]
w=z[3].real; assert abs(z[0])<1e-10 and w>0
print('dark cubic',w,'s=.65 click limit',-np.expm1(-.65**3*w*w))
for N in [64,512,4096,32768,262144]:
    q=.65*N**(2/3); e=q/N
    def f(t,z):
        u,v,P=z
        return [-kappa*u/2-1j*g*v,(-gamma/2-2*phi)*v-1j*g*u*(1-2*e*P.real),-gamma*P+2*g*np.imag(u*np.conj(v))]
    sol=solve_ivp(f,[0,T],np.array([1,0,0],complex),rtol=1e-11,atol=1e-13,dense_output=True)
    assert sol.success
    u,v,P=sol.y[:,-1]; residual=g*quad(lambda t:np.sqrt(max(0,e*(sol.sol(t)[2].real-abs(sol.sol(t)[1])**2))),0,T)[0]
    assert residual<=g*T*np.sqrt(e)+1e-10
    print('trial',N,'click',-np.expm1(-q*abs(u)**2),'residual bound',residual)
print('PASS: 32 finite spin/boson mean inequalities, four single-photon matches, five trial diagnostics')
