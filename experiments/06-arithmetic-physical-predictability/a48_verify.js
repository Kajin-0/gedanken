function verify(){
 let seed=20261208, checks=0,maxCrossRatio=0,maxQuietRatio=0,maxFarRatio=0,maxFourierNormRatio=0,maxDilationError=0;
 const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const z=(r=0,i=0)=>[r,i], add=(a,b)=>z(a[0]+b[0],a[1]+b[1]), sc=(a,s)=>z(a[0]*s,a[1]*s), mul=(a,b)=>z(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]),cj=a=>z(a[0],-a[1]),abs=a=>Math.hypot(...a),norm=a=>Math.sqrt(a.reduce((s,x)=>s+abs(x)**2,0)),dot=(a,b)=>a.reduce((s,x,i)=>add(s,mul(cj(x),b[i])),z()),test=(x,l)=>{if(!x)throw Error(l);checks++};
 // Exact piecewise-constant time signals on unit cells. Angular energies [-pi,pi],
 // density piecewise constant on bins. Fourier Gram sampled at midpoint frequencies.
 const N=64,M=256,dh=2*Math.PI/M, freq=Array.from({length:M},(_,j)=>-Math.PI+(j+.5)*dh);
 const sinc=x=>Math.abs(x)<1e-14?1:Math.sin(x)/x;
 for(let k=0;k<150;k++){
  const w=Array.from({length:M},()=>.02+rnd()), cap=Math.max(...w),gamma=.2+2*rnd();
  const p=Array.from({length:N},()=>z(rnd()-.5,rnd()-.5)),q=Array.from({length:N},()=>z(rnd()-.5,rnd()-.5));
  const pp=p.map(v=>sc(v,1/(Math.sqrt(gamma)*norm(p)))),qq=q.map(v=>sc(v,1/(Math.sqrt(gamma)*norm(q))));
  const windows=[[0,8],[8,16],[16,32],[32,48]],ener=windows.map(([a,b])=>norm(pp.slice(a,b))**2);
  let i=ener.indexOf(Math.min(...ener)),[R,S]=windows[i],s=R+Math.floor((S-R)/2);
  let part=pp.slice(R,s),future=qq.slice(s),old=pp.slice(0,R);
  const fft=(v,start)=>freq.map(x=>sc(v.reduce((sum,y,j)=>add(sum,mul(y,z(Math.cos(x*(start+j+.5)),Math.sin(x*(start+j+.5))))),z()),sinc(x/2)));
  const fa=fft(part,R),fb=fft(future,s),fo=fft(old,0),F=2*Math.PI*cap;
  const weighted=(a,b)=>a.reduce((sum,x,j)=>add(sum,sc(mul(cj(x),b[j]),w[j]*dh)),z());
  const nfa=Math.sqrt(Math.max(0,weighted(fa,fa)[0])),nfb=Math.sqrt(Math.max(0,weighted(fb,fb)[0]));
  test(nfa<=Math.sqrt(F)*norm(part)+1e-10,"observation Gram bound");test(nfb<=Math.sqrt(F)*norm(future)+1e-10,"future bound");
  const c=abs(weighted(fb,fa)),bd=F*norm(part)*norm(future);test(c<=bd+1e-10,"recent cross");
  maxCrossRatio=Math.max(maxCrossRatio,c/Math.max(bd,1e-30));
  maxFourierNormRatio=Math.max(maxFourierNormRatio,nfa/Math.max(Math.sqrt(F)*norm(part),1e-30));
  const quiet=ener[i]*gamma*windows.length;test(quiet<=1+1e-10,"quiet window");maxQuietRatio=Math.max(maxQuietRatio,quiet);
  // Finite sampled Gram cross block; Frobenius bound, no claim about infinite tail.
  let hs=0;
  for(let u=0;u<R;u++)for(let v=s;v<N;v++){
   const G=freq.reduce((sum,x,j)=>add(sum,sc(z(Math.cos(x*(u-v)),Math.sin(x*(u-v))),w[j]*dh*sinc(x/2)**2)),z());
   hs+=abs(G)**2;
  }
  const cold=abs(weighted(fb,fo)),obd=Math.sqrt(hs)*norm(old)*norm(future);
  test(cold<=obd+1e-10,"old cross");maxFarRatio=Math.max(maxFarRatio,cold/Math.max(obd,1e-30));
 }
 // Exact unitary one-mode dilation of a rank-one damping step.
 for(let k=0;k<200;k++){
  const gamma=.01+3*rnd(),dt=.001+rnd(),p=z(rnd()-.5,rnd()-.5),m=z(rnd()-.5,rnd()-.5);
  const e=Math.exp(-gamma*dt/2),theta=Math.acos(e),sink=mul(z(0,-Math.sin(theta)),p),ret=sc(p,Math.cos(theta));
  const err=abs(add(ret,sc(p,-e)));test(err<1e-14,"dilation amplitude");test(Math.abs(abs(ret)**2+abs(sink)**2+abs(m)**2-abs(p)**2-abs(m)**2)<1e-14,"dilation norm");
  maxDilationError=Math.max(maxDilationError,err);
 }
 return {status:"PASS",seed:20261208,windowCases:150,dilationCases:200,checks,maxCrossRatio,maxQuietRatio,maxFarRatio,maxFourierNormRatio,maxDilationError,scope:"finite angular-frequency grid Gram diagnostics with exact unit-cell Fourier factors, finite cross-block Frobenius bound, elementary unitary damping-step checks; not infinite spectral construction or certified integration"};
}
console.log(JSON.stringify(verify(),null,2));
