"""Exact rational moment correction and Jacobi-prefix checks for tiled Cantor measures."""
from fractions import Fraction as F
from math import comb
import datetime, hashlib, platform

def cantor_moments(r,degree):
    M=[F(1)]
    for k in range(1,degree+1):
        M.append(sum(F(comb(k,j),2)*(1-r)**(k-j)*r**j*M[j] for j in range(k))/(1-r**k))
    return M

def power_sums(N,degree):
    S=[N]
    for p in range(1,degree+1):
        num=N**(p+1)-sum(comb(p+1,j)*S[j] for j in range(p))
        assert num%(p+1)==0
        S.append(num//(p+1))
    return S

def tiled_moments(r,N,degree,kind):
    M=cantor_moments(r,degree); S=power_sums(N,degree+1)
    out=[]
    for k in range(degree+1):
        if kind==0: out.append(sum(comb(k,j)*S[k-j]*M[j] for j in range(k+1))/N**(k+1))
        else: out.append(sum(comb(k,j)*(2*S[k-j+1]+S[k-j])*M[j] for j in range(k+1))/N**(k+2))
    return out

def solve(A,b):
    A=[list(row)+[v] for row,v in zip(A,b)]; n=len(A)
    for i in range(n):
        p=next(j for j in range(i,n) if A[j][i]); A[i],A[p]=A[p],A[i]
        q=A[i][i]; A[i]=[v/q for v in A[i]]
        for j in range(n):
            if j!=i:
                q=A[j][i]; A[j]=[x-q*y for x,y in zip(A[j],A[i])]
    return [row[-1] for row in A]

def jacobi_prefix(M,n):
    def inner(p,q): return sum(a*b*M[i+j] for i,a in enumerate(p) for j,b in enumerate(q))
    pp=[F(0)]; p=[F(1)]; prev=F(1); ans=[]
    for k in range(n):
        norm=inner(p,p); xp=[F(0)]+p; b=inner(xp,p)/norm
        a_prev=norm/prev if k else F(0)
        q=xp[:]
        for i,x in enumerate(p): q[i]-=b*x
        for i,x in enumerate(pp): q[i]-=a_prev*x
        nextnorm=inner(q,q); ans.append((b,nextnorm/norm)); prev=norm; pp,p=p,q
    return ans

counts={'exact_moments':0,'positive_reweighting':0,'jacobi_prefix':0}; maxN=0
for r in [F(1,3),F(1,4),F(2,5)]:
    for kind in [0,1]:
        for n in range(1,7):
            K=2*n; target=[F(1,k+1) if kind==0 else F(2,k+2) for k in range(K+1)]
            N=4
            while True:
                M=tiled_moments(r,N,2*K,kind)
                A=[[M[i+j] for j in range(K+1)] for i in range(K+1)]
                a=solve(A,[target[i]-M[i] for i in range(K+1)])
                if sum(abs(x) for x in a)<=F(1,2): break
                N*=2
                assert N<=2**50
            assert M[0]==1
            assert sum(abs(x) for x in a)<=F(1,2); counts['positive_reweighting']+=1
            adjusted=[M[k]+sum(a[j]*M[k+j] for j in range(K+1)) for k in range(K+1)]
            assert adjusted==target; counts['exact_moments']+=1
            assert jacobi_prefix(adjusted,n)==jacobi_prefix(target,n); counts['jacobi_prefix']+=1
            maxN=max(maxN,N)
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat())
print('Python',platform.python_version(),'exact Fraction arithmetic')
print(counts,'total',sum(counts.values()),'PASS','max tile count',maxN)
print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
