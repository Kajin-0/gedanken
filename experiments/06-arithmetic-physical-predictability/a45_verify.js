function verify(){
 let seed=20261208,checks=0,maxIdentity=0,maxNorm=0,maxBoundRatio=0,maxPortLoss=0;
 const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const z=(r=0,i=0)=>[r,i],add=(a,b)=>z(a[0]+b[0],a[1]+b[1]),sc=(a,s)=>z(a[0]*s,a[1]*s),mul=(a,b)=>z(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]),cj=a=>z(a[0],-a[1]),abs=a=>Math.hypot(...a),dot=(a,b)=>a.reduce((s,v,i)=>add(s,mul(cj(v),b[i])),z()),n2=a=>dot(a,a)[0],va=(a,b)=>a.map((v,i)=>add(v,b[i])),vs=(a,s)=>a.map(v=>sc(v,s));
 const test=x=>{if(!x)throw Error("diagnostic failure");checks++};
 for(let k=0;k<120;k++){
  const gamma=.1+2*rnd(),d=[gamma,k%2===0?0:.1*rnd(),k%2===0?0:.1*rnd(),0],a=.2+rnd(),b=.2+rnd(),t=2*rnd(),T=.3+2*rnd(),N=240,h=T/N;
  const coupling=Array.from({length:N},()=>4*rnd()-2);
  // Angular-frequency H chain: bonds a,b, no onsite. Port=0, memory=3.
  function gen(v,K){let hv=[add(sc(v[1],a),sc(v[3],K)),add(sc(v[0],a),sc(v[2],b)),sc(v[1],b),sc(v[0],K)];return hv.map((x,i)=>add(mul(z(0,-1),x),sc(v[i],d[i]/2)))}
  function step(v,dt,K){let x=gen(v,K),y=gen(va(v,vs(x,dt/2)),K),q=gen(va(v,vs(y,dt/2)),K),r=gen(va(v,vs(q,dt)),K);return va(v,vs(va(va(x,vs(y,2)),va(vs(q,2),r)),dt/6))}
  // Exact free decoupled-tail reference h(u) = exp(-i H_Q u) |site 1>.
  const ref=u=>[z(),z(Math.cos(b*u)),z(0,-Math.sin(b*u)),z()];
  let v=[z(),z(),z(),z(1)],integral=z(),P=0,E=0,C=0,J=0;
  for(let i=N-1;i>=0;i--){
   let u=t+(i+1)*h,K=coupling[i],mid=step(v,-h/2,K),left=step(mid,-h/2,K);
   for(const [r,s,w] of [[left,u-h,1],[mid,u-h/2,4],[v,u,1]]){
    let f=ref(s),q=h*w/6,link=sc(r[0],a),loss=r.map((x,j)=>sc(x,d[j]/2));
    integral=add(integral,sc(add(mul(z(0,-1),mul(cj(f[1]),link)),dot(f,loss)),q));
    P+=q*abs(r[0])**2;E+=q*r.reduce((ss,x,j)=>ss+d[j]*abs(x)**2,0);C+=q*a*a*abs(f[1])**2;J+=q*f.reduce((ss,x,j)=>ss+d[j]*abs(x)**2,0);
   }v=left;
  }
  const overlap=dot(ref(t),v),res=abs(add(overlap,integral)),bal=Math.abs(1-n2(v)-E),bd=Math.sqrt(C/gamma)+.5*Math.sqrt(J);
  test(res<2e-7);test(bal<2e-7);test(gamma*P<=1+2e-7);test(abs(overlap)<=bd+2e-7);
  maxIdentity=Math.max(maxIdentity,res);maxNorm=Math.max(maxNorm,bal);maxBoundRatio=Math.max(maxBoundRatio,abs(overlap)/bd);maxPortLoss=Math.max(maxPortLoss,gamma*P);
 }
 return {status:"PASS",seed:20261208,cases:120,portOnlyCases:60,checks,maxOverlapIdentityResidual:maxIdentity,maxNormBalanceResidual:maxNorm,maxOverlapToBound:maxBoundRatio,maxPortLossProbability:maxPortLoss,scope:"finite three-site plus one-memory reverse propagation, RK4/Simpson floating point; not validated numerics, AC scattering, or infinite witness simulation"};
}
console.log(JSON.stringify(verify(),null,2));
