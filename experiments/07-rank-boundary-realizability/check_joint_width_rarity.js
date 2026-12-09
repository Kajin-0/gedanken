// Intermediate-width and rare-token resource diagnostics. Seed 20261209.
console.log(JSON.stringify((function verify(){
 const eta=1/8,beta=1/8,delta=1/32,L=4096;let seed=20261209;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32;};
 const logadd=(a,b)=>Math.max(a,b)+Math.log1p(Math.exp(-Math.abs(a-b)));
 let budgets=0,moments=0,gateChecks=0,phaseChecks=0,sectorChecks=0,maxLogCapMargin=-Infinity,minJointRatio=Infinity,minMomentRatio=Infinity,maxAlignRatio=0,maxBadEnvelopeRatio=0,maxDecodeError=0;
 for(const logS of [5,20,100,1000,10000,100000,1000000])for(const frac of [0,.01,.1,.5,.9,.99,1])for(const W of [0,1,16,4096,1e5,1e7,1e10]){
  let logP=-frac*logS,logSP=logS+logP,E=Math.min(W/L,logSP),target=Math.min(W+1,logadd(1,Math.log(5)+logSP));
  let scale=E>=1?E:1;
  minJointRatio=Math.min(minJointRatio,scale/target);
  if(scale/target<1/(L+10))throw Error("resource comparison");
  if(E>=1){let w=Math.floor(L*E);if(w>W||E>logSP+1e-8||E>logS+1e-8)throw Error("budget");
   // log proxy of T²/(sp P_B/(w+1)), omitting model constants and polynomial B factors.
   let margin=(2*eta+beta)*E+Math.log(w+1)-logSP;maxLogCapMargin=Math.max(maxLogCapMargin,margin);
   if(margin>Math.log(L*E+1)-(1-2*eta-beta)*E+1e-8)throw Error("cap");
   if(4*eta*E-logS>-(1-4*eta)*E+1e-8)throw Error("multiple count");
  }
  budgets++;
 }
 for(const logR of [10,100,1000,100000])for(const f of [0,.01,.5,.9,.999,1,1.1,-1])for(let k of [1,2,4,8]){
   let logM=-f*logR,x=logR+Math.min(0,logM),H=logadd(1,x),logp=Math.min(0,logM-k*Math.log(L*H)),H2=logadd(1,logR+logp);if(logp+k*Math.log(L*H)>logM+1e-8)throw Error("moment budget");minMomentRatio=Math.min(minMomentRatio,H2/H);moments++;
 }
 const norm=v=>Math.hypot(...v);
 for(let i=0;i<3000;i++){
   let d=2+i%5, v=Array.from({length:d},()=>2*rnd()-1),A=Math.exp(2+12*rnd());v=v.map(x=>A*x/norm(v)); // correct normalization on original array
   let gr=Array.from({length:d},()=>2*rnd()-1),gi=Array.from({length:d},()=>2*rnd()-1),g=Math.hypot(...gr,...gi);
   if(i%3===0){let f=A**.05/(1+g);gr=gr.map(x=>x*f);gi=gi.map(x=>x*f);g=Math.hypot(...gr,...gi);}
   if(i%3===1){let f=A**1.2/(1+g);gr=gr.map(x=>x*f);gi=gi.map(x=>x*f);g=Math.hypot(...gr,...gi);}
   let zr=v.map((x,j)=>x+gr[j]),zi=gi,j=zr.map((x,k)=>Math.hypot(x,zi[k])).reduce((m,z,k,a)=>z>a[m]?k:m,0),zj=Math.hypot(zr[j],zi[j]),v0=zr.map((x,k)=>(x*zr[j]+zi[k]*zi[j])/zj),a0=norm(v0),N=a0*a0,z= Math.hypot(...zr,...zi);
   if(a0+1e-8<z/Math.sqrt(d)||a0>z+1e-8)throw Error("alignment gate");
   if(g<=z/(4*Math.sqrt(d))){let sign=Math.sign(v[j])||1,err=norm(v0.map((x,k)=>x-sign*v[k]));maxAlignRatio=Math.max(maxAlignRatio,err/(g||1));if(err> (1+8*Math.sqrt(d))*g+1e-8)throw Error("alignment");}
   if(g>N**delta){let env=(1+g)**40,val=(1+N**.25)*norm(v)**2+N**.75;maxBadEnvelopeRatio=Math.max(maxBadEnvelopeRatio,val/env);if(val> (4*d+4)*env)throw Error("bad gate envelope");}
   gateChecks++;
 }
 for(const E of [16,128,512,2048,8192,32768,131072])for(const extra of [0,1,10,100,1000]){
  const logN=2*eta*E+extra-Math.log(6);if(delta*2*logN>=Math.log(E)){const logJ=Math.max(0,.5*Math.log(E)+delta*logN,2*delta*logN);if(logJ>2*delta*logN+1e-12)throw Error("phase J");if(-.25*logN+2*logJ>-.125*logN+1e-10)throw Error("phase rate");phaseChecks++;}
 }
 for(let W of [0,1,2,4,8,16,32,64])for(let a of [0,.1,1,2,4]){
  let mu=a*a,p=Math.exp(-mu),sum=0,coeffs=[];for(let n=0;n<=W;n++){if(n)p*=mu/n;sum+=p;coeffs.push(Math.sqrt(p)/Math.sqrt(W+1));}
  let dec=coeffs.reduce((s,x)=>s+x*x,0),err=Math.abs(dec-sum/(W+1));maxDecodeError=Math.max(maxDecodeError,err);if(err>1e-13)throw Error("sector normalization");sectorChecks++;
 }
 return {budget_cases:budgets,moment_cases:moments,orbit_gate_cases:gateChecks,far_phase_exponent_cases:phaseChecks,sector_normalization_cases:sectorChecks,minimum_sampled_joint_scale_ratio:minJointRatio,minimum_sampled_moment_log_ratio:minMomentRatio,maximum_sampled_log_cap_proxy:maxLogCapMargin,maximum_alignment_error_over_noise:maxAlignRatio,maximum_bad_gate_polynomial_ratio:maxBadEnvelopeRatio,maximum_sector_normalization_error:maxDecodeError,status:"PASS",notes:"Checks of rate arithmetic, alignment and exact sector normalization only. No full conversion simulation. Cap proxy omits fixed model constants; positive values at small scales expected."};
})(),null,2));
