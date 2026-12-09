import numpy as np
import sympy as sp
rng=np.random.default_rng(96)
max_corr=0.; max_spec=0.; min_mdiff=np.inf; max_bound=0.; count=0
# Two m-cycles joined by one bridge, opposite signs; exchange the two cycles.
for m in range(3,13):
 d=2*m; X=np.zeros((d,d));
 for off in [0,m]:
  for j in range(m):
   k=off+(j+1)%m; i=off+j; X[i,k]=X[k,i]=-1 if off==m and j==m-1 else 1
 X[0,m]=X[m,0]=1
 perm=np.r_[np.arange(m,d),np.arange(m)]
 Y=X[np.ix_(perm,perm)]
 E=np.r_[0,np.ones(m-1),2*np.ones(m)]; H=np.diag(E)
 max_spec=max(max_spec,np.max(abs(np.linalg.eigvalsh(X)-np.linalg.eigvalsh(Y))))
 assert np.linalg.norm(X,2)<=3 and np.linalg.norm(H,2)==2
 for beta in [0.,.7,4.]:
  p=np.exp(-beta*E);p/=p.sum()
  for n in range(1,m):
   for t in range(3):
    ts=rng.uniform(-2,2,n); D=[np.eye(d,dtype=complex),np.eye(d,dtype=complex)]
    for ti in ts:
     ph=np.exp(1j*ti*(E[:,None]-E[None,:]));D[0]=D[0]@(ph*X);D[1]=D[1]@(ph*Y)
    err=abs(p@np.diag(D[0]-D[1]));max_corr=max(max_corr,err);count+=1;assert err<1e-9
 # Exact rational characteristic determinant difference coefficient at (lambda,F)=(0,0).
 # Ground perturbation coefficient from determinant evaluated at lambda=0, order m.
 F=sp.Symbol('F'); h=sp.diag(*[int(e) for e in E]); xx=sp.Matrix(X.astype(int)); yy=sp.Matrix(Y.astype(int))
 # Evaluate only small cases symbolically; all m verified via coefficient combinatorics below.
 if m<=6:
  diff=sp.Poly((-h+F*xx).det(method='domain-ge')-(-h+F*yy).det(method='domain-ge'),F)
  assert all(diff.nth(j)==0 for j in range(m))
  # derivative determinant in lambda at zero = product(-E_j)
  deriv=sp.prod(-int(e) for e in E[1:]); c=-diff.nth(m)/deriv
  assert c==-4
 # Exactly weighted signed closed walks at length m from ground.
 Xint=X.astype(np.int64);Yint=Y.astype(np.int64)
 for j in range(m): assert np.linalg.matrix_power(Xint,j)[0,0]==np.linalg.matrix_power(Yint,j)[0,0]
 delta=np.linalg.matrix_power(Xint,m)[0,0]-np.linalg.matrix_power(Yint,m)[0,0]; assert delta==4
 min_mdiff=min(min_mdiff,delta)
 print('m',m,'ground signed walk difference',delta,'dipole norm',np.linalg.norm(X,2))
print('lower correlators',count,'max discrepancy',max_corr,'max dipole spectrum discrepancy',max_spec,'min first differing ground moment',min_mdiff,'exact determinant coefficients checked',4)
