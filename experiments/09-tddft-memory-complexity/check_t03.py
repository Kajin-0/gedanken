import numpy as np
import sympy as sp
import platform
print('Python',platform.python_version(),'NumPy',np.__version__,'SymPy',sp.__version__)
E=sp.symbols('E'); Hs=sp.Matrix([[0,-sp.sqrt(2),-sp.sqrt(2)],[-sp.sqrt(2),6,0],[-sp.sqrt(2),0,2]])
g=sp.Matrix([1,sp.sqrt(2)/(6-E),sp.sqrt(2)/(2-E)]); Ds=sp.diag(0,2,-2)
assert sp.simplify(sp.det(sp.Matrix.hstack(g,Ds*g,Hs*Ds*g))-32*(E**2-8*E+8)/((E-6)**2*(E-2)**2))==0
H=np.array(Hs).astype(float); D=np.array(Ds).astype(float); en,V=np.linalg.eigh(H); omega=en[1:]-en[0]; lam=omega**2; a=2*omega*(V[:,1:].T@D@V[:,0])**2
u=lam+1j; v=lam+1+1j; f=lambda x: np.sum(a/(x[...,None]-lam),axis=-1); L=(f(u)[:,None]-f(v)[None,:])/(u[:,None]-v[None,:]); G=2/abs(u[:,None]-v[None,:]); delta=np.linalg.svd(L,compute_uv=False)[-1]/np.linalg.norm(G,2)
print('omega',omega,'residues',a,'delta',delta)
for d in (1,2,4,8,16,32,64):
 s=np.linalg.svd(np.kron(L,np.eye(d)),compute_uv=False)
 assert np.allclose(s[-1],np.linalg.svd(L,compute_uv=False)[-1])
print('7 replicated Loewner ranks passed')
rng=np.random.default_rng(20261208); checks=0; worst=0.; moment_worst=0.
for d in (1,2,4):
 for n in (32,96):
  for k in (1,2,4,6):
   for eta in (.1,.5,2.):
    vals=np.sort(rng.uniform(1,3,n)); W=rng.normal(size=(n,d)); W=W/np.linalg.norm(W,2); S=np.linalg.norm(W,2)**2
    # well-conditioned Chebyshev basis of block Krylov space
    X0=W; X1=(vals-2)[:,None]*W; blocks=[X0]
    for j in range(1,k):
     blocks.append(X1); X0,X1=X1,2*(vals-2)[:,None]*X1-X0
    Q,_=np.linalg.qr(np.hstack(blocks),mode='reduced'); A=Q.T@(vals[:,None]*Q); w=Q.T@W
    eig,V=np.linalg.eigh(A); w=V.T@w
    rho=np.exp(-np.arcsinh(eta)); bound=4*S/eta*rho**(2*k)/(1-rho)
    for uu in np.linspace(0,4,31):
     z=uu+1j*eta; exact=W.T@((1/(z-vals))[:,None]*W); approx=w.T@((1/(z-eig))[:,None]*w); ratio=np.linalg.norm(exact-approx,2)/bound; worst=max(worst,ratio); assert ratio<=1+1e-12; checks+=1
    for j in range(2*k):
     exact=W.T@(((vals-2)**j)[:,None]*W); approx=w.T@(((eig-2)**j)[:,None]*w); moment_worst=max(moment_worst,np.linalg.norm(exact-approx,2))
print('block resolvent checks',checks,'max error/bound',worst,'max centered moment error',moment_worst)
