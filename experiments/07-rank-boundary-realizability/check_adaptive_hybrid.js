// Deterministic adaptive cost-cover and shifted midpoint diagnostics.
console.log(JSON.stringify((function verify(){
 const k=3/8,vs=[[1,0],[-.5,Math.sqrt(3)/2],[-.5,-Math.sqrt(3)/2]];
 const norm2=a=>a.reduce((s,x)=>s+x*x,0),g=(j,a)=>(vs[j][0]*a[0]+vs[j][1]*a[1])**2;
 let minmax=0,frameErr=0,angles=0,seed=20261208,selectionCases=0,maxNegRatio=0,maxDeltaRatio=0;
 for(let i=0;i<3600;i++){const t=2*Math.PI*i/3600,a=[Math.cos(t),Math.sin(t)],gs=vs.map((_,j)=>g(j,a));minmax=Math.max(minmax,Math.min(...gs));frameErr=Math.max(frameErr,Math.abs(gs.reduce((s,x)=>s+x,0)-1.5));if(Math.min(...gs)>.25+1e-12)throw Error("angular cover");angles++;}
 const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return 2*seed/4294967296-1};
 for(let i=0;i<4000;i++){
  const a=[rand(),rand()],scale=10**(-5+5*(rand()+1)/2),e=[scale*rand(),scale*rand()],f=[scale*rand(),scale*rand()],y=a.map((x,j)=>x+e[j]),z=a.map((x,j)=>x+f[j]),j=vs.map((_,i)=>i).sort((i,j)=>g(i,y)-g(j,y))[0],R=x=>k*norm2(x)-g(j,x),neg=Math.max(0,-R(z)),ed=norm2(e)+norm2(f),diff=Math.max(0,R(z))-R(a),bound=norm2(a)*norm2(f)+norm2(f)**2+norm2(e)**2;
  if(ed>0)maxNegRatio=Math.max(maxNegRatio,neg/ed);
  if(bound>0)maxDeltaRatio=Math.max(maxDeltaRatio,diff*diff/bound);
  if(neg>2e4*ed||diff*diff>1e9*bound)throw Error("selection bound");selectionCases++;
 }
 let midCases=0,minRelativeGap=Infinity;
 for(let kap of [.01,.1,.25,.5,.75,.9,.99]){
  const gap=kap+Math.sqrt(2)-1-Math.sqrt(kap*(kap+1)),t2=gap/10;
  const C=Math.exp(t2*(1.5-Math.sqrt(2)));
  if(!(kap+Math.sqrt(2)-1>C*Math.sqrt(kap*(kap+1))))throw Error("midpoint gap");
  for(let r of [100,1e4,1e6,1e8]){
   const a=[kap,kap+Math.sqrt(2)-1,kap+1].map(q=>-Math.expm1(-t2*q/r)),rel=(a[1]-C*Math.sqrt(a[0]*a[2]))/(t2/r);
   if(!(rel>0))throw Error("finite midpoint gap");minRelativeGap=Math.min(minRelativeGap,rel);midCases++;
  }
 }
 let positivityCases=0,maxRelCorrection=0,belowThreshold=0;
 for(let s of [1e8,1e10,1e12,1e14])for(let z of [.1*s**(-.25),s**(-.25),.01,.1,1,3])for(let j=0;j<=Math.floor(Math.log(s));j++){
  const rel=.5/s*Math.abs(1-2*j/z+j*(j-1)/(z*z));
  if(s<1e12){if(rel>=1)belowThreshold++;continue;}
  if(rel>=1)throw Error("relative correction at large s");maxRelCorrection=Math.max(maxRelCorrection,rel);positivityCases++;
 }
 return {angle_cases:angles,max_min_cost:minmax,max_tight_frame_error:frameErr,selection_cases:selectionCases,max_negative_residual_over_squared_errors:maxNegRatio,max_squared_residual_error_over_bound:maxDeltaRatio,subtractive_midpoint_cases:midCases,min_normalized_midpoint_gap:minRelativeGap,bright_relative_repair_cases:positivityCases,max_sampled_relative_repair:maxRelCorrection,below_threshold_negative_repair_cases:belowThreshold,status:"PASS"};
})(),null,2));
