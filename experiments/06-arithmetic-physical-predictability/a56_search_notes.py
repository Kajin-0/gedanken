# A56 heuristic search, actual local run 2026-12-08, not certified feasibility.
# Requires numpy, scipy; OPENBLAS_NUM_THREADS=1 was used. No VPS.
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import toeplitz

# Original first-event search on one moment-matched weight:
# w=.98 central |x|<=1/32, .02 at |x|>=7/32, .5 elsewhere in I.
for N in [16,32,64,128,256,512]:
    j=np.arange(N+1)
    F=np.sinc(j/2)+.12*(np.sinc(j/16)-np.cos(2*np.pi*j*15/64)*np.sinc(j/32))
    G=toeplitz(F[:N]); f=F[1:]
    def fun(a): return 1-2*f@a+a@G@a
    def jac(a): return 2*(G@a-f)
    def solve(lam,x):
        return minimize(lambda a:fun(a)+lam*np.sum(np.abs(a)**3),x,jac=lambda a:jac(a)+3*lam*a*np.abs(a),method='L-BFGS-B',options={'maxiter':1200,'ftol':1e-13,'gtol':1e-9}).x
    l=0.; h=10.; a=np.zeros(N)
    for _ in range(22):
        m=(l+h)/2; a=solve(m,a)
        if np.sum(np.abs(a)**3)>.499**3:l=m
        else:h=m
    a=solve(h,a)
    print(N,fun(a),np.linalg.norm(a,ord=3),max(a[k:]@G[:N-k,:N-k]@a[k:] for k in range(N)))
    if fun(a)<.249: break
# Actual columns N, endpoint squared, ell3 norm, maximum suffix squared:
# 16 0.4092132133259635 0.4989997181901722 0.26361904065839814
# 32 0.4039725978305269 0.4989995113627378 0.2715127935182176
# 64 0.39931231996271677 0.49899971454964 0.2767165561576648
# 128 0.39696690102659277 0.49899986094483567 0.2795230365822238
# 256 0.3957587501856661 0.4989999717731344 0.2809254497550663
# 512 0.39513858740945207 0.4989996201349296 0.2816725459358138

# Revised fixed-budget first event, reference w0:
for N in [4,8,12,16,24,32]:
    j=np.arange(N+1); f=np.sinc(j[1:]/2); G=toeplitz(np.sinc(j[:N]/2))
    def fun(a): return 1-2*f@a+a@G@a
    def jac(a): return 2*(G@a-f)
    x=np.zeros(N);l=0;h=4
    for _ in range(25):
        m=(l+h)/2
        res=minimize(lambda a:fun(a)+m*np.sum(np.abs(a)**3),x,jac=lambda a:jac(a)+3*m*a*np.abs(a),method='L-BFGS-B',options={'maxiter':2000,'ftol':1e-15,'gtol':1e-10})
        x=res.x
        if np.sum(np.abs(x)**3)>.99**3:l=m
        else:h=m
    a=np.round(x*1e5).astype(int);v=a/1e5
    print(N,fun(v),np.linalg.norm(v,ord=3),max(v[k:]@G[:N-k,:N-k]@v[k:] for k in range(N)),a.tolist())
    if fun(v)<.24 and np.linalg.norm(v,ord=3)<1 and max(v[k:]@G[:N-k,:N-k]@v[k:] for k in range(N))<.99:break
# Actual:
# 4 0.29276885491846194 0.9900023839739348 0.4422707365644458 [91973,-57299,5074,15940]
# 8 0.25325618029813934 0.9900036789243258 0.44534865228096854 [91082,-44963,-23114,41393,-6909,-27745,26447,-7000]
# 12 0.2391294835637261 0.9900012137405771 0.46432219312339074 [91378,-41394,-27373,37630,5089,-31595,9286,21951,-17130,-10993,22702,-11385]
# Exact certification of 12-coeff candidate is separate JS checker.
