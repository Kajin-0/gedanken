"""B15 diagnostics: spin-chain propagation and overlapping finite Weyl-field model.
Finite oscillator truncation is a diagnostic, not a relativistic field simulation.
"""
import math, sys
import numpy as np
import scipy
from scipy.linalg import expm
from scipy.sparse import csr_matrix, eye, kron
from scipy.sparse.linalg import expm_multiply
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
# Exact one-excitation XY chain, nonuniform bonds.
for ell in (1,2,3,4):
    J=np.linspace(.7,1.3,ell); H=np.diag(J,1)+np.diag(J,-1)
    ts=np.array([.08,.04,.02,.01]); amp=np.array([abs(expm(-1j*H*t)[-1,0]) for t in ts]); lead=np.prod(J)*ts**ell/math.factorial(ell)
    slope=np.polyfit(np.log(ts),np.log(amp),1)[0]
    assert abs(slope-ell)<.01 and abs(amp[-1]/lead[-1]-1)<.001
    print(f'XY ell={ell}: amplitude exponent={slope:.9g}, leading ratio={amp[-1]/lead[-1]:.9g}')
X=csr_matrix([[0,1],[1,0]],dtype=complex); Y=csr_matrix([[0,-1j],[1j,0]]); Z=csr_matrix([[1,0],[0,-1]],dtype=complex)

def experiment(ell,n,T):
    # tensor order material sites 0..ell, receiver, field1, field2
    dims=[2]*(ell+2)+[n,n]; r=ell+1; f1=r+1; f2=r+2
    def op(terms):
        out=csr_matrix([[1]],dtype=complex)
        for i,d in enumerate(dims): out=kron(out,terms.get(i,eye(d,format='csr')),format='csr')
        return out
    a=csr_matrix(np.diag(np.sqrt(np.arange(1,n)),1)); ad=a.getH()
    phi=lambda f:f*ad+f.conjugate()*a
    # Choosing the read axis according to the vacuum-one coherence phase.
    read=Y if ell%2==0 else X
    gs=.3j; g1=.4; g2=.4j; gr=.5; J=.8
    H0=op({0:X,f1:phi(g1)})+op({ell:read,f2:phi(g2)})+op({r:Z,f2:phi(gr)})
    for i in range(ell): H0+=J/2*(op({i:X,i+1:X})+op({i:Y,i+1:Y}))
    Hs=op({f1:phi(gs)})
    psi=np.zeros(np.prod(dims),complex)
    psi[0]=1/math.sqrt(2);psi[n*n]=1/math.sqrt(2)
    def rr(H):
        v=expm_multiply(-1j*T*H,psi).reshape(dims)
        v=np.moveaxis(v,r,0).reshape(2,-1)
        return v@v.conj().T
    delta1=abs(2*np.imag(np.conj(g1)*gs));delta2=abs(2*np.imag(np.conj(gr)*g2))
    D=np.linalg.norm(rr(H0+Hs)-rr(H0),ord='nuc')/2
    bound=2*delta1*delta2*(2*J)**ell*T**(ell+4)/math.factorial(ell+4)
    assert D<=bound+1e-11, (ell,n,T,D,bound)
    return D,bound
for ell in (0,1,2):
    ts=np.array([.3,.15,.075,.0375]); vals=[]
    for t in ts:
        d,b=experiment(ell,7,t);vals.append(d)
        assert d>0
    slope=np.polyfit(np.log(ts),np.log(vals),1)[0]
    d2,b2=experiment(ell,10,ts[0]); discrepancy=abs(d2-vals[0])
    assert abs(slope-(ell+4))<.12 and discrepancy<1e-9,(ell,slope,discrepancy)
    print(f'overlap ell={ell}: trace-distance exponent={slope:.9g}, predicted={ell+4}, largest-time D/bound={vals[0]/b2:.9g}, Fock-cutoff difference={discrepancy:.3g}')
print('PASS 16 XY time points and 15 overlapping field/probe evolutions (including cutoff comparisons)')

# Entirely field-mediated serial chain, including internal links. No bounded XY bonds.
# Independent oscillator per link. The constant quadratures check the CCR mechanism,
# not actual field delays, which require smooth localized free-field profiles.
def serial_field(m,n,T):
    # m internal material-to-material field edges, m+1 material qubits, receiver
    nq=m+2; nf=m+2; dims=[2]*nq+[n]*nf; r=nq-1
    def op(terms):
        out=csr_matrix([[1]],dtype=complex)
        for i,d in enumerate(dims): out=kron(out,terms.get(i,eye(d,format='csr')),format='csr')
        return out
    a=csr_matrix(np.diag(np.sqrt(np.arange(1,n)),1)); ad=a.getH()
    phi=lambda f:f*ad+f.conjugate()*a
    gs=.3j; gw=.4; ge=.4j; gr=.5
    H0=op({0:X,nq:phi(gw)})
    for i in range(m):
        H0+=op({i:Y,nq+i+1:phi(ge)})+op({i+1:X,nq+i+1:phi(gw)})
    H0+=op({m:Y,nq+nf-1:phi(ge)})+op({r:Z,nq+nf-1:phi(gr)})
    Hs=op({nq:phi(gs)})
    psi=np.zeros(np.prod(dims),complex); psi[0]=1/math.sqrt(2);psi[n**nf]=1/math.sqrt(2)
    def rr(H):
        v=expm_multiply(-1j*T*H,psi).reshape(dims)
        v=np.moveaxis(v,r,0).reshape(2,-1)
        return v@v.conj().T
    D=np.linalg.norm(rr(H0+Hs)-rr(H0),ord='nuc')/2
    k0=abs(2*np.imag(np.conj(gw)*gs));ki=abs(2*np.imag(np.conj(gw)*ge));kr=abs(2*np.imag(np.conj(gr)*ge))
    bound=(2**(m+1))*k0*ki**m*kr*T**(2*m+4)/math.factorial(2*m+4)
    assert D<=bound+1e-11
    return D,bound
for m in (1,2):
    ts=np.array([.4,.32,.256,.2048]); vals=[]
    for t in ts:
        d,b=serial_field(m,5,t);vals.append(d)
        assert d>0
    slope=np.polyfit(np.log(ts),np.log(vals),1)[0]
    d2,b2=serial_field(m,6,ts[0]); discrepancy=abs(d2-vals[0])
    assert abs(slope-(2*m+4))<.2 and discrepancy<1e-8,(m,slope,discrepancy)
    print(f'serial field m={m}: trace-distance exponent={slope:.9g}, predicted={2*m+4}, largest-time D/bound={vals[0]/b2:.9g}, Fock-cutoff difference={discrepancy:.3g}')
print('PASS 10 serial-field evolutions including cutoff comparisons')
