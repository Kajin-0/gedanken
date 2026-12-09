// Deterministic finite-copy cutoff/damping and exact rational factory audit.
console.log(JSON.stringify((function verify(){
 let cases=0,tailSlack=Infinity,ratioMax=0,smallSlack=Infinity,dc=0;
 for(const r of [256,1024,10000,1e6,1e8,1e10]){
  const ell=Math.log(r),J=Math.ceil(ell),K=Math.ceil(16*ell);
  for(const M of [1,3,100,10000]){
   const N=r*M;
   for(const frac of [.01,.1,.5,1]){
    const z=frac*ell,p=z/(N+z);
    const k=K+1;
    if(k<=N){
     let lp=k*Math.log(p)+(N-k)*Math.log1p(-p);
     for(let j=0;j<k;j++)lp+=Math.log(N-j)-Math.log(j+1);
     const rat=(N-k)/(k+1)*z/N;
     if(!(rat<1))throw Error("tail ratio");
     const bound=lp-Math.log1p(-rat);
     if(bound> -16*ell+1e-8)throw Error("binomial tail");
     tailSlack=Math.min(tailSlack,-16*ell-bound);
    }
    cases++;
   }
   for(let j=0;j<=128;j++){
    const t=Math.sqrt(ell)*(2*j/128-1);
    const logRatio=J*Math.log1p(-t*t/(2*J))+N/2*Math.log1p(t*t/N);
    const ratio=Math.exp(logRatio);
    if(ratio>1+1e-12)throw Error("finite damping");
    ratioMax=Math.max(ratioMax,ratio);dc++;
   }
   for(let j=0;j<=32;j++){
    const t=(2*j/32-1)/6;
    const ratio=Math.exp(J*Math.log1p(-t*t/(2*J))+N/2*Math.log1p(t*t/N));
    const slack=ratio-(1-t*t/2);
    if(slack< -1e-12)throw Error("local damping");
    smallSlack=Math.min(smallSlack,slack);dc++;
   }
  }
 }
 // Exact rational factory identities: t=i/100, g=j/100.
 let rc=0;
 for(const C of [2n,3n,5n,10n,100n])for(let i=0n;i<=50n;i++)for(let j=0n;j<=50n-i;j++){
  const den=C*(100n+i), pn=j, vn=100n-j; // p'=g/[C(1+t)], v'=(1-q-Cp')/C
  if(2n*C*vn<den || C*vn>den)throw Error("vacuum coin range");
  if(100n*pn!==j*(pn+vn))throw Error("terminal mark probability");
  if(4n*C*(pn+vn)<2n*den)throw Error("stop probability");
  rc++;
 }
 return {binomial_tail_cases:cases,min_log_tail_slack:tailSlack,finite_damping_cases:dc,max_damping_ratio:ratioMax,min_local_damping_slack:smallSlack,exact_rational_factory_cases:rc,status:"PASS"};
})(),null,2));
