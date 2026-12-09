function verify(){
 let seed=20261208;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],abs=a=>Math.hypot(...a),z=(x,n)=>[Math.cos(2*Math.PI*x*n),Math.sin(2*Math.PI*x*n)],rc=()=>[2*rand()-1,2*rand()-1];
 let checks=0,maxFilterRatio=0,maxTrotterRatio=0,maxVariationRatio=0,maxEdgeRatio=0;
 const test=x=>{if(!x)throw Error("diagnostic failure");checks++};
 for(let k=0;k<180;k++){
  let l=1+Math.floor(5*rand()),n=10+Math.floor(20*rand()),m=1+Math.floor(10*rand()),K=1+Math.floor(5*rand()),a=Array.from({length:n},()=>Array.from({length:l},rc)),c=Array.from({length:l},()=>Array.from({length:2*K+1},rc)),b=new Map(),M=c.reduce((s,r)=>s+r.reduce((v,w,j)=>v+Math.abs(j-K)*abs(w),0),0),A=Math.max(...a.map(r=>Math.hypot(...r.map(abs))));
  for(let i=0;i<n;i++)for(let j=0;j<l;j++)for(let v=-K;v<=K;v++){let q=m+i+v;b.set(q,add(b.get(q)||[0,0],mul(a[i][j],c[j][v+K])))}
  for(let t=m;t<=m+n;t++){
   let x=(rand()-.5)*.5,chi=c.map(r=>r.reduce((s,w,j)=>add(s,mul(w,z(x,j-K))),[0,0])),orig=[0,0],filtered=[0,0];
   for(let i=0;i<n;i++)if(m+i>=t)for(let j=0;j<l;j++)orig=add(orig,mul(mul(a[i][j],chi[j]),z(x,m+i)));
   for(let [i,w] of b)if(i>=t)filtered=add(filtered,mul(w,z(x,i)));
   let ratio=abs(sub(orig,filtered))/(A*M);maxFilterRatio=Math.max(maxFilterRatio,ratio);test(ratio<=1+1e-12);
  }
 }
 const mm=(A,B)=>A.map((r,i)=>B[0].map((_,j)=>r.reduce((v,x,k)=>add(v,mul(x,B[k][j])),[0,0]))),eye=()=>[[[1,0],[0,0]],[[0,0],[1,0]]],pauli=(x,z,t)=>{let r=Math.hypot(x,z),c=Math.cos(r*t),s=r?Math.sin(r*t)/r:t;return [[[c,-z*s],[0,-x*s]],[[0,-x*s],[c,z*s]]]};
 for(let k=0;k<180;k++){
  let x=.05+rand(),d=.05+rand(),T=.1+2*rand(),n=10+Math.floor(rand()*100),h=T/n,step=mm(pauli(x,d,h),pauli(0,-d,h)),P=eye();
  for(let j=0;j<n;j++)P=mm(step,P);
  let Q=pauli(x,0,T),f=Math.sqrt(P.flatMap((r,i)=>r.map((v,j)=>abs(sub(v,Q[i][j]))**2)).reduce((a,b)=>a+b,0)),bound=Math.SQRT2*x*d*T*T/n,ratio=f/bound;maxTrotterRatio=Math.max(maxTrotterRatio,ratio);test(ratio<=1+1e-10);
 }
 let seq=[];
 for(let N of [16,64,256,1024,4096,16384,65536]){
   const R=.25,a0=R/2,c=.4,aa=n=>a0*(1-c/Math.sqrt(n)),H=Array.from({length:N},(_,i)=>1/(i+1)).reduce((a,b)=>a+b,0),D2=2*a0*a0*c*c*H;
   let d2=0,lp=0,V=0,logprod=0;for(let j=1;j<=N;j++){d2+=2*(aa(j)-a0)**2;lp+=Math.abs(aa(j)-a0)**2.2;V+=(aa(j+1)-aa(j))**2;logprod+=Math.log(aa(j)/a0)}
   test(Math.abs(D2-d2)<1e-12);test(H>=Math.log(N+1)-1e-12&&H<=1+Math.log(N)+1e-12);test(lp<=(a0*c)**2.2*(1+1/.1)+1e-12);test(V<=(a0*c)**2+1e-12);
   test(logprod<=-c*2*(Math.sqrt(N+1)-1)+1e-12);maxVariationRatio=Math.max(maxVariationRatio,V/(a0*c)**2);
   for(let i=1;i<=Math.min(N,128);i++){let row=aa(i)+(i===1?0:aa(i-1));maxEdgeRatio=Math.max(maxEdgeRatio,row/R);test(row<R)}
   seq.push({N,D2,lp22:lp,V1:V,logProduct:logprod});
 }
 return {status:"PASS",seed:20261208,filterCases:180,trotterCases:180,checks,maxFilterRatio,maxTrotterFrobeniusErrorToBound:maxTrotterRatio,maxVariationRatio,maxSampledRowSumToBandRadius:maxEdgeRatio,explicitExample:seq,scope:"finite multiport Fourier crossing, two-level drift cancellation and coefficient sum diagnostics; not a simulation of infinite-chain recoverability or independent proof"};
}
console.log(JSON.stringify(verify(),null,2));
