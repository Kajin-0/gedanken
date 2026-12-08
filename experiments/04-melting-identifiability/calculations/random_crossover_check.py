from fractions import Fraction as F
from datetime import datetime, timezone
from math import isqrt
import sys
print('start UTC', datetime.now(timezone.utc).isoformat(), 'Python', sys.version.split()[0])
# beta*J = 1/20, K=(5/2)J, beta*K=1/8. J=1 in tests.
beta=F(1,20); J=F(1); K=F(5,2)*J
# Use integer multiples of 1/8 for boundary bounds to make exhaustive checks exact.
cases=0; mixed=0; smallest=None
for L in range(1,5):
    V=L*L
    edges=[(i*L+j,i*L+j+1) for i in range(L) for j in range(L-1)] + [(i*L+j,(i+1)*L+j) for i in range(L-1) for j in range(L)]
    external=[int(i==0)+int(i==L-1)+int(j==0)+int(j==L-1) for i in range(L) for j in range(L)]
    for mask in range(1<<V):
        S=[(mask>>k)&1 for k in range(V)]; N=mask.bit_count(); nt=V-N
        C=sum(S[i]!=S[j] for i,j in edges)
        Bs=sum(a*b for a,b in zip(S,external)); Bt=4*L-Bs
        et=sum(not S[i] and not S[j] for i,j in edges)
        # trivial-sector energy is -N_T + |E_T|/2 = -(B_T+C)/4.
        assert -4*nt+2*et == -(Bt+C)
        P=Bs+C
        assert P*P>=16*N
        # gap >= - beta*eta*N + (1/8) Bs + (5/8) C.
        gap8=2*(4*L-4*nt+2*et+4*C) - P  # 8*(-nt+et/2+C+L) - P
        assert gap8==Bs+5*C
        assert gap8>=P
        if N:
            assert gap8>=4
            smallest=gap8 if smallest is None else min(smallest,gap8)
            # at eta=1/(4 beta L), energy loss <= N/(4L);
            # gap >= 1/4 follows by squaring P >= 4 sqrt(N).
            assert L*gap8-2*N>=2*L
        if 0<N<V: mixed+=1
        cases+=1
    print('L',L,'subsets',1<<V)
print('exact subsets',cases,'mixed',mixed,'minimum right-side relative gap lower bound',str(F(smallest,8)))
# Mixed corner counterexample: beta*||a_site|| <= 1, L=8; guard=1 per interface.
L=8; V=L*L; nt=V-1; et=2*L*(L-1)-2
mixed_upper=-nt+F(et,2)+2+1
assert mixed_upper==-L+3 and mixed_upper<1
print('corner L',L,'mixed energy upper given beta*site_norm<=1',str(mixed_upper))
# Exact crossover bracket: guarantee trivial for L< (1/2)/(beta eta),
# nontrivial by integer L> (1+2 beta J)/(beta eta).
for eta in (F(1),F(1,10),F(1,100),F(1,10000)):
    lo=F(1,2)/(beta*eta); hi=(1+2*beta*J)/(beta*eta)
    floor_hi=hi.numerator//hi.denominator+1
    assert beta*(-eta*floor_hi**2+2*J*floor_hi)<-floor_hi
    print('eta',str(eta),'first loss lower',str(lo),'guaranteed nontrivial by',floor_hi)
print('end UTC',datetime.now(timezone.utc).isoformat())
