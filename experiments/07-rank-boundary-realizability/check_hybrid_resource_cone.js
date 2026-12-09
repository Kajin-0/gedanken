// Deterministic hybrid normalization and likelihood checks.
console.log(JSON.stringify((function verify(){
 let n=0,maxRatio=0,maxD=0,tailCases=0,likelihood=0,mid=0;
 // Finite hybrid scalar normalization and first-order reciprocal-power approximation.
 for(const N of [1000,10000,1000000,1000000000])for(const a of [0,.2,1,3])for(const g of [0,.1,1,2]){
  const H=Math.sqrt(Math.log(N)),J=Math.ceil((1+a+2*g)*H*H),K=Math.ceil(16*(1+a+g)*Math.log(N));
  for(const t of [0,.1,.5,1,H/2,H]){
   const x=g*t*t/N;if(x>.25)continue;
   const fLog=-N/2*Math.log1p(a*t*t/N)+N/2*Math.log1p(-x);
   const dampLog=J*Math.log1p(-(a+2*g)*t*t/(2*J));
   if(dampLog-fLog>1e-7)throw Error("damping");
   maxD=Math.max(maxD,Math.exp(dampLog-fLog));
   for(const k of [0,1,2,Math.min(K,N)]){
    const b=-k/2*Math.log1p(-x);
    const exact=Math.expm1(b),approx=k*x/2;
    const rem=Math.abs(exact-approx);
    const bound=(k+1)**2*x*x;
    if(k*x<.1&&rem>bound+1e-12)throw Error("reciprocal power");
    if(bound>0&&k*x<.1)maxRatio=Math.max(maxRatio,rem/bound);
    n++;
   }
  }
  const mu=(a+g)*H*H;if(mu>0){const ch=K*Math.log(K/mu)-K+mu;if(ch<16*Math.log(N))throw Error("tail");tailCases++;}
 }
 // Fixed-support regular spectator: representative log-likelihoods with bounded curvature.
 // log P(t)-log P(0)=A t + B t², |B|<=2, slopes include rare-label extremes.
 for(const A of [-100,-20,-5,-1,0,1,5,20,100])for(const B of [-2,-1,0,1,2])for(const t of [-.5,-.2,-.01,.01,.2,.5]){
   const f=x=>Math.exp(A*x+B*x*x),scale=f(1)+f(-1);
   const ratio=Math.abs(f(t)-1)/(Math.abs(t)*scale);
   if(ratio>20)throw Error("endpoint likelihood domination");likelihood++;
   if(t>0){if(f(t)>Math.exp(2*t*t)*Math.sqrt(f(0)*f(2*t))*(1+1e-12))throw Error("midpoint");mid++;}
 }
 return {hybrid_scalar_cases:n,max_relative_remainder_ratio:maxRatio,max_damping_ratio:maxD,chernoff_exponent_cases:tailCases,likelihood_domination_cases:likelihood,midpoint_cases:mid,status:"PASS"};
})(),null,2));
