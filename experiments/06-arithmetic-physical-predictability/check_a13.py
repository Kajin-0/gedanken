"""Exact finite-field rank lower certificates for real skew-Hermitian Lie algebra.
Gaussian integer matrices encoded as real and imaginary parts modulo prime.
No floating point rank threshold. No claim of synthesis or time bound.
"""
import itertools, hashlib, datetime, sys
import numpy as np
P=1009

def lie_rank(xs, bonds):
    n=len(xs[0]); k=len(xs)
    h=np.array([np.diag(x)+np.diag(bonds,1)+np.diag(bonds,-1) for x in xs], dtype=np.int64)
    c=np.zeros_like(h);c[:,0,0]=1
    def enc(a,b):return np.stack([a,b]).reshape(-1)%P
    def bracket(v,w):
        a,b=v.reshape(2,k,n,n); c,d=w.reshape(2,k,n,n)
        return enc(a@c-c@a-b@d+d@b,a@d+d*0+b@c-c@b-d@a)
    gens=[enc(np.zeros_like(h),h),enc(np.zeros_like(c),c)]
    basis=[]; piv=[]; queue=[]
    def add(v):
        v=v.copy()
        for i,w in zip(piv,basis):
            if v[i]:v=(v-v[i]*w)%P
        nz=np.flatnonzero(v)
        if len(nz):
            i=int(nz[0]);v=v*pow(int(v[i]),-1,P)%P
            piv.append(i);basis.append(v);queue.append(v)
    for v in gens:add(v)
    pos=0
    while pos<len(queue):
        v=queue[pos];pos+=1
        for g in gens:add(bracket(g,v))
    return len(basis)

def expected(xs):
    n=len(xs[0]); classes={tuple(np.array(x)-x[0]) for x in xs};return (n*n-1)*len(classes)+(1 if len({sum(x) for x in xs})==1 else 2)

count=0
for n in (2,3,4):
    for a,h,J in ((4,1,1),(5,2,1),(4,3,2)):
        xs=[tuple(a+h*y for y in b) for b in itertools.product((0,1),repeat=n)]
        rank=lie_rank(xs,[J]*(n-1));target=expected(xs)
        assert rank==target,(n,a,h,J,rank,target)
        print('iid',n,a,h,J,'rank',rank);count+=1
for n in (2,3,4):
    xs=[tuple(4+i+(1+i)*y for i,y in enumerate(b)) for b in itertools.product((0,1),repeat=n)]
    rank=lie_rank(xs,[1]*(n-1));target=expected(xs);assert rank==target,(n,rank,target)
    print('inhomogeneous',n,'rank',rank);count+=1
# trace-equal, distinct projective blocks: one central direction only
xs=[(4,5,6),(6,4,5),(5,6,4)]
rank=lie_rank(xs,[1,1]);assert rank==expected(xs)==25;count+=1
print('trace-equal rank',rank)
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat())
print('Python',sys.version.split()[0],'NumPy',np.__version__,'prime',P)
print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
print('cases',count,'PASS')
