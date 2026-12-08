function verify(){
 let seed=20261208;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],abs=a=>Math.hypot(...a),z=(x,n)=>[Math.cos(2*Math.PI*x*n),Math.sin(2*Math.PI*x*n)],rc=()=>[2*rnd()-1,2*rnd()-1];
 let checks=0,maxCrossRatio=0,maxDomRatio=0,maxMomentErr=0,maxCorrection=0,maxL1Ratio=0;
 const test=x=>{if(!x)throw Error("diagnostic failure");checks++};
 for(let k=0;k<250;k++){
  let m=1+Math.floor(6*rnd()),N=m+5+Math.floor(13*rnd()),L=1+Math.floor(6*rnd()),a=Array.from({length:N-m+1},rc),c=Array.from({length:2*L+1},rc),b=new Map(),A=Math.max(...a.map(abs)),M=c.reduce((s,v,i)=>s+Math.abs(i-L)*abs(v),0);
  for(let j=m;j<=N;j++)for(let n=-L;n<=L;n++)b.set(j+n,add(b.get(j+n)||[0,0],mul(a[j-m],c[n+L])));
  const nodes=Array.from({length:17},()=>.5*(rnd()-.5)),mu=nodes.map(()=>.1+rnd()),nu=nodes.map(()=>.1+rnd()),sm=mu.reduce((a,b)=>a+b,0),sn=nu.reduce((a,b)=>a+b,0);for(let i=0;i<nodes.length;i++){mu[i]/=sm;nu[i]/=sn}
  const chi=nodes.map(x=>c.reduce((s,v,i)=>add(s,mul(v,z(x,i-L))),[0,0])),C=Math.sqrt(Math.max(...chi.map((v,i)=>abs(v)**2*nu[i]/mu[i])));
  for(let p=m;p<=N+L+1;p++){
   const D=nodes.map(x=>a.reduce((s,v,i)=>i+m>=p?add(s,mul(v,z(x,i+m))):s,[0,0]));
   const B=nodes.map(x=>[...b.entries()].reduce((s,[j,v])=>j>=p?add(s,mul(v,z(x,j))):s,[0,0]));
   const chiD=D.map((v,i)=>mul(v,chi[i])),nrm=(v,w)=>Math.sqrt(v.reduce((s,x,i)=>s+w[i]*abs(x)**2,0));
   let cr=nrm(B.map((v,i)=>sub(v,chiD[i])),nu)/(A*M);maxCrossRatio=Math.max(maxCrossRatio,cr);test(cr<=1+1e-12);
   let dn=nrm(D,mu);if(dn>1e-12){let r=nrm(chiD,nu)/(C*dn);maxDomRatio=Math.max(maxDomRatio,r);test(r<=1+1e-12)}
  }
 }
 function solve(A,b){let X=A.map((r,i)=>[...r,b[i]]),n=b.length;for(let j=0;j<n;j++){let k=j;for(let i=j+1;i<n;i++)if(Math.abs(X[i][j])>Math.abs(X[k][j]))k=i;[X[j],X[k]]=[X[k],X[j]];let d=X[j][j];if(Math.abs(d)<1e-12)throw Error("singular");X[j]=X[j].map(x=>x/d);for(let i=0;i<n;i++)if(i!==j){let d=X[i][j];X[i]=X[i].map((x,k)=>x-d*X[j][k])}}return X.map(x=>x[n])}
 for(let k=0;k<200;k++){
  const n=96,M=2+Math.floor(rnd()*4),split=24+Math.floor(rnd()*48),x=Array.from({length:n},(_,i)=>-1+2*(i+.5)/n),w=x.map(()=>.2+.8*rnd()),s=w.reduce((a,b)=>a+b,0);for(let i=0;i<n;i++)w[i]/=s;
  const wp=w.map((v,i)=>v*(1+.001*(2*rnd()-1))),out=wp.slice();
  for(const [a,b] of [[0,split],[split,n]]){
   const X=x.slice(a,b),W=w.slice(a,b),V=wp.slice(a,b),mid=(X[0]+X.at(-1))/2,rad=(X.at(-1)-X[0])/2,z=X.map(x=>(x-mid)/rad),mom=(W,j)=>W.reduce((s,v,i)=>s+v*z[i]**j,0),G=Array.from({length:M+1},(_,j)=>Array.from({length:M+1},(_,l)=>mom(V,j+l))),rhs=Array.from({length:M+1},(_,j)=>mom(W,j)-mom(V,j)),coef=solve(G,rhs);
   for(let i=0;i<X.length;i++){let f=1+coef.reduce((s,v,j)=>s+v*z[i]**j,0);maxCorrection=Math.max(maxCorrection,Math.abs(f-1));test(f>0);out[a+i]=V[i]*f}
   for(let j=0;j<=M;j++){let err=Math.abs(out.slice(a,b).reduce((s,v,i)=>s+v*X[i]**j,0)-W.reduce((s,v,i)=>s+v*X[i]**j,0));maxMomentErr=Math.max(maxMomentErr,err);test(err<1e-12)}
  }
  const err=out.reduce((s,v,i)=>s+Math.abs(v-w[i]),0),initial=wp.reduce((s,v,i)=>s+Math.abs(v-w[i]),0);maxL1Ratio=Math.max(maxL1Ratio,err/initial);test(Math.abs(out.reduce((a,b)=>a+b,0)-1)<1e-12);
 }
 return {status:"PASS",seed:20261208,filterCases:250,momentCases:200,checks,maxCrossingErrorToBound:maxCrossRatio,maxMultiplierNormToBound:maxDomRatio,maxMomentResidual:maxMomentErr,maxRelativeCorrection:maxCorrection,maxL1ChangeToInitial:maxL1Ratio,scope:"finite Fourier polynomial crossing and finite quadrature moment matching; not simulation of infinite witness, spectral measure type, or independent proof"};
}
console.log(JSON.stringify(verify(),null,2));
