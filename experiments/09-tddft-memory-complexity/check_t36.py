import math
import numpy as np
from scipy.sparse import coo_matrix,diags,eye
from scipy.sparse.linalg import eigsh,splu
from itertools import combinations
from scipy.optimize import brentq

def u(x,L):return sum(((x>>i)&1)*((x>>((i+1)%L))&1) for i in range(L))
def flipmask(i,m,L):return sum(1<<((i+j)%L) for j in range(2*m))
checks=0;maxrel=0.;maxabs=0.
for L in (26,34,42):
 A=sum(1<<i for i in range(0,L,2)); B=((1<<L)-1)^A
 basis=sorted({g^flipmask(i,m,L) for g in (A,B) for i in range(L) for m in range(1,L//2)})
 assert all(u(x,L)==1 and x.bit_count()==L//2 for x in basis)
 ix={x:j for j,x in enumerate(basis)};row=[];col=[]
 for j,x in enumerate(basis):
  for i in range(L):
   k=(i+1)%L
   if ((x>>i)&1)!=((x>>k)&1):
    y=x^(1<<i)^(1<<k)
    if u(y,L)==1:
     assert y in ix;row.append(ix[y]);col.append(j)
 K=coo_matrix((np.ones(len(row)),(row,col)),shape=(len(basis),len(basis))).tocsr();assert (K-K.T).nnz==0
 solver=[splu((1j*a*eye(len(basis))+K).tocsc()) for a in (1.,5.)]; graphbias=0.
 for n in range(1,L):
  if n==L//2:continue
  q=2*np.pi*n/L;v=np.zeros(len(basis),complex)
  for g in (A,B):
   for i in range(L):
    k=(i+1)%L;y=g^(1<<i)^(1<<k)
    v[ix[y]]+=(((g>>k)&1)-((g>>i)&1))*(np.exp(1j*q*i)-np.exp(1j*q*k))
  v/=np.linalg.norm(v);w=v.copy()
  aa=np.array([1.,5.]);pred=-2j/(aa+np.sqrt(aa*aa+16*np.cos(q)**2));gf=np.array([np.vdot(v,f.solve(v)) for f in solver]);graphbias=max(graphbias,float(np.max(abs(gf-pred)/abs(pred))))
  for p in range(9):
   expected=0 if p%2 else math.comb(p,p//2)//(p//2+1)*(2*np.cos(q))**p
   actual=np.vdot(v,w);err=abs(actual-expected);maxabs=max(maxabs,err);maxrel=max(maxrel,err/max(1,abs(expected)))
   assert err/max(1,abs(expected))<2e-11,(L,n,p,actual,expected)
   checks+=1;w=K@w
 print('defect graph',L,'dimension',len(basis),'edges',K.nnz//2,'resonance bias',graphbias,flush=True)
print('defect moment checks',checks,'max relative scaled discrepancy',maxrel,'max absolute',maxabs,flush=True)

def lanczos(Y,w,nsteps,z):
 norm=np.linalg.norm(w);v=w/norm;vs=[];al=[];be=[]
 for j in range(nsteps):
  vs.append(v.copy());a=Y@v;alpha=np.vdot(v,a).real;al.append(alpha)
  if j:a-=be[-1]*vs[-2]
  a-=alpha*v
  for _ in range(2):
   for vv in vs:a-=np.vdot(vv,a)*vv
  beta=np.linalg.norm(a)
  if beta<1e-11 or j==nsteps-1:break
  be.append(beta);v=a/beta
 T=np.diag(al)+np.diag(be,1)+np.diag(be,-1) if be else np.diag(al)
 e,Q=np.linalg.eigh(T);wt=norm**2*abs(Q[0,:])**2
 return np.array([np.sum(2*e*wt/(zz*zz-e*e)) for zz in z])
def finite_defect_g(L,q,a):
 A=sum(1<<i for i in range(0,L,2));B=((1<<L)-1)^A
 basis=sorted({g^flipmask(i,m,L) for g in (A,B) for i in range(L) for m in range(1,L//2)});ix={x:j for j,x in enumerate(basis)}
 K=np.zeros((len(basis),len(basis)));w=np.zeros(len(basis),complex)
 for j,x in enumerate(basis):
  for i in range(L):
   k=(i+1)%L;y=x^(1<<i)^(1<<k)
   if ((x>>i)&1)!=((x>>k)&1) and y in ix:K[ix[y],j]=1
 for g in (A,B):
  for i in range(L):
   k=(i+1)%L;y=g^(1<<i)^(1<<k);w[ix[y]]+=(((g>>k)&1)-((g>>i)&1))*(np.exp(1j*q*i)-np.exp(1j*q*k))
 w/=np.linalg.norm(w);e,Q=np.linalg.eigh(-K);wt=abs(Q.T@w)**2
 return np.array([np.sum(wt/(1j*aa-e)) for aa in a])
for L in (10,14):
 basis=[sum(1<<i for i in cc) for cc in combinations(range(L),L//2)];ix={x:j for j,x in enumerate(basis)};N=len(basis)
 occ=np.array([[(x>>i)&1 for i in range(L)] for x in basis]);U=np.sum(occ*np.roll(occ,-1,axis=1),axis=1);row=[];col=[]
 for j,x in enumerate(basis):
  for i in range(L):
   k=(i+1)%L
   if occ[j,i]!=occ[j,k]:row.append(ix[x^(1<<i)^(1<<k)]);col.append(j)
 K=coo_matrix((np.ones(len(row)),(row,col)),shape=(N,N)).tocsr()
 for V in (16.,32.,64.,128.):
  H=V*diags(U.astype(float))-K;E,g=eigsh(H,k=1,which='SA',v0=np.ones(N),tol=1e-13);g=g[:,0];Y=H-E[0]*diags(np.ones(N));maxerr=0.;rms=[];conv=0.;finerr=0.;finbias=0.
  for m in range(1,L//2):
   q=2*np.pi*m/L;G=4*np.sin(q/2)**2;w=(occ@np.exp(1j*q*np.arange(L)))*g/np.sqrt(L*G)
   zz=V+1j*np.array([1.,5.]);h=2*np.cos(q);a=np.array([1.,5.]);pred=-2j/(a+np.sqrt(a*a+4*h*h))
   f=lanczos(Y,w,45,zz)*V**2;f2=lanczos(Y,w,70,zz)*V**2
   fd=finite_defect_g(L,q,a);finerr=max(finerr,float(np.max(abs(f2-fd)/abs(fd))));finbias=max(finbias,float(np.max(abs(fd-pred)/abs(pred))))
   conv=max(conv,float(np.max(abs(f-f2)/abs(f2))));e=abs(f2-pred)/abs(pred);maxerr=max(maxerr,float(np.max(e)));rms.extend(e.tolist())
  print('physical',L,V,'max relative limit error',maxerr,'rms',float(np.sqrt(np.mean(np.array(rms)**2))),'45/70 convergence',conv,'finite-defect error',finerr,'finite-defect bias',finbias,flush=True)
a,b=1.,5.;S=(a+np.sqrt(a*a+16)+b+np.sqrt(b*b+16))/2
D=lambda H:(np.sqrt(a*a+4*H)-a-np.sqrt(b*b+4*H)+b)/2
print('half channel tolerance',D(2)/(S+D(2)),'any positive density tolerance',D(4)/(S+D(4)))
for eps in [.01,.03,.05,.07,.09]:
 budget=eps/(1-eps)*S
 frac=0 if budget>=D(4) else 2/np.pi*np.arccos(np.sqrt(brentq(lambda H:D(H)-budget,0,4)/4))
 print('eps',eps,'rank fraction',frac)
