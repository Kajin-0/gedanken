// Local harmonic potential for general-shift recovery.
console.log(JSON.stringify((function verify(){
let seed=20261208;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
const sum=a=>a.reduce((s,x)=>s+x,0),hm=(a,b)=>a+b>0?2*a*b/(a+b):0,P=a=>sum(a.slice(1).map((z,i)=>hm(a[i],z)));
let cases=0,pairs=0,paths=0,adaptiveSteps=0,maxRecoveryRatio=0,minGainRatio=Infinity,maxBalance=0,maxViolation=0,mergeCases=0,exactZeros=0;
function step(x,mode){
 const K=x.length,D=K+1,m=sum(x),y=Array.from({length:K+1},(_,i)=>((x[i]||0)+(x[i-1]||0))/2);
 const labels=Array.from({length:2*(2*K+2)},(_,j)=>({s:Math.floor(j/2)-K,sub:j%2}));
 const p=Array.from({length:K+2},(_,e)=>{let a=labels.map(({s},j)=>e-s>=0&&e-s<=K?(mode===0?rand():mode===1?(rand()<.75?0:rand()):Math.exp(-.3*(s-(e-K/2))**2)*rand()):0);let n=sum(a);if(!n){let j=labels.findIndex(({s})=>e-s>=0&&e-s<=K);a[j]=1;n=1;}return a.map(z=>z/n)});
 if(p.some(row=>row.some(z=>z===0)))exactZeros++;
 const h=y.map((_,e)=>Math.max(0,1-sum(p[e].map((v,k)=>Math.sqrt(v*p[e+1][k])))));
 const ell=sum(y.map((z,e)=>z*h[e]));
 const zs=labels.map(({s},k)=>Array.from({length:K},(_,i)=>{let e=i+s;return e>=0&&e<=K?y[e]*Math.sqrt(p[e][k]*p[e+1][k]):0;}));
 const mp=sum(zs.map(sum)),loss=P(y)-sum(zs.map(P)),gain=P(y)-P(x),scale=2*m/D**4;
 maxBalance=Math.max(maxBalance,Math.abs(m-mp-ell));
 if(m>1e-100){minGainRatio=Math.min(minGainRatio,gain/scale);if(ell>1e-100)maxRecoveryRatio=Math.max(maxRecoveryRatio,loss/(20*ell));maxViolation=Math.max(maxViolation,scale-(sum(zs.map(P))-P(x))-20*ell);if(gain+1e-12<scale||loss>20*ell+1e-12||Math.abs(m-mp-ell)>1e-12)throw Error("global inequality");}
 for(let e=0;e<K;e++){
 const a=y[e],b=y[e+1],local=hm(a,b)-sum(labels.map((_,k)=>hm(a*Math.sqrt(p[e][k]*p[e+1][k]),b*Math.sqrt(p[e+1][k]*p[e+2][k]))));if(local>10*(a*h[e]+b*h[e+1])+1e-12)throw Error("pair");pairs++;}
 const merged=Array.from({length:K},(_,i)=>sum(zs.map(z=>z[i])));if(P(merged)+1e-12<sum(zs.map(P)))throw Error("merging");mergeCases++;
 cases++;return {merged,zs};
}
for(const K of [1,2,3,4,8,16,32,64]){
 for(let j=0;j<120;j++){let x=Array.from({length:K},()=>rand()**(1+j%5));if(j%3===0)x=x.map(z=>z<.5?0:z);if(!sum(x))x[0]=1;let n=sum(x);x=x.map(z=>z/n);step(x,j%3);}
 for(let j=0;j<6;j++){let x=Array(K).fill(1/K),S=0;for(let t=0;t<80;t++){S+=sum(x);let z=step(x,(t+j)%3);x=z.merged;adaptiveSteps++;}if(S>10.5*(K+1)**4)throw Error("cumulative");paths++;}
}
return {single_step_inputs:960,switched_paths:paths,switched_steps:adaptiveSteps,total_steps:cases,local_pair_checks:pairs,branch_merging_checks:mergeCases,min_forced_gain_over_bound:minGainRatio,max_recovery_loss_over_bound:maxRecoveryRatio,max_mass_balance_error:maxBalance,max_positive_dissipation_violation:maxViolation,status:"PASS"};
})(),null,2));
