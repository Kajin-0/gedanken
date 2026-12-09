function verify(){
 const C=(r=0,i=0)=>[r,i],add=(a,b)=>C(a[0]+b[0],a[1]+b[1]),mul=(a,b)=>C(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]),scale=(a,s)=>C(a[0]*s,a[1]*s),abs=a=>Math.hypot(...a),phase=(x,t)=>C(Math.cos(2*Math.PI*x*t),Math.sin(2*Math.PI*x*t));
 let seed=20261208;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 let checks=0,maxSmoothingRatio=0,maxConvolutionRatio=0,maxEndpointRatio=0,maxAtomCancellation=0;
 const test=x=>{if(!x)throw Error("diagnostic failure");checks++};
 for(let k=0;k<200;k++){
  const h=.02+.3*rnd(),R=.25,Omega=2*Math.PI*R, n=10+Math.floor(40*rnd()),x=Array.from({length:11},()=>R*(2*rnd()-1)),w=x.map(()=>.1+rnd()),Z=w.reduce((a,b)=>a+b,0);for(let i=0;i<w.length;i++)w[i]/=Z;
  const norm=v=>Math.sqrt(v.reduce((s,z,i)=>s+w[i]*abs(z)**2,0));
  const times=Array.from({length:n},(_,i)=>i*h/8),a=times.map((_,i)=>C((i%2===0?1:-1)*(1+.1*rnd()),.03*(rnd()-.5)));
  let S=x.map(()=>C()),M=0;for(let i=n-1;i>=0;i--){S=S.map((v,j)=>add(v,mul(a[i],phase(x[j],times[i]))));M=Math.max(M,norm(S))}
  const phi=t=>Math.max(0,1-Math.abs(t)/h)/h;
  const cap=(2/h+Omega)*M;
  for(let j=0;j<100;j++){let u=-h+(times[n-1]+2*h)*j/99,v=a.reduce((s,z,i)=>add(s,scale(z,phi(u-times[i]))),C());let ratio=abs(v)/cap;test(ratio<=1+1e-12);maxSmoothingRatio=Math.max(maxSmoothingRatio,ratio)}
  // Fourier transform of normalized tent is sinc^2(pi*x*h).
  const Ss=S.map((v,j)=>{let y=Math.PI*x[j]*h,s=y?Math.sin(y)/y:1;return scale(v,s*s)});
  let err=norm(Ss.map((v,j)=>add(v,scale(S[j],-1)))),ratio=err/(Omega*h*M);
  test(ratio<=1+1e-12);maxEndpointRatio=Math.max(maxEndpointRatio,ratio);
  // Exact finite-shift model of continuous filter crossing for a piecewise constant bounded source.
  const dt=h/4,rate=a.map(z=>scale(z,1/dt)),A=Math.max(...rate.map(abs)),shifts=[-2*h,-h/3,h/2,2*h],coeff=shifts.map(()=>C(2*rnd()-1,2*rnd()-1));
  function integral(j,t0,t1){let z=C();for(let i=0;i<n;i++){let l=Math.max(t0,i*dt),r=Math.min(t1,(i+1)*dt);if(r<=l)continue;let y=Math.PI*x[j]*(r-l),s=y?Math.sin(y)/y:1;z=add(z,mul(rate[i],scale(phase(x[j],(r+l)/2),(r-l)*s)))}return z}
  for(let j=0;j<20;j++){let u=(n*dt+4*h)*rnd()-2*h,v=x.map((_,j)=>shifts.reduce((s,y,i)=>{let l=Math.min(u-y,u),r=Math.max(u-y,u),d=integral(j,l,r);return add(s,mul(mul(coeff[i],phase(x[j],y)),scale(d,y>=0?1:-1)))},C()));let b=A*shifts.reduce((s,y,i)=>s+Math.abs(y)*abs(coeff[i]),0),r=norm(v)/b;test(r<=1+1e-12);maxConvolutionRatio=Math.max(maxConvolutionRatio,r)}
  maxAtomCancellation=Math.max(maxAtomCancellation,a.reduce((s,z)=>s+abs(z),0)/M)
 }
 return {status:"PASS",seed:20261208,cases:200,checks,maxSmoothingAmplitudeToBound:maxSmoothingRatio,maxFilterCrossingToBound:maxConvolutionRatio,maxEndpointSmoothingErrorToBound:maxEndpointRatio,maxSourceVariationToSuffixNorm:maxAtomCancellation,scope:"finite atomic tent smoothing and finite-shift crossing inequalities; not an infinite-chain simulation or independent proof"}
}
console.log(JSON.stringify(verify(),null,2));
