import numpy as np, sys
n=256
k=2*np.pi*np.arange(n)/n
x,y=np.meshgrid(k,k,indexing='ij')
dx,dy,dz=np.sin(x),np.sin(y),1+np.cos(x)+np.cos(y)
e=np.sqrt(dx*dx+dy*dy+dz*dz)
P=np.empty((n,n,2,2),complex)
P[:,:,0,0]=(1-dz/e)/2; P[:,:,1,1]=(1+dz/e)/2
P[:,:,0,1]=-(dx-1j*dy)/(2*e);P[:,:,1,0]=P[:,:,0,1].conj()
I=np.eye(2); Q=I-P
c=np.fft.ifft2(P,axes=(0,1))
print('Python',sys.version.split()[0],'NumPy',np.__version__,'grid',n)
print('R, min_frame, max_frame, density, squared_tail, density/(2*tail)')
for R in (0,1,2,3,4,6,8,10,12):
    t=np.zeros_like(c)
    ix=np.arange(-R,R+1)%n
    t[np.ix_(ix,ix)]=c[np.ix_(ix,ix)]
    A=np.fft.fft2(t,axes=(0,1)); A=(A+A.swapaxes(-1,-2).conj())/2
    G=A@A; F=G+(I-A)@(I-A)
    C=np.linalg.solve(F,G)
    nu=np.trace(P@(I-C)+Q@C,axis1=-2,axis2=-1).real.mean()
    tail=np.sum(abs(A-P)**2,axis=(-2,-1)).mean()
    ev=np.linalg.eigvalsh(F)
    print(R, f'{ev.min():.9g}',f'{ev.max():.9g}', f'{nu:.12e}',f'{tail:.12e}',f'{nu/(2*tail):.9g}')
