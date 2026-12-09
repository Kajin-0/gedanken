import numpy as np
from scipy.special import jv, ive
from scipy.linalg import eigvalsh

def mu(J,D,k): return np.arcsinh(np.sqrt((D*k+k*k/4)/(D*D+4*J*J)))
for D in [0,.1,1.]:
 for k in [.2,1.,4.]:
  m=mu(1,D,k)
  nx,ny=7,5; N=nx*ny; H=np.zeros((N+2,N+2),complex); K=np.zeros_like(H); x=np.tile(np.arange(nx),ny); x=np.r_[x,0,nx-1]
  K[:N,:N]=k*np.eye(N)
  rng=np.random.default_rng(44)
  for y in range(ny):
   for i in range(nx):
    u=y*nx+i
    for v in ([u+1] if i+1<nx else [])+([u+nx] if y+1<ny else []):
     h=rng.uniform(-1,1);H[u,v]=h;H[v,u]=h.conjugate();K[u,u]+=D;K[v,v]+=D;K[u,v]-=D;K[v,u]-=D
  H[N,0]=H[0,N]=.7; H[N+1,nx-1]=H[nx-1,N+1]=.9
  for u in range(N):
   if u%nx in [0,nx-1] or u//nx in [0,ny-1]: K[u,u]+=.3
  W=np.exp(m*x); G=(-1j*H-K/2)*W[:,None]/W[None,:]; mx=eigvalsh(G+G.conj().T)[-1]
  assert mx<1e-12
  print('D,k,mu,weighted generator max',D,k,m,mx)
J=1.;k=1.;m=mu(J,0,k)
for r in [20,50,100,200,500,1000,2000]:
 z0=r/np.cosh(m);zs=z0+np.linspace(0,2*np.pi,201);t=zs/2
 logp=2*(np.log(np.abs(jv(r,zs)))+np.log(np.abs(jv(0,zs))))-k*t
 ix=np.argmax(logp);slope=-logp[ix]/(2*r)
 assert slope>=m-1e-12
 print('r,mu,finite distance exponent,scaled prefactor',r,m,slope,np.exp(logp[ix]+2*m*r)*r*r)
for n in [16,32,64,128,256]:
 theta=np.pi/(n+1);l1=4-4*np.cos(theta);gap=2*(np.cos(theta)-np.cos(2*theta));e=1-(1-4*np.sin(theta)**2/(n+1))**2
 print('n, scaled lambda1,gap,edge weight',n,l1*(n+1)**2,gap*(n+1)**2,e*(n+1)**3)
for D,k in [(.1,1.),(1.,.2),(1.,1.)]:
 J=1.;m=mu(J,D,k);c=D/2+1j*J;S=D+k/2
 theta=np.arctan2(2*J*np.sinh(m),D*np.cosh(m));v=(D*D+4*J*J)*np.sinh(m)*np.cosh(m)/S
 pref=v*v/(4*np.pi*np.pi*abs((2*c*np.cos(theta+1j*m))*(2*c)))
 for r in [50,100,200,500,1000]:
  t=r/v;z=2*c*t
  logp=-k*t+2*(np.log(abs(ive(r,z)))+np.log(abs(ive(0,z))))
  ratio=np.exp(logp+2*m*r)*r*r/pref
  assert -logp/(2*r)>=m-1e-12
  print('D,k,r,mu,v,saddle prefactor ratio',D,k,r,m,v,ratio)
