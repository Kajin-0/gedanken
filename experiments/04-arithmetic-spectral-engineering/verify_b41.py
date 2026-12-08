import numpy as np
import sys
from scipy.linalg import eigvalsh
from numpy.polynomial.legendre import leggauss
T=np.pi/2
x,w=leggauss(64)
def rule(edges):
    ts=[]; ws=[]
    for l,r in zip(edges[:-1],edges[1:]):
        ts.append((l+r)/2+(r-l)*x/2); ws.append(w*(r-l)/2)
    return np.concatenate(ts),np.concatenate(ws)
def kernel(t,r):
    h=np.column_stack((np.sin(t)*np.cos(t),np.sin(t)**2))
    return 2*(h@h.T)*r[np.maximum.outer(np.arange(len(t)),np.arange(len(t)))]
print('Python',sys.version.split()[0],'NumPy',np.__version__)
for endpoints,ds in [([T],[1]),([.4,T],[1,-.5]),([.3,.8,1.2],[1,-2,.25]),([.2,.5,1.1,T],[-1,3,-2,.1])]:
    edges=sorted(set([0,T]+endpoints)); t,wt=rule(edges); sw=np.sqrt(wt)
    r=sum(d*(t<e) for e,d in zip(endpoints,ds)); K=kernel(t,r)
    h=np.column_stack((np.sin(t)*np.cos(t),np.sin(t)**2)); G=np.column_stack([h[:,i]*(t<e) for e in endpoints for i in (0,1)])
    rec=2*(G*np.repeat(ds,2))@G.T
    err=np.max(abs(K-rec)); vals=eigvalsh(K*sw[:,None]*sw[None,:]); rank=np.sum(abs(vals)>1e-12)
    print('step terms',len(ds),'rank',rank,'factor error',format(err,'.9g'),'min nonzero',format(np.min(abs(vals[abs(vals)>1e-12])),'.9g'))
    assert rank==2*len(ds) and err<1e-13
# Smooth, nonconstant r on disjoint subintervals; compress against two local h functions.
for m in (2,4,8):
    t,wt=rule(np.linspace(.1,T-.1,m+1)); sw=np.sqrt(wt); r=np.cos(t); K=kernel(t,r)*sw[:,None]*sw[None,:]
    us=[]
    for i in range(m):
        sl=slice(i*64,(i+1)*64); tt=t[sl]; ww=sw[sl]
        U,_=np.linalg.qr(np.column_stack((np.sin(tt)*np.cos(tt)*ww,np.sin(tt)**2*ww)))
        P=np.eye(64)-U@U.T; A=P@K[sl,sl]@P
        v,V=np.linalg.eigh(A); u=np.zeros(len(t)); u[sl]=V[:,np.argmax(abs(v))]; us.append(u)
    U=np.column_stack(us); C=U.T@K@U; off=C-np.diag(np.diag(C)); mn=np.min(abs(np.diag(C)))
    print('disjoint intervals',m,'minimum diagonal',format(mn,'.9g'),'off-diagonal max',format(np.max(abs(off)),'.9g'))
    assert mn>1e-10 and np.max(abs(off))<1e-12
# Finite step response approximation by the B38 cutoff: interior and endpoint jumps.
for tau in (.8,T):
    for a in (.125,.0625,.03125,.015625):
        t,wt=rule(sorted(set([0,tau-a,tau,T]))); c=np.clip((tau-t)/a,0,1); chi=c**3*(10-15*c+6*c*c); cp=30*c*c*(1-c)**2; cpp=60*c*(1-c)*(1-2*c)
        F=np.sin(t)*chi; goal=np.sin(t)*(t<tau); p=-2*np.cos(t)*cp/a+np.sin(t)*cpp/a**2
        B=np.sqrt(np.sum(wt*p*p)); err=np.sqrt(np.sum(wt*(F-goal)**2)); v=err*B**(1/3)
        print('jump',format(tau,'.7g'),'a',a,'norm scaled',format(B*a**1.5,'.8g'),'error scaled',format(err/a**.5,'.8g'),'error*norm^(1/3)',format(v,'.8g'))
        assert .05<v<5
print('PASS: four signed step ranks, three disjoint-block tests, eight jump-approximation designs')
