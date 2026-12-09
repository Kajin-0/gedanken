// Finite microscopic adaptive conversion diagnostic.
console.log(JSON.stringify((function verify(){
 let seed=20261208;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;},dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),norm=a=>Math.sqrt(dot(a,a));
 let rot=0,maxInv=0,maxRel=0,moment=0,maxMoment=0,bin=0,maxSumErr=0,maxDerErr=0,mid=0,maxMidLog=0;
 for(const M of [4,16,100,10000])for(const s of [1e2,1e4,1e6])for(let i=0;i<40;i++){
  const v=[rnd()-.5,rnd()-.5],a=v.map(x=>x+(rnd()-.5)/Math.sqrt(s)),x0=v.map(x=>x/Math.sqrt(M)),x=a.map(x=>x/Math.sqrt(M)),alpha=1/Math.sqrt(1+dot(x0,x0)),c=x0.map(x=>alpha*x),D=z=>z.map((x,j)=>x-c[j]*dot(c,z)/(1+alpha));
  const y=D(x).map((z,j)=>Math.sqrt(M)*(z-c[j])/(alpha+dot(c,x))),u=D(y).map((z,j)=>(Math.sqrt(M)*c[j]+z)/(alpha-dot(c,y)/Math.sqrt(M)));
  const err=norm(u.map((z,j)=>z-a[j]));maxInv=Math.max(maxInv,err);if(err>1e-12)throw Error("rotation inverse");rot++;
  const n=s*M,z2=s*dot(y,y),factor=Math.exp(z2/2-n/2*Math.log1p(z2/n));if(Math.abs(factor-1)>Math.expm1(z2*z2/(4*n))+1e-12)throw Error("embedding prefactor");moment++;
 }
 for(const M of [4,16,64,256])for(const F of [.0001,.01,.1,.5,1,2]){
  let p=Math.exp(M*Math.log1p(-F/M)),sum=0,d1=0,d2=0,mean=0,second=0;
  for(let k=0;k<=M;k++){
   const l=k/F-(M-k)/(M-F),l2=-k/(F*F)-(M-k)/((M-F)**2);
   sum+=p;d1+=p*l;d2+=p*(l*l+l2);mean+=k*p;second+=k*(k-1)*p;
   maxRel=Math.max(maxRel,Math.abs(l*l+l2)*F*F/(k+1)**2);
   p*=((M-k)/(k+1))*F/(M-F);
  }
  maxSumErr=Math.max(maxSumErr,Math.abs(sum-1));maxDerErr=Math.max(maxDerErr,Math.abs(d1),Math.abs(d2));maxMoment=Math.max(maxMoment,Math.abs(mean-F),Math.abs(second-F*F*(1-1/M)));if(Math.abs(sum-1)>1e-11||Math.abs(d2)>1e-7||Math.abs(mean-F)>1e-10)throw Error("binomial");bin++;
 }
 for(const r of [100,1e4,1e8,1e12])for(const M of [4,16,100,10000])for(const t of [.01,.1,.2]){
  const c=[.1,.2,.4],m=.1,d=t/Math.sqrt(r),x1=d/(Math.sqrt(1+d/m)+1),gap=d*d/(2*m*(Math.sqrt(1+d/m)+1)**2),S=c.reduce((s,x)=>s+x,0),J=c.length;
  const vm=1-(S+J*d/2)/M,v2=1-(S+J*d)/M;
  const l=r*M*(Math.log1p(J*gap/(M*vm))-.5*Math.log1p(-((J*d/(2*M*vm))**2)));
  const lbound=r*M*(J*gap/(M*v2)+J*J*d*d/(8*M*M*v2*v2));
  if(l>lbound+1e-10||c.some(z=>z+x1>Math.sqrt(z*(z+d))+1e-12))throw Error("finite midpoint");maxMidLog=Math.max(maxMidLog,l);mid++;
 }
 return {local_rotation_cases:rot,max_inverse_error:maxInv,embedding_prefactor_checks:moment,finite_count_distribution_cases:bin,max_normalization_error:maxSumErr,max_signed_derivative_sum_error:maxDerErr,max_factorial_moment_error:maxMoment,max_scaled_relative_second_derivative:maxRel,shifted_multinomial_midpoint_cases:mid,max_midpoint_log_factor:maxMidLog,status:"PASS"};
})(),null,2));
