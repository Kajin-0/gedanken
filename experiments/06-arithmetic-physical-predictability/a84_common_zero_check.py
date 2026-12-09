import mpmath as mp
mp.mp.dps=80
H=mp.diag([-1,1,-2,2]);a=mp.matrix([mp.mpf('.5')]*4);C=mp.matrix([[mp.mpf('.25'),mp.mpf('.25'),-1,-1]])
As=[H+th*a*a.T-1j*C.T*C/2 for th in [0,1]]
for A in As:
 vals=mp.eig(A,left=False,right=False);assert max(x.imag for x in vals)<0
 print('max imag eigen',mp.nstr(max(x.imag for x in vals),12))
for n in [8,16,32,64,128]:
 om=mp.mpf(1)/n;k=om**3;data=[]
 for A in As:
  R=(om*mp.eye(4)-A)**-1;r=(a.T*R*a)[0];l=(C*R*a)[0]
  K=mp.matrix(5);K[0,0]=om
  for j in range(4):
   K[0,j+1]=K[j+1,0]=k*a[j]
   for j2 in range(4):K[j+1,j2+1]=A[j,j2]
  eig,U=mp.eig(K);inv=U**-1;idx=min(range(5),key=lambda j:abs(eig[j]-om));res=mp.norm(K*U-U*mp.diag(eig));assert res<mp.mpf('1e-65')
  data.append((r,l,eig,U,inv,idx,res))
 T=mp.pi/abs(mp.re(data[1][2][data[1][5]]-data[0][2][data[0][5]]));B=k*k*T
 amps=[sum(U[0,j]*inv[j,0]*mp.exp(-1j*(eig[j]-om)*T) for j in range(5)) for r,l,eig,U,inv,idx,res in data]
 D=[(1-abs(x)**2)/2 for x in amps];assert min(D)>0
 o=abs((1+mp.conj(amps[0])*amps[1])/2);dist=(abs(D[0]-D[1])+mp.sqrt((2-D[0]-D[1])**2-4*o**2))/2
 e=(1-dist)/2;assert e>=0
 vals=[n,B,max(D),B**2*max(D),e,abs(data[0][0]/om),abs(data[0][1]/om**3),max(d[-1] for d in data)]
 print(' '.join(mp.nstr(v,12) for v in vals))
print('limit',mp.nstr(mp.pi**3/2*(mp.mpf(3)/16)**2/(mp.mpf(5)/8)**6,15))
