function verify(){
 let checks=0, maxMassResidual=0, maxCrossRatio=0, maxTailAtomResidual=0, maxTailACMassResidual=0, maxMomentResidual=0, maxRevivalResidual=0, minRevival=1, maxProjBound=0, maxPulseResidual=0, minPulseCapture=1;
 const test=(v,l)=>{if(!v)throw Error(l);checks++};
 const beta=Math.sqrt(3/5), M0=3/2, pi=Math.PI;
 // w=3x²/2, exact m boundary, and stripped atom at zero.
 const N=65536;let mass=0, norm=0;
 for(let j=0;j<N;j++){const x=-1+(j+.5)*2/N,w=1.5*x*x,mr=3*x+1.5*x*x*Math.log((1-x)/(1+x)),mi=pi*w,den=mr*mr+mi*mi,rho=w/(beta*beta*den),hr=-beta*mr,hi=-beta*mi,rr=hr*rho,ri=hi*rho;
  const res=Math.abs((hr*hr+hi*hi)*rho-w),ratio=pi*beta*Math.hypot(rr,ri);
  maxMassResidual=Math.max(maxMassResidual,res);maxCrossRatio=Math.max(maxCrossRatio,ratio);
  test(res<2e-14,"inverse spectral mass");test(ratio<=1+1e-13,"bounded cross density");
  mass+=rho*2/N;norm+=(hr*hr+hi*hi)*rho*2/N;
 }
 maxTailACMassResidual=Math.abs(mass-4/9);test(maxTailACMassResidual<1e-5,"stripped continuous mass quadrature");test(Math.abs(norm-1)<1e-9,"wave norm quadrature");
 for(let k=1;k<=12;k++){let eta=10**(-k/2), a=(1/(3*(1-eta*Math.atan(1/eta)))-eta*eta)/(beta*beta),res=Math.abs(a-5/9);maxTailAtomResidual=Math.max(maxTailAtomResidual,res/eta);test(res<=2*eta,"atom limit bound");}
 // exact coefficient formula for Legendre projection of cos(tx).
 const cases=[];
 for(let d=0;d<=16;d+=2){for(const mult of [2,4,8]){
  let n=Math.max(16,Math.ceil(mult*(d+1)*(d+1)/pi)),t=n*pi;
  let js=[Math.sin(t)/t,Math.sin(t)/(t*t)-Math.cos(t)/t];
  for(let k=1;k<=d;k++)js.push((2*k+1)*js[k]/t-js[k-1]);
  const coeff=Array.from({length:d+1},(_,k)=>k%2===0?(2*k+1)*(k%4===0?1:-1)*js[k]:0);
  let bound=coeff.reduce((s,x)=>s+Math.abs(x),0);maxProjBound=Math.max(maxProjBound,bound);test(bound<=.25,"projection sup bound");
  const revival=.5*(.5-coeff.reduce((s,c,k)=>s+c*c/(2*k+1),0));minRevival=Math.min(minRevival,revival);test(revival>=7/32,"delayed revival lower bound");
  const qN=2*Math.ceil(Math.max(2048,40*n)/2),dt=2/qN;let moment=Array(d+1).fill(0),actual=0,minW=1,maxW=0;
  for(let j=0;j<=qN;j++){let x=-1+j*dt,pol=[1,x];for(let k=1;k<d;k++)pol.push(((2*k+1)*x*pol[k]-k*pol[k-1])/(k+1));let proj=coeff.reduce((s,c,k)=>s+c*pol[k],0),delta=.25*(Math.cos(t*x)-proj),w=.5+delta,wt=(j===0||j===qN?1:j%2?4:2)*dt/3;
   minW=Math.min(minW,w);maxW=Math.max(maxW,w);actual+=wt*w*Math.cos(t*x);let xp=1;
   for(let k=0;k<=d;k++){moment[k]+=wt*delta*xp;xp*=x}
  }
  let mr=Math.max(...moment.map(Math.abs));maxMomentResidual=Math.max(maxMomentResidual,mr);maxRevivalResidual=Math.max(maxRevivalResidual,Math.abs(actual-revival));
  test(minW>=3/16-1e-10&&maxW<=13/16+1e-10,"density floor/cap");test(mr<1e-5,"moment quadrature");test(Math.abs(actual-revival)<1e-5,"revival quadrature");
  if(mult===2&&d%4===0)cases.push({d,t,coeff,revival});
 }}
 // finite discretization of spectral model and actual damped swap pulse.
 for(const {d,t,coeff,revival} of cases){
  const n=Math.max(4096,Math.ceil(24*t)),dx=2/n,kappa=32,gamma=1,T=pi/(2*kappa),steps=100,h=T/steps;
  const x=new Float64Array(n),e=new Float64Array(n),u=new Float64Array(2*(n+1));
  let mass0=0;
  for(let j=0;j<n;j++){const y=-1+(j+.5)*dx;x[j]=y;let pol=[1,y];for(let k=1;k<d;k++)pol.push(((2*k+1)*y*pol[k]-k*pol[k-1])/(k+1));const w=.5+.25*(Math.cos(t*y)-coeff.reduce((s,c,k)=>s+c*pol[k],0));e[j]=Math.sqrt(dx*w);mass0+=e[j]*e[j];}
  for(let j=0;j<n;j++){e[j]/=Math.sqrt(mass0);u[2*j]=e[j]*Math.cos(t*x[j]);u[2*j+1]=-e[j]*Math.sin(t*x[j]);}
  const gen=v=>{const a=new Float64Array(v.length);let pr=0,pi0=0;for(let j=0;j<n;j++){pr+=e[j]*v[2*j];pi0+=e[j]*v[2*j+1];}
    const qr=kappa*v[2*n+1]-gamma*pr/2,qi=-kappa*v[2*n]-gamma*pi0/2;
    for(let j=0;j<n;j++){a[2*j]=x[j]*v[2*j+1]+e[j]*qr;a[2*j+1]=-x[j]*v[2*j]+e[j]*qi;}
    a[2*n]=kappa*pi0;a[2*n+1]=-kappa*pr;return a;};
  const add=(v,a,s)=>v.map((z,i)=>z+s*a[i]);let v=u;
  for(let i=0;i<steps;i++){const a=gen(v),b=gen(add(v,a,h/2)),c=gen(add(v,b,h/2)),d0=gen(add(v,c,h));v=v.map((z,j)=>z+h*(a[j]+2*b[j]+2*c[j]+d0[j])/6);}
  let pr=0,pi0=0;for(let j=0;j<n;j++){pr+=e[j]*u[2*j];pi0+=e[j]*u[2*j+1];}
  const f=Math.hypot(pr,pi0),cap=Math.hypot(v[2*n],v[2*n+1]),bound=f-(1+gamma/2)*T;
  minPulseCapture=Math.min(minPulseCapture,cap);maxPulseResidual=Math.max(maxPulseResidual,Math.max(0,bound-cap));test(cap+1e-8>=bound,"pulse Duhamel lower bound");
 }
 return {status:"PASS",checks,stripSamples:N,stripACMass:mass,stripAtomExact:5/9,maxMassResidual,maxCrossRatio,maxTailAtomResidualOverEta:maxTailAtomResidual,maxTailACMassResidual,revivalCases:27,maxMomentResidual,maxRevivalResidual,minRevival,maxProjBound,pulseCases:cases.length,minPulseCapture,maxPulseBoundViolation:maxPulseResidual,scope:"finite midpoint/Simpson spectral quadrature, exact analytic boundary formulas and Legendre coefficient recurrences, RK4 finite spectral-grid swap; not certified quadrature, infinite hard-density construction or independent proof"};
}
console.log(JSON.stringify(verify(),null,2));
