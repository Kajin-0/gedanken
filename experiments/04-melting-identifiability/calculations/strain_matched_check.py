import itertools as it
import numpy as np
from scipy.linalg import null_space
from scipy.special import roots_hermitenorm, logsumexp
from scipy.optimize import minimize_scalar
from math import log,sqrt

# V(y)=y^2/2+gamma*y^3/3+tau*y^4/4, dimensionless, fixed uniform strain q.
# Gaussian reference in harmonic-whitened coordinates. Subtract constant phi(q)
# per bond for quadrature stability; it cancels from boundary differences.
def frame(N,edges):
    D=np.zeros((len(edges),N))
    for e,(i,j) in enumerate(edges):D[e,i]=1;D[e,j]=-1
    S=null_space(np.ones((1,N)))
    H=(D@S).T@(D@S)
    A=S@np.linalg.inv(np.linalg.cholesky(H).T)
    return D@A,A

def integral(U,g,t,q,order,moments=False):
    M,n=U.shape
    if n==0:return (0.,np.zeros(M),np.zeros(M))
    z,w=roots_hermitenorm(order);w=w/sqrt(2*np.pi)
    grid=np.meshgrid(*([z]*(n-1)),indexing='ij')
    tail=np.stack([v.ravel() for v in grid],axis=1) if n>1 else np.zeros((1,0))
    wt=np.prod(np.array(np.meshgrid(*([w]*(n-1)),indexing='ij')),axis=0).ravel() if n>1 else np.ones(1)
    phi=lambda x:.5*x*x+g*x**3/3+t*x**4/4
    logs=[]; means=[]; seconds=[]
    for v,p in zip(z,w):
        Y=np.column_stack((np.full(len(tail),v),tail))@U.T
        lw=np.log(wt)+log(p)-np.sum(phi(q+Y)-phi(q)-.5*Y*Y,axis=1)
        Z=logsumexp(lw); logs.append(Z)
        if moments:
            ww=np.exp(lw-Z);means.append(ww@Y);seconds.append(ww@(Y*Y))
    total=logsumexp(logs)
    if not moments:return -total,None,None
    probs=np.exp(np.asarray(logs)-total)
    return -total,probs@np.asarray(means),probs@np.asarray(seconds)

def upper(a,B):return .5*(log(B)+1-a/B)
# Independent numerical checks of full and zero-boundary integrals. Small cyclic
# homogeneous directed graphs (all vertex-transitive), including 2D 2x3 torus.
graphs=[('cycle3',3,[(i,(i+1)%3) for i in range(3)]),
        ('cycle4',4,[(i,(i+1)%4) for i in range(4)]),
        ('tournament5',5,[(i,(i+j)%5) for i in range(5) for j in [1,2]]),
        ('torus2x3',6,[(3*i+j,3*((i+di)%2)+(j+dj)%3) for i in range(2) for j in range(3) for di,dj in [(1,0),(0,1)]])]
count=0;maxdiff=0.;maxmean=0.;maxframe=0.;minmargin=1e9;maxratio=0.;maxactualmargin=1e9
for name,N,edges in graphs:
    U,A=frame(N,edges);c=np.sum(U*U,axis=1)
    maxframe=max(maxframe,np.max(abs(U.T@U-np.eye(N-1))))
    # Higher-dimensional integrations deliberately limited to modest couplings.
    params=[(.02,0.,0.),(.05,1.,-.2),(.1,1.,.25),(.05,2.5,0.)] if N<5 else [(.02,1.,.15),(.05,2.,-.2)]
    orders=(40,64) if N<=4 else ((18,26) if N==5 else (14,20))
    for t,rho,q in params:
        g=sqrt(rho*t);a=1-rho/3
        G,mean,var=integral(U,g,t,q,orders[1],True)
        G0,_,_=integral(U,g,t,q,orders[0])
        maxdiff=max(maxdiff,abs(G-G0));maxmean=max(maxmean,max(abs(mean)))
        Ecurv=1+2*g*(q+mean)+3*t*(q*q+2*q*mean+var)
        cert=1+2*g*q+3*t*q*q+3*t*c/a
        assert np.all(Ecurv<=cert+1e-7)
        for size in range(2,N+1):
            # All boundaries for small graphs; one representative of each size for torus.
            subsets=list(it.combinations(range(N),size));subsets=subsets if N<=5 else subsets[:1]
            for S in subsets:
                P=null_space(A[list(S[1:])]-A[S[0]])
                UI=U@P;h=np.maximum(c-np.sum(UI*UI,axis=1),0);r=size-1
                assert abs(sum(h)-r)<1e-12
                GI,_,_=integral(UI,g,t,q,orders[1]);GI0,_,_=integral(UI,g,t,q,orders[0])
                maxdiff=max(maxdiff,abs(GI-GI0));D=G-GI
                B=float(cert@h/r);Ba=float(Ecurv@h/r)
                lo=r*log(a)/2;hi=r*upper(a,B);hia=r*upper(a,Ba)
                assert lo-1e-7<=D<=hi+1e-7
                assert D<=hia+1e-7
                minmargin=min(minmargin,D-lo,hi-D);maxactualmargin=min(maxactualmargin,hia-D)
                maxratio=max(maxratio,(D-lo)/(hi-lo));count+=1
        print('graph',name,'tau,rho,q',t,rho,q,'G',G,'max abs mean',max(abs(mean)),'max curvature',max(Ecurv),'bound',max(cert),flush=True)
print('boundary comparisons',count,'max quadrature difference',maxdiff,'max mean residual',maxmean,'max frame residual',maxframe,'min margin',minmargin,'min expected curvature upper margin',maxactualmargin,'max interval fraction',maxratio)
# Gaussian equality checks: a=B=s, exact D=r/2 log s.
for s in [.1,.5,1,2,10]:
    assert abs(upper(s,s)-.5*log(s))<1e-15
# Strongly convex minimizer displacement certificate, two independently shifted
# quadratic functions on common compact interval. Analytic sanity checks only.
rng=np.random.default_rng(20261207);maxratio=0.
for i in range(1000):
    a=rng.uniform(.1,3);A=a+rng.uniform(0,3);B=a+rng.uniform(0,3)
    x,y=rng.uniform(-1,1,2);c,d=rng.uniform(-1,1,2)
    f=lambda z:A/2*(z-x)**2+c;g=lambda z:B/2*(z-y)**2+d
    pts=[-1.,1.]
    if abs(A-B)>1e-14:
        p=(A*x-B*y)/(A-B)
        if -1<=p<=1:pts.append(p)
    diff=[f(z)-g(z) for z in pts];width=max(diff)-min(diff)
    assert a*(x-y)**2<=width+1e-12
    maxratio=max(maxratio,a*(x-y)**2/width)
print('quadratic minimizer checks',1000,'max ratio',maxratio)
# Illustrative 3D zero-strain bound, 3 independent scalar components.
T=1687;kB=8.617333262145e-5;d=3
for t,rho in [(.05,1.),(.1,1.),(.5,1.),(.05,2.5)]:
    a=1-rho/3;B=1+3*t/(d*a);C=upper(a,B)-log(a)/2
    for ell in [32,128,512,1024,2048,4096]:
        width=C*(1-(1-1/ell)**d);print('3D',t,rho,ell,'a,B',a,B,'width meV',3*kB*T*1000*width,'strain distance',sqrt(width/a))
