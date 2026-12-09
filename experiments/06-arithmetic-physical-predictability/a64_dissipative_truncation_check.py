import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
import json

def run():
    rng=np.random.default_rng(20261208)
    max_gram=0.; max_derivative=0.; max_energy=0.; max_dnorm=0.; max_control_ratio=0.; cases=0
    for k in range(12):
        n=7; gamma=.1+.1*k
        E=np.sort(rng.uniform(-1,1,n)); a=rng.uniform(.1,1,n); a=a/np.linalg.norm(a)
        J=np.diag(E); P=np.outer(a,a); L=-1j*J-gamma*P/2
        # A genuinely finite reverse path with terminal unit memory, not a weak-null infinite path.
        Jext=np.diag(np.r_[E,0.]); Pext=np.zeros((n+1,n+1));Pext[:n,:n]=P
        def K(t):
            b=.22*np.exp(1j*(.7*t+k*.1)); H=np.zeros((n+1,n+1),complex)
            H[:n,n]=b*a; H[n,:n]=np.conj(b)*a; H[n,n]=.13*np.sin(t)
            return H
        def rhs(t,y): return (-1j*(Jext+K(t))+gamma*Pext/2)@y
        end=4.5; y0=np.zeros(n+1,complex);y0[-1]=1
        sol=solve_ivp(rhs,[end,0],y0,rtol=2e-11,atol=2e-13,dense_output=True).sol
        T=np.array([.8,1.9,3.4,4.2]); snaps=[sol(t)[:n] for t in T]; N=len(T)
        def Y(i,s): return expm(L.conj().T*(T[i]-s))@snaps[i] if s<T[i] else np.zeros(n,complex)
        # Loss-record Gram matrices via quadrature, exact identity derived in text.
        from scipy.integrate import quad_vec
        V=np.empty((N,N),complex)
        for i in range(N):
            for j in range(N):
                ti=min(T[i],T[j]); v=quad_vec(lambda s: np.conj(np.vdot(a,Y(i,s)))*np.vdot(a,Y(j,s)),0,ti,epsabs=1e-11,epsrel=1e-11)[0]
                V[i,j]=np.vdot(Y(i,0),Y(j,0))+gamma*v
                if i==j:max_energy=max(max_energy,abs(V[i,i]-np.vdot(snaps[i],snaps[i])))
        rho=.4
        for s in [.15,.65,1.1,1.7,2.1,3.1,3.9,4.3]:
            active=np.flatnonzero(T>s); q=len(active)/N; lam=rho*q
            Z=sum((Y(i,s) for i in active),np.zeros(n,complex))/N
            z=np.vdot(a,Z); y=sol(s); D=lam*y[:n]-rho*Z; p=np.vdot(a,D)
            # Pointwise norm of average correction in state+future loss record.
            obs=quad_vec(lambda t: abs(sum(np.vdot(a,Y(i,t)) for i in active)/N)**2,s,max(s,T[-1]),epsabs=1e-10,epsrel=1e-10,points=[t for t in T if s<t<T[-1]])[0]
            exact=np.sum(V[np.ix_(active,active)]).real/N**2
            gram=abs(np.vdot(Z,Z).real+gamma*obs-exact);max_gram=max(max_gram,gram)
            dt=1e-5
            def Dfun(t):
                ac=np.flatnonzero(T>t); return rho*(len(ac)*sol(t)[:n]-sum((Y(i,t) for i in ac),np.zeros(n,complex)))/N
            alpha=np.vdot(a,(-1j*K(s)@y)[:n]); derivative=(-1j*J+gamma*P/2)@D+lam*a*alpha
            der=np.linalg.norm((Dfun(s+dt)-Dfun(s-dt))/(2*dt)-derivative);max_derivative=max(max_derivative,der)
            # Direct target memory and minimum Hermitian control cost for finite example.
            loss=quad_vec(lambda t:abs(np.vdot(a,Dfun(t)))**2,s,max(s,T[-1]),epsabs=1e-10,epsrel=1e-10,points=[t for t in T if s<t<T[-1]])[0]
            r2=1-np.vdot(D,D).real-gamma*loss
            assert r2>0
            r=np.sqrt(r2); G=np.hypot(abs(lam*alpha),np.real(np.conj(p)*lam*alpha)/r)/np.hypot(abs(p),r)
            ratio=G/np.linalg.norm(K(s),2);max_control_ratio=max(max_control_ratio,ratio)
            assert ratio<=1+1e-9
            max_dnorm=max(max_dnorm,np.linalg.norm(D));cases+=1
    assert max_gram<1e-8 and max_energy<1e-8 and max_derivative<1e-8
    clip=[]
    for M in [1,8,64,512,4096]:
        x=(1/(4*M))**(4/3)
        mass=x**.25
        norm2=M*M*x+.125*(x**(-.5)-1)
        clip.append(dict(cap=M,high_density_mass=mass,clipped_L2_squared=norm2))
    return dict(status='PASS',seed=20261208,finite_paths=12,cut_cases=cases,max_augmented_gram_residual=max_gram,max_correction_energy_residual=max_energy,max_differentiation_residual=max_derivative,max_truncated_chain_norm=max_dnorm,max_control_ratio=max_control_ratio,unbounded_density_clipping=clip,scope='Finite spectral grid reverse paths and backward dissipative corrections, numerical quadrature and finite differences. Does not establish infinite weak convergence, general no-gap, effective Hilbert transform, or independent proof. Clipping formula analytic decimal evaluation.')
if __name__=='__main__':print(json.dumps(run(),indent=2))
