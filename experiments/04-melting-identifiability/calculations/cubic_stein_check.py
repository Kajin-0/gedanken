import numpy as np
from math import sqrt,log
from scipy.integrate import quad
from scipy.linalg import null_space
from scipy.special import roots_hermitenorm,logsumexp

KB=8.617333262145e-5; T=1687.; UNIT=3*KB*T*1000

def frame(N,edges):
    D=np.zeros((len(edges),N))
    for e,(i,j) in enumerate(edges): D[e,i]=1;D[e,j]=-1
    S=null_space(np.ones((1,N)));H=(D@S).T@(D@S)
    U=D@S@np.linalg.inv(np.linalg.cholesky(H).T)
    return U

def sums(L,d=3):
    q=2*np.pi*np.fft.fftfreq(L)
    ds=[np.exp(1j*x)-1 for x in np.meshgrid(*([q]*d),indexing='ij',sparse=True)]
    den=sum(abs(x)**2 for x in ds);den[(0,)*d]=1
    s2=s3=s4=0.
    for u in ds:
        for v in ds:
            C=np.fft.ifftn(u*v.conj()/den).real
            s2+=np.sum(C**2);s3+=np.sum(C**3);s4+=np.sum(C**4)
    return s2,s3,s4

def bounds(c,nn,mm,s3,s4,tau,rho): # per site; nn=n/N, mm=M/N
    a=1-rho/3; gamma=sqrt(tau*rho);r=2/(1+sqrt(1+12*tau*c));g=gamma*r**1.5;t=tau*r*r
    J=nn*(r-1-log(r))/2+3*t*mm*c*c/4
    variance=2*g*g*s3/3+1.5*t*t*s4
    fisher=(2*g*g*s3+6*t*t*s4)/(2*r*a)
    def kernel(s):
        k=1-s+s*r*a;v=c/k
        D3=2*abs(g)*3**.25*sqrt(v);D4=3*t*(105**.25*v+c)
        gradW=abs(g)*sqrt(3)*v+t*(sqrt(15)*v**1.5+3*c*sqrt(v))
        gradA=2*sqrt(3*c/k)*(D3+D4)*(D3/3+D4/4)
        return .5*(1-s*s)*mm*gradW*gradA/k
    rem=quad(kernel,0,1,epsabs=1e-14,epsrel=1e-11)[0]
    low=J-fisher;high=J;center=J-variance/2
    return J,variance,fisher,center,rem,max(low,center-rem),min(high,center+rem),r

def gh(U,tau,rho,order,r,lam):
    N=U.shape[1]+1;M=U.shape[0];c=(N-1)/M;g=sqrt(tau*rho)*r**1.5;t=tau*r*r
    z,w=roots_hermitenorm(order);w=w/sqrt(2*np.pi);d=N-1
    grids=np.meshgrid(*([z]*(d-1)),indexing='ij');tail=np.stack([v.ravel() for v in grids],axis=1) if d>1 else np.zeros((1,0))
    wt=np.prod(np.array(np.meshgrid(*([w]*(d-1)),indexing='ij')),axis=0).ravel() if d>1 else np.ones(1)
    ls=[];E=[]
    P=U@U.T
    for x,p in zip(z,w):
        Y=np.column_stack((np.full(len(tail),x),tail))@U.T
        W3=g*np.sum(Y**3-3*c*Y,axis=1)/3
        W4=t*np.sum(Y**4-6*c*Y**2+3*c*c,axis=1)/4
        W=W3+W4
        G3=g*(Y*Y-c)@U;G4=t*(Y**3-3*c*Y)@U
        A=np.sum((G3/3+G4/4)*(G3+G4),axis=1)
        lw=np.log(wt)+log(p)-lam*W;l=logsumexp(lw);ls.append(l)
        E.append(np.exp(lw-l)@np.column_stack((W,A,W*W)))
    l=logsumexp(ls);E=np.exp(np.array(ls)-l)@np.array(E)
    return -l,E

maxdiff=0;maxstein=0;maxvar=0;count=0;maxscore=0;minmargin=1e9
for N,edges in [(3,[(i,(i+1)%3) for i in range(3)]),(4,[(i,(i+1)%4) for i in range(4)]),(5,[(i,(i+j)%5) for i in range(5) for j in (1,2)])]:
    U=frame(N,edges);P=U@U.T;M=len(edges);c=(N-1)/M
    assert np.max(abs(U.T@U-np.eye(N-1)))<1e-12 and np.max(abs(U.sum(axis=0)))<1e-12
    assert np.max(abs(np.diag(P)-c))<1e-12
    for tau,rho in [(.001,1),(.01,1),(.05,1),(.1,1),(.05,0),(.05,2.5)]:
        J,var,fish,center,rem,lo,hi,r=bounds(c,(N-1)/N,M/N,np.sum(P**3)/N,np.sum(P**4)/N,tau,rho)
        order=40 if N<5 else 16;order0=28 if N<5 else 12
        v0,e0=gh(U,tau,rho,order,r,0.)
        maxvar=max(maxvar,abs(e0[2]/N-var),abs(e0[1]/N-var))
        for s in [.25,.5,1.]:
            v,E=gh(U,tau,rho,order,r,s);v1,E1=gh(U,tau,rho,order0,r,s)
            maxdiff=max(maxdiff,abs(v-v1)/N);maxstein=max(maxstein,abs(E[0]+s*E[1])/N)
            if s==1:
                G=J+v/N
                assert lo-1e-7<=G<=hi+1e-7 and abs(G-center)<=rem+1e-7
                minmargin=min(minmargin,G-lo,hi-G);maxscore=max(maxscore,(J-G)/fish)
                count+=1
                print('graph',N,M,tau,rho,'G',G,'J',J,'center',center,'rem',rem,'fish',fish,'width',hi-lo,flush=True)
print('graph cases',count,'max quadrature discrepancy',maxdiff,'max Stein identity error',maxstein,'max variance error',maxvar,'min margin',minmargin,'max fish fraction',maxscore)
assert maxstein<1e-5 and maxvar<1e-10
for L in [8,16,32,64]:
    s2,s3,s4=sums(L);n=1-L**-3;c=n/3
    assert abs(s2-n)<1e-12
    print('FFT',L,s2,s3,s4)
    if L==64:
        for tau,rho in [(.000001,1),(.0001,1),(.001,1),(.005,1),(.01,1),(.05,1),(.1,1),(.05,0),(.05,2.5)]:
            J,var,fish,center,rem,lo,hi,r=bounds(c,n,3,s3,s4,tau,rho)
            gamma=sqrt(tau*rho)
            Z=quad(lambda x:np.exp(-x*x/2-gamma*sqrt(c)*x**3/3-tau*c*x**4/4),-np.inf,np.inf,epsabs=1e-13,epsrel=1e-12)[0]/sqrt(2*np.pi)
            BL=-n*log(Z)
            print('bulk',tau,rho,'J',J*UNIT,'center',center*UNIT,'Fisher width',fish*UNIT,'Stein width',2*rem*UNIT,'BL width',(J-BL)*UNIT,'intersect width',(hi-max(lo,BL))*UNIT)
