// Deterministic local-alignment, likelihood and anisotropic midpoint diagnostics.
console.log(JSON.stringify((function verify(){
 let seed=20261208;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return 2*seed/4294967296-1;};
 let gramCases=0,maxAlignedRatio=0,maxPoissonRatio=0,maxFiniteRatio=0;
 for(const h of [0,1e-8,1e-5,.001,.01,.1,.2])for(let i=0;i<100;i++){
  const p=rnd(),q=rnd(),k=rnd(),s=rnd(),t=rnd();
  const A=(1+h*p)**2+h*h*(q*q+k*k), B=h*h*(q*s+k*t), D=h*h*(s*s+t*t);
  const loss=B*B/A, S=Math.max(0,D-loss);
  if(D-loss < -1e-13)throw Error("Schur PSD");
  const rootDiff=D+S>0?loss/(Math.sqrt(D)+Math.sqrt(S)):0;
  const dist=loss+rootDiff**2;
  if(dist>2*loss+1e-12)throw Error("aligned purification");
  if(loss>0)maxAlignedRatio=Math.max(maxAlignedRatio,dist/loss);
  for(const r of [10,1000,1000000]){
   const pDist=-2*Math.expm1(-r*dist/2);
   if(pDist>r*dist+1e-12)throw Error("Poisson tensor overlap");
   if(dist>0)maxPoissonRatio=Math.max(maxPoissonRatio,pDist/(r*dist));
   const M=20,N=r*M;const fDist=-2*Math.expm1(N*Math.log1p(-dist/(2*M)));
   if(fDist>r*dist+1e-12)throw Error("finite tensor overlap");
   if(dist>0)maxFiniteRatio=Math.max(maxFiniteRatio,fDist/(r*dist));
  }
  gramCases++;
 }
 let lc=0,maxCurv=0,maxEndpointRatio=0,maxMidRatio=0;
 for(const r of [100,10000,1e8])for(const M of [4,10,1000])for(let trial=0;trial<30;trial++){
  const N=r*M,nb1=Math.floor(r*(.5+.5*rnd())),nb2=Math.floor(r*(.5+.5*rnd())),nv=N-nb1-nb2;
  const bs=[1,.5],ls=[.3*rnd(),.2*rnd()],qs=[.2,.1];
  function logp(t){
   const h=t/Math.sqrt(r),changes=bs.map((_,i)=>ls[i]*h+qs[i]*h*h);
   return nb1*Math.log1p(changes[0]/bs[0])+nb2*Math.log1p(changes[1]/bs[1])+nv*Math.log1p(-(changes[0]+changes[1]+.1*h*h)/(M-bs[0]-bs[1]));
  }
  function d2(t){
   const h=t/Math.sqrt(r);
   let ans=0;
   for(let i=0;i<2;i++){const z=bs[i]+ls[i]*h+qs[i]*h*h,zp=(ls[i]+2*qs[i]*h)/Math.sqrt(r),zpp=2*qs[i]/r;ans+=[nb1,nb2][i]*(zpp/z-(zp/z)**2);}
   const z=M-bs[0]-bs[1]-(ls[0]+ls[1])*h-(qs[0]+qs[1]+.1)*h*h,zp=(-(ls[0]+ls[1])-2*(qs[0]+qs[1]+.1)*h)/Math.sqrt(r),zpp=-2*(qs[0]+qs[1]+.1)/r;ans+=nv*(zpp/z-(zp/z)**2);
   return ans;
  }
  const lp=logp(1),lm=logp(-1),scl=Math.max(lp,lm,0),den=Math.exp(lp-scl)+Math.exp(lm-scl);
  for(const t of [-.5,-.2,-.01,.01,.2,.5]){
   const d=logp(t),ratio=Math.abs(Math.exp(d-scl)-Math.exp(-scl))/(Math.abs(t)*den);
   maxEndpointRatio=Math.max(maxEndpointRatio,ratio);
   if(ratio>20)throw Error("endpoint dominance");
   maxCurv=Math.max(maxCurv,Math.abs(d2(t)));
   if(Math.abs(d2(t))>10)throw Error("curvature");
   if(t>0){const mr=Math.exp(d-.5*logp(2*t));maxMidRatio=Math.max(maxMidRatio,mr);if(mr>Math.exp(5*t*t)+1e-12)throw Error("midpoint");}
   lc++;
  }
 }
 let mid=0,minGap=Infinity,maxC=1;
 const A=.5,lambda=A*A,eta=.5;
 for(const r of [100,10000,1e6,1e10])for(const t of [.001,.005,.01])for(const M of [4,10,100,1000]){
   const D=t/Math.sqrt(r),q0=lambda/(M-D),q2=(lambda+D)/(M-D),o0=q0/(1-q0),o2=q2/(1-q2),o1=Math.sqrt(o0*o2),q1=o1/(1+o1);
   const b1=(M-D)*(q1-q0);
   const logC=r*M/2*Math.log1p((Math.sqrt(o2)-Math.sqrt(o0))**2/(1+o1)**2);
   const f=[eta*D,eta*D+(1-eta)*b1,D].map(x=>-Math.expm1(M*Math.log1p(-x/M)));
   const gap=(f[1]-Math.exp(logC)*Math.sqrt(f[0]*f[2]))/D;
   if(gap<=.02)throw Error("finite anisotropic dark midpoint");
   minGap=Math.min(minGap,gap);maxC=Math.max(maxC,Math.exp(logC));mid++;
   const bp=D/(Math.sqrt(1+D/lambda)+1),p=[eta*D,eta*D+(1-eta)*bp,D].map(x=>-Math.expm1(-x));
   const logCP=r*D*D/(2*(Math.sqrt(lambda+D)+Math.sqrt(lambda))**2);
   const gp=(p[1]-Math.exp(logCP)*Math.sqrt(p[0]*p[2]))/D;
   if(gp<=.02)throw Error("Poisson anisotropic dark midpoint");
   minGap=Math.min(minGap,gp);maxC=Math.max(maxC,Math.exp(logCP));mid++;
 }
 return {aligned_gram_cases:gramCases,poisson_and_finite_overlap_cases:gramCases*6,max_aligned_squared_distance_over_schur_loss:maxAlignedRatio,max_poisson_overlap_ratio:maxPoissonRatio,max_finite_overlap_ratio:maxFiniteRatio,likelihood_cases:lc,max_sampled_log_curvature:maxCurv,max_endpoint_ratio:maxEndpointRatio,max_midpoint_ratio:maxMidRatio,anisotropic_midpoint_cases:mid,min_gap_over_rare_intensity:minGap,max_midpoint_factor:maxC,status:"PASS"};
})(),null,2));
