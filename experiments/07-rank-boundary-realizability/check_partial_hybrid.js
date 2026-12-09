// Exact chain algebra and finite/geometric midpoint diagnostics.
console.log(JSON.stringify((function verify(){
 let exact=0,positivity=0,secants=0,midpoints=0,maxGeometricRatio=0,maxOddsRatio=0,seed=20261208;
 const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%21-10};
 for(let p=2;p<=12;p++){
  for(let i=0;i<100;i++){
   const a=BigInt(rand()),b=BigInt(rand()),c=Array.from({length:p},()=>BigInt(rand()));
   const S=a*a+b*b+c.reduce((s,x)=>s+x*x,0n);
   const f=c.map((x,j)=>a*x-(j+1<p?b*c[j+1]:0n));
   for(const y of f){if(2n*y>S||2n*y< -S)throw Error("PSD");positivity++;}
   if(a!==0n){
    let sum=0n;for(let j=0;j<p;j++)sum+=a**BigInt(p-1-j)*b**BigInt(j)*f[j];
    if(sum!==a**BigInt(p)*c[0])throw Error("chain inverse");exact++;
   }
  }
  // Exact rational chain secants scaled to integer vector (t=1/q).
  for(const q0 of [2,3,5,10,100]){
   const q=BigInt(q0),a=q**BigInt(p-2),b=q**BigInt(p-1),c=Array.from({length:p},(_,i)=>q**BigInt(p-1-i));
   const f=c.map((x,j)=>a*x-(j+1<p?b*c[j+1]:0n));
   if(f.slice(0,-1).some(x=>x!==0n)||f[p-1]!==a)throw Error("secant cancellation");
   if((a+c[0])**2n-(a-c[0])**2n!==4n*a*c[0])throw Error("target contrast");secants++;
  }
 }
 for(const r of [100,10000,1e6,1e10])for(const lambda of [.1,.5,1])for(const t of [.05,.1,.2]){
  const mu0=r*lambda,mu1=mu0+t*Math.sqrt(r),mu2=mu1*mu1/mu0;
  const C=Math.exp(t*t/(2*lambda));if(C>2)throw Error("Poisson prefactor");
  maxGeometricRatio=Math.max(maxGeometricRatio,(mu2-mu0)/(mu1-mu0));
  for(const M of [4,20,100,10000]){
   const q0=lambda/M,delta=t/(M*Math.sqrt(r)),q1=q0+delta;
   const o0=q0/(1-q0),o1=q1/(1-q1),o2=o1*o1/o0,q2=o2/(1+o2);
   const ratio=(q2-q0)/delta;if(ratio>3||ratio<1.9)throw Error("odds midpoint");
   // stable exact log-partition midpoint via geometric odds identity
   const k=(Math.sqrt(o2)-Math.sqrt(o0))**2/(2*(1+o1));
   // use identity ((1+o0)(1+o2))/(1+o1)^2 = 1+(sqrt(o2)-sqrt(o0))²/(1+o1)^2
   const logC=r*M/2*Math.log1p((Math.sqrt(o2)-Math.sqrt(o0))**2/(1+o1)**2);
   if(logC>1)throw Error("binomial prefactor");maxOddsRatio=Math.max(maxOddsRatio,ratio);midpoints++;
  }
 }
 return {exact_chain_inverse_cases:exact,exact_psd_feature_cases:positivity,exact_high_contact_secants:secants,binomial_midpoint_cases:midpoints,max_poisson_endpoint_ratio:maxGeometricRatio,max_binomial_endpoint_ratio:maxOddsRatio,status:"PASS"};
})(),null,2));
