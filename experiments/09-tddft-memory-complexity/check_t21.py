import numpy as np
import platform, scipy
from scipy.linalg import eigvalsh
rng=np.random.default_rng(20261208)
print('versions',platform.python_version(),np.__version__,scipy.__version__)
checks=0; maxratio=0; max_split=0; min_eig=1; max_error=0
for d in (4,8,16,32):
 for bad in (0,1,2):
  for h in (1e-4,.01,.1):
   for alpha,beta in ((.1,.2),(.25,.25),(.5,.1)):
    for rep in range(5):
     # positive scalar gapped spectra, exceptional channels can be resonant
     lam=rng.uniform(16,64,(d,9));lam[:bad]=rng.uniform(0,4,(bad,9));a=rng.uniform(.1,1,(d,9));a/=a.sum(axis=1)[:,None];u=rng.uniform(0,4);x=u+1j*h
     chi=np.sum(a/(x-lam),axis=1);H=np.abs(chi);A=-chi.imag
     good=np.arange(bad,d);P=good[::2];p=len(P); gap=16-u
     assert max(A[good]/H[good])<=h/gap*(1+1e-12)
     def sym():
      Z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));Z=(Z+Z.conj().T)/2;return Z/np.linalg.norm(Z,2)
     Er=alpha*sym();Ea=beta*sym();Hh=np.sqrt(H);Ah=np.sqrt(A)
     out=np.diag(chi)+(Hh[:,None]*Er*Hh[None,:])+1j*(Ah[:,None]*Ea*Ah[None,:]);D=np.linalg.inv(out);loss=(D-D.conj().T)/(2j);v=np.trace(loss[np.ix_(P,P)]).real
     # bound using exact selected inverse magnitudes and exceptional contribution
     fac=(1+beta)/(1-alpha-beta)**2;bound=fac*(h/gap*np.sum(1/H[P])+bad*np.max(1/H[P]));assert v<=bound*(1+1e-11);maxratio=max(maxratio,v/bound)
     # split proof using normalized inverse and exceptional projection
     B=out/(Hh[:,None]*Hh[None,:]);Z=np.linalg.inv(B)[:,P]/Hh[P][None,:];C=(-((out-out.conj().T)/(2j)))/(Hh[:,None]*Hh[None,:]);exact=np.trace(Z.conj().T@C@Z).real;max_error=max(max_error,abs(exact-v));assert np.isclose(exact,v,rtol=1e-10,atol=1e-10)
     split=(1+beta)*(h/gap*np.linalg.norm(Z,'fro')**2+np.linalg.norm(Z[:bad],'fro')**2);assert v<=split*(1+1e-10);max_split=max(max_split,v/split);min_eig=min(min_eig,eigvalsh(-((out-out.conj().T)/(2j)))[0]);checks+=1
print('matrix cases',checks,'max actual/bound',maxratio,'max actual/split',max_split,'max inverse loss identity error',max_error,'min output loss eigenvalue',min_eig)
# Counterexample to treating ordinary relative amplitude as sufficient for relative absorption.
# chi=-1-i*h, output=-1-i*sqrt(h) has tiny ordinary relative error, but diverging relative loss error.
for h in (1e-2,1e-4,1e-6,1e-8):
 chi=-1-1j*h;out=-1-1j*np.sqrt(h);ordinary=abs(out-chi)/abs(chi);loss=abs(out.imag-chi.imag)/abs(chi.imag);print('pointwise illustration',h,ordinary,loss)
