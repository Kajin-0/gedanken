// Finite floating-point diagnostics for T17 follow-up. Not proof of uniform asymptotics.
function diagnostics(){
 const assert=(b,m)=>{if(!b)throw Error(m)};
 let count=0,atoms=0,proj=0,minJ=Infinity,maxAtomRatio=0,maxMassErr=0,maxPerr=0;
 const sizes=[18,34,66,130,258];
 for(const L of sizes){
  const N=L/2,j=(N-1)/2,ks=Array.from({length:L},(_,a)=>2*Math.PI*(a-j)/L);
  // Closed shell occupied indices 0,...,N-1.
  for(const t of [.08,.3,1])for(const [a,b] of [[0,0],[.1*t,0],[-.1*t,.04*t],[.12*t,-.035*t]]){
   const E=ks.map(k=>-2*t*Math.cos(k)+2*a*Math.cos(2*k)+2*b*Math.cos(4*k));
   const B=2*(t+Math.abs(a)+Math.abs(b)),Lip=2*t+4*Math.abs(a)+8*Math.abs(b),D=4*Math.PI*Lip;
   assert(Math.max(...E.slice(0,N))<Math.min(...E.slice(N)),"closed shell");
   const mass=2*t/(L*Math.sin(Math.PI/L));
   for(let x=0;x<L;x++){
    let re=0,im=0;for(let i=0;i<N;i++){re+=Math.cos(ks[i]*x)/L;im+=Math.sin(ks[i]*x)/L}
    const exact=x===0?.5:Math.sin(Math.PI*x/2)/(L*Math.sin(Math.PI*x/L));
    const err=Math.hypot(re-exact,im);maxPerr=Math.max(maxPerr,err);assert(err<1e-12,"projector");proj++;
   }
   for(let l=Math.ceil(L/4);l<=Math.floor(L/3);l++){
    const q=2*Math.PI*l/L,g=4*Math.sin(q/2)**2;
    const gaps=Array.from({length:l},(_,i)=>E[N-l+i+l]-E[N-l+i]);
    assert(gaps.every(d=>d>0),"positive gap");
    const poleList=gaps.map(d=>[d*d,2*d/(L*g)]).sort((x,y)=>x[0]-y[0]);
    const p=[];for(const [x,w] of poleList){if(p.length&&Math.abs(x-p.at(-1)[0])<1e-12*Math.max(1,x))p.at(-1)[1]+=w;else p.push([x,w])}
    const S=p.reduce((s,[x,w])=>s+w,0),m=p.reduce((s,[x,w])=>s+w*x,0)/S;
    const J=p.reduce((s,[x,w])=>s+w*(x-m)**2,0)/S**2;
    maxMassErr=Math.max(maxMassErr,Math.abs(S-mass));assert(Math.abs(S-mass)<1e-12,"matched mass");
    assert(J>0,"nonzero hidden mass");minJ=Math.min(minJ,J);
    const bound=16*B*D**2/L;
    for(let i=0;i<p.length-1;i++){
     const [lo]=p[i],[hi,wHi]=p[i+1];
     assert(Math.sqrt(hi)-Math.sqrt(lo)<=D/L+1e-11,"pole mesh");
     // Exact analytic bound checked numerically on adjacent poles; avoid root-conditioning.
     const r=(hi-lo)**2/wHi;maxAtomRatio=Math.max(maxAtomRatio,r/bound);assert(r<=bound*(1+1e-10),"atom majorant");atoms++;
    }
    count++;
   }
  }
 }
 return {channel_cases:count,projector_checks:proj,atom_majorants:atoms,min_hidden_mass:minJ,max_atom_majorant_to_bound:maxAtomRatio,max_mass_error:maxMassErr,max_projector_error:maxPerr,status:"PASS"};
}
console.log(JSON.stringify(diagnostics()));
