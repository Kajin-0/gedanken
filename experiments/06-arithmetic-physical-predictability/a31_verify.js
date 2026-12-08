function verify(){
 const pi=Math.PI;let checks=0,maxErrorRatio=0,maxCoefficientRatio=0,maxZeroDelayRatio=0,maxHarmonicRatio=0;
 const test=(ok)=>{if(!ok)throw Error("diagnostic failure");checks++};
 const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],abs=a=>Math.hypot(...a);
 for(const R of [.125,.25,1])for(const t of [0,.02,.2,1,3])for(const n of [8,16,32,64,128]){
  const b=R,A=2*pi*t*b,q=1/Math.sqrt(2),delta=Math.min((1-q)/2,Math.sqrt(Math.max(A,1e-8)/(n+1))),r=1-delta;
  const c=[1];for(let k=1;k<=n;k++){let s=0;for(let j=1;j<=k;j++)s+=(1+A*j)*c[k-j];c.push(s/k)}
  const pref=Math.exp(A*r/(1-r))/(1-r),tail=(1+q)*pref*(q/r)**(n+1)/(1-q/r);
  for(let k=0;k<=n;k++){let ratio=c[k]/(pref*r**(-k));maxCoefficientRatio=Math.max(maxCoefficientRatio,ratio);test(ratio<=1+1e-12)}
  for(let j=0;j<=64;j++){
   let x=R*(j/32-1),v=[x*x/(x*x+b*b),-x*b/(x*x+b*b)],P=[0,0];for(let k=n;k>=0;k--){P=mul(P,v);P[0]+=c[k]}
   P=mul(P,[1-v[0],-v[1]]);let err=abs([P[0]-Math.cos(2*pi*t*x),P[1]+Math.sin(2*pi*t*x)]),round=1e-10*Math.max(1,c.reduce((s,y,k)=>s+y*q**k,0));
   test(err<=tail+round);maxErrorRatio=Math.max(maxErrorRatio,err/(tail+round));
   if(t===0){let vpow=[1,0];for(let k=0;k<=n;k++)vpow=mul(vpow,v);let e=abs([P[0]-1+vpow[0],P[1]+vpow[1]]);test(e<1e-12);maxZeroDelayRatio=Math.max(maxZeroDelayRatio,e/1e-12)}
  }
 }
 for(const R of [.125,.25,1])for(const frac of [.1,.3,.8,1])for(const k of [2,3,5,10,100]){
  let m=2*R*frac,y=k*R,omega=(Math.atan(R/y)-Math.atan((R-m)/y))/pi;
  test(omega>=m/(2*pi*y)-1e-14&&omega<=m/(pi*y)+1e-14&&omega<.5);maxHarmonicRatio=Math.max(maxHarmonicRatio,omega/(m/(pi*y)));
 }
 return {status:"PASS",checks,parameterCases:75,maxTaylorCoefficientBoundRatio:maxCoefficientRatio,maxApproximationErrorToBoundPlusRoundoff:maxErrorRatio,maxZeroDelayIdentityError:maxZeroDelayRatio*1e-12,maxHarmonicUpperBoundRatio:maxHarmonicRatio,scope:"finite rational Taylor and harmonic measure inequalities; not physical optimal control or infinite witness simulation"};
}
console.log(JSON.stringify(verify(),null,2));
