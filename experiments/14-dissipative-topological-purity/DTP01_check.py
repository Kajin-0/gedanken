import numpy as np, sys
def calc(n,m=1.0):
    k=2*np.pi*np.arange(n)/n
    x,y=np.meshgrid(k,k,indexing='ij')
    dx,dy,dz=np.sin(x),np.sin(y),m+np.cos(x)+np.cos(y)
    e=np.sqrt(dx*dx+dy*dy+dz*dz)
    P=np.empty((n,n,2,2),complex)
    P[:,:,0,0]=(1-dz/e)/2; P[:,:,1,1]=(1+dz/e)/2
    P[:,:,0,1]=-(dx-1j*dy)/(2*e);P[:,:,1,0]=P[:,:,0,1].conj()
    c=np.fft.ifft2(P,axes=(0,1))
    for s in [1,2,3,4]:
        pos=[(i,j) for i in range(s) for j in range(s)]
        C=np.block([[c[(i-k)%n,(j-l)%n] for k,l in pos] for i,j in pos])
        eig=np.linalg.eigvalsh(C)
        mu=np.prod(np.minimum(eig,1-eig))
        print(n,s, f'{eig[0]:.9e}',f'{eig[-1]:.9e}',f'{mu:.9e}',f'{mu/(mu+(1+np.sqrt(2))**2):.9e}')
print(sys.version.split()[0], np.__version__)
for n in [64,128,256]:calc(n)
