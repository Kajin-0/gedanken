function verify(){
 let seed=20261208,checks=0,maxDensityResidual=0,maxRatioBound=0,maxRegErrorRatio=0,maxAbelResidual=0,maxFreeNormExcess=0,freeResidual=0;
 const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const test=(q,l)=>{if(!q)throw Error(l);checks++};
 const N=2048;
 for(let k=0;k<100;k++){
  const bins=12,raw=Array.from({length:bins},(_,j)=>j%4===0?1e-8*(.1+rnd()):.01+rnd()),sum=raw.reduce((s,x)=>s+x,0)*2/bins,w=raw.map(x=>x/sum),beta=.1+1.4*rnd(),b0=3*rnd()-1.5,delta=10**(-3+3*rnd());
  let err=0,major=0;
  for(let j=0;j<N;j++){
   const x=-1+(j+.5)*2/N,wi=w[Math.min(bins-1,Math.floor((x+1)*bins/2))];let m=0;
   for(let i=0;i<bins;i++){const a=-1+2*i/bins,c=-1+2*(i+1)/bins;m+=w[i]*Math.log(Math.abs((c-x)/(a-x)))}
   const d=x-b0+beta*beta*m,im=Math.PI*beta*beta*wi,ds=d*d+im*im,rho=beta*beta*wi/ds,gre=d/beta,gim=im/beta;
   const a=beta*wi*d/ds,ai=beta*wi*im/ds,den=Math.max(ds,delta*delta),ar=beta*wi*d/den,air=beta*wi*im/den;
   const res=Math.abs((gre*gre+gim*gim)*rho-wi);maxDensityResidual=Math.max(maxDensityResidual,res);
   const ratio=Math.hypot(a,ai)*Math.PI*beta;maxRatioBound=Math.max(maxRatioBound,ratio);
   test(res<=1e-10*Math.max(1,wi),"spectral mass");test(ratio<=1+1e-12,"cross-density bound");
   err+=Math.hypot(a-ar,ai-air)*2/N;
   if(wi<=delta/(Math.PI*beta*beta))major+=2/N/(Math.PI*beta);
  }
  test(err<=major+1e-10,"regularization bound");maxRegErrorRatio=Math.max(maxRegErrorRatio,err/Math.max(major,1e-30));
 }
 for(let k=0;k<80;k++){
  const x=3*rnd()-1.5,eta=.15+1.25*rnd(),T=32/eta,n=2*Math.ceil(T/.012/2),h=T/n;let sr=0,si=0;
  for(let j=0;j<=n;j++){let t=j*h,f=t===0?1:Math.sin(t)/t,weight=j===0||j===n?1:j%2?4:2,amp=weight*Math.exp(-eta*t)*f;sr+=amp*Math.cos(x*t);si+=amp*Math.sin(x*t)}
  sr*=h/3;si*=h/3;
  const mr=.25*Math.log(((1-x)**2+eta**2)/((-1-x)**2+eta**2)),mi=.5*(Math.atan((1-x)/eta)-Math.atan((-1-x)/eta));
  const residual=Math.hypot(-si-mr,sr-mi);maxAbelResidual=Math.max(maxAbelResidual,residual);test(residual<2e-8,"Abel Cauchy identity")
 }
 // Homogeneous J' and tail, beta=a=1, b0=b=0: phi(E)=cos(theta)+i sin(theta).
 const Q=8192,cs=[];let norm=0;
 for(let n=0;n<48;n++){
  let re=0,im=0;
  for(let j=0;j<Q;j++){const th=(j+.5)*Math.PI/Q,fac=2/Q*Math.sin((n+1)*th)*Math.sin(th);re+=fac*Math.cos(th);im+=fac*Math.sin(th)}
  cs.push([re,im]);norm+=re*re+im*im;maxFreeNormExcess=Math.max(maxFreeNormExcess,norm-1);test(norm<=1+1e-10,"Bessel coefficient norm");
 }
 freeResidual=Math.max(Math.abs(cs[0][0]),Math.abs(cs[0][1]-8/(3*Math.PI)),Math.abs(cs[1][0]-.5),Math.abs(cs[1][1]));
 test(freeResidual<1e-10,"explicit free wave coefficients");test(norm>0.99998,"free norm tail");
 return {status:"PASS",seed:20261208,piecewiseDensityCases:100,spectralSamplesPerCase:N,abelCases:80,freeCoefficients:48,checks,maxDensityResidual,maxRatioBound,maxRegErrorRatio,maxAbelResidual,maxFreeNormExcess,freeResidual,freePartialNormSquared:norm,scope:"piecewise constant density exact log Cauchy boundary formula, sampled algebra and regularization, Simpson Abel integrals, homogeneous sine-transform midpoint coefficients; not certified quadrature or hard spectral construction"};
}
console.log(JSON.stringify(verify(),null,2));
