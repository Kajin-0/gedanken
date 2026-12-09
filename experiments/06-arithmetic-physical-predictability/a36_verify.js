function verify(){
 let seed=20261208;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const abs=x=>Math.hypot(...x),add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
 let cases=0,checks=0,maxOneSidedRatio=0,maxTailRatio=0,maxLogIntegralRatio=0,minShellGrowth=Infinity;
 const test=x=>{if(!x)throw Error("diagnostic failure");checks++};
 for(let j=0;j<160;j++){
  const N=8+Math.floor(56*rand()),M=8+Math.floor(56*rand()),a=Array.from({length:N},()=>[2*rand()-1,2*rand()-1]),c=Array.from({length:M+1},(_,n)=>[(2*rand()-1)/(1+n)**3,(2*rand()-1)/(1+n)**3]),an=Math.sqrt(a.reduce((s,x)=>s+abs(x)**2,0));let left=0,right=0;
  for(let n=0;n<=M;n++){
   let v=[0,0],ss=0;for(let k=0;k<N&&n+k<=M;k++){v=add(v,mul(a[k],c[n+k]));ss+=abs(c[n+k])**2}
   const l=abs(v),r=an*Math.sqrt(ss);test(l<=r+1e-14);left+=l;right+=r;
  }
  maxOneSidedRatio=Math.max(maxOneSidedRatio,left/right);test(left<=right+1e-13);
  const g=[2*rand()-1,2*rand()-1],gn=abs(g),delta=.001+.03*rand(),K=10+Math.floor(50*rand());
  // Algebraic diagnostic of the block-stitching and geometric residual bounds.
  let blocks=Array.from({length:K},()=>add(g.map(x=>x/K),[(2*rand()-1)*delta*gn/(K*Math.sqrt(2)),(2*rand()-1)*delta*gn/(K*Math.sqrt(2))]));
  let sum=blocks.reduce(add,[0,0]),r=add(g,sum.map(x=>-x)),rn=abs(r);test(rn<=delta*gn+1e-12);
  let tail=r;for(let k=K-1;k>=0;k--){tail=add(tail,blocks[k]);let bound=(1+2*delta)*gn;test(abs(tail)<=bound+1e-12);maxTailRatio=Math.max(maxTailRatio,abs(tail)/bound)}
  let lg=0;for(let k=1;k<=24;k++){let q=2*rand()-1;lg+=2**(-k)*2*(Math.sqrt(1+q)+Math.sqrt(1-q))}
  test(lg<=4+1e-12);maxLogIntegralRatio=Math.max(maxLogIntegralRatio,lg/4);
  const depth=2**(-1-Math.floor(rand()*8));const s=depth**2/1024;
  // Lower bound for integral exp(depth/sqrt(x)) on [s/2,s].
  const logLower=x=>Math.log(x/2)+depth/Math.sqrt(x);
  let growth=logLower(s/4)-logLower(s);test(growth>0);minShellGrowth=Math.min(minShellGrowth,growth);
  cases++;
 }
 return {status:"PASS",seed:20261208,cases,checks,maxOneSidedRatio,maxTailRatio,maxLogIntegralRatio,minLogReciprocalShellGrowth:minShellGrowth,scope:"finite complex convolution and elementary residual/integral inequalities; no infinite spectral reconstruction or independent proof"};
}
console.log(JSON.stringify(verify(),null,2));
