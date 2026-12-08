import numpy as np
import itertools, math, sys
print(sys.version.split()[0], np.__version__)
# Connected spinless fermionic open chain; fixed half-filled particle number.
# h_i,i+1 = -t hopping + U n_i n_i+1, onsite potentials. Norm bound J=2*(t+abs(U))+max(abs(v)).
# Real matrices ensure reciprocity. Direct spectral representation at ground state and Gibbs states.
checks=0; max_moment_ratio=0; max_tail_ratio=0; max_compress_ratio=0; max_mass_err=0
for N in (4,6,8):
 for U in (0.,1.,4.):
  t=1.; v=np.linspace(-.3,.4,N); states=[sum(1<<i for i in comb) for comb in itertools.combinations(range(N),N//2)]; idx={a:i for i,a in enumerate(states)}; occ=np.array([[(a>>i)&1 for i in range(N)] for a in states]); H=np.diag(occ@v+U*np.sum(occ[:,:-1]*occ[:,1:],axis=1))
  for k,a in enumerate(states):
   for i in range(N-1):
    if ((a>>i)&1)!=((a>>(i+1))&1): H[idx[a^(3<<i)],k]=-t
  E,V=np.linalg.eigh(H); D=np.stack([V.T@(occ[:,i,None]*V) for i in range(N)],axis=-1); J=2*(t+abs(U))+max(abs(v)); s=2; b=1; C=2*J*s
  for beta in (0.5,2.,np.inf):
   p=np.exp(-beta*(E-E[0])) if np.isfinite(beta) else np.eye(1,len(E))[0]; p/=p.sum(); i,j=np.triu_indices(len(E),1); om=E[j]-E[i]; weights=2*om*(p[i]-p[j]); mask=weights>1e-14; om=om[mask]; W=np.sqrt(weights[mask])[:,None]*D[i[mask],j[mask],:]; S=np.linalg.norm(W.T@W,2)
   # verify sum rule via direct double commutator for odd orders
   for ell in (1,3,5,7):
    M=W.T@((om**(ell-1))[:,None]*W); bound=2*b*b*(1+ell*(s-1))*C**ell*math.factorial(ell); max_moment_ratio=max(max_moment_ratio,np.linalg.norm(M,2)/bound); assert np.linalg.norm(M,2)<=bound
    comm=np.empty((N,N))
    for q in range(N):
     ad=D[:,:,q]*(E[:,None]-E[None,:])**ell
     for a in range(N): comm[a,q]=np.dot(p,np.diag(D[:,:,a]@ad-ad@D[:,:,a]))
    assert np.allclose(M,comm,atol=2e-8,rtol=2e-9); checks+=1
   for L in (.5,2.,4.,8.,16.):
    Wtail=W[om>=L]; tail=np.linalg.norm(Wtail.T@Wtail,2); bound=656/27*b*b*C*s*np.exp(-L/(2*C)); max_tail_ratio=max(max_tail_ratio,tail/bound); assert tail<=bound; checks+=1
    # Clip tail, retain positive weights. Compress by block Krylov in squared frequencies; remove gauge/null via SVD.
    clipped=np.minimum(om,L)**2
    for k in (1,2,3):
     blocks=np.hstack([((clipped/L**2)**j)[:,None]*W for j in range(k)]); Q,sv,_=np.linalg.svd(blocks,full_matrices=False); Q=Q[:,sv>sv[0]*1e-13]; A=Q.T@(clipped[:,None]*Q); ea,VV=np.linalg.eigh(A); w=VV.T@Q.T@W; mass_err=np.linalg.norm(w.T@w-W.T@W,2); max_mass_err=max(max_mass_err,mass_err)
     for gamma in (.3,1.):
      rho=np.exp(-np.arcsinh(gamma/L)); bound=2*tail/gamma**2+4*S/gamma**2*rho**(4*k)/(1-rho)
      for omega in (0.,.5,2.,4.,8.):
       z=omega+1j*gamma; exact=W.T@((1/(z*z-om**2))[:,None]*W); approx=w.T@((1/(z*z-ea))[:,None]*w); err=np.linalg.norm(exact-approx,2); max_compress_ratio=max(max_compress_ratio,err/bound); assert err<=bound+1e-10; checks+=1
print('checks',checks,'max moment/bound',max_moment_ratio,'max tail/bound',max_tail_ratio,'max response error/bound',max_compress_ratio,'max mass err',max_mass_err)
