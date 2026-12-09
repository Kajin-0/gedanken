function verify(){
 let checks=0,maxBalance=0,maxGramResidual=0,maxPortRatio=0,maxGrowthRatio=0,maxDuhamelResidual=0;
 const test=(q,l)=>{if(!q)throw Error(l);checks++};
 const gamma=1/64,A=Math.PI,d=1-gamma*A/4,R=Math.sqrt(1+gamma*A/d**2),c=1/R,F=(1+c)**2/4;
 test(d>0,"small gain");test(c>.97,"spurious capture");test(F>.97,"spurious fidelity");test((1+1/32)**2/4<.266,"true upper");
 const results=[];
 for(let k=0;k<12;k++){
  const n=512+64*k,T=12+4*k,t0=7+3*k,rate=[1/64,.05,.1,.2][k%4],steps=Math.ceil(T/.025),h=T/steps,dx=2/n,e=1/Math.sqrt(n),D=1-rate*A/4;
  const E=Array.from({length:n},(_,j)=>-1+(j+.5)*dx);
  let v=new Float64Array(2*n);for(let j=0;j<n;j++){v[2*j]=e*Math.cos(t0*E[j]);v[2*j+1]=-e*Math.sin(t0*E[j])}
  const port=v=>{let r=0,i=0;for(let j=0;j<n;j++){r+=e*v[2*j];i+=e*v[2*j+1]}return [r,i]};
  const gen=v=>{let [pr,pi]=port(v),a=new Float64Array(v.length);for(let j=0;j<n;j++){a[2*j]=E[j]*v[2*j+1]+rate*e*pr/2;a[2*j+1]=-E[j]*v[2*j]+rate*e*pi/2}return a};
  const add=(v,a,s)=>v.map((z,i)=>z+s*a[i]);
  const step=v=>{let a=gen(v),b=gen(add(v,a,h/2)),c=gen(add(v,b,h/2)),d=gen(add(v,c,h));return v.map((z,j)=>z+h*(a[j]+2*b[j]+2*c[j]+d[j])/6)};
  let P=0,Q=0,inner=0,dr=new Float64Array(n),di=new Float64Array(n);
  for(let i=0;i<=steps;i++){
   let u=i*h,[pr,pi]=port(v),qr=0,qi=0,wt=h*(i===0||i===steps?.5:1);
   for(let j=0;j<n;j++){qr+=e*e*Math.cos((t0+u)*E[j]);qi-=e*e*Math.sin((t0+u)*E[j]);const cs=Math.cos((T-u)*E[j]),sn=Math.sin((T-u)*E[j]);dr[j]+=wt*e*(cs*pr+sn*pi);di[j]+=wt*e*(cs*pi-sn*pr)}
   P+=wt*(pr*pr+pi*pi);Q+=wt*(qr*qr+qi*qi);inner+=wt*(pr*qr+pi*qi);
   if(i<steps)v=step(v);
  }
  const norm=v.reduce((s,z)=>s+z*z,0),src=dr.reduce((s,z,j)=>s+z*z+di[j]*di[j],0),bal=Math.abs(norm-1-rate*P),gram=Math.abs(inner-P+rate*src/4);
  let err=0;for(let j=0;j<n;j++)err+=(v[2*j]-e*Math.cos((t0+T)*E[j])-rate*dr[j]/2)**2+(v[2*j+1]+e*Math.sin((t0+T)*E[j])-rate*di[j]/2)**2;
  maxBalance=Math.max(maxBalance,bal);maxGramResidual=Math.max(maxGramResidual,gram);maxDuhamelResidual=Math.max(maxDuhamelResidual,Math.sqrt(err));maxPortRatio=Math.max(maxPortRatio,Math.sqrt(P)*D/Math.sqrt(Math.max(Q,1e-30)));maxGrowthRatio=Math.max(maxGrowthRatio,norm/(1+rate*A/D**2));
  // Finite quadrature uses continuum bounds as diagnostics only; finite atomic model lacks infinite-time observation.
  test(bal<1e-5,"reverse growth balance");test(gram<1e-5,"anti-damped Gram sign");test(Math.sqrt(err)<1e-5,"anti-damped Duhamel");test(P<=Q/D**2+1e-5,"finite interval small gain");test(norm<=1+rate*A/D**2+1e-5,"growth majorant");
  results.push({T,t0,rate,portEnergy:P,normSquared:norm});
 }
 return {status:"PASS",checks,cases:12,gamma,A,smallGain:d,viableCaptureLower:c,viableFidelityLower:F,trueCaptureUpper:1/32,trueFidelityUpper:(1+1/32)**2/4,fidelityGap:F-(1+1/32)**2/4,maxBalance,maxGramResidual,maxPortRatio,maxGrowthRatio,maxDuhamelResidual,results,scope:"finite spectral-grid RK4/trapezoid anti-damped idle propagation; analytical infinite-time result uses continuum observation, not finite-grid infinite-time simulation or independent proof"};
}
console.log(JSON.stringify(verify(),null,2));
