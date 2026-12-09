from eqg04_check import *
def connected(N,m,gap,ell=5.,cutoff=40):
    q=2*np.pi*m/N
    energies=gap+np.array([0,0,1,1,3,3,4,4,4.]); D=X[1:,1:]
    b=np.r_[1.,1j,np.zeros(7)]/np.sqrt(2); bs=A[:,1:]@b; rho=v*v
    ks={n:np.zeros((10,10)) for n in range(1,N)}
    for n in range(-cutoff,cutoff+1):
        if n%N: ks[n%N]+=W(n,ell)
    c2=0.; s=np.zeros(9,complex); diag=0.; j=np.zeros((9,9),complex); diagpair=0.
    for n,k in ks.items():
        phase=np.exp(1j*q*n)
        j+=phase*T.T@k@T
        k=k-(k@rho)[:,None]-(rho@k)[None,:]+rho@k@rho
        def calc(z): return A[:,1:].T@(k*z)@A[:,1:]
        f=-(calc(np.outer(bs,v))+phase*calc(np.outer(v,bs)))/(energies[:,None]+energies[None,:]-gap)
        c2+=.5*np.vdot(f,D@f+f@D.T).real
        u=-calc(np.outer(v,v))/(energies[:,None]+energies[None,:])
        diagpair=max(diagpair,abs(np.vdot(u,D@u+u@D.T).real))
        x=b.conj()@u
        s+=phase*x
        diag+=np.vdot(x,D@x).real
    c3=np.vdot(s,D@s).real-diag
    L=-j[2:,:2]/(energies[2:,None]-gap); c1=-np.imag((L.conj().T@D[2:,2:]@L)[0,1])
    assert diagpair<1e-16
    return np.array([c1,c2,c3])
if __name__=='__main__':
    for N,m in [(3,1),(5,1),(10,2),(20,4),(40,8),(80,16),(160,32)]:
        p=connected(N,m,4.)
        print(N,m,*p,sum(p),sum(p)/p[0])
    for N,m in [(3,1),(5,1)]:
        actual=run(N,m,4.)
        np.testing.assert_allclose(connected(N,m,4.),actual,rtol=1e-9,atol=1e-18)
