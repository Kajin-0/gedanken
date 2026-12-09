// Adaptive nearest-shift coherence entropy diagnostics.
console.log(JSON.stringify((function verify(){
 let seed=20261208;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
 const sum=x=>x.reduce((a,b)=>a+b,0),H=x=>{let m=sum(x);return m===0?0:sum(x.map(z=>z>0?z*Math.log(m/z):0));};
 let steps=0,zeroCases=0,paths=0,stationarySteps=0,maxViolation=0,minSmoothingRatio=Infinity,maxResetRatio=0,maxBudgetRatio=0,maxMassResidual=0;
 function step(x,p){
  const K=x.length,D=K+1,m=sum(x),u=p.map(Math.sqrt),v=p.map(q=>Math.sqrt(1-q)),y=Array.from({length:D},(_,j)=>((x[j]||0)+(x[j-1]||0))/2);
  const h=y.map((_,j)=>((u[j]-u[j+1])**2+(v[j]-v[j+1])**2)/2);
  const z=Array.from({length:K},(_,j)=>u[j]*u[j+1]*y[j]+v[j+1]*v[j+2]*y[j+1]);
  const ell=sum(y.map((w,j)=>w*h[j])),root=Math.sqrt(m*ell),entropyLoss=ell>0?ell*Math.log(D*m/ell):0;
  const smoothing=H(y)-H(x),reset=H(y)-H(z),bound=2*root+entropyLoss+ell;
  maxMassResidual=Math.max(maxMassResidual,Math.abs(m-sum(z)-ell));
  const violation=m/D**2-(H(z)-H(x))-(2+2/Math.E)*root-(1+Math.log(D))*ell;
  maxViolation=Math.max(maxViolation,violation);
  if(m>1e-100){minSmoothingRatio=Math.min(minSmoothingRatio,smoothing*D**2/m);if(bound>0)maxResetRatio=Math.max(maxResetRatio,reset/bound);if(smoothing+1e-12<m/D**2||reset>bound+1e-12||violation>1e-12)throw Error("entropy inequality");}
  steps++;return z;
 }
 for(const K of [1,2,3,4,8,16,32,64,128]){
  for(let i=0;i<250;i++){
   let x=Array.from({length:K},()=>rand()**(i%5+1));if(i%4===0)x=x.map(z=>z<.5?0:z);if(sum(x)===0)x[0]=1;
   const mass=rand();x=x.map(z=>z*mass/sum(x));
   let p=[1,...Array.from({length:K},()=>{let a=rand();return i%3===0?(a<.33?0:a>.66?1:a):a;}),0];if(p.slice(1,-1).some(z=>z===0||z===1))zeroCases++;
   step(x,p);
  }
  for(let i=0;i<16;i++){
   let x=Array.from({length:K},()=>1/K),S=0;
   for(let t=0;t<300;t++){
    const mode=i%4;let p=[1,...Array.from({length:K},(_,j)=>{if(mode===0)return rand();if(mode===1)return (t+j)%3===0?1:0;if(mode===2)return 1/(1+Math.exp((j-K/2)*Math.sin(t/11)));let a=x[j]||0,b=x[j-1]||0;return a+b>0?a/(a+b):.5;}),0];
    S+=sum(x);x=step(x,p);
   }
   maxBudgetRatio=Math.max(maxBudgetRatio,S/(16*(K+1)**4));paths++;
  }
  if(K<=32){const L=K+2,f=j=>(j+1)**2*(L-j-1)**2,pi=Array.from({length:K+1},(_,j)=>f(j)**2),p=[1,...Array.from({length:K},(_,j)=>pi[j+1]/(pi[j]+pi[j+1])),0];let x=Array.from({length:K},(_,j)=>Math.sqrt(pi[j]*pi[j+1])/sum(pi));for(let t=0;t<1000;t++){x=step(x,p);stationarySteps++;}}
 }
 return {single_step_cases:2250,adaptive_paths:paths,adaptive_steps:paths*300,stationary_steps:stationarySteps,total_entropy_checks:steps,profiles_with_exact_interior_zero_or_one:zeroCases,max_positive_common_inequality_violation:maxViolation,min_smoothing_over_mass_gap:minSmoothingRatio,max_reset_loss_over_bound:maxResetRatio,max_sampled_cumulative_budget_fraction:maxBudgetRatio,max_mass_balance_residual:maxMassResidual,status:"PASS"};
})(),null,2));
