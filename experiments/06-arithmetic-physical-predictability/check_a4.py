import math, random, hashlib, sys
from itertools import product
rng = random.Random(20261208)
counts = dict(clock=0, transverse=0, tail=0, dyadic=0)
def dist(b,g,M,t):
    return max(abs(math.sin(math.pi*t*math.hypot(b+k/2**M,g))) for k in range(2**M))
for M in range(1,9):
    shifts={sum(y/2**j for j,y in enumerate(bits,1)) for bits in product((0,1),repeat=M)}
    assert shifts=={k/2**M for k in range(2**M)}
    counts['dyadic']+=1
    for _ in range(100):
        b=rng.uniform(.25,2); g=rng.uniform(.001,.4); n=rng.randrange(1,200); delta=rng.uniform(0,.01)
        gaps=[math.hypot(b+s,g) for s in shifts]
        d=max(abs(math.sin(math.pi*n*(1+e)*v)) for e in (-delta,delta) for v in gaps)
        if any(math.ceil(n*(1-delta)*v-.5)<=n*(1+delta)*v-.5 for v in gaps): d=1.
        bound=max(min(.5,abs(n*v-round(n*v))+n*delta*v) for v in gaps)
        assert abs(d-math.sin(math.pi*bound))<1e-10
        counts['clock']+=1
        assert abs(dist(b,g,M,n)-dist(b,0,M,n))<=math.pi*n*g*g/(2*b)+1e-10
        counts['transverse']+=1
        L=rng.randrange(0,M)
        assert -1e-10<=dist(b,g,M,n)-dist(b,g,L,n)<=math.pi*n*2**(-L)+1e-10
        counts['tail']+=1
print('Python',sys.version.split()[0],'seed 20261208')
print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
print(counts, 'total',sum(counts.values()),'PASS')
