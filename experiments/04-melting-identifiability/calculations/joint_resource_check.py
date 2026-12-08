from math import log, exp, log1p, isfinite
from fractions import Fraction as F
from datetime import datetime, timezone
import sys
print('Python',sys.version.split()[0],'start',datetime.now(timezone.utc).isoformat())
b=F(1,20); J=F(1); c=F(1,8); d=2
ngeom=0; cases=0; upperchecks=0; lowerchecks=0; small=0; hot=0; cold=0; worst=0.
for L in (1,2,3):
    V=L*L
    edges=[(i*L+j,i*L+j+1) for i in range(L) for j in range(L-1)]+[(i*L+j,(i+1)*L+j) for i in range(L-1) for j in range(L)]
    ext=[int(i==0)+int(i==L-1)+int(j==0)+int(j==L-1) for i in range(L) for j in range(L)]
    data=[]
    for mask in range(1<<V):
        S=[(mask>>i)&1 for i in range(V)]; s=sum(S); C=sum(S[i]!=S[j] for i,j in edges); B=sum(x*y for x,y in zip(S,ext)); P=B+C
        et=sum(not S[i] and not S[j] for i,j in edges)
        E0=-(V-s)+F(et,2)+C
        assert E0+L==F(B,4)+F(3*C,4)
        assert E0+L>=4*c*s/L
        data.append((s,E0+L)); ngeom+=1
    for eta in map(F,('0','1/100','1','1000')):
        for beta in (.01,.1,1.,10.,100.):
            for q in (2,8,2*2**16):
                lam=log(q/d); a=4*float(c)/L-float(b*eta)
                # Scalar A onsite -eta on d states, zero A bond. T q degenerate
                # ground and q excited internal states, with trivial energy gap 1.
                weights=[-beta*float(rel-b*eta*s)+s*(log(d/q)-log1p(exp(-beta))) for s,rel in data]
                z=max(weights); norm=sum(exp(x-z) for x in weights)
                m=sum(s*exp(x-z) for (s,_),x in zip(data,weights))/(V*norm)
                assert 0<=m<=1+1e-12
                D=d+2*q
                den=lam+beta*a
                if den>0:
                    ub=min(1.,log(2)/den); worst=max(worst,m-ub); assert m<=ub+1e-12; upperchecks+=1
                if eta>0:
                    lb=max(0.,1-((1+2*float(b*J))/L+log(D)/beta)/float(b*eta)); worst=max(worst,lb-m); assert m>=lb-1e-12; lowerchecks+=1
                if q==d*2**16:
                    if a>=0:
                        assert m<=1/16+1e-12; small+=1
                    if beta*float(b*eta)<=lam/2:
                        assert m<=1/8+1e-12; hot+=1
                    if eta>0 and L>=8*(1+2*float(b*J))/float(b*eta) and beta>=8*log(D)/float(b*eta):
                        assert m>=3/4-1e-12; cold+=1
                cases+=1
print('exact geometric subsets',ngeom)
print('direct scalar partition cases',cases,'upper bounds',upperchecks,'lower bounds',lowerchecks)
print('padded gates small',small,'hot',hot,'cold',cold,'max positive violation',worst)
print('end',datetime.now(timezone.utc).isoformat())
