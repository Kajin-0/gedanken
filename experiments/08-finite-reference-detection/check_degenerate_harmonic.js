// Degenerate operator harmonic recovery diagnostics; deterministic connector JS.
console.log(JSON.stringify((function verify(){
 let seed=20261208;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
 const M=(a,b,c,d)=>[a,b,c,d],I=M(1,0,0,1),O=M(0,0,0,0),add=(a,b)=>a.map((x,i)=>x+b[i]),scale=(a,s)=>a.map(x=>s*x),tr=a=>a[0]+a[3],tp=a=>M(a[0],a[2],a[1],a[3]),mul=(a,b)=>M(a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]),norm=a=>Math.sqrt(a.reduce((s,x)=>s+x*x,0)),sum=a=>a.reduce(add,O),cong=(a,b)=>mul(mul(a,b),tp(a));
 function eig(a){let t=tr(a)/2,d=(a[0]-a[3])/2,b=(a[1]+a[2])/2,r=Math.hypot(d,b),theta=.5*Math.atan2(b,d),c=Math.cos(theta),s=Math.sin(theta);return {l:[Math.max(0,t+r),Math.max(0,t-r)],v:M(c,-s,s,c)};}
 function spec(a,f){let {l,v}=eig(a);return cong(v,M(f(l[0]),0,0,f(l[1])));}
 const root=a=>spec(a,Math.sqrt),invroot=a=>spec(a,x=>1/Math.sqrt(x)),pol=x=>[root(mul(tp(x),x)),root(mul(x,tp(x)))],nuc=x=>tr(pol(x)[0]);
 function h(a,b){let {l,v}=eig(add(a,b)),B=cong(tp(v),b),z=M(0,0,0,0);for(let i=0;i<2;i++)for(let j=0;j<2;j++){let d=l[i]+l[j];z[2*i+j]=d>1e-15?2*B[2*i+j]/d:0;}return Math.max(0,2*(tr(b)-tr(mul(B,z))));}
 const P=x=>x.slice(1).reduce((s,z,i)=>s+h(pol(x[i])[1],pol(z)[0]),0);
 const mass=x=>x.reduce((s,z)=>s+nuc(z),0);
 let configs=0,maxRawDrop=0,maxLossNeg=0,maxDeficit=0,maxMassError=0,maxBoundRatio=0,zeroLossCases=0;
 for(const K of [1,2,3,4,8,16])for(let trial=0;trial<80;trial++){
  const rows=Array.from({length:2*(K+1)},()=>Array.from({length:5},()=>2*rnd()-1)),T=rows.flat().reduce((s,x)=>s+x*x,0);
  const xs=Array.from({length:K},(_,i)=>{let a=rows.slice(2*i+2,2*i+4),b=rows.slice(2*i,2*i+2);return Array.from({length:4},(_,k)=>a[k>>1].reduce((s,z,j)=>s+z*b[k%2][j],0)/T)});
  const m=mass(xs),pin=P(xs),shifts=[-2,-1,0,0,1,2],ks=shifts.map(()=>Array(K+1).fill(O));
  for(let j=0;j<=K;j++){let raw=shifts.map(k=>j-k>=0&&j-k<=K?M(2*rnd()-1,2*rnd()-1,2*rnd()-1,2*rnd()-1):O);if(trial%10===0)raw=shifts.map((k,i)=>i===2?I:O);let R=invroot(sum(raw.map(a=>mul(tp(a),a))));for(let l=0;l<shifts.length;l++)ks[l][j]=mul(raw[l],R);}
  let groups=trial%2===0?[shifts.map((_,i)=>i)]:shifts.map((_,i)=>[i]),pout=0,mout=0,praw=0,rawMass=0;
  for(const g of groups){
   const Y=Array.from({length:K+2},()=>O),A=Array.from({length:K+2},()=>O),B=Array.from({length:K+2},()=>O);
   for(const l of g)for(let i=0;i<K;i++){
    let e=i-shifts[l]+1,[a,b]=pol(xs[i]),u=ks[l][i],v=ks[l][i+1];
    if(e<0||e>=K+2)continue;
    Y[e]=add(Y[e],mul(mul(v,xs[i]),tp(u)));A[e]=add(A[e],cong(u,a));B[e]=add(B[e],cong(v,b));
   }
   pout+=P(Y);mout+=mass(Y);praw+=A.slice(1).reduce((s,a,i)=>s+h(B[i],a),0);rawMass+=.5*(A.reduce((s,a)=>s+tr(a),0)+B.reduce((s,b)=>s+tr(b),0));
  }
  let ell=Math.max(0,m-mout),bound= Math.sqrt(8*ell),def=Math.sqrt(Math.max(0,praw))-Math.sqrt(Math.max(0,pout));
  maxRawDrop=Math.max(maxRawDrop,pin-praw);maxLossNeg=Math.max(maxLossNeg,mout-m);maxDeficit=Math.max(maxDeficit,def-bound);maxMassError=Math.max(maxMassError,Math.abs(rawMass-m));
  if(ell<1e-12)zeroLossCases++;else maxBoundRatio=Math.max(maxBoundRatio,def/bound);
  if(praw+1e-9<pin||mout>m+1e-9||def>bound+1e-8||Math.abs(rawMass-m)>1e-9)throw Error(JSON.stringify({K,trial,pin,praw,pout,m,mout,ell,def,bound,rawMass}));configs++;
 }
 const a=M(.25,0,0,0),b=M(0,0,0,.25);
 return {random_physical_recovery_configurations:configs,zero_loss_cases:zeroLossCases,max_raw_potential_drop:maxRawDrop,max_negative_mass_loss:maxLossNeg,max_positive_stability_violation:maxDeficit,max_raw_mass_error:maxMassError,max_sampled_stability_ratio:maxBoundRatio,flagged_counterexample_scalar_initial:.25,flagged_counterexample_scalar_final:0,flagged_counterexample_operator_initial:h(a,b),status:"PASS"};
})(),null,2));
