import numpy as np, datetime,sys
r=np.random.default_rng(20261208); worst=0.; cond=0.; gram=0.
for _ in range(200):
 x=np.sqrt(2)*np.r_[np.eye(2),-np.eye(2)]; Z=r.normal(size=(3,4))+1j*r.normal(size=(3,4)); y=r.normal(size=(7,3)); p=[]; k=[]; E=[]
 for xi in x:
  q=r.dirichlet(np.ones(7)); v=np.r_[np.sqrt(q),np.zeros(4)]; U=r.normal(size=(11,3))+1j*r.normal(size=(11,3)); U-=v[:,None]*(v@U)[None,:]; U=np.linalg.qr(U)[0]; p.append(q/4); k.append((U[:7]@Z)/np.sqrt(q)[:,None]); E.append(U[7:].conj().T@U[7:])
 p=np.array(p); k=np.array(k); y-=p.sum(0)@y; e,V=np.linalg.eigh(y.T@(p.sum(0)[:,None]*y)); y=y@((V/np.sqrt(e))@V.T)
 B=np.einsum('xy,ya,xb->ab',p,y,x); C=np.einsum('xy,ya,xyj->aj',p,y,k); H=Z.conj().T@(np.eye(3)-np.mean(E,axis=0))@Z
 K=np.einsum('xy,xyi,xyj->ij',p,k.conj(),k); c=np.max(abs(np.einsum('xy,xyj->xj',p,k))); g=np.linalg.norm(K-H,2)
 L=np.block([[np.eye(3),B,C],[B.T,np.eye(2),np.zeros((2,4))],[C.conj().T,np.zeros((4,2)),H]]); ev=np.linalg.eigvalsh(L).min(); worst=min(worst,ev);cond=max(cond,c);gram=max(gram,g);assert ev>-1e-9 and c<1e-10 and g<1e-9
print('200 conditional POVM checks: min eigenvalue',worst,'max conditional mean',cond,'max Gram error',gram)
for m in [0,1,np.sqrt(2),1.5,2]:
 c=np.array([m/2,-1j*m/2]); C=np.c_[c,1j*c];H=np.array([[1,1j],[-1j,1]]); ev=np.linalg.eigvalsh(H-C.conj().T@C);assert (ev.min()>=-1e-12)==(m<=np.sqrt(2));print('gain',m,'min eig',ev.min())
for _ in range(1000):
 a,b,J=r.uniform(.01,5,3); ap=r.uniform(0,a);bp=r.uniform(0,a+b-ap); l=a-ap-max(0,bp-b); Jp=r.uniform(0,J+4*l); v=np.array([np.sqrt(J),2*np.sqrt(l)])*np.sqrt(Jp)/(J+4*l); assert abs(v@np.array([np.sqrt(J),2*np.sqrt(l)])-np.sqrt(Jp))<1e-10 and v@v<=1+1e-12
print('1000 scalar allocation checks PASS');print('Python',sys.version.split()[0],'numpy',np.__version__,'UTC',datetime.datetime.now(datetime.timezone.utc).isoformat())
