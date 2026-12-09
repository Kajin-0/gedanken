import numpy as np
from datetime import datetime, timezone
import sys, hashlib
rng=np.random.default_rng(20261208)
# F(t,w)=diag(t^2,Choi(w)); rotating rank-deficient non-SOS example.
def F(x):
    t=x[0]; w=x[1:]; A=-np.outer(w,w); A[np.diag_indices(3)]=w*w+np.roll(w*w,1)
    M=np.zeros((4,4)); M[0,0]=t*t; M[1:,1:]=A; return M
max_decomp=0.; max_hom=0.; min_res=0.; cases=0
for tau in [1e-2,1e-4,1e-6,1e-8]:
    for _ in range(100):
        e=np.r_[1.,np.sqrt(tau)*rng.normal(size=3)]; e/=np.linalg.norm(e)
        eig,U=np.linalg.eigh(F(e)); P=U[:,eig>=tau]; Q=U[:,eig<tau]; k=P.shape[1]; A0=P.T@F(e)@P; av,au=np.linalg.eigh(A0); inv=(au/np.sqrt(av))@au.T; root=(au*np.sqrt(av))@au.T
        def chart(x):
            f=F(x); A=P.T@f@P; B=Q.T@f@P; D=Q.T@f@Q; V=B@inv; U0=inv@A@inv
            ev,eu=np.linalg.eigh(U0); rt=(eu*np.sqrt(ev))@eu.T; it=(eu/np.sqrt(ev))@eu.T
            L=P@root@rt+Q@V@it; S=Q@(D-V@it@it@V.T)@Q.T
            return L,S
        x=e+.01*np.sqrt(tau)*rng.normal(size=4); L,S=chart(x); c=rng.uniform(.2,4.); L2,S2=chart(c*x)
        err=np.linalg.norm(L@L.T+S-F(x))/max(np.linalg.norm(F(x)),1e-12); max_decomp=max(max_decomp,err)
        err2=max(np.linalg.norm(L2-c*L),np.linalg.norm(S2-c*c*S))/max(1,np.linalg.norm(L2),np.linalg.norm(S2)); max_hom=max(max_hom,err2); min_res=min(min_res,np.linalg.eigvalsh(S).min()); assert err<1e-9 and err2<1e-9 and min_res>-1e-10; cases+=1
print('rank-changing charts',cases,'max decomposition error',max_decomp,'max homogeneity error',max_hom,'min residual eigenvalue',min_res)
# Phase-aligned real estimator: first derivative at real signal is Re noise.
worst=0.; ntest=0
for a in [.001,.01,.1,1.,4.]:
    e=np.array([1.,0.,0.,0.]); u=a*np.array([1.,.02,-.03,.01])
    for frac in [1e-1,1e-2,1e-3,1e-4]:
        for _ in range(100):
            h=rng.normal(size=4)+1j*rng.normal(size=4); h*=frac*a/np.linalg.norm(h); z=u+h
            v=(z*np.conj(z[0])/abs(z[0])).real; rem=np.linalg.norm(v-u-h.real); ratio=rem*a/np.linalg.norm(h)**2; worst=max(worst,ratio); assert ratio<5; ntest+=1
print('phase-aligned estimator remainder cases',ntest,'max scaled ratio',worst)
# Carrier phase distribution, numerical check of weighted second moments; finite samples, not tail certification.
for N in [100,1000,10000,1000000]:
    G=(rng.normal(size=200000)+1j*rng.normal(size=200000))/np.sqrt(2)
    phi=np.angle(np.sqrt(N)+G); J=np.sqrt(N)/10; m=np.mean(phi**2*np.exp(2*J*abs(phi))); assert N*m<2
    print('carrier N',N,'weighted phase moment times N',N*m)
# Asymptotic rate bookkeeping for T=(log s)^8, N>=T^2/4, tau=N^-1/4.
for l in [4,8,16,32,64,128]:
    N=l**16/4; tau=N**(-.25); T=l**8; J=1+T*np.sqrt(l)+T*T; L=np.ceil(T*J*np.sqrt(l)); K=np.ceil(J*J)
    vals=(l*N**(-.125),l*tau*l*l,l*T*T*J*J/L**2)
    assert max(vals)<3
    print('log s',l,'normalized occupied, far phase, near phase proxies',*vals,'log width',np.log(L+K))
print('completed',datetime.now(timezone.utc).isoformat(),'Python',sys.version.split()[0],'NumPy',np.__version__)
