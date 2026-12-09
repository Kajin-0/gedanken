// Deterministic Gaussian crossover and local reverse-mixture diagnostics.
console.log(JSON.stringify((function verify(){
 let cov=0,err=0,comp=0,slack=Infinity,seed=20261208;const rng=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
 for(const nu of [0,1e-12,1e-9,1e-6,.001,.01,.1,1,5,10]){
  const V=nu+.5,g=2*V,sig=nu*(nu+1);
  err=Math.max(err,Math.abs(V*g-(.5+2*sig)),Math.abs(V/g-.5));cov+=2;
  if(nu>0)for(const r of [1e2,1e4,1e8,1e12])for(const lambda of [.1,1,10]){
   const x=lambda*sig/(g*r);if(x>1)continue;
   const eps=x/100,p1=-Math.expm1(-x),p2=-Math.expm1(-4*x);
   const gap=(p1-eps-Math.sqrt(Math.E*eps*(p2+eps)))/x;if(!(gap>0))throw Error("noise witness");
   slack=Math.min(slack,gap);comp++;
  }
 }
 let gaussian=0,maxlog=0;
 for(let i=0;i<1000;i++){let y=8*(rng()-.5),t=2*(rng()-.5);const log=(x)=>-((y-x)**2)/2;const e=Math.abs(log(t)-(log(0)+log(2*t))/2-t*t/2);maxlog=Math.max(maxlog,e);if(e>1e-12)throw Error("Gaussian midpoint");gaussian++;}
 let reverse=0,maxreverse=0,minp=1;
 for(let i=0;i<600;i++){const a=Array.from({length:3},()=>.12*(rng()-.5));const p=a.flatMap(x=>[1/6+x,1/6-x]);const reconstructed=a.map((_,j)=>(p[2*j]-p[2*j+1])/2);const e=Math.max(...a.map((x,j)=>Math.abs(x-reconstructed[j])),Math.abs(p.reduce((s,x)=>s+x,0)-1));maxreverse=Math.max(maxreverse,e);minp=Math.min(minp,...p);if(e>1e-12||Math.min(...p)<=0)throw Error("reverse mixture");reverse++;}
 return {covariance_identities:cov,max_covariance_residual:err,thermal_witness_cases:comp,min_normalized_witness_slack:slack,gaussian_midpoint_cases:gaussian,max_log_identity_error:maxlog,qubit_reverse_mixture_cases:reverse,max_reverse_identity_error:maxreverse,min_mixture_weight:minp,status:"PASS"};
})(),null,2));
