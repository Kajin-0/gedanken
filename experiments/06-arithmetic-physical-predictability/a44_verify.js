function verify(){
 let seed=20261208,checks=0,maxBalance=0,maxSource=0,maxIBP=0,maxCutoffRatio=0,maxHolderRatio=0;
 const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const z=(r=0,i=0)=>[r,i],add=(a,b)=>z(a[0]+b[0],a[1]+b[1]),mul=(a,b)=>z(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]),sc=(a,s)=>z(a[0]*s,a[1]*s),cj=a=>z(a[0],-a[1]),abs=a=>Math.hypot(...a),dot=(a,b)=>a.reduce((s,v,i)=>add(s,mul(cj(v),b[i])),z()),n2=a=>dot(a,a)[0],va=(a,b)=>a.map((v,i)=>add(v,b[i])),vs=(a,s)=>a.map(v=>sc(v,s)),phase=t=>z(Math.cos(t),Math.sin(t));
 const test=x=>{if(!x)throw Error("diagnostic failure");checks++};
 for(let k=0;k<100;k++){
  const gamma=.1+2*rnd(),t=3*rnd(),T=.4+2*rnd(),N=160,h=T/N,omega=[-.6,.2,.8],port=[1/Math.sqrt(3),1/Math.sqrt(3),1/Math.sqrt(3)],g=port.map(v=>z(v)),couplings=Array.from({length:N},()=>2*rnd()-1),p=2.1+3*rnd();
  const E=u=>omega.map((w,i)=>sc(phase(w*u),port[i]));
  // Interaction picture: backward adjoint derivative = loss + skew exchange.
  function gen(v,u,b,rev){let e=E(u),S=v.slice(0,3),m=v[3],s=rev?gamma/2:-gamma/2;return [...S.map((x,i)=>add(sc(x,s),mul(sc(e[i],b),m))),sc(dot(e,S),-b)]}
  function step(v,u,d,b,rev){let a=gen(v,u,b,rev),c=gen(va(v,vs(a,d/2)),u+d/2,b,rev),e=gen(va(v,vs(c,d/2)),u+d/2,b,rev),f=gen(va(v,vs(e,d)),u+d,b,rev);return va(v,vs(va(va(a,vs(c,2)),va(vs(e,2),f)),d/6))}
  let rev=[z(),z(),z(),z(1)],source=z(),ibp=z(),energy=0,B=0,l2=0;
  for(let i=N-1;i>=0;i--){
   let u=t+(i+1)*h,b=couplings[i],mid=step(rev,u,-h/2,b,true),left=step(mid,u-h/2,-h/2,b,true);
   for(const [v,s,w] of [[left,u-h,1],[mid,u-h/2,4],[rev,u,1]]){
    const e=E(s),S=v.slice(0,3),f=dot(g,e),fp=dot(g,e.map((x,j)=>mul(z(0,omega[j]),x))),ep=e.map((x,j)=>mul(z(0,omega[j]),x)),weight=h*w/6,decay=Math.exp(-gamma*(s-t)/2),a=sc(v[3],-b);
    source=add(source,sc(mul(f,a),weight*decay));
    ibp=add(ibp,sc(add(mul(fp,dot(e,S)),mul(f,dot(ep,S))),weight*decay));
    energy+=weight*n2(S);l2+=weight*abs(f)**2;
   }
   B+=h*Math.abs(b)**p;rev=left;
  }
  const ov=dot(g,rev.slice(0,3)),boundary=mul(dot(g,E(t)),dot(E(t),rev.slice(0,3)));
  const err=abs(add(ov,sc(source,-1))),errI=abs(add(ov,sc(add(boundary,ibp),-1))),bal=Math.abs(1-n2(rev)-gamma*energy);
  test(err<2e-7);test(errI<2e-7);test(bal<2e-7);maxSource=Math.max(maxSource,err);maxIBP=Math.max(maxIBP,errI);maxBalance=Math.max(maxBalance,bal);
  const r=2*p/(p-2),bound=B**(1/p)*Math.sqrt(l2)*(2/(r*gamma))**(1/r);
  test(abs(ov)<=bound+2e-7);maxHolderRatio=Math.max(maxHolderRatio,abs(ov)/bound);
  let v=[...g,z()],midmax=0,cut=N/2;
  for(let i=0;i<N;i++){v=step(v,t+i*h,h,couplings[i],false);if(i+1<=cut)midmax=Math.max(midmax,abs(v[3])**2);}
  const c2=abs(v[3])**2,TT=h*Math.floor(cut),gap=Math.max(0,c2-midmax),bd=(1-c2)/(gamma*TT);
  test(gap<=bd+2e-7);maxCutoffRatio=Math.max(maxCutoffRatio,gap/bd);
  test(Math.abs(c2-abs(ov)**2)<2e-7);
 }
 return {status:"PASS",cases:100,checks,maxReverseNormBalanceResidual:maxBalance,maxDampedSourceResidual:maxSource,maxIntegrationByPartsResidual:maxIBP,maxCutoffGapToBound:maxCutoffRatio,maxHolderAmplitudeToBound:maxHolderRatio,scope:"finite three-mode plus ideal memory numerical RK4/Simpson diagnostics, not certified integration or infinite AC simulation"};
}
console.log(JSON.stringify(verify(),null,2));
