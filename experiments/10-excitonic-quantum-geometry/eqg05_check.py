"""EQG-05: finite-range one-electron comparator fiber, normalized beta."""
import numpy as np
I=np.eye(6); b1,b2,s1,s2,o,e=I
D=np.zeros((6,6));D[4,5]=D[5,4]=1
V=I[:,:2]; inv=np.diag([-1,-1,-1,-1,-1,1]); alpha=.71; t=1.; U=.8; Eg=4.; d=1.; ED=6.
A=np.sqrt(U/np.hypot(U,2*t)); EX=Eg+2*t-np.hypot(U,2*t)
def model(q):
    y=np.column_stack([np.cos(alpha)*(A*b1+np.sqrt(1-A*A)*s1)+np.sin(alpha)*o,
                       np.cos(q)*(A*b2+np.sqrt(1-A*A)*s2)+1j*np.sin(q)*e])
    P=y@y.conj().T
    return P,EX*P+ED*(I-P)
if __name__=="__main__":
    errs=np.zeros(7)
    for q in np.linspace(-np.pi,np.pi,257):
        P,H=model(q); Pm,Hm=model(-q)
        g=V.T@P@V; c=V.T@P@D@P@V
        b=np.diag([np.cos(alpha),np.cos(q)])
        dx=np.array([[0,1j*np.sin(alpha)*np.sin(q)],[-1j*np.sin(alpha)*np.sin(q),0]])
        g0=A*A*b@b; c0=A*A*b@dx@b
        errs=np.maximum(errs,[np.max(abs(P@P-P)),np.max(abs(g-g0)),np.max(abs(c-c0)),np.max(abs(H.conj()-Hm)),np.max(abs(inv@H@inv-Hm)),np.max(abs(np.linalg.eigvalsh(H)-np.array([EX,EX,ED,ED,ED,ED]))),np.max(abs(inv@D@inv+D))])
    qgrid=2*np.pi*np.arange(32)/32
    hs=np.array([model(q)[1] for q in qgrid]); coeff=np.fft.fft(hs,axis=0)/len(qgrid)
    tail=np.max(abs(coeff[3:-2]));print('A^2, EX',A*A,EX);print('max errors P,G,C,T,I,eigenvalues,D',errs);print('Fourier tail',tail)
    assert max(errs)<1e-12 and tail<1e-12
