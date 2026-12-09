function verify(){
 let checks=0,maxLossBalance=0,maxAccretivityResidual=0,maxNormRatio=0,maxIdleBoundRatio=0,maxDampedPortRatio=0,maxDuhamelResidual=0,minRevivalAfterLoss=1,minCapture=1,maxPulseBoundViolation=0;
 const test=(x,l)=>{if(!x)throw Error(l);checks++};
 const gamma=1/64,kappa=32,cap=13/16,A=2*Math.PI*cap;
 const c0=7/32,cRef=(Math.SQRT2+8)/Math.sqrt(2**17),cLower=c0-gamma*A/2-(1+gamma/2)*Math.PI/(2*kappa),f0=(1+1/32)**2/4,f1=(1+1/8)**2/4;
 test(cRef<1/32,"reference upper");test(cLower>1/8,"revival lower");test(f1-f0>2/64,"separation");
 for(let k=0;k<18;k++){
  const degree=[0,2,4,6,8,10][k%6],n=Math.max(8,Math.ceil((3+Math.floor(k/6))*(degree+1)**2/Math.PI)),t=n*Math.PI;
  const js=[Math.sin(t)/t,Math.sin(t)/(t*t)-Math.cos(t)/t];for(let i=1;i<=degree;i++)js.push((2*i+1)*js[i]/t-js[i-1]);
  const coeff=Array.from({length:degree+1},(_,i)=>i%2?0:(2*i+1)*(i%4===0?1:-1)*js[i]);
  test(coeff.reduce((s,c)=>s+Math.abs(c),0)<.25,"projection cap");
  const N=Math.max(512,Math.ceil(8*t)),dx=2/N,x=new Float64Array(N),e=new Float64Array(N);
  let mass=0;
  for(let j=0;j<N;j++){const E=-1+(j+.5)*dx;x[j]=E;let pol=[1,E];for(let i=1;i<degree;i++)pol.push(((2*i+1)*E*pol[i]-i*pol[i-1])/(i+1));let w=.5+.25*(Math.cos(t*E)-coeff.reduce((s,c,i)=>s+c*pol[i],0));e[j]=Math.sqrt(w*dx);mass+=e[j]**2}
  for(let j=0;j<N;j++)e[j]/=Math.sqrt(mass);
  const delay=t*(.4+.2*(k%3)),L=t-delay,steps=Math.ceil(L/.035),h=L/steps;
  let v=new Float64Array(2*N+2);
  for(let j=0;j<N;j++){v[2*j]=e[j]*Math.cos(delay*x[j]);v[2*j+1]=-e[j]*Math.sin(delay*x[j]);}
  const port=v=>{let a=0,b=0;for(let j=0;j<N;j++){a+=e[j]*v[2*j];b+=e[j]*v[2*j+1]}return [a,b]};
  const freePort=u=>{let a=0,b=0;for(let j=0;j<N;j++){a+=e[j]**2*Math.cos((delay+u)*x[j]);b-=e[j]**2*Math.sin((delay+u)*x[j]);}return [a,b]};
  const gen=(v,K)=>{let [pr,pi]=port(v),a=new Float64Array(v.length),qr=K*v[2*N+1]-gamma*pr/2,qi=-K*v[2*N]-gamma*pi/2;for(let j=0;j<N;j++){a[2*j]=x[j]*v[2*j+1]+e[j]*qr;a[2*j+1]=-x[j]*v[2*j]+e[j]*qi;}a[2*N]=K*pi;a[2*N+1]=-K*pr;return a};
  const add=(v,a,s)=>v.map((z,i)=>z+s*a[i]);const step=(v,h,K)=>{let a=gen(v,K),b=gen(add(v,a,h/2),K),c=gen(add(v,b,h/2),K),d=gen(add(v,c,h),K);return v.map((z,j)=>z+h*(a[j]+2*b[j]+2*c[j]+d[j])/6)};
  let P=0,P0=0,overlap=0,dr=new Float64Array(N),di=new Float64Array(N);
  for(let i=0;i<=steps;i++){
   let u=i*h,[pr,pi]=port(v),[fr,fi]=freePort(u),w=h*(i===0||i===steps?.5:1);
   P+=w*(pr*pr+pi*pi);P0+=w*(fr*fr+fi*fi);overlap+=w*(pr*fr+pi*fi);
   for(let j=0;j<N;j++){const c=Math.cos((L-u)*x[j]),s=Math.sin((L-u)*x[j]);dr[j]+=w*e[j]*(c*pr+s*pi);di[j]+=w*e[j]*(c*pi-s*pr);}
   if(i<steps)v=step(v,h,0);
  }
  let norm=v.reduce((s,z)=>s+z*z,0),diff=0,driftErr=0,sourceNorm=0;
  for(let j=0;j<N;j++){const er=v[2*j]-e[j]*Math.cos(t*x[j]),ei=v[2*j+1]+e[j]*Math.sin(t*x[j]);diff+=er*er+ei*ei;driftErr+=(er+gamma*dr[j]/2)**2+(ei+gamma*di[j]/2)**2;sourceNorm+=dr[j]**2+di[j]**2;}
  const balance=Math.abs(1-norm-gamma*P),acc=Math.abs(overlap-P-gamma*sourceNorm/4),rerr=Math.sqrt(driftErr);
  maxLossBalance=Math.max(maxLossBalance,balance);maxAccretivityResidual=Math.max(maxAccretivityResidual,acc);maxDuhamelResidual=Math.max(maxDuhamelResidual,rerr);
  test(balance<1e-5,"loss balance");test(acc<.002,"causal Gram identity");test(P<=P0+.001,"damped L2 contraction");test(rerr<.0002,"idle Duhamel");test(Math.sqrt(diff)<=gamma*A/2+.0002,"uniform idle bound");test(Math.sqrt(sourceNorm)<=Math.sqrt(A*P)+.002,"observation estimate");
  maxNormRatio=Math.max(maxNormRatio,P/Math.max(P0,1e-30));maxIdleBoundRatio=Math.max(maxIdleBoundRatio,Math.sqrt(diff)/(gamma*A/2));maxDampedPortRatio=Math.max(maxDampedPortRatio,Math.sqrt(P)/Math.sqrt(A));
  const pv=port(v),revival=Math.hypot(...pv);minRevivalAfterLoss=Math.min(minRevivalAfterLoss,revival);test(revival>=c0-gamma*A/2-.001,"revival after damping");
  const tau=Math.PI/(2*kappa),hs=tau/100;for(let i=0;i<100;i++)v=step(v,hs,kappa);
  const capture=Math.hypot(v[2*N],v[2*N+1]),bound=revival-(1+gamma/2)*tau;minCapture=Math.min(minCapture,capture);maxPulseBoundViolation=Math.max(maxPulseBoundViolation,bound-capture);
  test(capture>=bound-.00001,"swap bound");test(capture>=1/8-.001,"capture threshold");
 }
 // Check finite-transcript moment coverage: if halt stage s>j, degree 2s+4 covers all moments needed for coefficient j (zero-indexed).
 for(let s=0;s<128;s++)for(let j=0;j<s;j++)test(2*s+4>=2*j+2,"late-event coefficient coverage");
 return {status:"PASS",checks,idleAndPulseCases:18,transcriptCoverageCases:8128,parameters:{gamma,kappa,referenceDelay:2**17,referenceCaptureUpper:cRef,revivalCaptureLower:cLower,referenceFidelityUpper:f0,revivalFidelityLower:f1,gap:f1-f0},maxLossBalance,maxAccretivityResidual,maxNormRatio,maxIdleBoundRatio,maxDampedPortRatio,maxDuhamelResidual,minRevivalAfterLoss,minCapture,maxPulseBoundViolation,scope:"finite spectral-grid RK4/trapezoid diagnostics at moderate storage and idle times, analytical constants and finite index coverage; not a simulation at reference delay 131072, not certified quadrature, not a halting computation or infinite optimum"};
}
console.log(JSON.stringify(verify(),null,2));
