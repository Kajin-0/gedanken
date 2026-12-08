import numpy as np, datetime, sys
from scipy.optimize import minimize_scalar
rng=np.random.default_rng(20261208)
J=np.array([[0.,1.],[-1.,0.]])
# Finite Fock checks of thermal KMS cross-moment identity and displacement score.
max_kms=0.; max_score=0.
for n in [.02,.2,1.,3.]:
    dim=140; q=n/(1+n); p=(1-q)*q**np.arange(dim); p/=p.sum(); rho=np.diag(p)
    a=np.diag(np.sqrt(np.arange(1,dim)),1); R=[(a+a.T)/np.sqrt(2),(a-a.T)/(1j*np.sqrt(2))]; V=(n+.5)*np.eye(2); K=V+1j*J/2
    for _ in range(20):
        B=rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim)); B=(B+B.conj().T)/2; B/=np.linalg.norm(B,ord='fro')
        c=np.array([np.trace(rho@B@r) for r in R]); res=np.linalg.norm(c-c.real@np.linalg.solve(V,K)); max_kms=max(max_kms,res); assert res<1e-11
        m=rng.normal(size=2); L=sum(x*r for x,r in zip(np.linalg.solve(V,m),R)); gen=m[0]*R[1]-m[1]*R[0]; drho=-1j*(gen@rho-rho@gen); score=(L@rho+rho@L)/2; err=np.linalg.norm(drho-score,ord='fro'); max_score=max(max_score,err); assert err<1e-11
print('80 KMS/score tests: max KMS residual',max_kms,'max score residual',max_score)
# Algebraic Gram completion using arbitrary feasible random maps, including singular coherent budgets.
worst=0.; max_completion=0.; max_mean=0.
for _ in range(300):
    k=3; l=2; o=4; U=np.linalg.qr(rng.normal(size=(k,k))+1j*rng.normal(size=(k,k)))[0]; s=np.array([0.,rng.uniform(0,1),1.]); S=(U*s)@U.conj().T; P=S@S; Xr=rng.normal(size=(o,2*l)); D=rng.normal(size=(o,k))+1j*rng.normal(size=(o,k)); C=D@S
    Kr=np.kron(np.eye(l),1.1*np.eye(2)+1j*J/2); N=rng.normal(size=(o,o))+1j*rng.normal(size=(o,o)); Ko=Xr@Kr@Xr.T+D@D.conj().T+N@N.conj().T
    L=np.block([[Ko,Xr@Kr,C],[Kr@Xr.T,Kr,np.zeros((2*l,k))],[C.conj().T,np.zeros((k,2*l)),P]])
    ev=np.linalg.eigvalsh(L).min();worst=min(worst,ev);assert ev>-1e-9
    Dr=C@np.linalg.pinv(S); Xc=np.empty((o,2*k));Xc[:,0::2]=np.sqrt(2)*Dr.real;Xc[:,1::2]=-np.sqrt(2)*Dr.imag
    Kv=np.kron(np.eye(k),(np.eye(2)+1j*J)/2); err=np.linalg.norm(Xc@Kv@Xc.T-Dr@Dr.conj().T);max_completion=max(max_completion,err);assert err<1e-9
    z=rng.normal(size=k)+1j*rng.normal(size=k); sz=S@z; x=np.empty(2*k);x[0::2]=np.sqrt(2)*sz.real;x[1::2]=np.sqrt(2)*sz.imag;err=np.linalg.norm(Xc@x-2*(C@z).real);max_mean=max(max_mean,err);assert err<1e-9
    assert np.linalg.eigvalsh(Ko-Xr@Kr@Xr.T-Xc@Kv@Xc.T).min()>-1e-8
print('300 Gram completions: min eigenvalue',worst,'max covariance residual',max_completion,'max mean residual',max_mean)
# Shared real scalar case: analytic gain bound vs numerical 1D optimization and construct p gains.
max_opt=0.; min_eig=0.
for _ in range(500):
    eta=rng.uniform(0,1); a=np.sqrt(1-eta); kap=rng.uniform(0,3); nu=rng.uniform(.501,4); mu=rng.uniform(.5,4)
    V=np.diag([.5,nu]); hcap=min(np.sqrt(mu/nu),np.sqrt(max(0,(mu-1/(4*mu))/(nu-1/(4*nu)))))
    hu=np.sqrt(mu)*kap/(nu*np.sqrt(2*a*a+kap*kap/nu)); h=min(hcap,hu); t=np.sqrt(max(0,2*(mu-nu*h*h))); g=a*t+kap*h
    f=lambda h: a*np.sqrt(max(0,2*(mu-nu*h*h)))+kap*h
    res=minimize_scalar(lambda h:-f(h),bounds=(0,hcap),method='bounded',options={'xatol':1e-13}); best=max(f(0),f(hcap),-res.fun);err=abs(g-best);max_opt=max(max_opt,err);assert err<1e-7
    v=np.array([t,h]); A=v@V@v; denom=4*max(0,mu-A)+v@np.linalg.solve(V,v); p=np.linalg.solve(V,v)/denom
    X=np.array([[t,0,h,0],[0,p[0],0,p[1]]]);Kin=np.kron(np.eye(2),1j*J/2)+np.diag([.5,.5,nu,nu]);Kout=mu*np.eye(2)+1j*J/2
    e=np.linalg.eigvalsh(Kout-X@Kin@X.T).min();min_eig=min(min_eig,e);assert e>-1e-8
print('500 shared-real scalar optima: max optimization discrepancy',max_opt,'min CP eigenvalue',min_eig)
for mu in [.5,.51,.6,1.,1.5]:
    a=np.sqrt(.5); kap=1.; nu=1.5; hcap=min(np.sqrt(mu/nu),np.sqrt((mu-1/(4*mu))/(nu-1/(4*nu)))); h=min(hcap,np.sqrt(mu)*kap/(nu*np.sqrt(2*a*a+kap*kap/nu))); t=np.sqrt(max(0,2*(mu-nu*h*h))); g=a*t+kap*h; print('mu',mu,'g_max',g,'SLD-only',np.sqrt(mu*(2*a*a+kap*kap/nu)),'thermal gain',h)
print('Python',sys.version.split()[0],'NumPy',np.__version__,'UTC',datetime.datetime.now(datetime.timezone.utc).isoformat(),'PASS')
