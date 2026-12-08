"""Finite collision diagnostics for purified coherent trial, number projection,
loss gauge, and count localization. Piecewise phase controls, not Brownian samples.
Small N, exact Fock sectors; no asymptotic diamond optimization or certification.
"""
import sys, math
import numpy as np
import scipy
from scipy.linalg import expm
from scipy.integrate import solve_ivp, quad
from scipy.stats import poisson, binom
from collections import defaultdict

G=1.; T=1.4; K=3; dt=T/K; kap=.6; gam=.25
trans_o=np.exp(-kap*dt); trans_s=np.exp(-gam*dt)

def coeffs(N,step):
    j=np.arange(N)+1
    return G/np.sqrt(N)*np.exp(1j*(.17*j*(step+1)+.13*(-1.)**j*step))

def exact(N,n):
    # key: cavity photons, excited spin mask, optical bin occupations, atomic emission masks
    state={(n,0,(),()):1.+0j}
    for step in range(K):
        z=coeffs(N,step); grouped=defaultdict(dict)
        for (a,mask,o,l),v in state.items(): grouped[(o,l,a+mask.bit_count())][mask]=v
        after={}; cache={}
        for (o,l,k),x in grouped.items():
            if k not in cache:
                masks=[i for i in range(1<<N) if i.bit_count()<=k]; ix={v:i for i,v in enumerate(masks)}
                H=np.zeros((len(masks),len(masks)),complex)
                for i,mask in enumerate(masks):
                    a=k-mask.bit_count()
                    if a:
                        for j in range(N):
                            if not (mask>>j)&1:
                                r=ix[mask|(1<<j)]; val=z[j]*np.sqrt(a); H[r,i]+=val; H[i,r]+=val.conjugate()
                cache[k]=(masks,expm(-1j*dt*H))
            masks,U=cache[k]; v=U@np.array([x.get(mask,0.) for mask in masks]);
            for mask,amp in zip(masks,v):
                if abs(amp)>1e-16: after[(k-mask.bit_count(),mask,o,l)]=amp
        state=defaultdict(complex)
        for (a,mask,o,l),v in after.items():
            emit=mask
            while True:
                na=emit.bit_count(); stay=mask^emit; amp_s=trans_s**(stay.bit_count()/2)*(1-trans_s)**(na/2)
                for k in range(a+1):
                    amp_o=np.sqrt(math.comb(a,k)*trans_o**(a-k)*(1-trans_o)**k)
                    state[(a-k,stay,o+(k,),l+(emit,))]+=v*amp_s*amp_o
                if emit==0: break
                emit=(emit-1)&mask
    assert abs(sum(abs(v)**2 for v in state.values())-1)<1e-11
    return dict(state)

def trial(N,q):
    A=complex(np.sqrt(q)); phase=0.; integrated_residual=0.; loc=[np.array([[1.],[0.]],complex) for _ in range(N)]; out=[]
    for step in range(K):
        z=coeffs(N,step); d=2**step
        y0=np.r_[A,complex(phase),np.concatenate([v.ravel() for v in loc])]
        def rhs(t,y):
            a=y[0]; v=y[2:].reshape(N,2,d); s=np.sum(v[:,0,:].conj()*v[:,1,:],axis=1); eta=np.dot(z.conj(),s)
            w=z*a; dv=np.empty_like(v); dv[:,0,:]=-1j*w.conj()[:,None]*v[:,1,:]; dv[:,1,:]=-1j*w[:,None]*v[:,0,:]
            return np.r_[-1j*eta, np.real(a.conjugate()*eta),dv.ravel()]
        sol=solve_ivp(rhs,[0,dt],y0,rtol=2e-11,atol=2e-13,dense_output=True); assert sol.success
        def residual(t):
            v=sol.sol(t)[2:].reshape(N,2,d); s=np.sum(v[:,0,:].conj()*v[:,1,:],axis=1); p=np.sum(abs(v[:,1,:])**2,axis=1); V=np.maximum(0,p-abs(s)**2)
            assert np.max(V)<=4*G*T*(q/N)**2+1e-10
            return G*np.sqrt(np.mean(V))
        integrated_residual+=quad(residual,0,dt,epsabs=1e-9)[0]
        y=sol.y[:,-1]; A=y[0]; phase=y[1].real; v=y[2:].reshape(N,2,d); loc=[]
        for j in range(N):
            a=np.zeros((2,2*d),complex); a[0,:d]=v[j,0]; a[1,:d]=np.sqrt(trans_s)*v[j,1]; a[0,d:]=np.sqrt(1-trans_s)*v[j,1]; loc.append(a)
        out.append(np.sqrt(1-trans_o)*A); A*=np.sqrt(trans_o)
    alpha=np.array([A]+out); eta=float(np.vdot(alpha,alpha).real)
    E=np.array([1.]); moments=[]
    for v in loc:
        dist=np.zeros(K+2)
        for s in (0,1):
            for l in range(2**K): dist[s+l.bit_count()]+=abs(v[s,l])**2
        assert abs(dist.sum()-1)<2e-10
        idx=np.arange(len(dist)); mu=idx@dist; fac=(idx*(idx-1))@dist; moments.append((mu,fac)); E=np.convolve(E,dist)
    lam=sum(x[0] for x in moments); assert abs(eta+lam-q)<2e-9
    return alpha,phase,loc,E,np.array(moments),integrated_residual

def harmonic(N):
    u=np.zeros(N+1,complex); u[0]=1; out=[]
    for step in range(K):
        H=np.zeros((N+1,N+1),complex); z=coeffs(N,step); H[1:,0]=z; H[0,1:]=z.conj(); u=expm(-1j*dt*H)@u
        out.append(np.sqrt(1-trans_o)*u[0]); u[0]*=np.sqrt(trans_o); u[1:]*=np.sqrt(trans_s)
    return np.array([u[0]]+out)

def inner_project(state,alpha,phase,loc,q,n):
    po=poisson.pmf(n,q); lam=float(np.vdot(alpha,alpha).real); c=np.exp(1j*phase-lam/2); val=0j
    for (a,mask,o,l),v in state.items():
        f=c
        for k,z in zip((a,)+o,alpha): f*=z**k/np.sqrt(float(math.factorial(k)))
        for j in range(len(loc)):
            hist=sum(((em>>j)&1)<<s for s,em in enumerate(l)); f*=loc[j][(mask>>j)&1,hist]
        val+=v.conjugate()*f
    return val/np.sqrt(po)

def tv_discrete(p,r):
    d=max(len(p),len(r)); return .5*np.sum(abs(np.pad(p,(0,d-len(p)))-np.pad(r,(0,d-len(r)))))

print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
print('g,T,steps,kappa,gamma',G,T,K,kap,gam)
for N,q in [(2,1.),(3,2.),(4,3.)]:
    alpha,phase,loc,E,mom,res=trial(N,q); lo=float(np.vdot(alpha,alpha).real); le=q-lo; z=harmonic(N); beta=1-float(np.vdot(z,z).real)
    idx=np.arange(len(E)); ep=poisson.pmf(idx,le); tv=.5*(np.sum(abs(E-ep))+poisson.sf(len(E)-1,le)); stein=-np.expm1(-le)/le*np.sum(mom[:,0]**2+mom[:,1]); assert tv<=stein+2e-9
    # Gauge rotates inaccessible amplitude, making the scalar overlap real.
    optical=np.vdot(z,alpha/np.sqrt(q)); env=np.sqrt(beta*le/q); theta=np.arcsin(-optical.imag/env); overlap=optical+env*np.exp(1j*theta); assert abs(overlap.imag)<1e-12 and -1e-12<=overlap.real<=1+1e-12
    agg=0.; worst=0.; count_tv=0.; loc_bound=0.; max_stein_ratio=tv/stein
    for n in range(6):
        exact_n=exact(N,n); pn=poisson.pmf(n,q); cond=np.array([poisson.pmf(n-l,lo)*E[l]/pn for l in range(n+1)]); norm=cond.sum()
        ip=inner_project(exact_n,alpha,phase,loc,q,n); err2=max(0.,1+norm-2*ip.real); agg+=pn*err2; worst=max(worst,np.sqrt(err2))
        # Product-trial isometry difference squared; Hellinger <= weighted L1.
        target=binom.pmf(np.arange(n+1),n,le/q); h2=np.sum((np.sqrt(cond)-np.sqrt(target))**2)
        hbound=2*tv*np.max(poisson.pmf(np.arange(n+1),lo))/pn
        assert h2<=hbound+2e-9
        # Exact environment count, and random shifted sqrt-number windows.
        pe=np.zeros(n+1)
        for (a,mask,o,l),v in exact_n.items(): pe[mask.bit_count()+sum(s.bit_count() for s in l)]+=abs(v)**2
        harm=binom.pmf(np.arange(n+1),n,beta); t=tv_discrete(pe,harm); count_tv=max(count_tv,t)
        Kwin=2.; dist=np.minimum(1,abs(np.sqrt(np.arange(n+1)/beta)-np.sqrt(n))/Kwin)
        mis=pe@dist; ideal=harm@dist; assert mis<=ideal+t+1e-12 and ideal<=np.sqrt((1-beta)/beta)/Kwin+1e-12
        loc_bound=max(loc_bound,mis)
        assert 2*(1-overlap.real**n)<=2*n*(1-overlap.real)+1e-11
    bound=G*T*np.sqrt(q/N); assert np.sqrt(agg)<=res+2e-8 and res<=bound+2e-8
    print(f'N={N} q={q:g} beta={beta:.8f} projected_partial_residual={np.sqrt(agg):.8f} integrated_residual={res:.8f} crude_bound={bound:.8f} max_sector_error={worst:.8f} env_TV={tv:.8f} stein_bound={stein:.8f} max_Fock_count_TV={count_tv:.8f} max_window_mismatch={loc_bound:.8f}')
# Abstract rare-multicount example: actual convolution of independent variables.
for N,q in [(128,8.),(512,16.),(2048,32.)]:
    e=q/N; p=np.array([1-e-.2*e**2,e,.2*e**2]); mu=p[1]+2*p[2]; fac=2*p[2]; E=np.array([1.])
    for _ in range(N): E=np.convolve(E,p)
    lam=N*mu; tv=.5*(np.sum(abs(E-poisson.pmf(np.arange(len(E)),lam)))+poisson.sf(len(E)-1,lam)); b=-np.expm1(-lam)/lam*N*(mu**2+fac); assert tv<=b+1e-12
    print(f'rare_counts N={N} q={q:g} TV={tv:.9f} Stein={b:.9f} TV/e={tv/e:.9f}')
print('PASS: 18 exact Fock-sector comparisons, 3 purified product trials, 18 Hellinger and loss-window checks, 3 rare-count convolution checks')
