import numpy as np
from itertools import combinations
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
import sys
Lx,Ly,m=map(int,sys.argv[1:4]);tp=float(sys.argv[4]) if len(sys.argv)>4 else -.5
n=Lx*Ly;N=n//3
states=[sum(1<<i for i in comb) for comb in combinations(range(n),N)];loc={s:i for i,s in enumerate(states)};d=len(states)
parts={}
for x in range(Lx):
 for y in range(Ly):
  i=x*Ly+y
  for dx,dy,t,phase in [(1,0,-1,0),(0,1,-1,2*np.pi*x/3),(1,1,-tp,2*np.pi*(x+.5)/3),(-1,1,-tp,2*np.pi*(x-.5)/3)]:
   X,Y=x+dx,y+dy;j=(X%Lx)*Ly+(Y%Ly)
   t=t*np.exp(1j*phase);wx=X//Lx;wy=Y//Ly
   for xx,yy,z,u,v in [(i,j,t,wx,wy),(j,i,t.conjugate(),-wx,-wy)]:
    rr,cc,vv=parts.setdefault((u,v),([],[],[]))
    for k,s in enumerate(states):
     if s>>yy&1 and not s>>xx&1:rr.append(loc[s^(1<<xx)^(1<<yy)]);cc.append(k);vv.append(z)
mats={key:coo_matrix((vv,(rr,cc)),shape=(d,d)).tocsr() for key,(rr,cc,vv) in parts.items()}
def H(tx,ty):return sum(M*np.exp(1j*(tx*u+ty*v)) for (u,v),M in mats.items())
V=np.empty((m,m,d),complex);gap=100;energies=[];maxres=0
rng=np.random.default_rng(93);v0=rng.normal(size=d)+1j*rng.normal(size=d)
for i in range(m):
 for j in range(m):
  A=H(2*np.pi*i/m,2*np.pi*j/m);E,U=eigsh(A,k=3,which='SA',tol=1e-10,v0=v0);idx=np.argsort(E);E=E[idx];U=U[:,idx];V[i,j]=U[:,0];gap=min(gap,E[1]-E[0]);energies.append(E[0]);maxres=max(maxres,np.linalg.norm(A@U-U*E,axis=0).max())
ux=np.sum(V.conj()*np.roll(V,-1,axis=0),axis=-1);uy=np.sum(V.conj()*np.roll(V,-1,axis=1),axis=-1);minol=min(abs(ux).min(),abs(uy).min());ux/=abs(ux);uy/=abs(uy);ang=np.angle(ux*np.roll(uy,-1,axis=0)*np.roll(ux,-1,axis=1).conj()*uy.conj())
print('Lx,Ly,N,dim,grid,tp',Lx,Ly,N,d,m,tp,'gap',gap,'Chern',ang.sum()/(2*np.pi),'min overlap',minol,'max plaquette phase',abs(ang).max(),'max eigen residual',maxres, 'ground min max',min(energies),max(energies),flush=True)
