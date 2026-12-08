from fractions import Fraction as F
from collections import Counter, defaultdict
from itertools import product
from math import log, sqrt, lcm, log1p
import numpy as np

def allowed(k):
    return [x for x in product((0,1),repeat=k) if all(not(a and b) for a,b in zip(x,x[1:]))]

def prob(w):
    p=F(2 if w[0]==0 else 1,3)
    for a,b in zip(w,w[1:]):
        p*=F(1,2) if a==0 else F(int(b==0))
    return p

def circuit(k):
    ps={w:prob(w) for w in allowed(k)};M=lcm(*(p.denominator for p in ps.values()))
    adj=defaultdict(list)
    for w,p in ps.items():adj[w[:-1]].extend([w[1:]]*int(M*p))
    stack=[(0,)*(k-1)];path=[]
    while stack:
        if adj[stack[-1]]:stack.append(adj[stack[-1]].pop())
        else:path.append(stack.pop())
    labels=path[::-1][:-1];assert len(labels)==M
    bits=[v[0] for v in labels]
    words=[tuple(bits[(i+j)%M] for j in range(k)) for i in range(M)]
    assert {w:F(n,M) for w,n in Counter(words).items()}==ps
    assert all(tuple(bits[(i+j)%M] for j in range(k-1))==v for i,v in enumerate(labels))
    return labels,bits,words,ps

eps=F(1,10000); h_g=2*log(2)/3; ntests=0
for k in [2,3,4,5,6,8,10,12]:
    labels,bits,words,ps=circuit(k);M=len(bits);classes=defaultdict(list)
    for i,v in enumerate(labels):classes[v].append(i)
    # exact incoming mass from deterministic cyclic shift plus within-label uniform shuffle
    incoming=[F(0)]*M; rowchecks=0
    for i in range(M):
        nxt=(i+1)%M;C=classes[labels[nxt]]
        # aggregate all shuffle contributions by class rather than forming dense matrix
        incoming[nxt]+=1-eps
        assert all(labels[j]==labels[nxt] for j in C[:1])
        rowchecks+=1
    for C in classes.values():
        for j in C:incoming[j]+=eps*len(C)/len(C)
    assert all(x==1 for x in incoming)
    assert any(labels[i]==labels[(i+1)%M] for i in range(M))
    # all transitions preserve original k-word; exact conditional DLR for all b<=k-2
    for b in range(1,k-1):
        marg=Counter()
        for w in words:marg[w[:b+2]]+=1
        for a,c in product((0,1),repeat=2):
            valid=[w for w in allowed(b+2) if w[0]==a and w[-1]==c]
            weights=[2**sum(w[1:-1]) for w in valid]
            n=sum(marg[w] for w in valid);z=sum(weights)
            assert n>0
            for w,wt in zip(valid,weights):assert F(marg[w],n)==F(wt,z);ntests+=1
    ef=float(eps);H=-ef*log(ef)-(1-ef)*log(1-ef)
    hb=H+ef*sum(len(C)*log(len(C)) for C in classes.values())/M
    print('window',k,'period',M,'allowed_words',len(ps),'mixing_entropy_upper',hb,'fraction_gibbs',hb/h_g)
print('exact conditional probabilities checked',ntests,'Gibbs entropy',h_g,'Gibbs pressure',log(2))
# Exact 1D equilibrium Markov marginals and block entropy brackets.
# P00=1/r, P01=1-1/r, P10=1, P11=0; lambda=r(r-1).
def H(p):
    p=np.asarray(p);p=p[p>0];return -sum(p*np.log(p))
count=0; maxwidth=0; minmargin=1e9
for lam in [.1,2.,10.,100.,1e4]:
    r=(1+sqrt(1+4*lam))/2;p=log(r);P=np.array([[1/r,1-1/r],[1,0]])
    rho=(r-1)/(2*r-1);pi=np.array([1-rho,rho]);h=pi[0]*H(P[0]);mu=log(lam)
    assert abs(h+mu*rho-p)<1e-12
    for n in [1,2,4,8,16,32,64,128]:
        Hm=H(pi)+(n-1)*h; Pgap=np.linalg.matrix_power(P,n+1);Hg=sum(pi[i]*H(Pgap[i]) for i in range(2));Hc=(n+1)*h-Hg
        sm=Hm+n*mu*rho;sc=Hc+n*mu*rho
        lo=max(sm/(n+1),sc/n);hi=sm/n
        assert lo-1e-12<=p<=hi+1e-12
        assert -1e-12<=Hm-Hc<=2*H(pi)+1e-12
        minmargin=min(minmargin,p-lo,hi-p);count+=1
        if n in [8,32,128]:print('pressure',lam,n,p,lo,hi,'width',hi-lo,'mutual_info',Hm-Hc)
print('pressure cases',count,'min margin',minmargin)
# Published central values used only as stipulated planning inputs, not certified.
p=11.5712;rl=.9392;rs=1.0376
print('hard sphere entropy gap/kB',p*(1/rl-1/rs))
for L in [16,64,256,1024]:
    R=(1+1/L)**3;print('3D relative width',L,R-1,'pressure width',p*(R-1),'entropy-gap width/kB',p*(R-1)*(1/rl-1/rs))
