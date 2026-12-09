import mpmath as mp
mp.mp.dps=70
H=mp.diag([-1,1]);a=mp.matrix([1,0]);C=mp.matrix([[1,1]]);om=mp.mpf(1);As=[H+th*a*a.T-1j*C.T*C/2 for th in [0,1]]
for A in As:
 R=(om*mp.eye(2)-A)**-1;print('r,l', (a.T*R*a)[0],(C*R*a)[0]);assert max(x.imag for x in mp.eig(A,left=False,right=False))<0
for n in [8,16,32,64,128]:
 k=mp.mpf(1)/n;data=[]
 for A in As:
  M=mp.matrix(3);M[0,0]=om;M[0,1]=M[1,0]=k
  for j in range(2):
   for l in range(2):M[j+1,l+1]=A[j,l]
  eig,U=mp.eig(M);inv=U**-1;idx=min(range(3),key=lambda j:abs(eig[j]-om));data.append((eig,U,inv,idx))
 T=mp.pi/abs(mp.re(data[1][0][data[1][3]]-data[0][0][data[0][3]]));B=k*k*T
 amps=[sum(U[0,j]*inv[j,0]*mp.exp(-1j*(eig[j]-om)*T) for j in range(3)) for eig,U,inv,idx in data]
 D=[(1-abs(x)**2)/2 for x in amps];assert min(D)>0
 o=abs((1+mp.conj(amps[0])*amps[1])/2);dist=(abs(D[0]-D[1])+mp.sqrt((2-D[0]-D[1])**2-4*o**2))/2
 print(n,*[mp.nstr(v,12) for v in [B,max(D),(1-dist)/2]])
