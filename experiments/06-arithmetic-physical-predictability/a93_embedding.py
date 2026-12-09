import numpy as np
from scipy.sparse import csr_matrix,diags
from scipy.linalg import eigh
rng=np.random.default_rng(20261209);n=4;d=2**(2*n); db=2**n
c=[]
for j in range(2*n):
 col=np.array([s for s in range(d) if s>>j&1]);row=col^(1<<j);val=np.array([(-1)**(int(s)&((1<<j)-1)).bit_count() for s in col]);c.append(csr_matrix((val,(row,col)),shape=(d,d)))
cd=[z.getH() for z in c];num=[cd[j]@c[j] for j in range(2*n)];F=[c[2*x+1]@c[2*x] for x in range(n)];nb=[(num[2*x]+num[2*x+1])/2 for x in range(n)];P=[num[2*x]+num[2*x+1]-2*num[2*x]@num[2*x+1] for x in range(n)]
b=[]
for j in range(n):
 col=np.array([s for s in range(db) if s>>j&1]);b.append(csr_matrix((np.ones(len(col)),(col^(1<<j),col)),shape=(db,db)))
bn=[z.getH()@z for z in b];even=[sum(3<<(2*x) for x in range(n) if s>>x&1) for s in range(db)]
max_embedding=max_gap_error=max_imag=max_pair_diff=max_rot=0.;min_defect=np.inf;min_gap=np.inf;cases=0
for k in range(12):
 t=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));t=(t+t.conj().T)/2;np.fill_diagonal(t,0)
 eps=rng.normal(size=n);V=rng.normal(size=(n,n));V=(V+V.T)/2;np.fill_diagonal(V,0)
 U=2.;sp=.25;sz=.4;s0=np.hypot(sp,sz)
 HB=sum(t[x,y]*b[x].getH()@b[y] for x in range(n) for y in range(n))+sum(eps[x]*bn[x] for x in range(n))+sum(V[x,y]*bn[x]@bn[y] for x in range(n) for y in range(x+1,n));HB=HB.toarray();Eb=eigh(HB,eigvals_only=True)
 HF=sum(t[x,y]*F[x].getH()@F[y] for x in range(n) for y in range(n))+sum(eps[x]*nb[x]+U*P[x]+sz*(num[2*x]-num[2*x+1])+sp*(cd[2*x]@c[2*x+1]+cd[2*x+1]@c[2*x]) for x in range(n))+sum(V[x,y]*nb[x]@nb[y] for x in range(n) for y in range(x+1,n));HF=HF.toarray();E,Z=eigh(HF);v=Z[:,0]
 max_embedding=max(max_embedding,np.max(abs(HF[np.ix_(even,even)]-HB)));min_gap=min(min_gap,E[1]-E[0]);max_gap_error=max(max_gap_error,abs(E[0]-Eb[0]));assert E[1]-E[0]>=min(Eb[1]-Eb[0],U-s0)-1e-10
 for mask in range(1,1<<n):
  sector=[s for s in range(d) if sum((((s>>(2*x))&3) in (1,2))<<x for x in range(n))==mask];emin=eigh(HF[np.ix_(sector,sector)],eigvals_only=True,subset_by_index=[0,0])[0];margin=emin-Eb[0]-(U-s0)*mask.bit_count();min_defect=min(min_defect,margin);assert margin>=-1e-10
 # Spectral matrices in full microscopic basis. Real within-site blocks, zero cross-site.
 O=np.linalg.qr(rng.normal(size=(2*n,2*n)))[0]
 for ops in (c,cd):
  W=np.stack([Z.conj().T@(op@v) for op in ops],axis=1)
  for m in range(6):
   A=W.conj().T@(((E-E[0])**m)[:,None]*W);scale=max(1,np.max(abs(A)));max_imag=max(max_imag,np.max(abs(A.imag))/scale);max_pair_diff=max(max_pair_diff,np.max(abs(A-A.conj()))/scale);rot=O@A@O.T;max_rot=max(max_rot,np.max(abs(rot-rot.conj()))/max(1,np.max(abs(rot))));assert np.max(abs(A.imag))/scale<1e-10;cases+=1
print('random parents',12,'full Fock dim',d,'defect sectors',12*15,'moment matrices',cases,'embedding max error',max_embedding,'ground energy max error',max_gap_error,'min gap',min_gap,'min defect margin',min_defect,'max normalized imag',max_imag,'pair discrepancy',max_pair_diff,'rotated discrepancy',max_rot)
# Exact rational local rotations, two nearest-neighbor matching layers.
L=5; N=L*L; D=2*N
idx=lambda x,y,a:2*((x%L)*L+y%L)+a
Q=[]
for dx,dy in [(1,0),(0,1)]:
 R=np.zeros((D,D),dtype=np.int64)
 for x in range(L):
  for y in range(L):
   i=idx(x,y,1);j=idx(x+dx,y+dy,0);R[i,i]=R[j,j]=99;R[i,j]=20;R[j,i]=-20
 assert np.array_equal(R@R.T,101**2*np.eye(D,dtype=np.int64));Q.append(R)
O=Q[1]@Q[0];h=np.kron(np.eye(N,dtype=np.int64),np.array([[4,1],[1,-4]],dtype=np.int64));H=O@h@O.T;den=4*101**4
bonds=[[],[],[]]
for x in range(L):
 for y in range(L):
  i=idx(x,y,1);bonds[0].append(abs(H[i,idx(x,y,0)]));bonds[1].append(abs(H[i,idx(x+1,y,0)]));bonds[2].append(abs(H[i,idx(x,y+1,0)]))
assert all(min(z)>0 for z in bonds)
print('rotation rational denominator',den,'min onsite,x,y bond numerators',[min(z) for z in bonds],'normalized',[min(z)/den for z in bonds])
