"""A9 finite spectral/record diagnostics. Not an asymptotic proof."""
import hashlib, sys, datetime
import numpy as np
import scipy
from scipy.special import rel_entr
rng=np.random.default_rng(20261208)
counts=dict(operator=0,record=0,shannon=0,leakage=0,clock=0,variance=0)
for _ in range(250):
    n=int(rng.integers(4,35)); m=int(rng.integers(2,8)); T=float(rng.uniform(.1,50)); s=float(rng.uniform(0,100))
    E=rng.uniform(1.5,10.5,n); w=rng.dirichlet(np.ones(n)); C=rng.dirichlet(np.ones(m),size=n).T
    p=C@w; post=C*w/p[:,None]; F=np.exp(-2j*np.pi*(s+(np.arange(512)+.5)*T/512)[:,None]*E)
    # Exact continuous-window Gram matrix, not the quadrature.
    diff=E[:,None]-E[None,:]; K=np.exp(-2j*np.pi*(s+T/2)*diff)*np.sinc(T*diff)
    G=np.sqrt(w[:,None]*w[None,:])*K
    B=min(1.,2*np.max((np.sinc(T*diff)**2)@w + 0.)) # row sum of tapered absolute kernel
    # A8 row-sum bound uses absolute triangular kernel, valid for every translate.
    assert np.linalg.eigvalsh(G)[-1]<=B+1e-12; counts['operator']+=1
    # Quadrature version of record-dependent schedule, with exact discrete operator norm.
    Fw=F*np.sqrt(w); Bd=min(1.,np.linalg.eigvalsh(Fw.conj().T@Fw/len(F))[-1]+1e-14)
    Z=post@F.T; eta=float(rng.uniform(.05,.49)); a=1-2*eta
    # choose schedules favoring good phases, subject to finite density cap A
    g=np.maximum(0,1+Z.real); k=g/g.mean(axis=1,keepdims=True); A=k.max()
    good=np.abs(1-Z)<=2*eta; H=k*good; sr=H.mean(axis=1); S=p@sr
    test=np.zeros((m,n))
    for i in range(m):
        if sr[i]>0: test[i]=abs(H[i]@F/len(F))**2/sr[i]
    P=np.sum(p[:,None]*post*test); Q=np.sum(p[:,None]*w*test)
    assert test.max()<=1+1e-12 and P+1e-12>=a*a*S and Q<=A*Bd+1e-12; counts['record']+=1
    I=np.sum(w*C*np.log(C/p[:,None]))/np.log(2)
    pb=np.clip(P,0,1); qb=np.clip(Q,1e-300,1-1e-15)
    KL=(rel_entr(pb,qb)+rel_entr(1-pb,1-qb))/np.log(2)
    assert I+1e-10>=KL; counts['shannon']+=1
    leak=np.sum(C.max(axis=1)); chi=np.sum(p[:,None]*post**2/w)
    assert P<=A*Bd*leak+1e-12 and chi<=leak+1e-12; counts['leakage']+=1
    # A6 robust clock slope identity on small phase residuals.
    x=rng.uniform(-.03,.03,n); z=np.sum(w*np.exp(-2j*np.pi*x)); mu=w@E
    slope=2*np.pi*np.sum(w*E*np.cos(2*np.pi*x)); assert slope>=2*np.pi*(mu-E.max()*(1-z.real))-1e-12; counts['clock']+=1
    # Variance forces spectral mass away from every interval center in support.
    var=w@((E-w@E)**2); c=rng.uniform(E.min(),E.max()); eps=rng.uniform(0,.5); Bwidth=E.max()-E.min()
    outside=w[abs(E-c)>eps].sum(); assert var<=eps**2+Bwidth**2*outside+1e-12; counts['variance']+=1
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat())
print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__)
print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest())
print('seed 20261208',counts,'total',sum(counts.values()),'PASS')
