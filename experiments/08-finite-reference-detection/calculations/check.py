from fractions import Fraction as F
from math import comb, sin, pi
from random import Random
from datetime import datetime, timezone

rng=Random(20261208)

def dist(n):
    a=[rng.randint(1,20) for _ in range(n)]
    return [F(x,sum(a)) for x in a]

def check(E,p,b,C,q):
    totals=sorted({e+c for e in E for c in C})
    Q={k:sum((w*q.get(k-e,F(0)) for e,w in zip(E,p)),F(0)) for k in totals}
    active=[k for k in totals if Q[k]]
    # independent direct support-projection cost: diagonal entries of the
    # rank-one block projector are p_i q_{k-E_i}/Q_k.
    block=sum((b_i*q.get(k-e,F(0))*(p_i*q.get(k-e,F(0))/Q[k]) for k in active for e,p_i,b_i in zip(E,p,b)),F(0))
    B0=sum((x*y for x,y in zip(p,b)),F(0))
    chis=[sum(((q.get(k-e,F(0))-Q[k])**2/Q[k] for k in active),F(0)) for e in E]
    assert block==B0+sum((x*y*z for x,y,z in zip(p,b,chis)),F(0))
    muS=sum((e*x for e,x in zip(E,p)),F(0)); muC=sum((c*q[c] for c in C),F(0))
    vS=sum((x*(e-muS)**2 for e,x in zip(E,p)),F(0));vC=sum((q[c]*(c-muC)**2 for c in C),F(0))
    lower=sum((x*y*(e-muS)**2 for e,x,y in zip(E,p,b)),F(0))/(vS+vC)
    assert block-B0>=lower
    assert B0<=block<=sum(b)
    return block,B0,vS,vC

print('start_utc',datetime.now(timezone.utc).isoformat())
for _ in range(500):
    E=sorted(rng.sample(range(12),rng.randint(2,5))); C=sorted(rng.sample(range(18),rng.randint(1,9)))
    p=dist(len(E)); b=[F(rng.randint(1,20),100*len(E)) for _ in E];q=dict(zip(C,dist(len(C))))
    check(E,p,b,C,q)
print('500 exact rational multi-energy block/chi-square/variance/scope cases PASS')
for p1 in [F(1,7),F(1,3),F(1,2),F(4,5)]:
    for m in range(41):
        E=[0,3];C=[3*j for j in range(m+1)];p=[1-p1,p1];b=[F(2,17),F(3,19)]
        q={3*j:F(comb(m,j))*p1**j*(1-p1)**(m-j) for j in range(m+1)}
        B,B0,vS,vC=check(E,p,b,C,q)
        assert vC==m*vS
        assert B==B0+(b[0]*p1+b[1]*(1-p1))/(m+1)
print('164 exact binomial variance saturation cases PASS')
for _ in range(250):
    E=sorted(rng.sample(range(8),rng.randint(2,4)));C=sorted(rng.sample(range(12),rng.randint(1,7))); p=dist(len(E));s=F(3,7);b=[s*x for x in p];q=dict(zip(C,dist(len(C))))
    B,B0,_,_=check(E,p,b,C,q)
    delta=F(rng.randint(1,19),20); threshold=delta*(1-B/s)
    eps=threshold*F(rng.randint(0,10),10)
    target=s*(1-eps/delta)
    assert B<=target<=s
    t=(target-B)/(s-B) if s>B else F(0)
    assert 0<=t<=1 and B+t*(s-B)==target
    # M=P+t(I-P), pure detection=1, incoherent detection=target/s.
    assert (1-delta)+delta*target/s==1-eps
print('250 exact matched-null finite-miss boundary cases PASS')
for m in [1,2,5,10,20,50,100]:
    q=[2/(m+1)*sin(pi*(j+1)/(m+1))**2 for j in range(m)];q=[0]+q+[0]
    d=sum((a-b)**2/(a+b) for a,b in zip(q,q[1:]) if a+b)
    hell=sum((a**.5-b**.5)**2 for a,b in zip(q,q[1:]))
    assert hell-1e-12<=d<=2*hell+1e-12
    assert abs(hell-(2-2*__import__('math').cos(pi/(m+1))))<1e-12
    print('sine ladder m=%d mean=%.1f relative excess=%.9g'%(m,(m-1)/2,d/2))
print('end_utc',datetime.now(timezone.utc).isoformat())
print('Arithmetic checks only; no experimental or detector-rate data.')
