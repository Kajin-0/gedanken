function verify(){
 const z=(x=0,y=0)=>[x,y],add=(a,b)=>z(a[0]+b[0],a[1]+b[1]),sc=(a,k)=>z(a[0]*k,a[1]*k),mul=(a,b)=>z(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]),cj=a=>z(a[0],-a[1]),ab=a=>Math.hypot(...a),ph=x=>z(Math.cos(x),Math.sin(x)),mi=a=>z(a[1],-a[0]),dot=(a,b)=>a.reduce((s,x,i)=>add(s,mul(cj(x),b[i])),z()),norm=a=>Math.sqrt(Math.max(0,dot(a,a)[0])),vadd=(a,b)=>a.map((x,i)=>add(x,b[i])),vsc=(a,k)=>a.map(x=>sc(x,k)),dif=(a,b)=>norm(vadd(a,vsc(b,-1))),test=(q,l)=>{if(!q)throw Error(l);checks++};
 let checks=0,maxEndpoint=0,maxReverseError=0,maxLossPairError=0,maxNorm=0,maxPhase=0,maxGeneratorRatio=0,maxWrongResidual=0,maxSmoothingResidual=0;
 function rk(v,dt,fn,t){let a=fn(v,t),b=fn(vadd(v,vsc(a,dt/2)),t+dt/2),c=fn(vadd(v,vsc(b,dt/2)),t+dt/2),d=fn(vadd(v,vsc(c,dt)),t+dt);return vadd(v,vsc(vadd(vadd(a,vsc(b,2)),vadd(vsc(c,2),d)),dt/6))}
 function integ(omega,a,b){if(Math.abs(omega)<1e-12)return z(b-a);return sc(mul(ph(omega*(a+b)/2),z(Math.sin(omega*(b-a)/2),0)),2/omega)}
 for(let k=0;k<20;k++){
  const t=0.3+0.21*k,L=1.6+0.035*k,end=t+L,N=400,dt=L/N,half=dt/2;
  const E=[-1.05,-.37,.16,.91],w=[.2,.3,.15,.35],port=w.map(Math.sqrt);
  const om=[.63,-1.2,2.4],cs=[z(.11,.085),z(-.062,.04),z(.025,-.031)];
  const b=u=>cs.reduce((s,c,i)=>add(s,mul(c,ph(om[i]*u))),z());
  const S=u=>E.map((e,i)=>sc(cs.reduce((s,c,j)=>add(s,mul(c,integ(e+om[j],u,end))),z()),port[i]));
  const data=u=>{const v=S(u),p=v.reduce((s,x,i)=>add(s,sc(mul(ph(-E[i]*u),x),port[i])),z()),r=Math.sqrt(1-norm(v)**2),a=mul(cj(b(u)),p);return {v,p,r,phiPrime:a[1]/(r*r),radialPrime:a[0]/r,wrong:a[1]/r}};
  const phases=Array(2*N+1);phases[2*N]=0;for(let i=2*N-1;i>=0;i--){const u=t+i*half;phases[i]=phases[i+1]-half*(data(u).phiPrime+4*data(u+half/2).phiPrime+data(u+half).phiPrime)/6;}
  const at=u=>{const i=Math.min(2*N,Math.max(0,Math.round((u-t)/half))),d=data(u),m=sc(ph(phases[i]),d.r),B=sc(mul(b(u),cj(m)),-1/(d.r*d.r));return {d,m,B}};
  const gen=(v,u,gamma,rev)=>{const {B}=at(u),p=v.slice(0,4).reduce((s,x,i)=>add(s,sc(x,port[i])),z()),a=mul(B,v[4]);return E.map((e,i)=>add(sc(mi(v[i]),e),sc(add(a,sc(p,(rev?1:-1)*gamma/2)),port[i]))).concat([sc(mul(cj(B),p),-1)])};
  const g=E.map((e,i)=>sc(ph(.31*k+1.1*i),.5));
  const initial=g.map((x,i)=>mul(ph(-E[i]*t),x)).concat([z()]);
  let forward=initial,reverse=[z(),z(),z(),z(),z(1)],lossy=initial,lossRev=[z(),z(),z(),z(),z(1)],gamma=.12+.025*k;
  for(let i=0;i<N;i++){
   const u=t+i*dt,v=end-i*dt;
   forward=rk(forward,dt,(x,s)=>gen(x,s,0,false),u);reverse=rk(reverse,-dt,(x,s)=>gen(x,s,0,true),v);
   lossy=rk(lossy,dt,(x,s)=>gen(x,s,gamma,false),u);lossRev=rk(lossRev,-dt,(x,s)=>gen(x,s,gamma,true),v);
   const d=at(u);maxNorm=Math.max(maxNorm,Math.abs(norm(forward)-1));maxPhase=Math.max(maxPhase,Math.abs(phases[2*i]));maxWrongResidual=Math.max(maxWrongResidual,Math.abs(d.d.wrong));
   const ratio=ab(d.B)*d.d.r/Math.max(ab(b(u)),1e-30);maxGeneratorRatio=Math.max(maxGeneratorRatio,Math.abs(ratio-1));test(Math.abs(ratio-1)<1e-12,"exchange norm");
   test(norm(lossy)<=1+1e-10,"forward contraction");
  }
  const exact=dot(S(t),g),target=S(t).map((x,i)=>mul(ph(-E[i]*t),x)).concat([at(t).m]);
  const e1=ab(add(forward[4],sc(exact,-1))),e2=dif(reverse,target),e3=ab(add(lossy[4],sc(dot(lossRev,initial),-1)));
  maxEndpoint=Math.max(maxEndpoint,e1);maxReverseError=Math.max(maxReverseError,e2);maxLossPairError=Math.max(maxLossPairError,e3);test(e1<1e-9,"actual forward capture");test(e2<1e-9,"reverse source reconstruction");test(e3<1e-9,"lossy adjoint pairing");
 }
 test(maxWrongResidual>1e-4,"real memory restriction nontrivial");
 // Exact analytically integrated atomic source with rectangular smoothing: suffix identity tested via independent midpoint quadratures.
 for(let k=0;k<10;k++){
  const E=[-.9,.2,1.3],w=[.2,.3,.5],port=w.map(Math.sqrt),times=[1,1.9,3.2],a=[z(.17,.05),z(-.12,.08),z(.09,-.12)],h=.12;
  for(let j=0;j<30;j++){
   const u=.8+j*.09;
   const actual=E.map((e,i)=>sc(times.reduce((s,T,l)=>add(s,sc(mul(a[l],integ(e,Math.min(T+h,Math.max(u,T-h)),T+h)),1/(2*h))),z()),port[i]));
   const approx=E.map((e,i)=>{let v=z();for(let l=0;l<times.length;l++){const upper=Math.min(h,Math.max(-h,times[l]-u)*-1); // integrate shifts v >= u-T
     const low=Math.max(-h,Math.min(h,u-times[l]));for(let k=0;k<128;k++){const s=low+(h-low)*(k+.5)/128;v=add(v,sc(mul(a[l],ph(e*(times[l]+s))),(h-low)/(256*h)));}}return sc(v,port[i])});
   const err=dif(actual,approx);maxSmoothingResidual=Math.max(maxSmoothingResidual,err);test(err<1e-7,"atomic suffix smoothing identity");
  }
 }
 return {status:"PASS",checks,sourceSynthesisCases:20,atomicSmoothingCases:300,maxEndpointError:maxEndpoint,maxReverseError,maxLossPairError,maxForwardNormResidual:maxNorm,maxMemoryPhase:maxPhase,maxRealMemoryDerivativeMismatch:maxWrongResidual,maxExchangeNormIdentityResidual:maxGeneratorRatio,maxSmoothingResidual,scope:"Finite spectral-mode RK4 forward/reverse exchange tests with exact source integrals and numerical phase quadrature; lossy pairing for same prescribed controls, not lossless source realization under loss. Rectangular smoothing finite midpoint checks, not certified infinite-chain or independent proof."};
}
console.log(JSON.stringify(verify(),null,2));
