import numpy as np
from scipy.linalg import eigh
rng=np.random.default_rng(20261209)
n=5; dim=2**n
c=np.zeros((n,dim,dim),complex)
for i in range(n):
 for x in range(dim):
  if (x>>i)&1:c[i,x^(1<<i),x]=(-1)**((x&((1<<i)-1)).bit_count())
cd=c.conj().transpose(0,2,1); num=cd@c
max_mom=max_recon=max_conj=max_excess=0.; min_margin=np.inf; min_gap_margin=np.inf; cases=0
for trial in range(30):
 h=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));h=(h+h.conj().T)/3
 V=rng.normal(size=(n,n));V=(V+V.T)/2;np.fill_diagonal(V,0)
 H=sum(h[i,j]*cd[i]@c[j] for i in range(n) for j in range(n))+sum(V[i,j]*num[i]@num[j] for i in range(n) for j in range(i+1,n))
 E,Z=eigh(H); v=Z[:,0]; energies=E-E[0]; assert energies[1]>1e-8
 # Wplus/Wminus columns indexed by creation/removal mode. Aminus^T at negative E.
 wp=np.stack([Z.conj().T@(cd[i]@v) for i in range(n)],axis=1)
 wm=np.stack([Z.conj().T@(c[i]@v) for i in range(n)],axis=1)
 rho=wm.T@wm.conj(); M=wp.conj().T@(energies[:,None]*wp)-(wm.conj().T@(energies[:,None]*wm)).T
 pred=h-V*rho+np.diag(V@np.diag(rho)); max_mom=max(max_mom,np.max(abs(M-pred)))
 rec=M+V*rho-np.diag(V@np.diag(rho));max_recon=max(max_recon,np.max(abs(rec-h)))
 # Compare conjugate pair. Signed spectral matrix rows: outer products at +E and -E.
 J=np.array([sum(abs(h[i]))+sum(abs(V[i])) for i in range(n)])
 for i in range(n):
  for j in range(i+1,n):
   a=abs(h[i,j]-h[i,j].conjugate())
   # bounded Lipschitz test f=clip(w,-W,W)/W, W>=1; delta_test<=true BL norm.
   W=max(1,8*J[i]*J[j]/max(a,1e-12))
   p=wp[:,i].conj()*wp[:,j]; m=wm[:,i]*wm[:,j].conj()
   # exact clipped moment of difference; pair rho difference.
   clip=np.minimum(energies,W); clipdiff=abs(np.dot(clip,p-p.conj()-m+m.conj()))
   delta_test=max(clipdiff/W,abs(rho[i,j]-rho[i,j].conjugate()))
   lower=a/(2*(W+abs(V[i,j])))
   min_margin=min(min_margin,delta_test-lower)
   max_conj=max(max_conj,abs((M[i,j]-M[i,j].conjugate())+V[i,j]*(rho[i,j]-rho[i,j].conjugate())-(h[i,j]-h[i,j].conjugate())))
   assert delta_test+1e-12>=lower
   cases+=1
 # quantitative interpolation test: perturb two-body Hamiltonian by small complex random hopping.
 dh=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));dh=(dh+dh.conj().T)/2
 X=sum(dh[i,j]*cd[i]@c[j] for i in range(n) for j in range(n))
 X*=energies[1]/(16*np.linalg.norm(X,2)); H1=H+X
 E1,Z1=eigh(H1);v1=Z1[:,0];g=min(energies[1],E1[1]-E1[0]);ep0=(v1.conj()@H@v1).real-E[0];ep1=(v.conj()@H1@v).real-E1[0];eps=max(ep0,ep1);max_excess=max(max_excess,eps/g)
 for t in np.linspace(0,1,21):
  ee=eigh((1-t)*H+t*H1,eigvals_only=True);margin=ee[1]-ee[0]-(g-eps)/2;min_gap_margin=min(min_gap_margin,margin);assert margin>=-1e-10
assert max(max_mom,max_recon,max_conj)<1e-10
print('Hamiltonians',30,'bond tests',cases,'max moment residual',max_mom,'max reconstruction residual',max_recon,'max conjugate identity residual',max_conj)
print('minimum explicit BL witness margin',min_margin,'max cross energy/gap',max_excess,'interpolation points',30*21,'min gap-bound margin',min_gap_margin)
