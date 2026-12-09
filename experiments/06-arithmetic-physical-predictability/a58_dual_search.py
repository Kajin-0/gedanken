# Actual bounded local dual candidate generation, 2026-12-08.
# Numerical optimizer only; exact verification is a58_dual_tv_verify.js.
# OPENBLAS_NUM_THREADS=1. No VPS.
import numpy as np
from scipy.optimize import minimize
for K in [1,2,3,4,6,8,12]:
    ks=np.arange(-K,K+1)
    j=np.arange(2,10001)
    F=np.sinc((j[:,None]-ks)/2)
    G=np.sinc((ks[:,None]-ks)/2)
    f=np.sinc(ks/2)
    mask=ks!=0
    B=np.eye(len(ks))[:,mask]
    B[K,:]=-f[mask]
    base=np.eye(len(ks))[:,K]
    def fun(v):
        h=base+B@v
        c=F@h
        n=np.sqrt(h@G@h)
        q=np.sum(abs(c)**1.5)**(2/3)
        return .5*n+q,B.T@(.5*G@h/n+F.T@(np.sign(c)*np.sqrt(abs(c)))/np.sqrt(q))
    res=minimize(fun,np.zeros(2*K),jac=True,method='L-BFGS-B',options={'maxiter':300,'ftol':1e-13})
    b=base+B@res.x
    print(K,res.fun,'gap',1-res.fun,'norm',np.sqrt(b@G@b),'q',np.sum(abs(F@b)**1.5)**(2/3),'coeff',np.round(b,6))
# Actual finite-tail objectives:
# K1 .7697186938383597
# K2 .7439000861448015
# K3 .7148019037718178
# K4 .7038519399872295
# K6 .6994505005797876
# K8 .6964205649788981
# K12 .6932964575045768
# K3 coefficients [-.743596,1.256344,-.569700,1.190165,.028931,.000804,.017423]
# Rounded K3 vector [-744,1256,-570,1190,29,1,17]/1000 certified with rigorous infinite tail.
# Not a certified optimum; no feasible weight search was run.
