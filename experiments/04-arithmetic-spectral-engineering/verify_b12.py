"""Finite-window driven-ladder, Dicke-spin and geometric port diagnostics.
Not a full Maxwell simulation or independent proof. Exact finite master equations
with numerical ODE integration; selected-mode normally ordered correlation via QRT.
"""
import math
import numpy as np
from scipy.sparse import csr_matrix, eye, kron
from scipy.integrate import solve_ivp
from scipy.stats import poisson


def ops(a):
    a=csr_matrix(a,dtype=complex); ad=a.getH(); d=a.shape[0]; I=eye(d,format='csr',dtype=complex)
    L=lambda X:kron(I,X,format='csr'); R=lambda X:kron(X.T,I,format='csr')
    def diss(C):
        Q=C.getH()@C
        return kron(C.conjugate(),C,format='csr')-(L(Q)+R(Q))/2
    return a,ad,L,R,diss

def row(O): return np.asarray(O.toarray().T).reshape(-1,order='F')

def response_ladder(K,G,Ar,sstar):
    B=1+G; tdrive=1/(16*math.sqrt(1+sstar)); s=sstar*tdrive
    h=B*math.sqrt(s/Ar)
    assert h*h <= K*B*B*tdrive/1024*(1+1e-12)
    a,ad,L,R,diss=ops(np.diag(np.sqrt(np.arange(1,K+1)),1)); Q=ad@a; d=K+1; n=d*d
    W=G*diss(a)+h*(L(ad-a)-R(ad-a)); v0=np.zeros(n,complex); v0[0]=1
    # u(t)=h * integral exp(-G(t-s)/2) ds. Fixed normalized temporal mode.
    u=lambda t: 2*h/G*(-np.expm1(-G*t/2))
    # stable exact integral of (1-exp(-G t/2))^2 from 0 to 1, use quad for small G
    from scipy.integrate import quad
    norm=math.sqrt(quad(lambda t:u(t)**2,0,1,epsabs=1e-12)[0]); v=lambda t:u(t)/norm
    ra,rad,rq,ri=row(a),row(ad),row(Q),row(eye(d,format='csr',dtype=complex)); la=L(a)
    # Z(t)=integral_0^t v(s)e^{W(t-s)}(a-u(s))rho(s) ds.
    # Last two entries: selected displaced photon count via QRT, integrated material discrepancy.
    def ode(t,Y):
        rho=Y[:n]; Z=Y[n:2*n]; ut=u(t); vt=v(t)
        out=np.empty_like(Y); out[:n]=W@rho; out[n:2*n]=W@Z+vt*(la@rho-ut*rho)
        out[-2]=2*Ar*vt*np.real((rad-ut*ri)@Z)
        out[-1]=Ar*np.real(rq@rho-ut*(ra+rad)@rho+ut*ut*(ri@rho))
        return out
    Y0=np.r_[v0,np.zeros(n+2,complex)]
    sol=solve_ivp(ode,[0,1],Y0,method='BDF',rtol=3e-9,atol=2e-12)
    assert sol.success,sol.message
    F=float(sol.y[-2,-1].real); Bnd=float(sol.y[-1,-1].real)
    eps=(K+1)*(9*math.e*tdrive/1024)**K
    assert abs(np.trace(sol.y[:n,-1].reshape(d,d,order='F'))-1)<1e-7
    assert -1e-5<=F<=Bnd+1e-5
    assert Bnd<=s*(12*eps+9*eps*eps)+1e-5
    assert Bnd<.01
    return sstar,s,Ar*norm**2,F,Bnd,sol.nfev

# Strongly active saturation: sstar at maximum allowed weak-drive scale for each ladder.
for K,G,Ar in [(1,.2,.1),(1,100,.5*100),(1,1e5,5e4),(1,1e7,5e6),(2,1e4,5e3),(4,100,50)]:
    sstar=K*Ar/1024
    a=response_ladder(K,G,Ar,sstar)
    print('ladder K=%d G=%g sstar=%.6g actual_s=%.6g ideal_mode_mean=%.6g displaced_mode=%.9g integrated_bound=%.9g nfev=%d'%((K,G)+a))
print('PASS 6 selected-mode QRT and integrated discrepancy checks')

# Photon count decoder for ideal coherent states, followed by an arbitrary TV perturbation.
# sqrt(count) nearest grid, spacing 8. Test exact Poisson tails (not output-state simulation).
maxerr=0
for Amax in [16,64,256,1024]:
    A=np.arange(0,Amax+1,8,dtype=float); mids=(A[:-1]+A[1:])/2
    edges=np.floor(mids*mids).astype(int); lo=np.r_[-1,edges]; hi=np.r_[edges,np.inf]
    err=1-(poisson.cdf(hi,A*A)-poisson.cdf(lo,A*A)); maxerr=max(maxerr,float(err.max()))
    assert err.max()<1/16
    print(f'Poisson decoder Amax={Amax} codewords={len(A)} max_error={err.max():.9g}')
print(f'PASS Poisson spacing diagnostics max error={maxerr:.9g}')

# Spin model: symmetric sector if local loss is absent; full tensor-product space with local loss.
def spin_check(N,Gc,z,theta,local):
    if local:
        d=2**N; low=np.array([[0,1],[0,0]],complex); I=np.eye(2)
        ss=[]
        for i in range(N):
            q=np.array([[1.]],complex)
            for j in range(N): q=np.kron(q,low if i==j else I)
            ss.append(csr_matrix(q))
        A=sum(ss)/math.sqrt(N); Q=sum(s.getH()@s for s in ss)
    else:
        d=N+1; A=csr_matrix(np.diag(np.sqrt(np.arange(1,N+1)*(N-np.arange(1,N+1)+1)/N),1)); Q=csr_matrix(np.diag(np.arange(d,dtype=float)))
    a,ad,L,R,diss=ops(A); G=Gc+z; B=1+G; h=B*math.sqrt(N)*theta
    W=Gc*diss(a)+h*(L(ad-a)-R(ad-a))
    if local:
        for sig in ss: W=W+z*diss(sig)
    rq=row(Q); rf=row(ad@a); ra=row(a); rqa=row(Q@a); n=d*d
    # Verify exact operator identity, including ordering of Q a and local decay.
    adj_a=ra@W; expected=-(G/2)*ra+(Gc/N)*rqa+h*(row(eye(d,format='csr'))-2*rq/N)
    assert np.max(abs(adj_a-expected))<1e-9*max(1,G,h)
    def ode(t,Y):
        rho=Y[:n]; out=np.empty_like(Y); out[:n]=W@rho; out[n:]=[np.real(rq@rho),np.real(rf@rho),np.real(ra@rho)]
        return out
    Y0=np.zeros(n+3,complex);Y0[0]=1
    sol=solve_ivp(ode,[0,1],Y0,method='BDF',rtol=2e-9,atol=1e-13)
    assert sol.success,sol.message
    nq,f,alpha=sol.y[-3:,-1].real
    assert nq>=-1e-10 and f>=-1e-10 and f<=nq+1e-8
    # the restricted proof applies at theta <=1e-5; larger theta runs illustrative only.
    if theta<=1e-5:
        assert nq<=640*h*h/B**2+1e-9
        assert alpha>=h/(8*B)-1e-9
    return nq/(h/B)**2, f/(h/B)**2,alpha/(h/B)
for N,Gc,z,theta,loc in [(1,.05,0,1e-5,False),(8,1,0,1e-5,False),(32,100,0,1e-5,False),(16,1000,0,.01,False),(2,10,5,1e-5,True),(3,1,10,1e-5,True),(3,.1,.05,1e-5,True),(3,100,.01,.01,True)]:
    vals=spin_check(N,Gc,z,theta,loc)
    print(f'spin N={N} Gc={Gc:g} z={z:g} theta={theta:g} local={loc} ratios n,f,alpha='+','.join(f'{v:.8g}' for v in vals))
print('PASS 8 spin operator identities and finite-window evolution checks (2 outside proved small-drive scope)')

# Gram/geometry check by angular quadrature. z-directed equal dipoles, atoms along x.
from numpy.polynomial.legendre import leggauss
zz,ww=leggauss(64); phi=np.arange(128)*2*np.pi/128
nx=np.sqrt(1-zz[:,None]**2)*np.cos(phi)[None,:]
w=np.broadcast_to((3/(8*np.pi))*(1-zz[:,None]**2)*ww[:,None]*(2*np.pi/128),nx.shape).ravel()
for kR in [.001,.01,.1,.5]:
    pos=np.linspace(-kR,kR,8); W=np.exp(1j*nx.ravel()[:,None]*pos[None,:])*np.sqrt(w[:,None]); Gamma=W.conj().T@W
    N=len(pos); bright=np.ones(N)/np.sqrt(N); dark=np.trace(Gamma).real-(bright@Gamma@bright).real
    assert np.max(abs(np.diag(Gamma)-1))<1e-12 and dark<=N*kR*kR+1e-12
    print(f'geometry kR={kR:g} dark trace/(N*(kR)^2)={dark/(N*kR*kR):.9g}')
print('PASS 4 free-space angular Gram diagnostics')
