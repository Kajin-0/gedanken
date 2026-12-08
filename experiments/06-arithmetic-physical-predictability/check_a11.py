import numpy as np
from scipy.linalg import eigh_tridiagonal, expm
import scipy, hashlib, datetime, sys
rng=np.random.default_rng(20261208)
counts=dict(cut_identity=0,duhamel=0,channel=0,interlace=0,mean_amplitude=0)
for M in range(2,10):
 for _ in range(30):
  L=int(rng.integers(1,M)); x=rng.uniform(4,5,M)+rng.integers(0,2,M)*rng.uniform(1,3,M); J=rng.uniform(1,1.25,M-1);t=rng.uniform(.001,8)
  H=np.diag(x)+np.diag(J,1)+np.diag(J,-1); Hc=H.copy();Hc[L-1,L]=Hc[L,L-1]=0
  e=np.eye(M)[:,0]; psi=expm(-2j*np.pi*t*H)@e; cut=expm(-2j*np.pi*t*Hc)@e; v=expm(2j*np.pi*t*H[:L,:L])@psi[:L]
  err=np.linalg.norm(psi-cut); assert abs(err**2-(np.linalg.norm(v-e[:L])**2+np.linalg.norm(psi[L:])**2))<1e-10;counts['cut_identity']+=1
  # Spectral absolute-amplitude envelope of cut evolution: valid for all s.
  w,u=np.linalg.eigh(H[:L,:L]); C=np.sum(abs(u[-1]*u[0]));assert err<=2*np.pi*t*J[L-1]*C+1e-10;counts['duhamel']+=1
  z=v[0]; q=abs(z)**2; psi_in=rng.normal(size=4)+1j*rng.normal(size=4);psi_in/=np.linalg.norm(psi_in);rho=np.outer(psi_in,psi_in.conj());A,B,D=rho[:2,:2],rho[:2,2:],rho[2:,2:];diff=np.block([[(1-q)*D,(z.conjugate()-1)*B],[(z-1)*B.conj().T,-(1-q)*D]]);assert np.sum(abs(np.linalg.eigvalsh(diff)))/2<=err+1e-10;counts['channel']+=1
  # consecutive irreducible principal blocks strictly interlace
  w0=np.linalg.eigvalsh(H[:-1,:-1]);wf=np.linalg.eigvalsh(H);assert np.all(wf[:-1]<w0) and np.all(w0<wf[1:]);counts['interlace']+=1
  # exact finite-window complex mean of cut echo amplitude using frequencies
  wf,U=np.linalg.eigh(H);wl,V=np.linalg.eigh(H[:-1,:-1]); coef=(V[0,:,None]*(V.T@U[:-1,:]))*U[0,None,:]; dif=wf[None,:]-wl[:,None];T=1e4; mean=np.sum(coef*np.exp(-1j*np.pi*T*dif)*np.sinc(T*dif)); bound=np.sum(abs(coef)*np.minimum(1,1/(np.pi*T*abs(dif))));assert abs(mean)<=bound+1e-12;counts['mean_amplitude']+=1
print('UTC',datetime.datetime.now(datetime.timezone.utc).isoformat());print('Python',sys.version.split()[0],'NumPy',np.__version__,'SciPy',scipy.__version__);print('SHA256',hashlib.sha256(open(__file__,'rb').read()).hexdigest());print('seed 20261208',counts,'total',sum(counts.values()),'PASS')
