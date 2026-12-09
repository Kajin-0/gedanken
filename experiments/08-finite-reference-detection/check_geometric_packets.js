// Exact packet purity, inverse metrics, Gram identity and spectral drift diagnostics.
console.log(JSON.stringify((function verify(){
 const add=(a,b)=>a.map((x,i)=>x+b[i]),zero=[0,0,0,0],tr=a=>a[0]+a[3],mul=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]],tp=a=>[a[0],a[2],a[1],a[3]],scale=(a,s)=>a.map(x=>x*s);
 function spec(a,f){let mid=tr(a)/2,d=(a[0]-a[3])/2,b=(a[1]+a[2])/2,r=Math.hypot(d,b),theta=.5*Math.atan2(b,d),c=Math.cos(theta),s=Math.sin(theta),V=[c,-s,s,c];return mul(mul(V,[f(Math.max(0,mid+r)),0,0,f(Math.max(0,mid-r))]),tp(V));}
 let seed=20261208;const rng=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
 let algebra=0,roof=0,blocks=0,grams=0,maxR=0,maxS=0,maxRoof=0,maxGram=0,minGeoRatio=Infinity,drift=0,maxDriftRatio=0;
 for(const L of [2,3,4,5,8,16,32,64,128]){
 for(const [p,q] of [[0,1],[1,10],[1,2],[2,3],[3,4],[9,10],[99,100],[1,1]]){
 let l=BigInt(L),pn=BigInt(p),qn=BigInt(q);
 for(let i=0;i<60;i++){
  let a=BigInt(Math.floor(21*rng())-10),b=BigInt(Math.floor(21*rng())-10),d=BigInt(Math.floor(21*rng())-10),e=BigInt(Math.floor(21*rng())-10),A=a*a+b*b,B=d*d+e*e,X=A+B,Z=2n*pn*(a*d+b*e),Q=qn;
  if(X===0n)continue;
  let T=l*X*Q+(l-1n)*Z,pp=(A*Q)**2n+(B*Q)**2n+(l-1n)*(X*Q+Z)**2n;
  if(T*T-l*pp!==2n*l*A*B*Q*Q-(l-1n)*Z*Z)throw Error("rational purity");
  if(2n*(l-1n)*pn*pn<=l*Q*Q&&T*T-l*pp<0n)throw Error("zero roof");
  algebra++;
 }
 }
 for(const c of [0,.1,.5,Math.SQRT1_2,.75,.9,.99,.9999,1]){
   const q=(L-1)/L,h=q*c;
   const delta=Math.max(0,q*c*c-.5)/(L*L*(1-h*h));
   for(let i=0;i<120;i++){let a=2*rng()-1,b=2*rng()-1,d=2*rng()-1,e=2*rng()-1,A=a*a+b*b,B=d*d+e*e,X=A+B,w=2*(a*d+b*e)/X,z=c*X*w,t=X+q*z,p0=A/(L*t),pL=B/(L*t),pi=(X+z)/(L*t),pur=p0*p0+pL*pL+(L-1)*pi*pi,expr=(q*z*z-2*A*B)/(L*L*t*t);maxRoof=Math.max(maxRoof,Math.abs(pur-1/L-expr));if(Math.abs(pur-1/L-expr)>1e-10|| (delta===0&&pur>1/L+1e-10)|| w*w/(1+h*w)>(1+w)/(2*(1+h))+(1-w)/(2*(1-h))+1e-10)throw Error("roof");roof++;}
   const plus=(q*c*c-.5)/(L*L*(1+h)**2),minus=(q*c*c-.5)/(L*L*(1-h)**2),mean=(1+h)*plus/2+(1-h)*minus/2;if(Math.abs(Math.max(0,mean)-delta)>1e-10)throw Error("roof attainment");
   const u=1/Math.sqrt(L),v=Math.sqrt(Math.max(0,1-c*c));let P=zero.slice(),Q=zero.slice(),G=zero.slice();
   for(let j=0;j<=L;j++){
    let C=[j<L?u:0,j>0?u*c:0,0,j>0?u*v:0],S=scale(mul(C,tp(C)),.5),R=spec(S,x=>x>1e-14?1/x:0),W=spec(S,x=>x>1e-14?1/Math.sqrt(x):0);
    P=add(P,mul(mul(tp(C),R),C));Q=add(Q,mul(mul(tp(C),W),C));G=add(G,mul(tp(C),C));blocks++;
   }
   let rld=tr(mul(P,G))/4,geo=tr(mul(Q,Q))/4,rd=c<1?L:L-(L-1)/(2*L),gd=L-q*(2-Math.sqrt(1+c)-Math.sqrt(1-c)),adv=q*c/2;
   maxR=Math.max(maxR,Math.abs(rld-rd));maxS=Math.max(maxS,Math.abs(geo-gd));if(Math.abs(rld-rd)>1e-7||Math.abs(geo-gd)>1e-8)throw Error(JSON.stringify({L,c,rld,rd,geo,gd}));if(adv>0){minGeoRatio=Math.min(minGeoRatio,(L-gd)/(adv*adv));if(L-gd+1e-12<adv*adv)throw Error("geo lower");}
 }
 }
 for(let j=0;j<400;j++){let Cs=Array.from({length:2+j%9},()=>Array.from({length:4},()=>2*rng()-1)),norm=Cs.reduce((s,C)=>s+tr(mul(tp(C),C)),0);Cs=Cs.map(C=>scale(C,1/Math.sqrt(norm)));let lhs=zero.slice(),rhs=zero.slice();for(let C of Cs){let S=mul(C,tp(C));lhs=add(lhs,mul(mul(tp(C),spec(S,x=>x>1e-15?1/Math.sqrt(x):0)),C));rhs=add(rhs,spec(mul(tp(C),C),Math.sqrt));}let err=Math.abs(tr(mul(lhs,lhs))-tr(mul(rhs,rhs)));maxGram=Math.max(maxGram,err);if(err>1e-8)throw Error("Gram");grams++;}
 for(let n of [1,2,4,10,100,10000,1e8,1e12])for(let d of [1,0.5,.1,.01,1e-4,1e-8,1e-12,1e-15]){let x=-Math.expm1(n*Math.log1p(-d)),ratio=x*x/(n*d);if(ratio>1+1e-12)throw Error("spectral drift");maxDriftRatio=Math.max(maxDriftRatio,ratio);drift++;}
 return {exact_integer_purity_cases:algebra,roof_superposition_and_chord_checks:roof,physical_packet_configurations:81,direct_charge_block_inverse_checks:blocks,random_rank_two_gram_checks:grams,scalar_spectral_drift_checks:drift,max_rld_error:maxR,max_geometric_error:maxS,max_purity_identity_error:maxRoof,max_gram_error:maxGram,min_sampled_geometric_loss_over_advantage_squared:minGeoRatio,max_drift_ratio:maxDriftRatio,status:"PASS"};
})(),null,2));
