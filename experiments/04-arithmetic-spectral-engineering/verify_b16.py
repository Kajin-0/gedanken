import sys, math, itertools
import numpy as np
import scipy
from scipy.sparse import csr_matrix, eye, kron
from scipy.sparse.linalg import expm_multiply
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
X=csr_matrix([[0,1],[1,0]],dtype=complex); Y=csr_matrix([[0,-1j],[1j,0]],dtype=complex); Z=csr_matrix([[1,0],[0,-1]],dtype=complex)
def run(n,t,direct):
    # Two relay qubits, one detector, two COMMON field modes, all switches overlap.
    dims=[2,2,2,n,n]; a=csr_matrix(np.diag(np.sqrt(np.arange(1,n)),1)); ad=a.getH()
    def op(terms):
        out=csr_matrix([[1]],dtype=complex)
        for i,d in enumerate(dims): out=kron(out,terms.get(i,eye(d,format='csr')),format='csr')
        return out
    def coupling(site,A,g):
        return sum(op({site:A,3+k:c*ad+c.conjugate()*a}) for k,c in enumerate(g) if c!=0)
    source=np.array([.3j,direct*1j]); terms=[[(X,np.array([.4,0.])),(Y,np.array([0.,.4j]))],[(X,np.array([.25,0.])),(Y,np.array([0.,.3j]))],[(Z,np.array([0.,.5]))]]
    H=sum(coupling(i,A,g) for i,ts in enumerate(terms) for A,g in ts)
    Hs=sum(op({3+k:c*ad+c.conjugate()*a}) for k,c in enumerate(source) if c!=0)
    psi=np.zeros(np.prod(dims),complex); psi[0]=psi[n*n]=2**-.5
    def rr(h):
        v=expm_multiply(-1j*t*h,psi).reshape(dims); v=np.moveaxis(v,2,0).reshape(2,-1); return v@v.conj().T
    D=np.linalg.norm(rr(H+Hs)-rr(H),ord='nuc')/2
    gs=[[g for _,g in ts] for ts in terms]
    delta=lambda a,b:abs(2*np.imag(np.vdot(a,b)))
    w=np.array([[sum(delta(g,h) for g in gs[i] for h in gs[j]) for j in range(3)] for i in range(3)])
    v=np.array([sum(delta(g,source) for g in ts) for ts in gs])
    # Source can enter any site; each material vertex occurs at most once.
    bd=0.
    for m in range(3):
        for path in itertools.permutations(range(2),m):
            route=path+(2,); prod=v[route[0]]
            for j,k in zip(route,route[1:]): prod*=2*w[j,k]
            bd+=prod*t**(2*(m+1))/math.factorial(2*(m+1))
    assert D<=bd+1e-10,(D,bd)
    return D,bd
for direct in (0.,.08):
    ts=np.array([.24,.12,.06,.03]); ds=[]
    for t in ts:
        d,b=run(7,t,direct); ds.append(d)
    d2,b2=run(10,ts[0],direct); slope=np.polyfit(np.log(ts),np.log(ds),1)[0]
    expected=4 if direct==0 else 2
    assert abs(slope-expected)<.08 and abs(d2-ds[0])<1e-9
    print(f'common field direct={direct:g}: exponent={slope:.8f}, target={expected}, largest-time D/bound={ds[0]/b2:.8f}, cutoff difference={abs(d2-ds[0]):.3g}')
# Geometric shell packing diagnostic: unit separated centers on cubic lattice.
# A radius-2 shell contains O((1+radius)^2) centers, unlike O(radius^3) ball.
n=36; xyz=np.indices((2*n+1,)*3,dtype=np.int32)-n; radii=np.sqrt(np.sum(xyz*xyz,axis=0)); ratios=[]
for r in range(1,33):
    count=np.count_nonzero(abs(radii-r)<=2)
    ratios.append(count/(1+r)**2)
assert max(ratios)<100
print(f'32 cubic shell counts: maximum count/(1+radius)^2={max(ratios):.8f}')
# Dimensionless illustration of Laplace tail with assumed kernel majorant C=1.
# It is NOT a numerical estimate of the physical EM constant.
for a0 in (1/16,1/64,1/256,1/1024):
    p=4*a0**(-2/3); eta=1/(a0*p*p)+1/(a0*a0*p**3); m=math.ceil(.3/(2*a0))
    logtail=p+(m-1)*math.log(eta)-math.log1p(-eta)-4*math.log(a0*p)
    assert eta<.5
    print(f'illustrative a={a0:.9g}: p={p:.6g}, eta={eta:.6g}, minimum relays={m}, log tail bound={logtail:.6g}')
print('PASS shared-field dynamics, shell packing, and conditional tail arithmetic')
