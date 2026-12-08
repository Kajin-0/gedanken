import itertools, math, sys
from collections import Counter
import mpmath as mp
mp.mp.dps=80
q,g,L=10,8,3
N=L*L
edges=[(i*L+j,((i+1)%L)*L+j) for i in range(L) for j in range(L)]+[(i*L+j,i*L+(j+1)%L) for i in range(L) for j in range(L)]
M=len(edges)
def partitions(s=(0,),k=1):
    if len(s)==N:
        yield s,k
    else:
        for v in range(k+1):
            yield from partitions(s+(v,),max(k,v+1))
counts=Counter(); npart=0
for s,k in partitions():
    npart+=1
    counts[sum(s[i]!=s[j] for i,j in edges)]+=math.prod(range(q-k+1,q+1))
assert sum(counts.values())==q**N
assert counts[0]==q and min(k for k in counts if k)>0
assert min(k for k in counts if k)==4
assert counts[4]==q*(q-1)*N
C=counts[4]*4*g//q
assert C==4*g*(q-1)*N
print('Python',sys.version.split()[0],'mpmath',mp.__version__)
print('partitions',npart,'spin configurations',sum(counts.values()),'minimum mismatch',min(k for k in counts if k),'count',counts[4],'active coefficient',C)
Kc=mp.log(1+mp.sqrt(q)); E=mp.mpf('.5')
def K(b,l):return b+mp.log1p(g*mp.exp(-b*E))-mp.log1p(g*mp.exp(-b*(E+l)))
def Kb(b,l):return 1-E*g*mp.exp(-b*E)/(1+g*mp.exp(-b*E))+(E+l)*g*mp.exp(-b*(E+l))/(1+g*mp.exp(-b*(E+l)))
roots=[mp.findroot(lambda b:K(b,l)-Kc,(mp.mpf('.1'),2*Kc)) for l in (0,1)]
Ts=[1/b for b in roots]
shift=(Ts[1]-Ts[0])/Ts[0]
assert shift>=mp.mpf('.1')
assert all(abs(K(b,l)-Kc)<mp.mpf('1e-70') for b,l in zip(roots,(0,1)))
for l in range(11):
    for b in map(mp.mpf,['.01','.1','.5','1','2','4','8','16']):assert Kb(b,mp.mpf(l)/10)>=mp.mpf('.5')
f=lambda x:mp.nstr(x,15)
print('Kc',f(Kc),'T0',f(Ts[0]),'T1',f(Ts[1]),'relative shift',f(shift),'half gap',f((Ts[1]-Ts[0])/2),'Kb endpoints',*(f(Kb(b,l)) for b,l in zip(roots,(0,1))))
def active(b,l):
    A=1+g*mp.exp(-b*E); B=1+g*mp.exp(-b*(E+l))
    Z=sum(c*A**(M-k)*mp.exp(-b*k)*B**k for k,c in counts.items())
    # positive sums to avoid cancellation
    Zactive=sum(c*A**(M-k)*mp.exp(-b*k)*sum(math.comb(k,j)*(B-1)**j for j in range(1,k+1)) for k,c in counts.items())
    Zno=sum(c*A**(M-k)*mp.exp(-b*k) for k,c in counts.items())
    assert abs((Zactive+Zno)/Z-1)<mp.mpf('1e-70')
    return Zactive/Z
prev=None
for b in map(mp.mpf,['2','4','6','8','12','20']):
    p0,p1=active(b,0),active(b,1)
    assert 0<p1<p0<1
    r0=p0/(C*mp.exp(-b*mp.mpf('4.5')));r1=p1/(C*mp.exp(-b*mp.mpf('5.5')))
    n=int(mp.ceil(mp.log(10)/(-mp.log1p(-p0))))
    a0=mp.exp(n*mp.log1p(-p0));a1=mp.exp(n*mp.log1p(-p1))
    lo=a0/2; hi=(a0+1-a1)/2
    lower_mm=a0*a1/(a0+a1)
    upper_mm=a0/(a0+a1) if a0+a1>=1 else max(a0,1-a1)
    assert lo<=hi and lower_mm<=upper_mm
    print('b',b,'p0',f(p0),'p1',f(p1),'ratio0',f(r0),'ratio1',f(r1),'n',n,'Bayes bracket',f(lo),f(hi),'minimax bracket',f(lower_mm),f(upper_mm))
    prev=(r0,r1)
assert max(abs(x-1) for x in prev)<mp.mpf('.002')
print('all checks passed')
