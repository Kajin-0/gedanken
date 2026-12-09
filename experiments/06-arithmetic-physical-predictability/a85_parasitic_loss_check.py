import mpmath as mp
mp.mp.dps=65
H=mp.diag([-1,1,-2,2]); a=mp.matrix([mp.mpf('0.5')]*4); C=mp.matrix([[mp.mpf('.25'),mp.mpf('.25'),-1,-1]])
s=mp.mpf(5)/8; v=mp.mpf(3)/16; phi=mp.pi

def run(delta,eta,uniform):
    k=delta**3; L=C.T*C+eta*(mp.eye(4) if uniform else a*a.T); data=[]
    for th in [0,1]:
        A=H+th*a*a.T-1j*L/2
        M=mp.matrix(5); M[0,0]=delta
        for j in range(4):
            M[0,j+1]=M[j+1,0]=k*a[j]
            for l in range(4): M[j+1,l+1]=A[j,l]
        ev,U=mp.eig(M); inv=U**-1; j=min(range(5),key=lambda i:abs(ev[i]-delta));res=mp.norm(M*U-U*mp.diag(ev)); assert res<mp.mpf('1e-50')
        data.append((ev,U,inv,j,res))
    T=phi/abs(mp.re(data[1][0][data[1][3]]-data[0][0][data[0][3]]));B=k*k*T
    amp=[sum(U[0,j]*inv[j,0]*mp.exp(-1j*(ev[j]-delta)*T) for j in range(5)) for ev,U,inv,j,res in data]
    D=[(1-abs(x)**2)/2 for x in amp];assert min(D)>0
    o=abs((1+mp.conj(amp[0])*amp[1])/2);dist=(abs(D[0]-D[1])+mp.sqrt((2-D[0]-D[1])**2-4*o**2))/2
    e=(1-dist)/2; assert e>=0
    pred=phi/(2*s*s)*(v*v*delta**4 + eta*(s/delta**2 if uniform else s*s))
    return B,max(D),e,max(D)/pred,max(x[-1] for x in data)
for n in [16,32,64,128]:
    d=mp.mpf(1)/n
    for uniform in [False,True]:
        for factor in [mp.mpf('.1'),mp.mpf(1),mp.mpf(10)]:
            eta=factor*d**(6 if uniform else 4)
            B,D,e,ratio,res=run(d,eta,uniform)
            print('uniform' if uniform else 'port',n,mp.nstr(factor,2),*[mp.nstr(x,12) for x in [eta,B,D,e,ratio,res]])
# Uniform loss: fixed eta sweep with budget slack. Choose the larger of the
# unconstrained asymptotic optimal detuning and the fluence-limited detuning.
for eta in [mp.mpf('1e-6'),mp.mpf('1e-9'),mp.mpf('1e-12')]:
    opt=(eta*s/(2*v*v))**(mp.mpf(1)/6)
    Bstar=phi/(s*s*opt*opt)
    for factor in [mp.mpf('.25'),mp.mpf(2),mp.mpf(20)]:
        Bcap=factor*Bstar
        d=max(opt,mp.sqrt(phi/(s*s*mp.mpf('.8')*Bcap)))
        B,D,e,ratio,res=run(d,eta,True)
        assert B<=Bcap
        print('crossover',*[mp.nstr(x,12) for x in [eta,factor,Bcap,B,D,e,ratio,res]])
