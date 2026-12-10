import numpy as np,sys
print('versions',sys.version.split()[0],np.__version__)
for n in (32,64,128,256):
    k=2*np.pi*np.arange(n)/n
    x,y=np.meshgrid(k,k,indexing='ij')
    dx,dy,dz=np.sin(x),np.sin(y),1+np.cos(x)+np.cos(y)
    e=np.sqrt(dx*dx+dy*dy+dz*dz)
    P=np.empty((n,n,2,2),complex)
    P[:,:,0,0]=(1-dz/e)/2;P[:,:,1,1]=(1+dz/e)/2
    P[:,:,0,1]=-(dx-1j*dy)/(2*e);P[:,:,1,0]=P[:,:,0,1].conj()
    c=np.fft.ifft2(P,axes=(0,1))
    s=np.linalg.eigvalsh(c[0,0]);kapS=min(s[0],1-s[-1]);mu=np.prod(np.minimum(s,1-s))
    pos=[(0,0),(1,0),(-1,0),(0,1),(0,-1)]
    C=np.block([[c[(i-u)%n,(j-v)%n] for u,v in pos] for i,j in pos]);ev=np.linalg.eigvalsh(C);kapB=min(ev[0],1-ev[-1])
    floor=kapB/20*(mu/10)**2
    # J=5, no coherent commutator, uniform centered activity. Product onsite fill orbital 2; empty orbital 1.
    prod=float(np.mean(2*P[:,:,0,0].real))
    print(n,'gap',f'{e.min():.9f}','muS',f'{mu:.12e}','kappaB',f'{kapB:.12e}','general',f'{floor:.12e}','linear',f'{kapS:.12e}','product',f'{prod:.12e}')
