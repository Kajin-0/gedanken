function verify(){
 let seed=20261208,checks=0,maxScaledRatio=0,maxPerturbationRatio=0,maxNormBudgetViolation=0,maxTruncationCapRatio=0,maxTruncationCostRatio=0,maxEndpointError=0,maxTangentResidual=0,maxTailAverageRatio=0,maxCellErrorRatio=0;
 const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const z=(a=0,b=0)=>[a,b],add=(a,b)=>z(a[0]+b[0],a[1]+b[1]),sc=(a,s)=>z(a[0]*s,a[1]*s),mul=(a,b)=>z(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]),cj=a=>z(a[0],-a[1]),abs=a=>Math.hypot(...a),dot=(a,b)=>a.reduce((s,x,i)=>add(s,mul(cj(x),b[i])),z()),n2=a=>dot(a,a)[0],va=(a,b)=>a.map((x,i)=>add(x,b[i])),vs=(a,s)=>a.map(x=>sc(x,s)),phase=x=>z(Math.cos(x),Math.sin(x)),negI=z(0,-1);
 const randz=()=>z(rnd()-.5,rnd()-.5),test=(v,l)=>{if(!v)throw Error(l);checks++};
 const G=(p,a,r)=>Math.hypot(abs(a),mul(cj(p),a)[0]/r)/Math.hypot(abs(p),r);
 // Random exact local skew tangencies and strict scaling margins.
 for(let i=0;i<6000;i++){
  const p=randz(),m=randz(),R=Math.hypot(abs(p),abs(m)),d1=2*rnd()-1,d2=2*rnd()-1,c=randz(),kn=Math.abs((d1+d2)/2)+Math.hypot((d1-d2)/2,abs(c));
  const a=mul(negI,add(sc(p,d1),mul(c,m))),mp=mul(negI,add(mul(cj(c),p),sc(m,d2)));
  const lam=.98*rnd(),E=abs(p)**2+(1-R*R)*rnd(),rl=Math.sqrt(1-lam*lam*E),pp=sc(p,lam),aa=sc(a,lam);
  const g=G(pp,aa,rl),bound=lam*kn;
  test(Math.abs(mul(cj(p),a)[0]+mul(cj(m),mp)[0])<2e-15,"tangency");
  test(g<=bound+2e-14,"scaled generator");maxScaledRatio=Math.max(maxScaledRatio,g/Math.max(bound,1e-30));
  const eps=1e-5*(1+ rnd()),err=vs([randz()],eps)[0],rr=Math.max(Math.sqrt(1-lam*lam)/2,rl-eps);
  const ap=add(aa,sc(err,.5)),pt=add(pp,err),gp=G(pt,ap,rr);
  const h=Math.sqrt(1-lam*lam)/2,major=(10/(h*h)+10/(h*h*h))*eps*(kn+1);
  test(gp<=g+major+1e-14,"tangent perturbation");maxPerturbationRatio=Math.max(maxPerturbationRatio,Math.max(0,gp-g)/major);
 }
 // Actual finite reverse ODE trajectories, then convex cutoff and scaled reconstruction.
 for(let k=0;k<100;k++){
  const n=6,N=480,L=2+2*rnd(),dt=L/N,gamma=.1+1.2*rnd(),rho=.82;
  const omega=Array.from({length:n},()=>2*rnd()-1),w=Array.from({length:n},()=>.2+rnd()),norm=Math.sqrt(w.reduce((s,x)=>s+x*x,0)),e=w.map(x=>x/norm);
  const ctl=t=>{const c=z(.55*Math.sin(1.3*t+.1*k),.45*Math.cos(.8*t-.2*k)),a=.2*Math.cos(t),d=.2*Math.sin(t),kn=Math.abs((a+d)/2)+Math.hypot((a-d)/2,abs(c));return {a,d,c,kn}};
  function parts(v,t){const p=v.slice(0,n).reduce((s,x,i)=>add(s,sc(x,e[i])),z()),m=v[n],{a,d,c,kn}=ctl(t),alpha=mul(negI,add(sc(p,a),mul(c,m))),mp=mul(negI,add(mul(cj(c),p),sc(m,d)));return {p,m,alpha,mp,kn}}
  function gen(v,t){const {p,alpha,mp}=parts(v,t),src=add(alpha,sc(p,gamma/2));return v.slice(0,n).map((x,i)=>add(mul(z(0,-omega[i]),x),sc(src,e[i]))).concat([mp])}
  function step(v,t,h){const a=gen(v,t),b=gen(va(v,vs(a,h/2)),t+h/2),c=gen(va(v,vs(b,h/2)),t+h/2),d=gen(va(v,vs(c,h)),t+h);return va(v,vs(va(va(a,vs(b,2)),va(vs(c,2),d)),h/6))}
  const states=Array(N+1);states[N]=Array.from({length:n},()=>z()).concat([z(1)]);for(let j=N-1;j>=0;j--)states[j]=step(states[j+1],(j+1)*dt,-dt);
  const S=states.map((v,j)=>v.slice(0,n).map((x,i)=>mul(phase(omega[i]*j*dt),x)));
  const cut=[N-5,N-3,N-1,N],Z=Array(N+1),D=Array(N+1),pr=Array(N+1),ar=Array(N+1),mr=Array(N+1),g=Array(N+1),raw=states.map((v,j)=>parts(v,j*dt));
  const zero=()=>Array.from({length:n},()=>z());
  for(let j=0;j<=N;j++){
   const ids=cut.filter(i=>i>j),q=ids.length/cut.length;
   Z[j]=ids.reduce((a,i)=>va(a,vs(S[i],1/cut.length)),zero());
   D[j]=vs(va(vs(S[j],q),vs(Z[j],-1)),rho);
   const zv=Z[j].reduce((a,x,i)=>add(a,sc(mul(phase(-omega[i]*j*dt),x),e[i])),z());
   pr[j]=D[j].reduce((a,x,i)=>add(a,sc(mul(phase(-omega[i]*j*dt),x),e[i])),z());
   ar[j]=add(sc(raw[j].alpha,rho*q),sc(zv,rho*gamma/2));
  }
  let loss=0,cost=0,cost0=0;
  for(let j=N;j>=0;j--){
   if(j<N)loss+=gamma*dt*(abs(pr[j])**2+abs(pr[j+1])**2)/2;
   const m2=1-n2(D[j])-loss;test(m2>0,"strict memory slack");mr[j]=Math.sqrt(m2);
   g[j]=G(pr[j],ar[j],mr[j]);
   maxNormBudgetViolation=Math.max(maxNormBudgetViolation,Math.abs(n2(D[j])+loss+mr[j]**2-1));
   test(g[j]<=1+1e-12,"reconstructed peak cap");maxTruncationCapRatio=Math.max(maxTruncationCapRatio,g[j]);
   if(j<N){cost+=dt*(g[j]**2+g[j+1]**2)/2;cost0+=dt*(raw[j].kn**2+raw[j+1].kn**2)/2;}
  }
  test(cost<=cost0+1e-8,"reconstructed quadratic cost");maxTruncationCostRatio=Math.max(maxTruncationCostRatio,cost/cost0);
  const endpoint=Math.sqrt(n2(va(D[0],vs(S[0],-rho))));test(endpoint<=rho*Math.sqrt(n2(Z[0]))+1e-12,"endpoint identity");maxEndpointError=Math.max(maxEndpointError,endpoint);
  for(let j=1;j<N;j++)if(!cut.some(c=>Math.abs(c-j)<=1)){
   const d=(mr[j+1]-mr[j-1])/(2*dt),res=Math.abs(d+mul(cj(pr[j]),ar[j])[0]/mr[j]);maxTangentResidual=Math.max(maxTangentResidual,res);test(res<.001,"memory radial derivative");
  }
 }
 // Orthogonal Fourier snapshots with weak-null truncation observation tails (finite quadrature).
 for(let N of [8,16,32]){
  const times=Array.from({length:N},(_,i)=>16*(i+1)+4),ns=times.map(t=>t-4),L=times[N-1],step=.025,steps=Math.ceil(L/step),h=L/steps;
  const gram=Array.from({length:N},()=>Array(N).fill(0)),sinc=x=>Math.abs(x)<1e-13?1:Math.sin(Math.PI*x)/(Math.PI*x);
  for(let j=0;j<=steps;j++){const u=j*h,wt=h*(j===0||j===steps?.5:1),v=ns.map((n,i)=>u<=times[i]?sinc(u-n):0);for(let a=0;a<N;a++)for(let b=0;b<=a;b++)gram[a][b]+=wt*v[a]*v[b];}
  let maxCross=0,actual=0;
  for(let a=0;a<N;a++)for(let b=0;b<=a;b++){if(a!==b)maxCross=Math.max(maxCross,Math.abs(gram[a][b]));actual+=gram[a][b]*(a===b?1:2)/(N*N);}
  const bound=1/N+(N-1)/N*maxCross;test(actual<=bound+1e-5,"average observation norm");maxTailAverageRatio=Math.max(maxTailAverageRatio,actual/bound);
 }
 // A51 exact gap survives the fixed quadratic resource.
 test(16*Math.PI<64,"fixed revival quadratic budget");test((81/256-1089/4096)>2/64,"fidelity gap");
 return {status:"PASS",seed:20261208,checks,randomTangentCases:6000,reverseTrajectoryCases:100,orthogonalSnapshotCases:3,maxScaledRatio,maxPerturbationRatio,maxNormBudgetViolation,maxTruncationCapRatio,maxTruncationCostRatio,maxEndpointError,maxTangentResidual,maxTailAverageRatio,scope:"finite floating-point local tangent algebra, finite spectral-grid reverse ODE and convex truncation with small terminal snapshots, finite quadrature of orthogonal Fourier observation averages; not an infinite weak compactness computation, certified quadrature, hard-density search, or independent proof"};
}
console.log(JSON.stringify(verify(),null,2));
