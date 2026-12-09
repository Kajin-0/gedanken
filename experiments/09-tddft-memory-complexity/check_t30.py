# Sparse formal perturbation, not full-volume diagonalization. Periodic spin
# chain, L divisible by 4, evaluates local Taylor coefficient at q=pi/2.
from collections import defaultdict
from fractions import Fraction as F
from math import pi, cos
import platform
import numpy as np

def calc(L):
    mask=(1<<L)-1; a=sum(1<<i for i in range(0,L,2)); b=mask^a
    def energy(x):return (x & ((x<<1 & mask)|(x>>(L-1)))).bit_count()
    def K(v):
        out=defaultdict(int)
        for x,w in v.items():
            if w:
                for i in range(L):
                    j=(i+1)%L
                    if ((x>>i)^(x>>j))&1:out[x^(1<<i)^(1<<j)]+=w
        return {x:w for x,w in out.items() if w}
    def U(v):return {x:w*energy(x) for x,w in v.items() if energy(x)}
    def add(*terms):
        out=defaultdict(int)
        for v,c in terms:
            for x,w in v.items():out[x]+=c*w
        return {x:w for x,w in out.items() if w}
    def inner(v,w):return sum(c*w.get(x,0)*energy(x) for x,c in v.items())
    g0={a:F(1),b:F(1)}; gs=[g0]; E=[F(0)]
    for n in range(1,4):
        kg=K(gs[-1]); en=-(kg.get(a,F(0))+kg.get(b,F(0)))/2; E.append(en)
        rhs=add((kg,1),*((gs[n-j],E[j]) for j in range(1,n+1)))
        assert not rhs.get(a,0) and not rhs.get(b,0)
        gs.append({x:w/energy(x) for x,w in rhs.items() if energy(x)})
    assert E==[0,0,-L,0]
    den=F(0); norm=F(0); overlap=F(0); cross=F(0); AA=[];RR=[]
    for phase in ((1,0,-1,0),(0,1,0,-1)):
        def D(v):
            return {x:w*sum(((x>>i)&1)*phase[i%4] for i in range(L)) for x,w in v.items() if w}
        A1,A2,A3=map(D,gs[1:]); A1=add((A1,1)); A2=add((A2,1)); A3=add((A3,1))
        R2=add((U(U(A2)),1),(A2,-1),(U(K(A1)),-1),(K(U(A1)),-1)); assert not R2
        R3=add((U(U(A3)),1),(A3,-1),(U(K(A2)),-1),(K(U(A2)),-1),(K(K(A1)),1),(U(A1),-2*E[2]))
        den+=inner(A1,A1);norm+=inner(R3,R3);overlap+=inner(A1,R3);AA.append(A1);RR.append(R3)
    cross=inner(AA[0],RR[1])-inner(AA[1],RR[0]); coef=norm/den-(overlap**2+cross**2)/den**2
    assert (den,norm,overlap,cross,coef)==(4*L,392*L,32*L,0,34)
    print('L',L,'support sizes',list(map(len,gs)),'E2',E[2],'norm',norm,'den',den,'overlap',overlap,'coefficient',coef,flush=True)
    # Diagnostic R2 leading coefficient, all momenta except 0 and pi.
    # Use float only for these non-Gaussian-root frequencies.
    if L==16:
        for j in range(1,L):
            if j==L//2:continue
            q=2*pi*j/L;phase=np.exp(1j*q*np.arange(L))
            def Dcomplex(v):return {x:complex(w)*sum(phase[i] for i in range(L) if (x>>i)&1) for x,w in v.items()}
            A1,A2=map(Dcomplex,gs[1:3]); R2=add((U(U(A2)),1),(A2,-1),(U(K(A1)),-1),(K(U(A1)),-1));den2=sum(abs(w)**2*energy(x) for x,w in A1.items()); norm2=sum(abs(w)**2*energy(x) for x,w in R2.items());ov2=sum(np.conj(w)*R2.get(x,0)*energy(x) for x,w in A1.items());
            assert abs(norm2/den2-abs(ov2/den2)**2-16*cos(q)**2)<1e-10
        print('14 Fourier coefficient checks passed',flush=True)
print('Python',platform.python_version(),'NumPy',np.__version__,flush=True)
for L in (16,32,64):calc(L)
