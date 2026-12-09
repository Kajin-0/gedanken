import numpy as np
from itertools import combinations
from scipy.linalg import eigh
from scipy.sparse import coo_matrix
import sys
Lx=Ly=3; n=Lx*Ly
# Eq. (1), arXiv:1602.02438; convention b_r^dagger b_{r+d}
# nearest +x,+y, diagonals +x+y,-x+y; periodic seam twists.
links=[]
for x in range(Lx):
 for y in range(Ly):
  i=x*Ly+y
  for dx,dy,t,phase in [(1,0,-1,0),(0,1,-1,2*np.pi*x/3),(1,1,.5,2*np.pi*(x+.5)/3),(-1,1,.5,2*np.pi*(x-.5)/3)]:
   X,Y=x+dx,y+dy;j=(X%Lx)*Ly+(Y%Ly)
   links.append((i,j,t*np.exp(1j*phase),X//Lx,Y//Ly))
def build(N):
 states=[sum(1<<i for i in comb) for comb in combinations(range(n),N)]; loc={s:i for i,s in enumerate(states)}; d=len(states)
 # collect each matrix multiplying exp(i seam twist)
 mats={}
 for i,j,t,wx,wy in links:
  for x,y,z,u,v in [(i,j,t,wx,wy),(j,i,t.conjugate(),-wx,-wy)]:
   M=mats.setdefault((u,v),np.zeros((d,d),complex))
   for k,s in enumerate(states):
    if s>>y&1 and not s>>x&1:M[loc[s^(1<<x)^(1<<y)],k]+=z
 def H(tx,ty):return sum(M*np.exp(1j*(tx*u+ty*v)) for (u,v),M in mats.items())
 return H,states,mats
N=3;H,states,mats=build(N)
for m in [12,24,48]:
 V=np.empty((m,m,len(states)),complex);gap=100;minol=1; energies=[]
 for i in range(m):
  for j in range(m):
   E,U=eigh(H(2*np.pi*i/m,2*np.pi*j/m),subset_by_index=[0,1]);V[i,j]=U[:,0];gap=min(gap,E[1]-E[0]);energies.append(E[0])
 ux=np.sum(V.conj()*np.roll(V,-1,axis=0),axis=-1);uy=np.sum(V.conj()*np.roll(V,-1,axis=1),axis=-1); minol=min(abs(ux).min(),abs(uy).min());ux/=abs(ux);uy/=abs(uy)
 angles=np.angle(ux*np.roll(uy,-1,axis=0)*np.roll(ux,-1,axis=1).conj()*uy.conj())
 print('grid',m,'gap',gap,'Chern',angles.sum()/(2*np.pi),'min link overlap',minol,'max abs plaquette phase',abs(angles).max(),'ground min max',min(energies),max(energies),flush=True)
# Check grand-canonical chemical potential window all sectors
m=12;low=-np.inf;high=np.inf; minchargegap=np.inf
models=[build(k)[0] for k in range(n+1)]
for i in range(m):
 for j in range(m):
  E=np.array([eigh(h(2*np.pi*i/m,2*np.pi*j/m),eigvals_only=True,subset_by_index=[0,0])[0] for h in models]);low=max(low,max((E[N]-E[k])/(N-k) for k in range(N)));high=min(high,min((E[k]-E[N])/(k-N) for k in range(N+1,n+1)))
print('sampled chemical potential window',low,high,flush=True)
print('seam derivative matrix norm bounds',sum(abs(u)*np.linalg.norm(M,2) for (u,v),M in mats.items()),sum(abs(v)*np.linalg.norm(M,2) for (u,v),M in mats.items()))
