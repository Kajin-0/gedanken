import math
import numpy as np
from mpmath import iv
from scipy.linalg import eigh_tridiagonal

# Directed interval calculation of two-sample Gram eigenvalue.
iv.dps=50
x=iv.mpf(3)/2; a=iv.mpf(11)/10
budget=(1/a**2+1/(a*iv.sqrt(x*x+a*a)))/20
min_lower=1.
for i in range(200):
    # Exact rational endpoints (multiples of 1/200).
    s=iv.mpf([str((200+i)/200),str((201+i)/200)])
    A=x*x-a*a-4*s*s; B=2*x*a; R=iv.sqrt(A*A+B*B)
    p=iv.sqrt((R+A)/2); q=iv.sqrt((R-A)/2); den=(x+p)**2+(a+q)**2
    lam=2*(a+q)/(a*den)-2/(iv.sqrt(den)*iv.sqrt(x*x+a*a))
    assert lam.a>iv.mpf('0.09')
    min_lower=min(min_lower,float(lam.a))
assert budget.b<iv.mpf('0.066')
print('interval bins',200,'small eigenvalue lower (display)',min_lower,'budget upper (display)',float(budget.b))

# Check exact semicircle Gram identity against positive quadrature.
maxerr=0.; count=0; minratio=1e300
for s in np.linspace(1,2,21):
    for k in range(2,9):
        w=np.linspace(-1,1,k)+1.1j
        g=2/(w+np.sqrt(w-2*s)*np.sqrt(w+2*s))
        G=(g[:,None]-g.conj()[None,:])/(w.conj()[None,:]-w[:,None])
        T=g[:,None]*g.conj()[None,:]; Q=T/(1-s*s*T)
        err=np.max(abs(G-Q)); maxerr=max(maxerr,err); count+=1
        e=np.linalg.eigvalsh(G); bound=1/(36*k*(80*math.e)**(2*(k-1)))
        assert e[0]>bound
        minratio=min(minratio,e[0]/bound)
print('Gram cases',count,'max discrepancy',maxerr,'minimum numerical eigenvalue / conservative bound',minratio)

# Finite positive quadrature via scalar Lanczos, fully reorthogonalized.
def gauss(y,p,k):
    if len(y)<=k:return y,p
    mass=p.sum(); q=np.sqrt(p/mass); old=[]; diag=[]; off=[]
    for j in range(k):
        old.append(q.copy()); v=y*q; alpha=q@v; diag.append(alpha); v-=alpha*q
        for _ in range(2):
            for u in old:v-=u*(u@v)
        if j==k-1:break
        beta=np.linalg.norm(v)
        if beta<1e-15:break
        off.append(beta);q=v/beta
    e,U=eigh_tridiagonal(diag,off)
    return e,mass*U[0]**2

def compress(y,p,k):
    idx=np.clip(np.floor((y+5)/.1).astype(int),0,99);out=[]
    for j in range(100):
        mask=(abs(y)<=5)&(idx==j)
        if mask.any():out.append(gauss(y[mask],p[mask],k))
    for mask in (y<-5,y>5):
        if mask.any():out.append(gauss(y[mask],p[mask],2))
    return np.concatenate([a for a,b in out]),np.concatenate([b for a,b in out])

maxmom=0.; maxerr=0.; count=0; maxnodes=0; nfreq=0
# Synthetic semicircle and rare satellites, not actual interacting-chain spectra.
for s in [.2,1.,2.]:
  for V in [32.,128.,512.]:
    theta=np.pi*(np.arange(2048)+.5)/2048; y=2*s*np.cos(theta); p=np.sin(theta)**2;p/=p.sum()
    tail=np.array([-.3*V,.5*V,1.5*V]); tw=np.array([.3,.2,.1])/V**2; y=np.r_[y,tail];p=np.r_[p*(1-tw.sum()),tw]
    for k in [2,3,5]:
        Y,P=compress(y,p,k);assert min(P)>0;assert len(P)<=100*k+6
        mom=max(abs(P@Y**j-p@y**j)/max(1,abs(p@y**j)) for j in range(3));assert mom<1e-10
        w=np.r_[np.linspace(-8,8,151)+.2j, np.linspace(-8,8,151)+1.1j, 1j*np.geomspace(.2,100,31),tail+.2j]
        G=np.sum(p/(w[:,None]-y),axis=1);C=np.sum(P/(w[:,None]-Y),axis=1);err=max(abs(C/G-1));assert err<5*.5**(2*k)+1e-10
        maxmom=max(maxmom,mom);maxerr=max(maxerr,err);maxnodes=max(maxnodes,len(P));count+=1;nfreq+=len(w)
print('synthetic quadrature cases',count,'samples',nfreq,'max moment error',maxmom,'max sampled relative error',maxerr,'max nodes',maxnodes)
