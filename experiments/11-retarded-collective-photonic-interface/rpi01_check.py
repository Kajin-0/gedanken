"""RPI-01 deterministic full-mode no-jump versus frozen emitter-only test.
Requires numpy/scipy. Round scaled energies to 1e-9 only to group degeneracies.
"""
import numpy as np
from scipy.linalg import eig

def run(n,b=.1,eta0=.2,krel=.02):
    eta=eta0/(1+np.log(n)); k=krel*eta; T=np.pi/(np.sqrt(2)*eta)
    m=np.arange(n); d=4*n*n*(np.sin(np.pi*m[:,None]/n)**2+np.sin(np.pi*m[None,:]/n)**2)
    s=np.broadcast_to((-1.)**m[:,None],d.shape); z=d-1j*(b*d+k)/2
    nz=d>0; S=(1/z[nz]).sum(); C=(s[nz]/z[nz]).sum(); delta=eta**2*S.real
    vals=[]; cond=[]
    for sign in [1,-1]:
        de,count=np.unique(np.round(d[s==sign],9),return_counts=True)
        zz=de-1j*(b*de+k)/2
        v=eta*np.sqrt(2*count); H=np.diag(np.r_[delta,zz]).astype(complex)
        H[0,1:]=v; H[1:,0]=v
        w,U=eig(H); c=np.linalg.solve(U,np.eye(len(w),dtype=complex)[:,0])
        vals.append(np.sum(U[0,:]*np.exp(-1j*T*w)*c)); cond.append(np.linalg.cond(U))
    p=abs((vals[0]-vals[1])/2)**2
    mplus=delta-eta**2*(S+C)-4j*eta**2/k; mminus=delta-eta**2*(S-C)
    pm=abs((np.exp(-1j*T*mplus)-np.exp(-1j*T*mminus))/2)**2
    sn=(abs(1/z[nz])**2).sum(); wnorm=eta*np.sqrt(2*sn)
    M=eta**2*(abs(S.imag)+abs(C)); err=wnorm+T*(M+np.sqrt(2)*eta*wnorm+k/2)
    assert p>=max(0,1-err)**2-1e-8 and pm<=min(1,(.5+T*M)**2)+1e-8
    return n,eta,T,p,pm,err,max(cond),S.imag,abs(C)
if __name__=='__main__':
    for n in [8,16,32,64]: print(run(n),flush=True)
