import sys
import numpy as np
from scipy.linalg import eigvalsh
from numpy.polynomial.legendre import leggauss
T=np.pi/2
n=64
z,w=leggauss(n)
def rule(l,r):
    return (l+r)/2+(r-l)*z/2,w*(r-l)/2
def chi(x):
    x=np.clip(x,0,1)
    return x**3*(10-15*x+6*x*x)
def matrices(a):
    t0,w0=rule(0,T-a); t1,w1=rule(T-a,T)
    t=np.r_[t0,t1]; sw=np.sqrt(np.r_[w0,w1]);
    f1=np.sin(2*t); fa=2*np.sin(t)**2*chi((T-t)/a)
    s=t[:,None]; u=t[None,:]; c=chi((T-t)/a)
    K1=2*np.sin(np.minimum(s,u))*np.cos(s-u)*np.cos(np.maximum(s,u))
    Ka=2*np.sin(s)*np.sin(u)*np.cos(s-u)*np.minimum(c[:,None],c[None,:])
    R=(Ka-.5*(np.outer(f1,f1)+np.outer(fa,fa)))/a
    wt=sw[:,None]*sw[None,:]
    U,_=np.linalg.qr(np.column_stack((f1*sw,fa*sw)))
    P=np.eye(2*n)-U@U.T
    A=P@(K1*wt)@P; B=P@(R*wt)@P
    return A,B
x,wx=rule(0,1); c=chi(x)
H=2*(np.minimum(c[:,None],c[None,:])-c[:,None]*c[None,:])*np.sqrt(wx[:,None]*wx[None,:])
assert eigvalsh(H)[0]>-1e-12
print('Python',sys.version.split()[0],'NumPy',np.__version__)
print('quadrature nodes per block',n,'angles',65,'singular index',8)
print('bridge HS',format(np.linalg.norm(H),'.9g'),'s8',format(eigvalsh(H)[-8],'.9g'))
for a in [1.5,.5,.25,.125,.0625,.015625,.00390625,.0009765625]:
    A,B=matrices(a)
    mins=min(np.sort(np.abs(eigvalsh(np.cos(theta)*A+np.sin(theta)*B)))[-8] for theta in np.linspace(0,2*np.pi,65))
    # Tail blocks vanish in the singular boundary limit. For finite a no monotonicity assumed.
    print(f'a={a:.9g} min_grid_s8={mins:.9g} cavity_layer_HS={np.linalg.norm(A[n:,n:]):.9g} bridge_bulk_HS={np.linalg.norm(B[:n,:n]):.9g} bridge_cross_HS={np.linalg.norm(B[:n,n:]):.9g}')
    assert mins>1e-6
assert np.linalg.norm(A[n:,n:])<.002 and np.linalg.norm(B[:n,:n])<.002 and np.linalg.norm(B[:n,n:])<.03
for b in [.251,.28,.32,.332]:
    p=5/6-b/2; al=1/6-b/2
    assert abs((1-b-p)-al)<1e-12 and abs(1.5*p-1-1.5*al)<1e-12
print('PASS: sampled spectral nondegeneracy and exponent checks; not uniform certification')
