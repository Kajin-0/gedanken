import sys
import numpy as np
import scipy
from scipy.linalg import expm, eigvalsh, svdvals
from math import sin, sqrt
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
# Ideal two-mode quartic model, not a microscopic time evolution.
# v(d,l)=|d|^2|l|^2; fiber diameter=1/4; midpoint g(l)=y(1-y)/2.
for M in (16,32,64,128,256):
    n,l=np.indices((M+1,M+1)); ok=n+l<=M
    centered=(n*l-.5*M*l+.5*l*(l-1))/M**2
    norm=np.max(abs(centered[ok])); assert abs(norm-.125)<=1/M
    # Pair exchange: v=2 Re(conj(d)^2 l^2), fiber diameter=1.
    k=np.arange(M-1); b=np.sqrt((k+1)*(k+2)*(M-k)*(M-k-1))/M**2
    A=np.diag(b,2)+np.diag(b,-2); pairnorm=np.max(abs(eigvalsh(A)))
    assert abs(pairnorm-.5)<=3/M
    # Integrated quartic cancellation for a noncommuting group commutator.
    B=np.diag(np.arange(M+1)*(M-np.arange(M+1))/M**2)
    UA=expm(-1j*A); UB=expm(-1j*B)
    err=svdvals(UA@UB@UA.conj().T@UB.conj().T-np.eye(M+1))[0]
    assert err*M<5
    print(f'M={M} centered_cross_norm={norm:.9f} pair_norm={pairnorm:.9f} cancellation_error={err:.9f} M_error={M*err:.9f}')
# Fixed-number condensate cat for balanced rotated Kerr: z+ and z- share l.
# common bypass amplitude sqrt(1-r^2), no padding needed in this case.
# v(z)=|(d+l)/sqrt(2)|^4, v+=r^4, v-=0.  Both branches total M.
# Exact phase-only trial trace distance is computed in each loss-count block.
from scipy.stats import binom
r=.9; beta=.55; c=1.4
for M in (16,32,64,128,256):
    d=r/sqrt(2); l=d; loss=beta*l*l
    ov_in=1-2*d*d
    ov_out=(1-loss-2*d*d)/(1-loss)
    k=np.arange(M+1); p=binom.pmf(k,M,loss)
    theta=c*c*(1-1/M)*r**4
    # branch phase trial; normalization of branch cat under phase shift differs exponentially.
    # use exact original and separately normalized phase trial global cat.
    n0=2*(1+ov_in**M); n1=2*(1+np.cos(theta)*ov_in**M)
    tv=0.
    for k0,p0 in zip(k,p):
        t=ov_out**int(M-k0); u=np.array([1.,0.]); w=np.array([t,sqrt(max(0.,1-t*t))]);
        x=sqrt(p0)*(u+w)/sqrt(n0); y=sqrt(p0)*(np.exp(-1j*theta)*u+w)/sqrt(n1)
        tv+=.5*np.sum(abs(eigvalsh(np.outer(x,x.conj())-np.outer(y,y.conj()))))
    target=abs(sin(c*c*r**4/2)); assert abs(tv-target)<.1
    print(f'M={M} phase_trial_TV={tv:.9f} interior_limit={target:.9f} phase={theta:.9f}')
print('PASS: 5 cross-Kerr norms, 5 pair-exchange norms, 5 noncommuting cancellation checks, 5 fixed-number cat phase-trial checks')
