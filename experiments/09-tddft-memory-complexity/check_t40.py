import numpy as np
from scipy.linalg import eigh, null_space
import scipy, platform

def posroot(A, tol=1e-10):
    e,U=eigh((A+A.T)/2); assert e.min()>-tol, e.min(); return (U*np.sqrt(np.maximum(e,0)))@U.T

def moment(Y,R,k):
    return sum(y**k*r for y,r in zip(Y,R))

def block_quad(y,B,bins):
    # B has one transition row per original node; preserve moments 0..2.
    Y=[];R=[]
    for ix in np.array_split(np.argsort(y),bins):
        a=y[ix]; b=B[ix]; Q,s,_=np.linalg.svd(np.c_[b,a[:,None]*b],full_matrices=False); Q=Q[:,s>1e-12]
        e,U=eigh(Q.T@(a[:,None]*Q)); C=b.T@Q@U
        for t,u in zip(e,C.T):Y.append(t);R.append(np.outer(u,u))
    return Y,R

def run(L,W,V,eta,mix):
    assert L>2*(W+2) and W%2==0
    c=2/V; q=2*np.pi*np.arange(L)/L
    mean=.15*np.cos(q); var=1+.2*np.cos(2*q); yq=np.array([mean-np.sqrt(var),mean+np.sqrt(var)]).T
    # Real Fourier basis, each mode's two positive atoms. Exact ring-shaped mass.
    j=np.arange(L); F=[np.ones(L)/np.sqrt(L)]; ids=[0]
    for k in range(1,L//2):
        F.extend([np.sqrt(2/L)*np.cos(q[k]*j),np.sqrt(2/L)*np.sin(q[k]*j)]);ids.extend([k,k])
    F.append((-1.)**j/np.sqrt(L));ids.append(L//2); F=np.array(F).T
    Y=yq[ids].ravel(); B=np.repeat(F[:W].T,2,axis=0)/np.sqrt(2)
    A=[B.T@((Y**k)[:,None]*B) for k in range(3)]
    Yc,Rc=block_quad(Y,B,6)
    assert max(np.linalg.norm(moment(Yc,Rc,k)-A[k],2) for k in range(3))<1e-10
    # Reserve at fixed detuning nodes, residual moment realization by 2-block Schur.
    t=np.array([-2.,0.,2.]); a0=1-3*eta; M=(A[1]-eta*sum(t)*np.eye(W))/a0
    S=(A[2]-eta*sum(t*t)*np.eye(W))/a0-M@M; assert np.linalg.eigvalsh(S).min()>0
    C=posroot(S); lower=-V/4; hidden=(lower+1)*np.eye(W)+C@np.linalg.solve(M-lower*np.eye(W),C)
    H=np.block([[M,C],[C,hidden]]); yy,U=eigh(H); assert yy.min()>lower
    baseY=list(yy)+list(t); baseR=[a0*np.outer(u,u) for u in U[:W].T]+[eta*np.eye(W) for _ in t]
    assert max(np.linalg.norm(moment(baseY,baseR,k)-A[k],2) for k in range(3))<1e-10
    Yh=Yc+baseY; Rh=[(1-mix)*r for r in Rc]+[mix*r for r in baseR]
    # Exact de-tapered moments. Off-diagonal coefficients outside range two vanish.
    taper=1-abs(np.arange(W)[:,None]-np.arange(W)[None,:])/W
    Astar=[a/taper for a in A]; delta=np.array(Astar)-np.array(A)
    weights=np.linalg.solve(np.vstack([t**k for k in range(3)]),delta.reshape(3,-1)).reshape(3,W,W)
    for i in range(3):
        Rh[-3+i]+=weights[i]
        margin=np.linalg.eigvalsh(Rh[-3+i]).min()
        if margin<=0:
            print(f"NEGATIVE reserve L={L} W={W} eta={eta} mix={mix} node={i} margin={margin:.6g}",flush=True); return
    assert max(np.linalg.norm(moment(Yh,Rh,k)-Astar[k],2) for k in range(3))<1e-10
    # Pair consecutive windows in one copy, one ground electron per two physical sites.
    s=W+2; E=np.eye(s)[:,:-1]-np.eye(s)[:,1:]; E0=E[:,:W]; E1=E[:,1:]
    R=[c/W*(E0@r@E0.T+E1@r@E1.T) for r in Rh]; y=np.array(Yh); lam=V*V+2*V*y
    assert lam.min()>0; R0=moment(y,R,0); Q=np.eye(s)-np.ones((s,s))/s; Cov=Q/s
    Ch=sum(r/(2*np.sqrt(a)) for a,r in zip(lam,R)); residual=Cov-Ch; assert np.linalg.eigvalsh(residual)[1]>0
    # Solve for soft atom and three reserve repairs in detuning coordinates.
    omega=1e-7; Vdm=np.vstack([t**k for k in range(3)]); reserve=R[-3:]
    while True:
        ys=(omega**2-V*V)/(2*V); coeff=np.linalg.solve(Vdm,np.array([1,ys,ys*ys])); a=1/(2*omega)-np.sum(coeff/(2*np.sqrt(V*V+2*V*t)))
        soft=residual/a; updated=[r-f*soft for r,f in zip(reserve,coeff)]
        if a>0 and min(np.linalg.eigvalsh(r)[0] for r in updated)>-1e-13:break
        omega/=10; assert omega>1e-18
    old=[moment(y,R,k) for k in range(3)]; R=R[:-3]+updated+[soft]; y=np.r_[y,ys]; lam=np.r_[lam,omega**2]
    repair=max(np.linalg.norm(moment(y,R,k)-old[k],2) for k in range(3)); assert repair<1e-10
    cov_err=np.linalg.norm(sum(r/(2*np.sqrt(a)) for a,r in zip(lam,R))-Cov,2); assert cov_err<1e-10
    # Build actual one-electron patch Hamiltonian, with all bright eigenvectors.
    vcols=[]; energies=[]
    for a,r in zip(lam,R):
        e,U=eigh((r+r.T)/(4*np.sqrt(a))); keep=e>1e-13
        vcols.append(U[:,keep]*np.sqrt(e[keep]));energies.extend([np.sqrt(a)]*sum(keep))
    Z=np.concatenate(vcols,axis=1); energies=np.array(energies); p=np.ones(s)/s; g=np.sqrt(p)
    rows=np.c_[g,Z/np.sqrt(p[:,None])]; ortho=np.linalg.norm(rows@rows.T-np.eye(s),2); assert ortho<1e-8,ortho
    # Actual full orthogonal eigenbasis. Small roundoff in row orthogonality corrected by polar normalization.
    rows=np.linalg.solve(posroot(rows@rows.T),rows); rest=null_space(rows); U=np.vstack([rows,rest.T]); ep=np.r_[0.,energies]; h=(U*ep)@U.T
    assert np.linalg.norm(U.T@U-np.eye(len(ep)),2)<1e-8
    # Extra internal orbitals assigned to first patch site; occupied amplitude there is ~0.
    labels=np.r_[np.arange(s),np.zeros(len(ep)-s,dtype=int)]; transition=U[:,0,None]*U[:,1:]; X=np.zeros((s,len(energies))); np.add.at(X,labels,transition)
    density=np.zeros(s);np.add.at(density,labels,U[:,0]**2)
    Rhm=[(X*(2*energies**(2*k+1)))@X.T for k in range(3)]
    # Compare stable y moment identities using analytical residues; compare explicit h's fsum and response separately.
    assert np.linalg.norm(Rhm[0]-R0,2)<1e-8
    fsum=np.zeros((s,s)); pp=U[:,0,None]*U[:,0]; wij=-2*h*pp
    for i in range(s):
        for k in range(s):
            if i!=k:fsum[i,k]=-wij[np.ix_(labels==i,labels==k)].sum()
    fsum-=np.diag(fsum.sum(axis=1)); dc_err=np.linalg.norm(fsum-R0,2);assert dc_err<1e-8
    # Assemble full physical ring in bond coordinates via pinv(E), normalized by c.
    Ep=np.linalg.pinv(E); embed=[(np.arange(s-1)+i)%L for i in range(0,L,2)]
    glob=[np.zeros((L,L)) for _ in range(3)]
    for k in range(3):
        b=Ep@moment(y,R,k)@Ep.T/c
        for ii in embed:glob[k][np.ix_(ii,ii)]+=b
    targets=[(F*np.array([1,mean,var+mean**2][k] if k else np.ones(L))[ids])@F.T for k in range(3)]
    global_err=max(np.linalg.norm(g-tg,2) for g,tg in zip(glob,targets)); assert global_err<1e-9,global_err
    rho=np.zeros(L)
    for i in range(0,L,2):rho[(np.arange(s)+i)%L]+=density
    assert np.max(abs(rho-.5))<1e-9
    maxrel=0.;embederr=0.
    for z in V+np.linspace(-3,3,13)+1j:
        rr=sum(r/(z*z-a) for a,r in zip(lam,R)); b=Ep@rr@Ep.T/c; out=np.zeros((L,L),complex)
        for ii in embed:out[np.ix_(ii,ii)]+=b
        exact=np.mean(1/(z*z-(V*V+2*V*yq)),axis=1)[ids]; inverse=(F*(1/exact))@F.T
        maxrel=max(maxrel,np.linalg.norm(out@inverse-np.eye(L),2))
        rrh=(X*(2*energies/(z*z-energies**2)))@X.T;embederr=max(embederr,np.linalg.norm(rr-rrh,2))
    print(f'eta={eta} mix={mix} L={L} W={W} V={V} patchdim={len(ep)} orbitals={L//2*len(ep)} omega={omega:.2g} moment={global_err:.3g} softrepair={repair:.3g} covariance={cov_err:.3g} fsumDC={dc_err:.3g} density={max(abs(rho-.5)):.3g} response_embedding={embederr:.3g} sampled_relative={maxrel:.6g}',flush=True)

print(platform.python_version(),np.__version__,scipy.__version__)
for L,W in [(64,12),(96,24),(128,40)]:run(L,W,16.,.04,.25)
for L,W in [(96,24),(128,40)]:run(L,W,16.,.08,.04)
