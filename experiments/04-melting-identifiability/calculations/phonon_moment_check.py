import numpy as np
from scipy.special import eval_jacobi, roots_jacobi, gammaln, i0e, beta
from scipy.integrate import quad
from fractions import Fraction as F
from math import comb, factorial, pi, sqrt, log, exp

def mul(a,b):
 c=[F(0)]*(len(a)+len(b)-1)
 for i,u in enumerate(a):
  for j,v in enumerate(b): c[i+j]+=u*v
 return c

def res_poly(n,k):
 # U_(n-1)(z), z=sqrt(1-x); square polynomial even in z
 a,b=[F(1)],[F(0),F(2)]
 if n==1: b=a
 else:
  for j in range(2,n):
   c=[F(0)]+[2*v for v in b]
   for i,v in enumerate(a): c[i]-=v
   a,b=b,c
 sq=mul(b,b); p=[F(0)]*n
 for j in range(n):
  assert sq[2*j+1]==0 if 2*j+1<len(sq) else True
  for l in range(j+1): p[l]+=sq[2*j]*comb(j,l)*(-1)**l/n**2
 r=[F(1)]
 for _ in range(k):r=mul(r,p)
 assert r[0]==1
 return r

def lattice_moments(m):
 a=[F(comb(2*j,j),4**j*factorial(j)) for j in range(m+1)]
 c=mul(mul(a,a),a)
 return [c[j]*factorial(j)/3**j for j in range(m+1)]

def err_bound(alpha,C,n,k):return C*n**(-2*alpha)*(1/alpha+1/(k-alpha))
def R(x,n,k):
 if x==0:return 1.
 return (np.sin(n*np.arcsin(np.sqrt(x)))/(n*np.sqrt(x)))**(2*k)
truth,quaderr=quad(lambda t:(i0e(t/6)**3-np.exp(-t))/t,0,np.inf,epsabs=2e-12,epsrel=2e-12,limit=300)
C=pi*sqrt(3)/2
print('lattice log moment',truth,'quad error estimate',quaderr,'C',C)
for n in [3,5,9,17,33]:
 k=2;m=k*(n-1);r=res_poly(n,k);mom=lattice_moments(m)
 p=sum(r[j]*(mom[j]-1)/j for j in range(1,m+1))
 err=truth-float(p);B=err_bound(1.5,C,n,k)
 assert -1e-11<=err<=B+1e-11
 print('lattice',m,float(p),err,B,err/B, 'free-energy bound meV',1.5*8.617333262145e-5*1687*1000*B)
maxmoment=0.;maxlower=0.;maxupper=0.
for alpha in [1.,1.5,2.5]:
 k=int(alpha)+1
 for n in [3,5,9,17,33,65]:
  m=k*(n-1);j=m+1;C=2.;upper=err_bound(alpha,C,n,k)
  norm=exp(gammaln(j+alpha)-gammaln(alpha)-gammaln(j+1))
  lower=2*alpha*beta(alpha,j+1)/(j*norm)
  # exact polynomial moments via quadrature (weight x^(alpha-1))
  t,w=roots_jacobi(j+3,0,alpha-1); x=(t+1)/2; w=w/2**alpha
  pol=eval_jacobi(j,alpha-1,0,1-2*x)/norm
  errmom=max(abs(np.dot(w,pol*x**l)) for l in range(m+1));maxmoment=max(maxmoment,errmom)
  # log quadrature with endpoint log weight
  val=quad(lambda x:eval_jacobi(j,alpha-1,0,1-2*x)/norm,0,1,weight='alg-loga',wvar=(alpha-1,0),epsabs=1e-12,limit=500)[0]
  errlog=abs(2*alpha*val+lower);maxlower=max(maxlower,errlog)
  smootherr=quad(lambda x:x**(alpha-1)*R(x,n,k),0,1,epsabs=1e-12,limit=500)[0]
  maxupper=max(maxupper,smootherr/upper)
  assert lower<=upper and errmom<1e-10 and errlog<1e-10 and smootherr<=upper
  print('sharp',alpha,m,lower,upper,lower/upper,lower*m**(2*alpha),smootherr)
print('max moment error',maxmoment,'max lower integral error',maxlower,'max upper ratio',maxupper)
# quantum analytic remainder check on 2001 points, y=beta*hbar*omega_max
for y in [.1,.55,2.,10.]:
 a=(y/(2*pi))**2;rr=a/(1+a);x=np.linspace(0,1,2001)
 # compute smooth part with 20000 product terms, compare one-sided truncation remainder via summation of omitted Taylor terms, avoid cancellation
 for m in [4,16,32]:
  j=np.arange(1,20001,dtype=float);aj=a/j**2;rj=aj/(1+aj)
  # maximum at x=0; sum exact series omitted terms without cancellation
  rem=sum(np.sum(rj**l)/l for l in range(m+1,m+1001))
  bound=y*y/24*rr**m/(m+1)
  assert rem<=bound*(1+1e-12)
  print('quantum',y,m,rem,bound,rem/bound if bound else 0)
