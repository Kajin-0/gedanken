from fractions import Fraction as Q
from datetime import datetime, timezone
import numpy as np
import sys
rng=np.random.default_rng(20261208)
# Affine quantum factory: normalized pure-state input, arbitrary constant column.
worst=0.; checks=0
for d in range(1,7):
 for _ in range(200):
  B=rng.normal(size=(3,2,d+1))+1j*rng.normal(size=(3,2,d+1)); B[:, :, 0]*=.03
  E=sum(b.conj().T@b for b in B); C=max(2,int(np.ceil(np.linalg.eigvalsh(E).max())))
  x=rng.normal(size=d); x*=rng.uniform(0,.1)/np.linalg.norm(x)
  w=np.r_[1.,x]; t=x@x; A=sum(np.outer(b@w,(b@w).conj()) for b in B)
  # Scale all Kraus operators to a uniform small target intensity.
  scale=min(1., .2/max(np.trace(A).real,1e-30)); B*=np.sqrt(scale); A*=scale
  D=sum(np.outer(b@w,(b@w).conj()) for b in B)/(C*(1+t)); p=np.trace(D).real; q=t/(1+t); v=(1-q-C*p)/C
  assert v>=1/(2*C) and v<=1/C
  err=np.linalg.norm(D/(p+v)-A); worst=max(worst,err); assert err<1e-12
  checks+=1
print('affine complex marked factory identities',checks,'max residual',worst)
# Exact race identity with nonzero vacuum-input mark intensity, t and g independent.
checks=0
for C in [2,3,8,16,32]:
 for i in range(11):
  t=Q(i,100)
  for j in range(11):
   g=Q(j,40); q=t/(1+t); p=g/(C*(1+t)); v=(1-q-C*p)/C
   assert 1/(2*Q(C))<=v<=1/Q(C) and p/(p+v)==g
   checks+=1
print('exact affine race probabilities',checks)
# Chart derivative and covariance: fixed 3d-outcome POVM; real inverse h.
def chart(b):
 b=np.asarray(b); z=np.sqrt(1-np.sum(b*b,axis=-1)); return b/(1+z)[...,None]
def derivative(b):
 z=np.sqrt(1-b@b); return np.eye(len(b))/(1+z)+np.outer(b,b)/(z*(1+z)**2)
checks=0;worst=0.
for d in range(1,7):
 for _ in range(100):
  b=rng.normal(size=d); b*=rng.uniform(0,.35)/np.linalg.norm(b); h=chart(b); J=derivative(b)
  w=rng.normal(size=d); w/=np.linalg.norm(w); q=1e-5
  err=np.linalg.norm((chart(b+q*w)-chart(b-q*w))/(2*q)-J@w);worst=max(worst,err);assert err<1e-8
  assert np.linalg.norm(2*h/(1+h@h)-b)<1e-14
  checks+=1
print('chart Jacobian and inverse checks',checks,'max finite-difference residual',worst)
# Choi axis smooth Gram, analytic local factor on x=1.
checks=0;worst=0.
for _ in range(1000):
 y,z=rng.uniform(-.2,.2,2); x=1.
 F=np.array([[x*x+z*z,-x*y,-x*z],[-x*y,y*y+x*x,-y*z],[-x*z,-y*z,z*z+y*y]])
 A=F[:2,:2]; C=F[2:,:2]; ev,U=np.linalg.eigh(A); sq=(U*np.sqrt(ev))@U.T; inv=(U/np.sqrt(ev))@U.T
 L=np.zeros((3,4)); L[:2,:2]=sq; L[2,:2]=C@inv; L[2,2:]=[y*np.sqrt(1-3*z*z+y*y*z*z),z*z]/np.sqrt(np.linalg.det(A))
 err=np.linalg.norm(L@L.T-F);worst=max(worst,err);assert err<1e-12
 checks+=1
print('unregularized Choi axis Gram checks',checks,'max residual',worst)
# Illustrative exact finite multinomial expectation of the second-order amplitude correction.
# L(u)=||u||, not Choi; d=2, true u=(a,0) so one POVM category has p=0.
# Sum all 5-category count vectors, no sampling and no approximation except float.
from scipy.special import gammaln
from itertools import product
for M,n in [(16,24),(16,48),(64,48)]:
 u=np.array([.6,0.]);x=u/np.sqrt(M);a=np.linalg.norm(u);z=np.r_[1.,x]/np.sqrt(1+x@x)
 p=np.array([(z[0]+z[1])**2/4,(z[0]-z[1])**2/4,z[0]**2/4,z[0]**2/4,z[1]**2/2]); p/=p.sum()
 # linear b features from five outcomes
 T=np.array([[2,-2,0,0,0],[0,0,2,-2,0]])
 rows=[]
 for i in range(n+1):
  for j in range(n-i+1):
   for k in range(n-i-j+1):
    l=np.arange(n-i-j-k+1); rows.append(np.stack([np.full_like(l,i),np.full_like(l,j),np.full_like(l,k),l,n-i-j-k-l],axis=1))
 K=np.concatenate(rows); Y=K/n; w=np.exp(gammaln(n+1)-gammaln(K+1).sum(1)+K@np.log(p)); assert abs(w.sum()-1)<1e-12
 b=Y@T.T; good=(np.linalg.norm(b,axis=1)<.48); b=b[good]; Y=Y[good]; w=w[good]; v=np.sqrt(M)*chart(b); a_v=np.linalg.norm(v,axis=1); good=a_v>.15; v=v[good];a_v=a_v[good];b=b[good];Y=Y[good];w=w[good]; q=v/a_v[:,None]
 J=np.array([derivative(row)@T for row in b]); cov=np.einsum('nai,ni,nbi->nab',J,Y,J)-np.einsum('na,nb->nab',np.einsum('nai,ni->na',J,Y),np.einsum('nai,ni->na',J,Y)); H=(np.eye(2)[None,:,:]-q[:,:,None]*q[:,None,:])/a_v[:,None,None]
 raw=q@u; corr=raw+M/(2*n)*np.einsum('nij,nij->n',H,cov)
 print(f'illustrative scalar amplitude exact accepted-mass M={M} n={n}: mass={w.sum():.6g} raw conditional bias={w@(raw-a)/w.sum():.6g} corrected conditional bias={w@(corr-a)/w.sum():.6g}')
print('Python',sys.version.split()[0],'NumPy',np.__version__,'UTC',datetime.now(timezone.utc).isoformat(),'PASS')
