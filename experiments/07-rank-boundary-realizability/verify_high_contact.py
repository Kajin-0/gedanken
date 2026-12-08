from fractions import Fraction as Q
from datetime import datetime,timezone
import sys
# Rational projectors onto (q,+q) and (q,-q), q_i=t^(2^(i-1)), q_0=1.
def features(P,n):
    a=[P[i][j] for off in [0,n] for i in range(off,off+n) for j in range(i,off+n)]
    a += [P[i][n+j]-P[j][n+i] for i in range(n) for j in range(i+1,n)]
    a += [P[i][n+i]-P[0][n+i+1] for i in range(1,n-1)]
    return a+[P[n-1][2*n-1]]
checks=0
for m in range(1,9):
    n=m+1; p=2**m
    for b in range(2,13):
        E=2**(m-1); q=[b**E]+[b**(E-2**(i-1)) for i in range(1,n)]
        S=sum(x*x for x in q); den=2*S
        v=q+q; w=q+[-x for x in q]
        P=[[Q(x*y,den) for y in v] for x in v]; W=[[Q(x*y,den) for y in w] for x in w]
        assert sum(v[i]*w[i] for i in range(2*n))==0
        assert sum(P[i][i] for i in range(2*n))==sum(W[i][i] for i in range(2*n))==1
        D=[[P[i][j]-W[i][j] for j in range(2*n)] for i in range(2*n)]
        f=features(D,n); h=len(f)
        assert h==n*(n+1)+n*(n-1)//2+m
        assert f[:-1]==[0]*(h-1) and f[-1]==Q(1,S)
        S0=Q(S,b**(2*E)); t=Q(1,b)
        assert 1<=S0<=Q(4,3) and f[-1]==t**p/S0
        g=D[0][n+1]+D[1][n]
        assert g==2*t/S0 and g>=3*t/2
        for A in [P,W]:
            fs=features(A,n); probs=[(1+s*x/4)/(2*h) for x in fs for s in [-1,1]]
            assert sum(probs)==1 and min(probs)>=Q(1,4*h)
            assert abs(A[0][n+1]+A[1][n])<=Q(1,2)
        # A rank-four kernel element gives no linear map: X=E01+E10.
        K=[[Q(0) for j in range(2*n)] for i in range(2*n)]
        for i,j in [(0,1),(1,0)]: K[i][n+j]=K[n+j][i]=1
        assert all(x==0 for x in features(K,n)) and K[0][n+1]+K[1][n]==2
        checks+=1
print('exact rational orthogonal secants, feature residuals, positivity and kernel relations:',checks)
for m in range(1,9):
    p=2**m; print(f'm={m} d={2*(m+1)} p={p} lower exponent={Q(1,2*(p-1))} upper exponent={Q(1,2*p)}')
print('Python',sys.version.split()[0],'UTC',datetime.now(timezone.utc).isoformat(),'PASS')
