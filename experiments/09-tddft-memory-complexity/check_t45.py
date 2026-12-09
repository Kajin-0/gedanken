"""T45 exact Python-integer sparse moment certificate, auxiliary spin ring.
Equivalent to the sparse section of the executed local diagnostic.
No eigensolver, floating point, or full Hilbert-space enumeration.
"""
from collections import defaultdict

def sparse_certificate(L):
    mask=(1<<L)-1;A=sum(1<<i for i in range(0,L,2));B=mask^A
    def energy(x):return (x&(((x<<1)&mask)|(x>>(L-1)))).bit_count()
    def hops(v):
        out=defaultdict(int)
        for x,c in v.items():
            diff=x^((x>>1)|((x&1)<<(L-1)))
            while diff:
                bit=diff&-diff;diff-=bit
                other=((bit<<1)&mask)|(bit>>(L-1))
                out[x^bit^other]+=c
        return {x:c for x,c in out.items() if c}
    def add(*terms):
        out=defaultdict(int)
        for scale,v in terms:
            for x,c in v.items():out[x]+=scale*c
        return {x:c for x,c in out.items() if c}
    def U(v):return {x:energy(x)*c for x,c in v.items() if energy(x)}
    def divU(v):
        out={}
        for x,c in v.items():
            d=energy(x)
            if d:
                assert c%d==0
                out[x]=c//d
            else:assert c==0
        return out
    def dot(a,b):return sum(c*b.get(x,0) for x,c in a.items())
    def current(v,i,sign=True):
        j=(i+1)%L;out={}
        for x,c in v.items():
            t=((x>>j)&1)-((x>>i)&1)
            if t:out[x^(1<<i)^(1<<j)]=c*(t if sign else 1)
        return out
    g0={A:6,B:6};g1=divU(hops(g0))
    g2=add((1,divU(add((1,hops(g1)),(-L,g0)))),(-L//2,g0))
    g3=divU(add((1,hops(g2)),(-L,g1)))
    g=[g0,g1,g2,g3];den=72
    for k in range(4):
        assert sum(dot(g[i],g[k-i]) for i in range(k+1))==(den if k==0 else 0)
        terms=[(1,U(g[k]))]
        if k>=1:terms.append((-1,hops(g[k-1])))
        if k>=2:terms.append((L,g[k-2]))
        assert not add(*terms)
    cnum=[sum(dot(g[i],current(g[k-i],0,False)) for i in range(k+1)) for k in range(4)]
    assert all(x%den==0 for x in cnum)
    c=[x//den for x in cnum]
    assert c==[0,2,0,-4],c
    left=[current(x,0) for x in g[:3]]
    ans=[]
    for r in range(-4,5):
        v=[current(x,r%L) for x in g[:3]];coeff=[]
        for power in range(1,4):
            v=[U(v[0]),add((1,U(v[1])),(-1,hops(v[0]))),add((1,U(v[2])),(-1,hops(v[1])),(L,v[0]))]
            if power in (1,3):
                num=[2*sum(dot(left[i],v[k-i]) for i in range(k+1)) for k in range(3)]
                assert all(x%den==0 for x in num)
                coeff.append([x//den for x in num])
        expected1=[2 if r==0 else 0,0,{-2:-6,-1:-4,1:-4,2:-6}.get(r,0)]
        expected2=[2 if r==0 else 0,0,{-2:-4,-1:-8,0:20,1:-8,2:-4}.get(r,0)]
        assert coeff==[expected1,expected2],(r,coeff)
        ans.append((r,coeff))
    print('sparse L',L,'support sizes',[len(x) for x in g],'c',c,'current coefficients',ans,flush=True)

if __name__=='__main__':
    sparse_certificate(64)
