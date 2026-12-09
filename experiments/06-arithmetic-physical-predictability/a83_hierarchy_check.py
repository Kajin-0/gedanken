"""80-digit direct spectral diagnostics, not certified enclosures."""
import mpmath as mp
import json
mp.mp.dps=80
rows=[]
for m in [1,2,3,4]:
    for omega in [4,8,16,32,64,128]:
        om=mp.mpf(omega); k=om**(-m); h=mp.mpf('.5'); gamma=2*h
        spectra=[]; shifts=[]
        for theta in [-mp.mpf('.5'),mp.mpf('.5')]:
            H=mp.matrix(m+2); H[0,0]=om; H[1,1]=theta; H[m+1,m+1]=-1j*h
            H[0,1]=H[1,0]=k
            for j in range(1,m+1): H[j,j+1]=H[j+1,j]=1
            eigen,U=mp.eig(H); inv=U**-1
            ind=min(range(m+2),key=lambda j:abs(eigen[j]-om)); d=eigen[ind]-om
            assert d.imag<0
            err=mp.norm(H*U-U*mp.diag(eigen)); assert err<mp.mpf('1e-65')
            shifts.append(d); spectra.append((eigen,[U[0,j]*inv[j,0] for j in range(m+2)],err))
        T=mp.pi/abs(mp.re(shifts[1]-shifts[0])); B=k*k*T
        amps=[sum(c*mp.exp(-1j*(l-om)*T) for l,c in zip(eig,coef)) for eig,coef,_ in spectra]
        D=[(1-abs(a)**2)/2 for a in amps]; assert min(D)>0
        dmax=max(D); overlap=abs((1+mp.conj(amps[0])*amps[1])/2)
        dist=(abs(D[0]-D[1])+mp.sqrt((2-D[0]-D[1])**2-4*overlap**2))/2
        Pe=(1-dist)/2; assert Pe>=0
        F=overlap+mp.sqrt(D[0]*D[1]); limit=gamma*mp.pi**(m+1)/2
        rows.append(dict(m=m,omega=omega,B=float(B),T=float(T),Dmax=float(dmax),Pe=float(Pe),Froot=float(F),product=float(B**m*dmax),asymptote=float(limit),relative=float(B**m*dmax/limit),max_eigen_residual=float(max(x[2] for x in spectra))))
print(json.dumps(rows,indent=2))
