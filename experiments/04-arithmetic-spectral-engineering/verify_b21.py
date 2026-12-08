"""Exact number-diagonal spin-cavity master equation, concurrent cavity loss.
The master equation is finite since total excitations can only decrease.
Poisson input is conditioned on hard cap M. No phase reference or bypass.
"""
import numpy as np
import scipy
from scipy.integrate import solve_ivp
from scipy.sparse import coo_matrix, csr_matrix, eye, kron, diags
from scipy.sparse.linalg import expm_multiply
from scipy.stats import poisson, norm
import sys, time
G, KAPPA, T = 1., .4, 1.2
S = .65

def orbit(T=T, g=G, kappa=KAPPA, delta=0.):
    def rhs(t, y):
        u,v,wa,wb=y
        return [-kappa*u/2-1j*g*v, -1j*delta*v-1j*g*u,
                -kappa*wa/2-1j*g*wb+1j*g/2*abs(v)**2*v,
                -1j*delta*wb-1j*g*wa+1j*g/2*(2*abs(v)**2*u+np.conj(u)*v**2)]
    sol=solve_ivp(rhs,[0,T],np.array([1,0,0,0],complex),rtol=2e-12,atol=2e-14)
    assert sol.success
    return sol.y[:,-1]

def evolve(N, q, M, T=T, g=G, kappa=KAPPA, spin=True):
    # Basis per total k: |k-j,j>. Rotate material mode by -i, so
    # coherent evolution is real, with real skew generator A=-i H_rot.
    if spin: assert M<=N
    sizes=np.arange(1,M+2,dtype=np.int64)
    off=np.r_[0,np.cumsum(sizes*sizes)]
    rows=[]; cols=[]; vals=[]
    for k in range(M+1):
        n=k+1; j=np.arange(n)
        idx=off[k]+j[:,None]*n+j[None,:]
        # Density derivative A rho+rho A^T, A[j+1,j]=+c[j].
        c=g*np.sqrt((k-j[:-1])*(j[:-1]+1))
        if spin:c*=np.sqrt(1-j[:-1]/N)
        def add(r,c_,v):
            r,c_,v=np.broadcast_arrays(r,c_,v)
            rows.append(r.ravel());cols.append(c_.ravel());vals.append(v.ravel())
        add(idx,idx,-kappa/2*(2*k-j[:,None]-j[None,:]))
        if k:
            add(idx[1:,:],idx[:-1,:],c[:,None]);add(idx[:-1,:],idx[1:,:],-c[:,None])
            add(idx[:,1:],idx[:,:-1],c[None,:]);add(idx[:,:-1],idx[:,1:],-c[None,:])
            prev=off[k-1]+np.arange(k)[:,None]*k+np.arange(k)[None,:]
            add(prev,idx[:-1,:-1],kappa*np.sqrt((k-j[:-1,None])*(k-j[None,:-1])))
    L=coo_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(off[-1],off[-1])).tocsr()
    x=np.zeros(off[-1]); weights=poisson.pmf(np.arange(M+1),q);weights/=weights.sum()
    x[off[:-1]]=weights
    y=expm_multiply(L*T,x,traceA=L.diagonal().sum()*T)
    out=np.zeros(M+1)
    for k in range(M+1):
        d=np.diag(y[off[k]:off[k+1]].reshape(k+1,k+1))
        out[:k+1]+=d[::-1]
    assert abs(out.sum()-1)<2e-10,(N,out.sum())
    assert out.min()>-2e-12,(N,out.min())
    return out

def independent_small_check():
    # Full product Hilbert space; complex Hamiltonian, column-vectorization.
    # Independent implementation of the exact microscopic Lindbladian.
    N,M,q=4,3,1.7
    a=kron(diags(np.sqrt(np.arange(1,M+1)),1,shape=(M+1,M+1)),eye(N+1),format='csr')
    b=kron(eye(M+1),diags(np.sqrt(np.arange(1,N+1)*(1-np.arange(N)/N)),1,shape=(N+1,N+1)),format='csr')
    H=G*(a@b.conjugate().T+a.conjugate().T@b)
    D=(a.conjugate().T@a).tocsr(); I=eye(H.shape[0],format='csr')
    L=-1j*(kron(I,H)-kron(H.T,I))+KAPPA*(kron(a.conjugate(),a)-.5*kron(I,D)-.5*kron(D.T,I))
    rho=np.zeros((H.shape[0],H.shape[0]),complex)
    p=poisson.pmf(np.arange(M+1),q); p/=p.sum()
    rho[np.arange(M+1)*(N+1),np.arange(M+1)*(N+1)]=p
    y=expm_multiply(L*T,rho.ravel(order='F')).reshape(rho.shape,order='F')
    actual=np.real(np.diag(y)).reshape(M+1,N+1).sum(axis=1)
    compact=evolve(N,q,M)
    err=np.abs(actual-compact).max()
    print('independent product-space implementation max error',err,flush=True)
    assert err<1e-12

if __name__=='__main__':
    print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__,flush=True)
    independent_small_check()
    u,v,wa,wb=orbit()
    eta=abs(u)**2
    print('g,kappa,T,s',G,KAPPA,T,S,'u',u,'v',v,'wa',wa,'wb',wb,'eta',eta,flush=True)
    limit=2*norm.cdf(S**1.5*abs(np.real(np.conj(u)*wa))/abs(u))-1
    print('critical photon-count TV limit',limit,flush=True)
    assert 0<eta<1 and np.real(np.conj(u)*wa)>0
    for t in [.01,.02,.04]:
        w=orbit(T=t)[2].real
        ratio=w/(G**4*t**4/6)
        print('small-time coefficient ratio',t,ratio,flush=True)
        assert abs(ratio-1)<.04
    for N in [64,216,512]:
        q=S*N**(2/3)
        M=min(N,int(poisson.ppf(1-1e-10,q)))
        t0=time.monotonic()
        p=evolve(N,q,M,spin=True)
        h=evolve(N,q,M,spin=False)
        x=np.arange(M+1)
        h0=poisson.pmf(x,q*eta)
        tail=poisson.sf(M,q)
        assert .5*np.abs(h-h0).sum() <= tail+2e-10
        ca=abs(np.sqrt(q)*u+q**1.5/N*wa)**2
        pred=poisson.pmf(x,ca)
        tv=.5*np.abs(p-h).sum()
        approx=.5*(np.abs(p-pred).sum()+poisson.sf(M,ca))
        approx_tv=.5*(np.abs(h0-pred).sum()+abs(poisson.sf(M,q*eta)-poisson.sf(M,ca)))
        print('N',N,'q',q,'cap',M,'tail',tail,'TV exact',tv,'TV coherent approximation',approx_tv,'spin-to-trial count TV',approx,'seconds',time.monotonic()-t0,flush=True)
    om=np.sqrt(G**2-(KAPPA/4)**2)
    Td=np.arctan(4*om/KAPPA)/om
    ud,vd,wad,wbd=orbit(T=Td)
    assert abs(ud)<1e-11 and abs(wad)>0.1
    darklim=-np.expm1(-S**3*abs(wad)**2)
    print('dark-port time',Td,'u',ud,'wa',wad,'limit click probability',darklim,flush=True)
    for N in [64,216,512]:
        q=S*N**(2/3); M=min(N,int(poisson.ppf(1-1e-10,q)))
        p=evolve(N,q,M,T=Td,spin=True)
        h=evolve(N,q,M,T=Td,spin=False)
        assert h[1:].sum()<1e-10
        print('dark port N',N,'cap',M,'exact spin click',p[1:].sum(),'harmonic click',h[1:].sum(),flush=True)
    print('PASS: independent small model, orbit leading term, normalization, positivity tolerance, harmonic attenuation and dark-port checks',flush=True)
