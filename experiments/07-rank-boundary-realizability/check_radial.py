import numpy as np
from scipy.stats import poisson
from scipy.special import gammaln
import scipy
from datetime import datetime,timezone
from math import sqrt
rng=np.random.default_rng(20261208)
# Evaluate Poisson moments on a centered integer grid. Track omitted mass and use fsum-like normalized log weights.
max_cross=0.; max_trans=0.; max_mass=0.; max_old=0.
for lam in np.geomspace(8,1e5,120):
    lo=max(0,int(np.floor(lam-14*np.sqrt(lam)-30))); hi=int(np.ceil(lam+14*np.sqrt(lam)+60))
    n=np.arange(lo,hi+1,dtype=float); p=np.exp(-lam+n*np.log(lam)-gammaln(n+1)); mass=p.sum(); max_mass=max(max_mass,abs(mass-1)); p/=mass
    c=1+1/(8*np.maximum(n,1)); a=sqrt(lam)
    x=np.dot(p,np.sqrt(n)*c); z=np.dot(p,c*c)
    cross=abs(x-a)*a**3; trans=abs(z-1)*lam
    old=abs(np.dot(p,np.sqrt(n))-a)*a
    max_cross=max(max_cross,cross); max_trans=max(max_trans,trans); max_old=max(max_old,old)
    assert cross<1.5 and trans<1 and abs(mass-1)<1e-8
print('Poisson radial moment cases 120; max scaled cross bias',max_cross,'max scaled transverse bias',max_trans,'max original scaled cross bias',max_old,'max normalization residual',max_mass)
# Quadratic moment identity for rank-changing PSD intensity diag(t^2, Choi(w)).
def F(x):
    x=np.asarray(x); w=x[...,1:]; M=-w[..., :,None]*w[...,None,:]; idx=np.arange(3); M[...,idx,idx]=w*w+np.roll(w*w,1,axis=-1)
    A=np.zeros(x.shape[:-1]+(4,4)); A[...,0,0]=x[...,0]**2; A[...,1:,1:]=M; return A
worst=0.; cases=0
# Rademacher transverse noise has exact prescribed mean/covariance (not a filter simulation).
from itertools import product
signs=np.array(list(product([-1.,1.],repeat=3)))
for a in [4.,8.,16.,32.,64.]:
    lam=a*a; n=np.arange(int(poisson.ppf(1e-14,lam)),int(poisson.ppf(1-1e-14,lam))+1,dtype=float); n=np.maximum(n,0); p=poisson.pmf(n,lam); p/=p.sum(); c=1+1/(8*np.maximum(n,1)); ec2=np.dot(p,c*c); esc=np.dot(p,np.sqrt(n)*c); en=np.dot(p,n)
    for _ in range(20):
        e=rng.normal(size=4); e/=np.linalg.norm(e); Q=np.linalg.qr(np.column_stack((e,rng.normal(size=(4,3)))))[0]; e=Q[:,0]; U=Q[:,1:]; b=U@rng.normal(size=3); sigma=.2
        Y=b+sigma*signs@U.T; x=np.sqrt(n)[:,None,None]*e+c[:,None,None]*Y[None,:,:]; direct=np.einsum('n,nyij->ij',p,F(x))/len(Y)
        cross=(F(e+b)-F(e)-F(b))/2
        pred=en*F(e)+2*esc*cross+ec2*(F(b)+sigma*sigma*sum(F(U[:,j]) for j in range(3)))
        err=np.linalg.norm(direct-pred)/max(1,np.linalg.norm(pred)); worst=max(worst,err); assert err<1e-11; cases+=1
print('Rank-changing quadratic moment identity cases',cases,'max relative error',worst)
# Orbit alignment including true sign, attenuation, and average transverse error.
worst=0.; mincarrier=np.inf; cases=0
for ell in [8,16,32,64]:
    for scale in [20,100,1000]:
        for _ in range(100):
            v=rng.normal(size=4); v*=scale*np.sqrt(ell)/np.linalg.norm(v); G=(rng.normal(size=4)+1j*rng.normal(size=4))/np.sqrt(2); z=v+G; j=np.argmax(abs(z)); v0=(z*np.conj(z[j])/abs(z[j])).real; e=v0/np.linalg.norm(v0); a=e@v; b=v-a*e; k=min(1,8*np.sqrt(ell)/np.linalg.norm(v0)); ratio=np.linalg.norm(b)/np.linalg.norm(G); worst=max(worst,ratio); mincarrier=min(mincarrier,abs(k*a)/np.sqrt(ell)); assert ratio<4 and abs(k*a)>4*np.sqrt(ell); cases+=1
print('Orbit/sign/attenuation cases',cases,'max transverse/noise norm ratio',worst,'min tapped carrier/sqrt(log s)',mincarrier)
# Scaling with conservative constants. No finite-r onset claim.
for alpha in [.1,.5,.9]:
    beta=(1-alpha)/4; gamma=(1-alpha)/8
    assert alpha+beta+2*gamma<1 and gamma<.25
    print('alpha',alpha,'beta',beta,'gamma',gamma,'amplifier exponent slack',1-alpha-beta-2*gamma,'multiphoton exponent slack',1-4*gamma)
print('UTC',datetime.now(timezone.utc).isoformat(),'NumPy',np.__version__,'SciPy',scipy.__version__)
