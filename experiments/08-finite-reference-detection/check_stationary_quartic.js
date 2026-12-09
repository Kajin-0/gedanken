// Deterministic stationary reset spectral and absorption diagnostics.
console.log(JSON.stringify((function verify(){
 let seed=20261208;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
 let profiles=0,rayleigh=0,eigenchecks=0,endpointProfiles=0,minRatio=Infinity,minRayRatio=Infinity,maxResidual=0,maxSumRatio=0,maxAbsorptionRatio=0,stationary=[];
 const dot=(x,y)=>x.reduce((s,a,i)=>s+a*y[i],0);
 function evaluate(p,label){
  const K=p.length-2,u=p.map(Math.sqrt),v=p.map(z=>Math.sqrt(1-z)),H=Array.from({length:K+1},(_,e)=>((u[e+1]-u[e])**2+(v[e+1]-v[e])**2)/2);
  const up=Array.from({length:K},(_,j)=>u[j+1]*u[j+2]/2),down=Array.from({length:K},(_,j)=>v[j+1]*v[j]/2),stay=Array.from({length:K},(_,j)=>(u[j+1]*u[j]+v[j+2]*v[j+1])/2),delta=H.slice(0,K).map((h,j)=>(h+H[j+1])/2),diag=stay.map(z=>1-z),off=up.slice(0,K-1).map((z,j)=>Math.sqrt(z*down[j+1]));
  for(let j=0;j<K;j++)maxResidual=Math.max(maxResidual,Math.abs(1-up[j]-down[j]-stay[j]-delta[j]));
  for(let trial=0;trial<20;trial++){
   let y=Array.from({length:K},()=>2*rand()-1);if(trial===0)y=y.map((_,j)=>Math.sin(Math.PI*(j+1)/(K+1)));
   let norm=dot(y,y),get=i=>y[i]||0;
   let E=dot(delta,y.map(z=>z*z));for(let j=0;j<K-1;j++)E+=(Math.sqrt(up[j])*y[j]-Math.sqrt(down[j+1])*y[j+1])**2;
   let Q=0,res=0,det=0,other=0;for(let e=1;e<=K;e++){
    const x=get(e-1),l=get(e-2),r=get(e),A=u[e]*x-v[e]*r,B=u[e]*l-v[e]*x,C=v[e]*l+u[e]*x,D=v[e]*x+u[e]*r;
    Q+=x*x-l*r;res+=A*A+B*B;det+=A*C-B*D;other+=C*C+D*D;
   }
   const E2=dot(diag,y.map(z=>z*z))-2*off.reduce((s,z,j)=>s+z*y[j]*y[j+1],0);
   if(Math.abs(E-E2)>1e-9||Math.abs(Q-det)>1e-9||res>28*E+1e-10||other>4*norm+1e-10||Q*Q>112*E*norm+1e-10)throw Error("Rayleigh inequality");
   minRayRatio=Math.min(minRayRatio,E*norm/(Q*Q));rayleigh++;
  }
  function count(x){let q=diag[0]-x,n=q<0?1:0;for(let j=1;j<K;j++){if(Math.abs(q)<1e-30)q=q<0?-1e-30:1e-30;q=diag[j]-x-off[j-1]**2/q;if(q<0)n++;}return n;}
  let eig=[];for(let m=1;m<=K;m++){let l=-1,h=3;for(let k=0;k<60;k++){let z=(l+h)/2;if(count(z)<m)l=z;else h=z;}eig.push((l+h)/2);}
  let mu=[];for(let L of [Math.ceil(K/2),Math.floor(K/2)])for(let j=1;j<=L;j++)mu.push(1-Math.cos(Math.PI*j/(L+1)));mu.sort((a,b)=>a-b);
  for(let j=0;j<K;j++){if(eig[j]+1e-13<mu[j]**2/112||eig[j]<=0)throw Error("spectral comparison");minRatio=Math.min(minRatio,eig[j]/(mu[j]**2/112));eigenchecks++;}
  const trace=eig.reduce((s,z)=>s+1/z,0),bound=448*Math.PI**4/90*(K+1)**4;maxSumRatio=Math.max(maxSumRatio,trace/bound);
  let d=diag.slice(),rhs=Array(K).fill(1),lo=down.slice(1).map(z=>-z),hi=up.slice(0,K-1).map(z=>-z);
  for(let j=1;j<K;j++){let f=lo[j-1]/d[j-1];d[j]-=f*hi[j-1];rhs[j]-=f*rhs[j-1];}
  let t=Array(K).fill(0);for(let j=K-1;j>=0;j--)t[j]=(rhs[j]-(j+1<K?hi[j]*t[j+1]:0))/d[j];
  const mt=Math.max(...t);if(mt>trace*(1+1e-5)||mt<0)throw Error("absorption trace bound");maxAbsorptionRatio=Math.max(maxAbsorptionRatio,mt/trace);
  if(label==="quartic")stationary.push({K,gap:eig[0],gap_times_Kplus1_fourth:eig[0]*(K+1)**4,max_expected_mode_survival:mt,trace});
  profiles++;
 }
 for(let K of [1,2,3,4,8,16,32,64,128,256]){
  for(let trial=0;trial<12;trial++){
   let p=[1,...Array.from({length:K},()=>{let x=rand();return trial%3===0?(x<.33?0:x>.67?1:x):trial%3===1?x:1/(1+Math.exp(20*(x-.5)));}),0];
   if(p.slice(1,-1).some(x=>x===0||x===1))endpointProfiles++;
   evaluate(p,"random");
  }
  const L=K+2,f=j=>(j+1)**2*(L-j-1)**2,pi=Array.from({length:K+1},(_,j)=>f(j)**2);
  evaluate([1,...Array.from({length:K},(_,j)=>pi[j+1]/(pi[j]+pi[j+1])),0],"quartic");
  evaluate([1,...Array(K).fill(.5),0],"flat");
 }
 return {profiles,endpointProfiles,rayleigh,eigenchecks,minRatio,minRayRatio,maxResidual,maxSumRatio,maxAbsorptionRatio,stationary,status:"PASS"};
})(),null,2));
