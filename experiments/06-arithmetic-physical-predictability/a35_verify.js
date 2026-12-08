function verify(){
 let seed=20261208;const rnd=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296};
 const solve=(A,b)=>{let X=A.map((r,i)=>[...r,b[i]]),n=b.length;for(let j=0;j<n;j++){let k=j;for(let i=j+1;i<n;i++)if(Math.abs(X[i][j])>Math.abs(X[k][j]))k=i;[X[k],X[j]]=[X[j],X[k]];let d=X[j][j];if(Math.abs(d)<1e-15)throw Error("singular");X[j]=X[j].map(v=>v/d);for(let i=0;i<n;i++)if(i!==j){let d=X[i][j];X[i]=X[i].map((v,k)=>v-d*X[j][k]);}}return X.map(r=>r[n])};
 let checks=0,maxMomentError=0,maxUniformError=0,maxChangedFraction=0,maxChangedMass=0,maxCorrection=0,minFloorRatio=Infinity,maxRestrictionMomentError=0,maxRestrictionCorrection=0;
 const test=ok=>{if(!ok)throw Error("diagnostic failure");checks++};
 for(let k=0;k<400;k++){
  let n=512,M=2+Math.floor(5*rnd()),x=Array.from({length:n},(_,i)=>-1+2*(i+.5)/n),D=x.map((_,i)=>i%32===0||i%32===1),w=x.map((_,i)=>D[i]?(i%128===0?1e-8:1e-3*(.5+rnd())):.3+rnd()),Z=w.reduce((a,b)=>a+b,0)/n;w=w.map(v=>v/Z);let tau=1e-7/Z;
  let v=w.map((a,i)=>D[i]?Math.max(a,tau):a),moment=(a,j,Donly=false)=>a.reduce((s,y,i)=>s+(!Donly||D[i]?y*x[i]**j/n:0),0),G=Array.from({length:M+1},(_,j)=>Array.from({length:M+1},(_,l)=>moment(v,j+l,true))),b=Array.from({length:M+1},(_,j)=>moment(w,j,true)-moment(v,j,true)),c=solve(G,b);
  let out=v.map((a,i)=>{if(!D[i])return a;let r=1+c.reduce((s,a,j)=>s+a*x[i]**j,0);maxCorrection=Math.max(maxCorrection,Math.abs(r-1));test(r>.5&&r<1.5);return a*r});
  for(let j=0;j<=M;j++){let e=Math.abs(moment(out,j)-moment(w,j));maxMomentError=Math.max(maxMomentError,e);test(e<1e-12)}
  test(out.every((a,i)=>D[i]||a===w[i]));let floor=Math.min(...out);minFloorRatio=Math.min(minFloorRatio,floor/tau);test(floor>=tau/2);
  let err=Math.max(...out.map((a,i)=>Math.abs(a-w[i])));maxUniformError=Math.max(maxUniformError,err);test(err<1e-5);
  let frac=D.filter(Boolean).length/n,mass=moment(w,0,true);maxChangedFraction=Math.max(maxChangedFraction,frac);maxChangedMass=Math.max(maxChangedMass,mass);test(frac<.1&&mass<.001);
  // Spectral restriction to nearly full set and exact reference moment correction, tested on a finite quadrature.
  let r=x.map((_,i)=>.8+.4*rnd()),S=r.reduce((a,b)=>a+b,0)/n;r=r.map(v=>v/S);
  let cut=x.map((_,i)=>i%256!==k%256),v2=r.map((a,i)=>cut[i]?a:0);
  const G2=Array.from({length:M+1},(_,j)=>Array.from({length:M+1},(_,l)=>moment(v2,j+l))),b2=Array.from({length:M+1},(_,j)=>moment(r,j)-moment(v2,j)),c2=solve(G2,b2);
  let r2=v2.map((a,i)=>{let p=1+c2.reduce((s,v,j)=>s+v*x[i]**j,0);maxRestrictionCorrection=Math.max(maxRestrictionCorrection,Math.abs(p-1));test(p>.5&&p<1.5);return a*p});
  test(r2.every((a,i)=>cut[i]?a>0:a===0));
  for(let j=0;j<=M;j++){let e=Math.abs(moment(r2,j)-moment(r,j));maxRestrictionMomentError=Math.max(maxRestrictionMomentError,e);test(e<1e-12)}
 }
 return {status:"PASS",seed:20261208,randomCases:400,checks,maxMomentError,maxUniformError,maxChangedFraction,maxChangedMass,maxCorrection,minFloorRatio,maxRestrictionMomentError,maxRestrictionCorrection,scope:"finite quadrature localized floor repair and restricted support moment matching; no infinite spectral measure or recovery simulation"};
}
console.log(JSON.stringify(verify(),null,2));
