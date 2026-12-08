function verify(){
 let seed=20261208;const rnd=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296};
 const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0), norm=a=>Math.sqrt(dot(a,a)), add=(a,b,s=1)=>a.map((v,i)=>v+s*b[i]),sc=(a,s)=>a.map(v=>v*s),zero=n=>Array(n).fill(0);
 const E=(w,t)=>[[Math.cos(w*t),Math.sin(w*t),0,0],[0,0,Math.cos(w*t),Math.sin(w*t)]];
 const apply=(e,d)=>add(sc(e[0],d[0]),e[1],d[1]);
 const integ=(w,a,b,d)=>{let c=(Math.sin(w*b)-Math.sin(w*a))/w,s=(Math.cos(w*a)-Math.cos(w*b))/w;return [c*d[0],s*d[0],c*d[1],s*d[1]]};
 const Q=(S,e)=>{let x=e.map(v=>dot(v,S)),q=1-dot(S,S)+dot(x,x);return [q-x[0]**2,-x[0]*x[1],q-x[1]**2]};
 const minEig=(q)=>.5*(q[0]+q[2]-Math.hypot(q[0]-q[2],2*q[1]));
 const plusI=(q,a)=>[q[0]+a,q[1],q[2]+a];
 const cost=(q,d)=>(q[2]*d[0]**2-2*q[1]*d[0]*d[1]+q[0]*d[1]**2)/(q[0]*q[2]-q[1]**2);
 let checks=0,maxEndpointRatio=0,maxQRatio=0,maxCostRatio=0,maxReconstructionRatio=0,bench=[];
 const test=(ok)=>{if(!ok)throw Error("diagnostic failure");checks++};
 for(let k=0;k<160;k++){
  let T=.3+1.7*rnd(),w=.1+2*rnd(),n=8+Math.floor(24*rnd()),h=T/n,m=4,step=h/m;
  let d=Array.from({length:n*m},()=>[2*rnd()-1,2*rnd()-1]),energy=d.reduce((s,v)=>s+step*dot(v,v),0);
  let scale=.65/Math.sqrt(T*energy);d=d.map(v=>sc(v,scale));const B=energy*scale**2;
  const avg=Array.from({length:n},(_,i)=>sc(d.slice(i*m,(i+1)*m).reduce((s,v)=>add(s,v),[0,0]),1/m));
  let exact=Array(n*m+1),frozen=Array(n+1);exact[n*m]=zero(4);frozen[n]=zero(4);
  for(let j=n*m-1;j>=0;j--)exact[j]=add(exact[j+1],integ(w,j*step,(j+1)*step,d[j]),-1);
  for(let i=n-1;i>=0;i--)frozen[i]=add(frozen[i+1],apply(E(w,i*h),avg[i]),-h);
  const e=w*h*Math.sqrt(T*B),D=e+Math.sqrt(B*h),delta=(2+e)*(2*D+3*w*h),M=Math.sqrt(1+delta),delta2=(2*M+D)*(2*D+3*w*h*M),alpha=1/Math.sqrt(1+delta+delta2);
  const err=norm(add(exact[0],frozen[0],-1));test(err<=e+1e-12);maxEndpointRatio=Math.max(maxEndpointRatio,err/e);
  let Sbar=Array(n+1);Sbar[n]=zero(4);for(let i=n-1;i>=0;i--)Sbar[i]=add(Sbar[i+1],integ(w,i*h,(i+1)*h,avg[i]),-1);
  for(let i=0;i<n;i++){
   let qh=Q(frozen[i],E(w,i*h)),qo=[0,0,0],b=0;
   for(let j=i*m;j<(i+1)*m;j++){
    let u=(j+.5)*step,S=add(exact[j+1],integ(w,u,(j+1)*step,d[j]),-1),q=Q(S,E(w,u));
    qo=add(qo,q,1/m);b+=cost(q,d[j])/m;
    let diff=add(qh,q,-1),min=minEig(diff);test(min>=-delta-1e-12);maxQRatio=Math.max(maxQRatio,Math.max(0,-min/delta));
   }
   let outer=plusI(qh,delta),co=cost(outer,avg[i]);test(co<=b+1e-12);maxCostRatio=Math.max(maxCostRatio,co/(b||1));
   for(let j=0;j<=4;j++){
    let u=i*h+j*h/4,S=add(Sbar[i+1],integ(w,u,(i+1)*h,avg[i]),-1),qa=Q(sc(S,alpha),E(w,u)),diff=add(qa,sc(outer,alpha**2),-1);
    test(minEig(diff)>=-1e-12);let ca=cost(qa,sc(avg[i],alpha));test(ca<=co+1e-12);maxReconstructionRatio=Math.max(maxReconstructionRatio,ca/(co||1));
   }
  }
 }
 // Stationary benchmark, no peak; exact c*=sin(sqrt(BT)).
 // Evaluate feasible outer primal and rigorous supporting-plane dual formula in exact arithmetic (floating-point diagnostics only).
 for(let n of [16,64,256,1024]){
  let T=1,B=.49,h=1/n,delta=4*Math.sqrt(B*h),M=Math.sqrt(1+delta),D=Math.sqrt(B*h),delta2=(2*M+D)*2*D,alpha=1/Math.sqrt(1+delta+delta2),theta=Math.sqrt(B),lambda=M*Math.cos(theta)/(2*theta);
  let d=Array.from({length:n},(_,i)=>M*(Math.sin(theta*(1-i*h))-Math.sin(theta*(1-(i+1)*h)))/h);
  const evalJ=d=>{let S=Array(n+1).fill(0);for(let i=n-1;i>=0;i--)S[i]=S[i+1]+h*d[i];let v=d.map((a,i)=>a/(1+delta-S[i]**2));let J=h*dot(v,d),grad=[],acc=0;for(let i=0;i<n;i++){acc+=h*v[i]**2*S[i];grad.push(2*v[i]+2*acc)}return {J,grad,c:S[0]}};
  // supporting plane at unscaled smooth candidate; not required to satisfy the budget
  let a=evalJ(d),res=a.grad.map(v=>1-lambda*v);
  let U=a.c+lambda*(B-a.J)-h*dot(res,d)+Math.sqrt(B*h*dot(res,res));
  let energy=h*dot(d,d),s=Math.min(1,Math.sqrt(B/a.J),Math.sqrt(B/energy)),p=evalJ(sc(d,s));
  test(p.J<=B+1e-12);test(h*s*s*dot(d,d)<=B+1e-12);test(U>=p.c-1e-12);
  let lower=alpha*p.c,upper=Math.min(1,U),exact=Math.sin(theta);
  test(lower<=exact+1e-12&&exact<=upper+1e-12);
  bench.push({n,lower,upper,exact,gap:upper-lower,outerPrimal:p.c,outerDualUpper:U});
 }
 return {status:"PASS",seed:20261208,randomCases:160,checks,maxEndpointErrorToBound:maxEndpointRatio,maxNegativeQErrorToBound:maxQRatio,maxOuterCostToAveragedCost:maxCostRatio,maxReconstructedCostToOuterCost:maxReconstructionRatio,stationaryBenchmarks:bench,scope:"finite rotating-port exact piecewise integrals and sampled matrix inequalities; stationary supporting-plane certificate arithmetic; not general SDP solver or infinite witness simulation"};
}
console.log(JSON.stringify(verify(),null,2));
