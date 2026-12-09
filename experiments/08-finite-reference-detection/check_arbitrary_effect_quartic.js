// Arbitrary-effect local mixing and weighted curvature diagnostic.
console.log(JSON.stringify((function verify(){
let seed=20261208;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
const sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),sqdiff=(a,b)=>sum(a.map((x,i)=>(x-b[i])**2)),hm=(a,b)=>a+b>0?2*a*b/(a+b):0,P=x=>sum(x.slice(1).map((z,i)=>hm(x[i],z)));
let cases=0,pairs=0,nonzero=0,zeroLoss=0,maxLossResidual=0,maxRootError=0,maxWeightedRatio=0,minGainRatio=Infinity;
for(const K of [1,2,3,4,8,16,32,64])for(let trial=0;trial<100;trial++){
 const L=2*K+2,D=K+1,shifts=Array.from({length:L},(_,i)=>i-K);
 let x=Array.from({length:K},(_,i)=>trial%5===0?Math.sin(Math.PI*(i+1)/(K+1))**4:rnd()**(1+trial%4));if(trial%5===1)x=x.map(z=>z<.4?0:z);if(!sum(x))x[0]=1;const mass=.1+.9*rnd();x=x.map(z=>z*mass/sum(x));const m=sum(x),get=i=>x[i]||0;
 function amps(e,kind){let a=shifts.map(s=>e-s>=0&&e-s<=K?(trial%4===0?(s===0||s===1?1:0):trial%4===1?(rnd()<.7?0:rnd()):trial%4===2?Math.exp(-.25*(s-(e-K/2))**2):rnd()):0);if(!sum(a))a[shifts.findIndex(s=>e-s>=0&&e-s<=K)]=1;const n=Math.sqrt(sum(a));return a.map(z=>Math.sqrt(z)/n);}
 const A=Array.from({length:K+1},(_,e)=>amps(e,0)),B=Array.from({length:K+2},(_,e)=>e===0?Array(L).fill(0):amps(e,1));A.push(Array(L).fill(0));
 const alpha=shifts.map((s,l)=>Array.from({length:K+1},(_,e)=>get(e)*A[e][l]*A[e+1][l])),beta=shifts.map((s,l)=>Array.from({length:K+1},(_,e)=>get(e-1)*B[e][l]*B[e+1][l]));
 const Z=alpha.map((a,l)=>a.map((z,e)=>(z+beta[l][e])/2)),ell=m-sum(Z.map(sum)),ell2=sum(x.map((z,i)=>z*(sqdiff(A[i],A[i+1])+sqdiff(B[i+1],B[i+2]))/4));
 maxLossResidual=Math.max(maxLossResidual,Math.abs(ell-ell2));if(Math.abs(ell-ell2)>1e-12)throw Error("mass");
 let G=sum(Z.map(P))-.5*sum(alpha.map(P))-.5*sum(beta.map(P)),G0=0,rootErr2=0,U=0;
 const o=x.map((_,i)=>dot(A[i+1],B[i+1])),d=dot(x,o),q=i=>{let a=get(i),b=get(i-1);return a+b?(a-b)/(a+b):0};
 function gap(a,b,c,d){let sa=a+b,sb=c+d;return sa&&sb?sa*sb/(sa+sb)*(a/sa-c/sb)**2:0;}
 for(let i=0;i<K;i++){U+=x[i]*o[i]**2*(q(i)-q(i+1))**2;for(let l=0;l<L;l++){
 const u=A[i+1][l],v=B[i+1][l],ideal=[get(i)*u*u,get(i+1)*u*u,get(i-1)*v*v,get(i)*v*v],actual=[alpha[l][i],alpha[l][i+1],beta[l][i],beta[l][i+1]];
 G0+=gap(...ideal);rootErr2+=sum(ideal.map((z,k)=>(Math.sqrt(z)-Math.sqrt(actual[k]))**2));pairs++;
 }}
 const E=sum(x.slice(1).map((z,i)=>Math.min(z,x[i])*(o[i+1]-o[i])**2));
 const target=d**4/(m**3*D**4),delta=sum(Z.map(P))-P(x);
 if(d>0)nonzero++;if(Math.abs(ell)<1e-14)zeroLoss++;
 if(G0+1e-12<U/8||rootErr2>8*ell2+1e-12||Math.sqrt(G0)>Math.sqrt(Math.max(0,G))+4*Math.sqrt(rootErr2)+1e-12||E>8*ell2+1e-12||2*d*d/(m**1.5*D**2)>Math.sqrt(U)+3*Math.sqrt(8*ell2)+1e-12||delta<G-20*ell2-1e-12||target>4*delta+980*ell2+1e-12)throw Error(JSON.stringify({K,trial,G,G0,U,ell,ell2,E,delta,target,rootErr2}));
 if(ell2>1e-14)maxRootError=Math.max(maxRootError,rootErr2/(8*ell2));
 if(U+ell2>0)maxWeightedRatio=Math.max(maxWeightedRatio,target/(U+ell2));
 if(target>0)minGainRatio=Math.min(minGainRatio,(4*delta+980*ell2)/target);
 cases++;
}
return {configurations:cases,local_pair_label_checks:pairs,positive_overlap_cases:nonzero,zero_loss_cases:zeroLoss,max_mass_balance_residual:maxLossResidual,max_root_error_ratio:maxRootError,max_weighted_curvature_ratio:maxWeightedRatio,min_dissipation_over_required:minGainRatio,status:"PASS"};
})(),null,2));
