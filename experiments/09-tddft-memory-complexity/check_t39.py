import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq
from itertools import combinations
import scipy, platform

def deform(lam,p,mass,V):
    p=p/p.sum(); m=p@lam; var=p@((lam-m)**2)
    delta=V**-8
    if var<=delta*m*m/(1-delta): return None
    def high(omega):
        ell=omega**2; mh=(m-delta*ell)/(1-delta)
        vh=(var-delta/(1-delta)*(m-ell)**2)/(1-delta)
        assert vh>0
        return mh+np.sqrt(vh/var)*(lam-m)
    def cov(t):
        omega=t*delta*mass; hh=high(omega); assert hh.min()>0
        return (1-delta)*mass/2*np.sum(p/np.sqrt(hh))+1/(2*t)-.5
    assert cov(1)>0 and cov(2)<0
    t=brentq(cov,1.,2.,xtol=1e-14); omega=t*delta*mass
    l=np.r_[high(omega),omega**2]; w=np.r_[(1-delta)*p,delta]
    covweights=mass*w/np.sqrt(l) # twice equal-time covariance
    assert abs(covweights.sum()-1)<2e-12
    mom=max(abs(w@(l**k)-p@(lam**k))/max(1,abs(p@(lam**k))) for k in range(3))
    assert mom<2e-12
    zz=np.r_[V+np.linspace(-8,8,101)+1j,np.linspace(0,3*V,111)+1j,1j*np.geomspace(1,4*V,31)]
    G=np.sum(p/(zz[:,None]**2-lam),axis=1); H=np.sum(w/(zz[:,None]**2-l),axis=1)
    err=max(abs(H/G-1))
    return l,w,covweights,mom,err,t

def fourier(L):
    j=np.arange(L); modes=[np.ones(L)/np.sqrt(L)]; qs=[0]
    for k in range(1,L//2):
        modes.extend([np.sqrt(2/L)*np.cos(2*np.pi*k*j/L),np.sqrt(2/L)*np.sin(2*np.pi*k*j/L)]);qs.extend([k,k])
    modes.append((-1.)**j/np.sqrt(L));qs.append(L//2)
    return np.array(modes),qs

def reference(L,c,spec):
    Q,qs=fourier(L); N=L//2; K=max(len(spec[k][0]) for k in spec)
    n=L*K; h=np.zeros((n,n)); g=np.kron(Q[0],np.eye(K)[0]); exc=[]; energies=[]
    for q,phi in zip(qs,Q):
        if q==0:
            for j in range(1,K):
                v=np.kron(phi,np.eye(K)[j]);h+=np.outer(v,v);exc.append(v);energies.append(1.)
            continue
        lam,cw=spec[q]; a=np.zeros(K);a[:len(cw)]=np.sqrt(cw);a/=np.linalg.norm(a)
        e0=np.eye(K)[0]; d=e0-a; U=np.eye(K) if np.linalg.norm(d)<1e-14 else np.eye(K)-2*np.outer(d,d)/(d@d)
        assert np.max(abs(U[0]-a))<1e-12
        e=np.ones(K);e[:len(lam)]=np.sqrt(lam)
        for j in range(K):
            v=np.kron(phi,U[:,j]);h+=e[j]*np.outer(v,v);exc.append(v);energies.append(e[j])
    ex=np.array(exc).T; e=np.array(energies); W=np.sqrt(N)*(g[:,None]*ex).reshape(L,K,-1).sum(axis=1)
    M=(W*(2*e))@W.T; C=W@W.T; G=2*np.eye(L)-np.roll(np.eye(L),1,axis=0)-np.roll(np.eye(L),-1,axis=0)
    masserr=np.max(abs(M-c*G)); coverr=np.max(abs(C-.5*(np.eye(L)-np.ones((L,L))/L)))
    P=np.outer(g,g); Pfull=N*P # multiplied copy contributions, not a projector for single copy
    ww=-2*N*h*P; labs=np.repeat(np.arange(L),K); A=np.zeros((L,L))
    for i in range(L):
        for j in range(L): A[i,j]=ww[np.ix_(labs==i,labs==j)].sum()
    np.fill_diagonal(A,0); Mdc=np.diag(A.sum(axis=1))-A
    dcerr=np.max(abs(Mdc-c*G)); rhoerr=np.max(abs(N*(g*g).reshape(L,K).sum(axis=1)-.5))
    eigerr=np.max(abs(h@ex-ex*e)); ortherr=np.max(abs(ex.T@ex-np.eye(n-1)))
    assert max(masserr,coverr,dcerr,rhoerr,eigerr,ortherr)<2e-10
    # compare each mode to prescribed response on actual explicit transition vectors
    z=3+1j; Chi=(W*(2*e/(z*z-e*e)))@W.T
    expected=np.zeros((L,L),complex)
    for q,phi in zip(qs,Q):
        if q==0:continue
        lam,cw=spec[q]; expected+=np.outer(phi,phi)*np.sum(cw*np.sqrt(lam)/(z*z-lam))
    resp=np.max(abs(Chi-expected));assert resp<2e-10
    return L*N*K,masserr,coverr,dcerr,rhoerr,eigerr,ortherr,resp,min(e)

rows=[]; physical=[]; misses=[]; refs=[]
for L in [6,10,18]:
    for V in [8.,16.,32.,64.]:
        c=2/V; spec={}
        for q in range(1,L//2):
            h=2*np.cos(2*np.pi*q/L); y=np.array([-max(.2,abs(h)),0,max(.2,abs(h))]);p=np.array([.25,.5,.25]); lam=V*V+2*V*y; mass=c*4*np.sin(np.pi*q/L)**2
            d=deform(lam,p,mass,V);assert d is not None
            l,w,cw,me,err,t=d;rows.append((me,err));spec[q]=(l,cw)
        mass=c*4;spec[L//2]=(np.array([mass**2]),np.array([1.]))
        refs.append(reference(L,c,spec))
for L in [6,10]:
    basis=[sum(1<<i for i in co) for co in combinations(range(L),L//2)]; ix={x:i for i,x in enumerate(basis)};occ=np.array([[(x>>i)&1 for i in range(L)] for x in basis]); U=np.sum(occ*np.roll(occ,-1,axis=1),axis=1);K=np.zeros((len(basis),len(basis)))
    for a,x in enumerate(basis):
        for i in range(L):
            j=(i+1)%L
            if occ[a,i]!=occ[a,j]: K[ix[x^(1<<i)^(1<<j)],a]=1
    for V in [16.,32.,64.]:
        e,Q=eigh(V*np.diag(U)-K);g=Q[:,0];omega=e-e[0];c=g@(K@g)/L;spec={};ok=True
        for q in range(1,L//2):
            phase=2*np.pi*q/L; G=4*np.sin(phase/2)**2; v=(occ@np.exp(1j*phase*np.arange(L)))*g/np.sqrt(L*G);p=2*omega*abs(Q.T@v)**2/c;mask=(p>1e-20)&(omega>V/4)
            assert abs(p[mask].sum()-1)<1e-8
            lam=omega[mask]**2;p=p[mask];mass=c*G;d=deform(lam,p,mass,V)
            if d is None: misses.append((L,V,q));ok=False;continue
            l,w,cw,me,err,t=d;physical.append((me,err));spec[q]=(l,cw)
        if ok:
            spec[L//2]=(np.array([(4*c)**2]),np.array([1.]));refs.append(reference(L,c,spec))
print('versions',platform.python_version(),np.__version__,scipy.__version__)
print('synthetic channel cases',len(rows),'max moment',max(r[0] for r in rows),'max sampled error',max(r[1] for r in rows))
print('microscopic channel cases',len(physical),'max moment',max(r[0] for r in physical),'max sampled error',max(r[1] for r in physical),'reserve failures',misses)
print('explicit reference cases',len(refs),'max orbitals',max(r[0] for r in refs),'mass cov doublecomm density eigen orth response max',np.max(np.array(refs)[:,1:8],axis=0),'min constructed gap',min(r[8] for r in refs))
