function verify(){
 let seed=20261208,checks=0,maxIdentity=0,maxBalance=0,maxBoundRatio=0,maxReciprocity=0,maxReferenceBalance=0,maxCoercivityViolation=0;
 const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const z=(r=0,i=0)=>[r,i],add=(a,b)=>z(a[0]+b[0],a[1]+b[1]),sc=(a,s)=>z(a[0]*s,a[1]*s),mul=(a,b)=>z(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]),cj=a=>z(a[0],-a[1]),abs=a=>Math.hypot(...a),dot=(a,b)=>a.reduce((s,v,i)=>add(s,mul(cj(v),b[i])),z()),n2=a=>dot(a,a)[0],va=(a,b)=>a.map((v,i)=>add(v,b[i])),vs=(a,s)=>a.map(v=>sc(v,s));
 const test=(x,label)=>{if(!x)throw Error("diagnostic failure: "+label);checks++};
 let counts={separatorOnly:0,summable:0,coerciveTail:0};
 for(let k=0;k<180;k++){
  const m=1+k%4, Nchain=7, mem=Nchain, n=Nchain+1, cut=m+1, kind=Math.floor(k/4)%3;
  const gamma=.15+1.6*rnd(),eta=.12+.7*rnd(),d=Array(n).fill(0),bond=Array.from({length:Nchain-1},()=>.15+1.2*rnd()),onsite=Array.from({length:Nchain},()=>rnd()-.5);
  if(kind===0){d[m]=gamma;counts.separatorOnly++}else if(kind===1){d[m]=gamma;for(let j=cut;j<Nchain;j++)d[j]=.6*rnd();counts.summable++}else{for(let j=cut;j<Nchain;j++)d[j]=eta+.8*rnd();counts.coerciveTail++}
  const T=.25+1.6*rnd(),steps=260,dt=T/steps;
  const controls=Array.from({length:steps},()=>z(3*rnd()-1.5,3*rnd()-1.5));
  const zeros=()=>Array.from({length:n},()=>z());
  const ref0=zeros();for(let j=cut;j<Nchain;j++)ref0[j]=z(rnd()-.5,rnd()-.5);
  let init=vs(ref0,1/Math.sqrt(n2(ref0)));
  function gen(v,K,mode){let hv=zeros();for(let j=0;j<Nchain;j++){if(mode==="ref"&&j<cut)continue;hv[j]=sc(v[j],onsite[j]);if(j>0&&!(mode==="ref"&&j===cut))hv[j]=add(hv[j],sc(v[j-1],bond[j-1]));if(j<Nchain-1)hv[j]=add(hv[j],sc(v[j+1],bond[j]));}if(mode!=="ref"){hv[0]=add(hv[0],mul(K,v[mem]));hv[mem]=mul(cj(K),v[0]);}
   return hv.map((x,j)=>add(mul(z(0,-1),x),sc(v[j],(mode==="reverse"?1:mode==="ref"&&kind!==2?0:-1)*d[j]/2)))}
  function step(v,h,K,mode){const f=x=>gen(x,K,mode),a=f(v),b=f(va(v,vs(a,h/2))),c=f(va(v,vs(b,h/2))),e=f(va(v,vs(c,h)));return va(v,vs(va(va(a,vs(b,2)),va(vs(c,2),e)),h/6))}
  let refs=[init],mids=[],forward=init;for(let i=0;i<steps;i++){let mid=step(refs[i],dt/2,z(),"ref");mids.push(mid);refs.push(step(mid,dt/2,z(),"ref"));forward=step(step(forward,dt/2,controls[i],"forward"),dt/2,controls[i],"forward")}
  let r=zeros();r[mem]=z(1);let integral=z(),E=0,C=0,J=0,A=0,refLoss=0,lossSep=0;
  for(let i=steps-1;i>=0;i--){let K=controls[i],mid=step(r,-dt/2,K,"reverse"),left=step(mid,-dt/2,K,"reverse");
   for(const [v,f,w,s] of [[left,refs[i],1,i*dt],[mid,mids[i],4,(i+.5)*dt],[r,refs[i+1],1,(i+1)*dt]]){
    const q=dt*w/6,link=sc(v[m],bond[m]),loss=v.map((x,j)=>sc(x,d[j]/2));
    integral=add(integral,sc(add(mul(z(0,-1),mul(cj(f[cut]),link)),kind===2?z():dot(f,loss)),q));
    E+=q*v.reduce((ss,x,j)=>ss+d[j]*abs(x)**2,0);C+=q*bond[m]**2*abs(f[cut])**2;A+=q*bond[m]*abs(f[cut]);J+=q*f.reduce((ss,x,j)=>ss+d[j]*abs(x)**2,0);lossSep+=q*d[m]*abs(v[m])**2;
    if(kind===2)maxCoercivityViolation=Math.max(maxCoercivityViolation,n2(f)-Math.exp(-eta*s));
   }r=left;
  }
  const overlap=dot(init,r),identity=abs(add(overlap,integral)),balance=Math.abs(1-n2(r)-E),recip=abs(add(overlap,sc(cj(forward[mem]),-1))),bd=kind===2?A:Math.sqrt(C/gamma+J/4);
  test(identity<3e-8,"overlap identity");test(balance<3e-8,"reverse norm");test(recip<3e-8,"forward reciprocity");test(abs(overlap)<=bd+3e-8,"capture bound");
  if(kind===2){let rb=Math.abs(1-n2(refs[steps])-J);test(rb<3e-8,"reference energy");test(A<=2*bond[m]*(1-Math.exp(-eta*T/2))/eta+3e-8,"coercive tail L1");maxReferenceBalance=Math.max(maxReferenceBalance,rb)}else{test(lossSep<=E+3e-8,"separator budget");test(Math.abs(n2(refs[steps])-1)<3e-8,"free reference norm")}
  maxIdentity=Math.max(maxIdentity,identity);maxBalance=Math.max(maxBalance,balance);maxReciprocity=Math.max(maxReciprocity,recip);maxBoundRatio=Math.max(maxBoundRatio,abs(overlap)/Math.max(bd,1e-300));
 }
 test(maxCoercivityViolation<3e-8,"coercivity");
 return {status:"PASS",seed:20261208,cases:180,counts,checks,maxIdentity,maxBalance,maxReciprocity,maxBoundRatio,maxReferenceBalance,maxCoercivityViolation,scope:"finite seven-site plus one-memory RK4/Simpson diagnostics, angular frequency, not infinite AC simulation or validated integration"};
}
console.log(JSON.stringify(verify(),null,2));
