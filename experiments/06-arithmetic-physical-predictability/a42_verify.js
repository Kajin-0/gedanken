function verify(){
 let seed=20261208,checks=0,maxDualRatio=0,maxIdentityError=0,maxRepeatRatio=0,maxCrossRatio=0;
 const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),sc=(a,s)=>a.map(v=>v*s),dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),norm=a=>Math.hypot(...a);
 const test=x=>{if(!x)throw Error("diagnostic failed");checks++};
 for(let k=0;k<500;k++){
   let n=8+Math.floor(48*rnd()),p=1.1+5*rnd(),q=p/(p-1),E=Array.from({length:n},()=>{let t=6.28*rnd();return [Math.cos(t),Math.sin(t)]}),a=E.map(()=>2*rnd()-1),S=Array(n+1);S[n]=[0,0];
   for(let i=n-1;i>=0;i--)S[i]=add(S[i+1],sc(E[i],a[i]));
   let M=Math.max(...S.map(norm),1);a=a.map(x=>x/M);S=S.map(x=>sc(x,1/M));
   let h=Array.from({length:n+1},()=>[2*rnd()-1,2*rnd()-1]),b=E.map((v,i)=>dot(v,h[i])),v=h.slice(1).map((x,i)=>sub(x,h[i])),eta=a.reduce((s,x)=>s+Math.abs(x)**p,0)**(1/p);
   let residual=b.reduce((s,x)=>s+Math.abs(x)**q,0)**(1/q),variation=v.reduce((s,x)=>s+norm(x),0);
   let lhs=dot(h[n],S[0]),rhs=a.reduce((s,x,i)=>s+x*b[i],0)+v.reduce((s,x,i)=>s+dot(x,sub(S[0],S[i+1])),0);
   maxIdentityError=Math.max(maxIdentityError,Math.abs(lhs-rhs));test(Math.abs(lhs-rhs)<1e-11);
   let ratio=Math.abs(lhs)/(eta*residual+2*variation);maxDualRatio=Math.max(maxDualRatio,ratio);test(ratio<=1+1e-12);
   let K=2+Math.floor(40*rnd()),sum=K*a.reduce((s,x)=>s+Math.abs(x/K)**p,0),expected=eta**p*K**(1-p);
   test(Math.abs(sum-expected)<=1e-10*Math.max(1,expected));maxRepeatRatio=Math.max(maxRepeatRatio,Math.abs(sum-expected)/Math.max(1,expected));
 }
 // Kernel crossing-count estimate on a discrete quadrature, with a rapidly decaying surrogate kernel.
 for(let k=-12;k<=12;k++)for(let u=-120;u<=120;u++){
   let x=u/8, crossing=0;
   for(let j=-128;j<=128;j++){let r=x-j;if((j>=k)!=(x>=k))crossing+=Math.exp(-Math.abs(r))}
   let dist=Math.abs(x-k),bound=Math.exp(-Math.max(0,dist))/(1-Math.exp(-1));
   test(crossing<=bound+1e-12);maxCrossRatio=Math.max(maxCrossRatio,crossing/bound);
 }
 return {status:"PASS",checks,dualCases:500,maxDualRatio,maxIdentityError,maxRepeatRelativeError:maxRepeatRatio,maxKernelCrossingRatio:maxCrossRatio,scope:"finite real summation-by-parts, repetition cost, and surrogate exponential kernel crossing diagnostics; not a proof or spectral witness simulation"}
}
console.log(JSON.stringify(verify(),null,2));
