import numpy as np, sys, datetime
rng=np.random.default_rng(20261208)
max_scaled=0.
for _ in range(300):
    X=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
    W=X@X.conj().T/np.linalg.norm(X,2)**2
    T=rng.normal(size=(3,4))+1j*rng.normal(size=(3,4))
    T=T/max(1,np.linalg.norm(T,2))
    V=T@W@T.conj().T
    v=np.linalg.eigvalsh(V).clip(0)
    a=np.trace(W@(T.conj().T@T)).real
    assert abs(a-v.sum())<1e-12
    for s in [1e-2,1e-4,1e-6]:
        # Thermal nonvacuum probability, stable determinant calculation
        p=-np.expm1(-np.log1p(s*v).sum())
        assert 0<=p<=s*a+1e-12
        assert abs(p-s*a)<=s*s*a*a+1e-12
        max_scaled=max(max_scaled,abs(p-s*a)/s**2)
print('300 random contractions; 900 thermal probability bounds; max quadratic residual/s^2=',max_scaled)
for _ in range(1000):
    a=rng.uniform(.05,5); b=rng.uniform(0,5)
    ap=rng.uniform(0,a); bp=rng.uniform(0,a+b-ap)
    used=(ap+max(0,bp-b))/a
    old=min(b,bp); new=bp-old
    assert 0<=used<=1+1e-12 and abs(old+new-bp)<1e-12
    assert used+1e-12>=ap/a
print('1000 scalar exact-feasibility / used-budget identities')
W=np.array([[1.,.8],[.8,1.]])
t=np.array([.5,-.4]); a=t@W@t
assert abs(a-.09)<1e-12 and t@t<=1
print('correlated inactive mode: cost',a,'vs',.25,'contraction norm squared',t@t)
print('Python',sys.version.split()[0],'NumPy',np.__version__,'UTC',datetime.datetime.now(datetime.timezone.utc).isoformat(),'PASS')
