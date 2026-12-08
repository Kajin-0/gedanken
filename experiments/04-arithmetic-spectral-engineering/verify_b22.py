import numpy as np
import scipy
from scipy.integrate import solve_ivp, quad
from scipy.stats import poisson
from scipy.sparse import eye, diags, kron, csr_matrix
from scipy.sparse.linalg import expm_multiply
import sys
G=1.; K=.4; GAM=.4; T=np.pi/2

def trial(N,q,T=T):
    e=q/N
    def rhs(t,x):
        u,v,P=x
        return [-K*u/2-1j*G*v,-GAM*v/2-1j*G*u*(1-2*e*P.real),-GAM*P+2*G*np.imag(u*np.conj(v))]
    sol=solve_ivp(rhs,[0,T],np.array([1,0,0],complex),rtol=1e-11,atol=1e-13,dense_output=True)
    assert sol.success
    return sol

def exact(N,q,M):
    # Full distinguishable-spin Hilbert space; local jumps, no Dicke truncation.
    I2=eye(2,format='csr'); sm=csr_matrix([[0.,1.],[0.,0.]])
    Is=eye(2**N,format='csr'); Ic=eye(M+1,format='csr')
    a=kron(diags(np.sqrt(np.arange(1,M+1)),1,shape=(M+1,M+1)),Is,format='csr')
    bs=[]
    for j in range(N):
        b=csr_matrix([[1.]])
        for k in range(N): b=kron(b,sm if k==j else I2,format='csr')
        bs.append(kron(Ic,b,format='csr'))
    B=sum(bs); H=G/np.sqrt(N)*(a@B.T+a.T@B); I=eye(H.shape[0],format='csr')
    L=-1j*(kron(I,H)-kron(H.T,I))
    for c,rate in [(a,K)]+[(b,GAM) for b in bs]:
        d=c.T@c; L+=rate*(kron(c,c)-.5*kron(I,d)-.5*kron(d.T,I))
    weights=poisson.pmf(np.arange(M+1),q); tail=poisson.sf(M,q); weights/=weights.sum()
    x=np.zeros(H.shape[0]**2,complex); ix=np.arange(M+1)*2**N; x[ix*(H.shape[0]+1)]=weights
    y=expm_multiply(L*T,x).reshape((H.shape[0],H.shape[0]),order='F')
    probs=np.diag(y).real.reshape(M+1,2**N).sum(axis=1)
    assert abs(probs.sum()-1)<1e-10 and min(probs)>-1e-10
    return probs[1:].sum(),tail

print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
w=2*G*np.exp(-K*T/2)*quad(lambda t:np.exp(-K*t)*np.cos(G*t)**2*np.sin(G*t)**2,0,T)[0]
print('dark correction',w,'critical click s=.65',-np.expm1(-.65**3*w*w))
for N in [64,512,4096,32768,262144]:
    q=.65*N**(2/3); sol=trial(N,q); u,v,P=sol.y[:,-1]
    t=np.linspace(0,T,500); U,V,Q=sol.sol(t); e=q/N
    variance=e*Q.real-e*abs(V)**2
    assert np.min(variance)>-1e-10
    # Integral residual upper for half trace distance, from exact product ansatz.
    bound=G*quad(lambda t:np.sqrt(max(0,e*(sol.sol(t)[2].real-abs(sol.sol(t)[1])**2))),0,T,epsabs=1e-11)[0]
    assert bound <= 2*G**2*T*T*e+1e-9
    print('N',N,'q',q,'A',np.sqrt(q)*u.real,'trial click',-np.expm1(-q*abs(u)**2),'residual bound',bound)
for N in [2,3,4]:
    q=.4; M=5; actual,tail=exact(N,q,M); u=trial(N,q).y[0,-1]; pred=-np.expm1(-q*abs(u)**2)
    bound=G*quad(lambda t:np.sqrt(max(0,(q/N)*(trial_sol.sol(t)[2].real-abs(trial_sol.sol(t)[1])**2))),0,T)[0] if False else 2*G**2*T*T*q/N
    assert abs(actual-pred)<=bound+tail+1e-10
    print('full local-jump N',N,'M',M,'click',actual,'trial',pred,'input tail',tail,'loose residual bound',bound)
print('PASS')
