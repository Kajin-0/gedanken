import hashlib
import platform
import numpy as np
import scipy
from scipy.linalg import eigh_tridiagonal, expm, svdvals
from scipy.integrate import quad
rng = np.random.default_rng(20261208)
counts = dict(edge_mass=0, separated_projection=0, exterior_weight=0, finite_prefix=0)
for _ in range(120):
    J = float(rng.uniform(.2, 2.))
    h = float(J * 10**rng.uniform(-4, 0))
    value = quad(lambda x: np.sqrt(max(0., 4*J*J-x*x))/(2*np.pi*J*J),2*J-h,2*J,epsabs=1e-12)[0]
    assert value <= 2/(3*np.pi)*(h/J)**1.5+1e-11
    counts['edge_mass'] += 1
for _ in range(160):
    n = int(rng.integers(12, 101)); J = float(rng.uniform(.2,2)); d = float(J*10**rng.uniform(-3,0))
    h = J*(d/J)**(4/7)
    E,U = eigh_tridiagonal(np.zeros(n), np.full(n-1,J))
    E1,U1 = eigh_tridiagonal(d*rng.integers(0,2,n),np.full(n-1,J))
    A = U[:,E<=2*J-h]; B = U1[:,E1>2*J]
    norm = svdvals(B.T@A)[0] if A.shape[1] and B.shape[1] else 0.
    assert norm <= d/h+1e-10
    counts['separated_projection'] += 1
    actual = np.sum(B[0,:]**2); finite_edge = np.sum(U[0,E>2*J-h]**2)
    assert actual <= (d/h+np.sqrt(finite_edge))**2+1e-10
    counts['exterior_weight'] += 1
for _ in range(100):
    n = int(rng.integers(5,14)); N=n+int(rng.integers(1,8)); J=float(rng.uniform(.2,1)); a=float(rng.uniform(.2,1.4)); t=float(rng.uniform(.01,.6))
    v = rng.integers(0,2,N)*.03; w=v.copy(); w[n:]=.03*rng.integers(0,2,N-n)
    H=lambda x: np.diag(x)+np.diag(np.full(N-1,J),1)+np.diag(np.full(N-1,J),-1)
    u=expm(-2j*np.pi*t*H(v))[:,0]; z=expm(-2j*np.pi*t*H(w))[:,0]
    bound=4*np.pi*J*t*np.exp(-a*(n-1)+4*np.pi*J*np.sinh(a)*t)
    assert np.linalg.norm(u-z)<=bound+1e-10
    counts['finite_prefix']+=1
print('Python',platform.python_version(),'NumPy',np.__version__,'SciPy',scipy.__version__)
print('seed',20261208,counts,'total',sum(counts.values()),'PASS')
print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
