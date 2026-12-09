import numpy as np
from numpy.polynomial.legendre import leggauss
s=np.pi/2
D=3*np.pi/s**4
# Out-of-plane dipoles, angular radiation Gram, factorized normalized envelopes.
def rate(M, stagger, nt, nphi):
    t,wt=leggauss(nt); t=(t+1)/2; wt=wt/2
    phi=2*np.pi*np.arange(nphi)/nphi
    q=s*np.sqrt(1-t[:,None]**2)
    x=q*np.cos(phi); y=q*np.sin(phi)
    i=np.arange(1,M); f=np.sin(np.pi*i/M)**4;f/=np.linalg.norm(f)
    norm=np.linalg.norm(np.sin(np.pi*i/M)**4)
    if stagger:f*=(-1.)**i
    def power(q):
        q=q.ravel();res=np.empty(len(q))
        if stagger:
            z=-np.exp(-1j*q); a=(1-z)**2
            t1=2*np.sin(np.pi/M)**2; t2=2*np.sin(2*np.pi/M)**2
            # Stable exact combination of five finite geometric series, M even.
            val=-np.expm1(-1j*q*M)*z*(1+z)/(8*(1-z))*(2*t1*t1*a+6*z*t1*t2)/((a+2*z*t1)*(a+2*z*t2))/norm
            return (abs(val)**2).reshape(nt,nphi)
        for k in range(0,len(q),2048):
            res[k:k+2048]=abs(np.exp(-1j*q[k:k+2048,None]*i)@f)**2
        return res.reshape(nt,nphi)
    gamma=1.5*np.sum(wt*(1-t*t)*np.mean(power(x)*power(y),axis=1))
    energy=4-4*np.dot(f[1:],f[:-1])
    return gamma,energy,gamma/(D*energy)
if __name__=='__main__':
    print('s, D/Gamma0',s,D)
    for M in [8,16,32,64,128]:
        for stagger in [False,True]:
            a=rate(M,stagger,max(128,2*M),max(256,8*M));b=rate(M,stagger,max(256,4*M),max(512,16*M))
            err=abs(a[0]-b[0])/max(b[0],1e-300)
            print(M,stagger,'rate,energy,ratio',*b,'quadrature relative delta',err,flush=True)
            assert err<.02
