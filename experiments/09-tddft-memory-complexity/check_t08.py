# T08 deterministic numerical probes. Two separate executions were made;
# filter probe timed out during L=14,V=32. Results preceding timeout retained.
import numpy as np
from scipy.linalg import eigh
from itertools import combinations
from math import comb
import platform, sys
print(platform.python_version(),np.__version__)
def ring(L):
 p=L//2; st=[sum(1<<i for i in c) for c in combinations(range(L),p)]; idx={a:i for i,a in enumerate(st)}; occ=np.array([[(a>>i)&1 for i in range(L)] for a in st]); H=np.zeros((len(st),len(st)))
 for a in st:
  for i in range(L):
   j=(i+1)%L
   if ((a>>i)&1)!=((a>>j)&1): H[idx[a^(1<<i)^(1<<j)],idx[a]]= -((-1)**(p-1) if j==0 else 1)
 return H,occ,np.sum(occ*np.roll(occ,1,axis=1),axis=1)
def calc(L,V,beta):
 H,occ,ds=ring(L); E,Q=eigh(H+np.diag(V*ds)); pr=np.exp(-beta*(E-E[0]));pr/=pr.sum(); ii,jj=np.triu_indices(len(E),1); om=E[jj]-E[ii]; w=2*om*(pr[ii]-pr[jj]); ys=np.array([1.,2.,3.]); ret=[]
 for qi in range(L//4,L//2+1):
  q=2*np.pi*qi/L; phase=np.exp(1j*q*np.arange(L))/np.sqrt(L); D=Q.T@((occ@phase)[:,None]*Q); a=w*abs(D[ii,jj])**2; g=4*np.sin(q/2)**2; X=-np.sum(a[:,None]/(om[:,None]**2+ys),axis=0)/g; inv=1/X; ret.append((qi,float(inv@[1,-2,1]),float(min(abs(X)))))
 return ret
if sys.argv[1]=='thermal':
 for L in (6,8,10):
  for beta in (.2,1.,3.):
   ref=np.array(calc(L,0,beta))
   for V in (-8.,-2.,-.5,.5,2.,4.,8.,16.):
    a=np.array(calc(L,V,beta));diff=ref[:,1]-a[:,1];print(L,beta,V,'gap',np.round(diff,5),'target_m',round(min(a[:,2]),7),flush=True)
elif sys.argv[1]=='filter':
 counts=0
 for L in (6,10,14):
  H,occ,ds=ring(L); qs=[i for i in range(1,L) if np.pi/2<=2*np.pi*i/L<=3*np.pi/4];ys=np.arange(1.,9.);reference={}
  for V in (0.,8.,16.,32.):
   E,Q=eigh(H+np.diag(V*ds));om=E[1:]-E[0];vals=[]
   for qi in qs:
    q=2*np.pi*qi/L;D=Q[:,1:].T@((occ@np.exp(1j*q*np.arange(L))/np.sqrt(L))*Q[:,0]);a=2*om*abs(D)**2/(4*np.sin(q/2)**2);chi=-np.sum(a[:,None]/(om[:,None]**2+ys),axis=0);inv=1/chi
    filt=np.array([sum(poles*(-1)**j*comb(poles-1,j)*inv[j] for j in range(poles)) for poles in (3,4,5,6,7,8)])
    if V==0:reference[qi]=filt
    gap=min(om[abs(D)**2>1e-10]);vals.append((qi,round(gap,5),np.round(reference[qi]-filt,8).tolist(),round(min(abs(chi)),8)));counts+=1
   print('L',L,'V',V,'gap above doublet',round(E[2]-E[0],6),'q results',vals,flush=True)
 print('channel evaluations',counts)
