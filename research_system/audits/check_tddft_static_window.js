// Synthetic positive spectra; ingredient checks only, not interacting t-V simulation.
function check(){
 const C=(a,b=0)=>[a,b],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],abs=a=>Math.hypot(...a),inv=a=>{let s=a[0]**2+a[1]**2;return [a[0]/s,-a[1]/s]},scale=(a,s)=>[a[0]*s,a[1]*s];
 const chi=(x,ls,ws)=>ls.reduce((s,l,i)=>add(s,scale(inv(sub(x,C(l))),ws[i])),C(0));
 let cases=0, maxBoundRatio=0, rows=[];
 for(const V of [32,128,512,2048,8192]){let worst=0,worstLoss=0,worstEta=0;const D=V/4,R2=4*(8*(1+V))**2*((Math.log((64/3)*4*V))**2+2*Math.log((64/3)*4*V)+2),h0=Math.min(1,D**2/(272*R2));
 for(const c of [1/(4*V),.2,1]){const t=c/(2/Math.PI),a=16*t*t,b=17*t*t,h=h0*t*t;
  const ls=[.1,1,3,7,11,16].map(x=>x*t*t),ws=[.1,.15,.2,.15,.25,.15].map(x=>x*c);
  const lt=[D**2,2*D**2,4*D**2],wt=[.3,.4,.3].map(x=>x*c);
  const ds0=inv(chi(C(0),ls,ws)),dt0=inv(chi(C(0),lt,wt)),shift=sub(dt0,ds0);
  if(!(dt0[0]<0))throw Error("static sign");
  for(let j=0;j<=400;j++){const x=C(b*j/400,h),ds=inv(chi(x,ls,ws)),dt=inv(chi(x,lt,wt)),dh=add(ds,shift),ct=inv(dt),ch=inv(dh);
   const eta=(abs(x)+2*a+a*a/h)/(D**2-b)+abs(x)/(D**2-b);
   const actual=abs(sub(dh,dt))/abs(dt);
   if(actual>eta*(1+1e-9)||!(dh[1]>0)||!(ch[1]<0))throw Error("bound/passivity");
   maxBoundRatio=Math.max(maxBoundRatio,actual/eta);worstEta=Math.max(worstEta,eta);worst=Math.max(worst,abs(sub(ch,ct))/abs(ct));worstLoss=Math.max(worstLoss,Math.abs((ch[1]-ct[1])/ct[1]));cases++;
  }
 }
 rows.push({V,h0,maxOrdinaryRelative:worst,maxLossRelative:worstLoss,conservativeEta:worstEta});
 }
 return {cases,maxBoundRatio,rows,status:"PASS"};
}
console.log(JSON.stringify(check()));
