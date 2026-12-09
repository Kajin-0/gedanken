import numpy as np
import sympy as sp
import platform
print('versions',platform.python_version(),np.__version__,sp.__version__)
t,a=sp.symbols('t a',real=True)
assert sp.factor((t-a*t/(t*t-1)+a/t)*t*(t*t-1)-(t**4-t*t-a))==0
for alpha in (1e-8,1e-6,1e-4,.01,.1,.5,.99):
    A=np.array([[2,np.sqrt(alpha/2),np.sqrt(alpha/2)],[np.sqrt(alpha/2),1,0],[np.sqrt(alpha/2),0,3]])
    assert np.linalg.eigvalsh(A)[0]>0
    q=np.sqrt(2*alpha/(np.sqrt(1+4*alpha)+1)) # stable expression for sqrt((sqrt(1+4a)-1)/2)
    x=2+1j*q; z=np.sqrt(x)
    assert z.imag>0
    assert abs((x-2)**4-(x-2)**2-alpha)<1e-13
    print('alpha',alpha,'unstable z',z)
# Three point curvature and passive exact cancellation lower bound;
# deterministic random pole weights and removed subsets.
rng=np.random.default_rng(20261208); count=0; worst=1e99
for N in (1,2,4,8,16,32,64,128):
    lam=1+(np.arange(N)+.5)/N
    for r in sorted({0,N//4,N//2,3*N//4,N}):
        for trial in range(20):
            keep=np.ones(N,dtype=bool);keep[rng.choice(N,r,replace=False)]=False
            # choose any positive new slope and constant, ensure positive stiffness via Schur complement
            l=rng.uniform(.5,2); D=3+rng.uniform(0,2)
            extra_lam=rng.uniform(.5,4,4);extra_mass=rng.uniform(0,.05,4)
            def F(y):return -l*y-D+np.sum(1/N/(y+lam[keep]))+np.sum(extra_mass/(y+extra_lam))
            vals=np.array([F(y) for y in (1.,2.,3.)]); K=vals@[1.,-2.,1.]; lower=(1-r/N)/30
            assert K>=lower-1e-12
            err=np.max(abs(1/vals+1/(np.array([1,2,3])+3)))
            bound=lower/(144+6*lower)
            assert err>=bound-1e-12
            if bound>0:worst=min(worst,err/bound)
            count+=1
print('passive curvature checks',count,'min error/bound',worst)
