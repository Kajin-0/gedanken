import numpy as np
from scipy.sparse import coo_matrix,diags
from itertools import combinations
from scipy.optimize import brentq
import platform, scipy
print(platform.python_version(),np.__version__,scipy.__version__)
# Independent direct Fock operator and Pauli nearest-neighbour exchange, fixed odd particle sector
for L in (6,10,14):
 p=L//2; states=[sum(1<<i for i in c) for c in combinations(range(L),p)]; ind={a:i for i,a in enumerate(states)}; row=[]; col=[]; val=[]; spinrow=[]; spincol=[]; spinval=[]; d=[]; z=[]
 for a in states:
  c=ind[a]; bits=np.array([(a>>i)&1 for i in range(L)]); d.append(np.dot(bits,np.roll(bits,-1))); Z=2*bits-1; z.append(np.dot(Z,np.roll(Z,-1))/4)
  for i in range(L):
   j=(i+1)%L
   if bits[i]==bits[j]:continue
   # independent fermion signs for c^dag_i c_j or reverse
   dst,src=(i,j) if bits[j] else (j,i)
   sign=(-1)**((a&((1<<src)-1)).bit_count()); aa=a^(1<<src);sign*=(-1)**((aa&((1<<dst)-1)).bit_count()); aa^=1<<dst
   row.append(ind[aa]);col.append(c);val.append(-sign)
   spinrow.append(ind[a^(1<<i)^(1<<j)]);spincol.append(c);spinval.append(-1)
 A=coo_matrix((val,(row,col)),shape=(len(states),)*2).tocsr();B=coo_matrix((spinval,(spinrow,spincol)),shape=A.shape).tocsr()
 assert (A-B).nnz==0; assert np.allclose(np.array(d)-np.array(z),L/4)
 print('sector mapping',L,len(states),'PASS')
# Free reference, check T08 lower bound and coefficient scaling, all nonzero q mass
checks=0; minmass=1e99; minJ=1e99; maxR=0; maxgap=0; maxid=0
for L in (130,258,514,1026):
 k=2*np.pi*np.arange(L)/L; e=-2*np.cos(k); f=e<0
 assert f.sum()==L//2
 for qi in range(1,L):
  q=2*np.pi*qi/L;g=4*np.sin(q/2)**2;D=np.roll(e,-qi)-e; a=D*(f.astype(float)-np.roll(f,-qi).astype(float))/L; lam=D**2; M=a.sum()/g
  assert abs(M-2/(L*np.sin(np.pi/L)))<1e-9;minmass=min(minmass,M);checks+=1
  if not (np.pi/2<=q<=2*np.pi/3):continue
  _,inv=np.unique(np.round(lam,10),return_inverse=True);w=np.bincount(inv,weights=a); l=np.bincount(inv,weights=lam)/np.bincount(inv);sel=w>1e-13;w=w[sel];l=l[sel];assert l[0]>=1-1e-9
  J=g*np.sum(w*(l-np.dot(w,l)/sum(w))**2)/sum(w)**2;minJ=min(minJ,J); assert J>=1/200000
  maxgap=max(maxgap,L*np.diff(l).max());assert L*np.diff(l).max()<=32*np.pi
  # sparse q subset for root checks
  if qi in (int(np.ceil(L/4)),int(np.floor(L/3))):
   r=[]
   for lo,hi in zip(l[:-1],l[1:]):
    mu=brentq(lambda x:np.sum(w/(x-l)),lo+1e-12,hi-1e-12,xtol=1e-13); rr=g/np.sum(w/(mu-l)**2);r.append(rr);assert L*rr<=4096*np.pi**2;maxR=max(maxR,L*rr);checks+=1
   maxid=max(maxid,abs(sum(r)-J))
  checks+=1
 print('free reference',L,'PASS')
print('checks',checks,'min normalized mass',minmass,'min hidden J',minJ,'max L*spacing',maxgap,'max L*residue',maxR,'max residue sum error',maxid)
