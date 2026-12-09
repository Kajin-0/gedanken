# Actual local bounded heuristic search, 2026-12-08. Not certified.
# Requires numpy/scipy; OPENBLAS_NUM_THREADS=1. No VPS.
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import toeplitz

# Constant-target search (onset 2,3,4).
for m in [2,3,4]:
    for N in [32,128,512]:
        js=np.arange(m,m+N); f=np.sinc(js/2); G=toeplitz(np.sinc(np.arange(N)/2))
        fun=lambda a:1-2*f@a+a@G@a
        jac=lambda a:2*(G@a-f)
        a=np.zeros(N); l=0.;h=4.
        for _ in range(20):
            v=(l+h)/2
            a=minimize(lambda a:fun(a)+v*np.sum(abs(a)**3),a,jac=lambda a:jac(a)+3*v*a*abs(a),method='L-BFGS-B',options={'maxiter':300,'ftol':1e-12}).x
            if np.linalg.norm(a,3)>.999:l=v
            else:h=v
        print("constant",m,N,fun(a))
# Actual squared errors:
# m2: .6421342166897288 .6242052712782484 .618843932402668
# m3: .8227536153862791 .8076737285764497 .8031252916112133
# m4: .8226375659781118 .8099089390796429 .8059960267014894

# Linear target, imaginary coefficients -i*a. Actual accepted case m=2,N=32.
for m in [1,2]:
    for N in [4,8,12,16,24,32,64]:
        j=np.arange(m,m+N);k=np.arange(N);G=toeplitz(np.sinc(k/2))
        f=np.sqrt(48)*(-np.cos(np.pi*j/2)/(2*np.pi*j)+np.sin(np.pi*j/2)/(np.pi**2*j*j))
        fun=lambda a:1-2*f@a+a@G@a
        jac=lambda a:2*(G@a-f)
        a=np.zeros(N);l=0.;h=4.
        for _ in range(25):
            v=(l+h)/2
            a=minimize(lambda a:fun(a)+v*np.sum(abs(a)**3),a,jac=lambda a:jac(a)+3*v*a*abs(a),method='L-BFGS-B',options={'maxiter':1000,'ftol':1e-14}).x
            if np.linalg.norm(a,3)>.99:l=v
            else:h=v
        ai=np.rint(a*1e5).astype(int);a=ai/1e5
        su=max(a[k:]@G[:N-k,:N-k]@a[k:] for k in range(N))
        print("linear",m,N,fun(a),np.linalg.norm(a,3),su,ai.tolist() if fun(a)<.25 and su<1 else '')
        if fun(a)<.25 and su<1:break
# Actual onset2 squared errors N=4,8,12,16,24,32:
# .34577357791486446 .2938234675377769 .27146146199677645 .26071737044941645 .25086632372003903 .24557146161486676
# Exact certificate for last candidate is separate JS code. 
