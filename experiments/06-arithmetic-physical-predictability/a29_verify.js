function verify(){
 let seed=20261208;
 function rnd(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
 let checks=0,maxForm=0,maxNorm=0,maxDiffRatio=0,minBondRatio=1;
 const norm=x=>Math.sqrt(x.reduce((s,y)=>s+y*y,0));
 const apply=(a,b,x)=>x.map((v,j)=>b[j]*v+(j? a[j-1]*x[j-1]:0)+(j<a.length?a[j]*x[j+1]:0));
 const dot=(x,y)=>x.reduce((s,v,j)=>s+v*y[j],0);
 function check(ok){if(!ok)throw Error("verification failed");checks++}
 for(let k=0;k<400;k++){
  const N=3+Math.floor(rnd()*30),L=2*N+15,R=.25,a0=R/2;
  const a=Array.from({length:L-1},()=>.025+.095*rnd()),b=Array.from({length:L},()=>.02*(2*rnd()-1));
  const row=Math.max(...b.map((v,j)=>Math.abs(v)+(j?a[j-1]:0)+(j<L-1?a[j]:0)));
  const scale=Math.min(1,R/row);for(let j=0;j<L-1;j++)a[j]*=scale;for(let j=0;j<L;j++)b[j]*=scale;
  const c=Array.from({length:L},(_,j)=>Math.cos(Math.PI/2*Math.max(0,Math.min(1,(j+1-N)/N))));
  const s=Array.from({length:L},(_,j)=>Math.sin(Math.PI/2*Math.max(0,Math.min(1,(j+1-N)/N))));
  const aa=a.map((v,j)=>v*c[j]*c[j+1]+a0*s[j]*s[j+1]),bb=b.map((v,j)=>v*c[j]*c[j]);
  const ad=Math.max(...a.slice(N-1).map(v=>Math.abs(v-a0))),bd=Math.max(...b.slice(N-1).map(Math.abs));
  const bound=bd+2*ad+2*Math.max(...a)*(1-Math.cos(Math.PI/(2*N)));
  const lo=Math.min(a0,...a)*Math.cos(Math.PI/(2*N));
  check(aa.every(v=>v>=lo-1e-14));minBondRatio=Math.min(minBondRatio,Math.min(...aa)/lo);
  check(a.slice(0,N-1).every((v,j)=>aa[j]===v)&&b.slice(0,N).every((v,j)=>bb[j]===v));
  check(aa.slice(2*N-1).every(v=>Math.abs(v-a0)<1e-14)&&bb.slice(2*N-1).every(v=>Math.abs(v)<1e-14));
  const diffRow=Math.max(...b.map((v,j)=>Math.abs(bb[j]-v)+(j?Math.abs(aa[j-1]-a[j-1]):0)+(j<L-1?Math.abs(aa[j]-a[j]):0)));
  check(diffRow<=bound+1e-14);maxDiffRatio=Math.max(maxDiffRatio,diffRow/bound);
  for(let t=0;t<5;t++){
   let x=Array.from({length:L},()=>2*rnd()-1);const xn=norm(x);x=x.map(v=>v/xn);
   const y=apply(aa,bb,x),cx=x.map((v,j)=>v*c[j]),sx=x.map((v,j)=>v*s[j]);
   const form=dot(cx,apply(a,b,cx))+dot(sx,apply(Array(L-1).fill(a0),Array(L).fill(0),sx));
   const e=Math.abs(dot(x,y)-form);maxForm=Math.max(maxForm,e);check(e<1e-13);
   maxNorm=Math.max(maxNorm,norm(y));check(norm(y)<=R+1e-13);
  }
 }
 return {status:"PASS",seed:20261208,chains:400,checks,maxQuadraticFormError:maxForm,maxSampledOutputNorm:maxNorm,operatorNormCeiling:.25,maxDifferenceRowBoundRatio:maxDiffRatio,minBondBoundRatio:minBondRatio,scope:"finite synthetic tridiagonal splice checks; not a simulation or construction of the Olevskii weight"};
}
console.log(JSON.stringify(verify(),null,2));
