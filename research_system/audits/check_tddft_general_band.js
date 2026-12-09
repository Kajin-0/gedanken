// Ingredient diagnostics on arbitrary real finite-range dispersions; not all f-sum matched.
function check(){
 let cases=0,atoms=0,positive=0,minSmallMass=Infinity,maxIdentityError=0,maxRatio=0;
 const models=[[1,0,0,0],[1,.2,-.8,0],[1,-.35,1.2,.4],[.3,.1,1,-.6],[1,1.1,-.4,.6]];
 for(const L of [34,66,130,258]) for(const a of models){
  const k=Array.from({length:L},(_,j)=>2*Math.PI*j/L);
  const E=k.map(x=>-2*a.reduce((s,v,i)=>s+v*Math.cos((i+1)*x),0));
  const order=Array.from({length:L},(_,i)=>i).sort((i,j)=>E[i]-E[j]);
  if(E[order[L/2]]-E[order[L/2-1]]<1e-10) continue;
  const occ=new Set(order.slice(0,L/2));
  for(let l=Math.ceil(L/4);l<=Math.floor(L/3);l++){
   const g=4*Math.sin(Math.PI*l/L)**2,p=[];
   for(const j of occ){const z=(j+l)%L;if(!occ.has(z)){const delta=E[z]-E[j];if(!(delta>0))throw Error("gap");p.push([delta*delta,2*delta/(L*g)])}}
   p.sort((a,b)=>a[0]-b[0]);const z=[];
   for(const [x,w] of p){if(z.length&&Math.abs(x-z.at(-1)[0])<1e-10*Math.max(1,x))z.at(-1)[1]+=w;else z.push([x,w])}
   if(z.length<2)continue;
   const S=z.reduce((s,[x,w])=>s+w,0),mean=z.reduce((s,[x,w])=>s+x*w,0)/S,J=z.reduce((s,[x,w])=>s+w*(x-mean)**2,0)/S**2;
   let sum=0,small=0;const scale=Math.max(1,z.at(-1)[0]);
   for(let j=0;j<z.length-1;j++){
    let lo=z[j][0],hi=z[j+1][0];const bound=(hi-lo)**2/z[j+1][1];
    for(let i=0;i<65;i++){const m=(lo+hi)/2;if(m===lo||m===hi)break;const f=z.reduce((s,[x,w])=>s+w/(m-x),0);if(f>0)lo=m;else hi=m}
    const m=(lo+hi)/2;const residue=1/z.reduce((s,[x,w])=>s+w/(m-x)**2,0);
    if(residue>bound*(1+1e-9))throw Error("atom bound");maxRatio=Math.max(maxRatio,residue/bound);
    sum+=residue;atoms++;if(residue*L<=100*scale*scale/S){small+=residue;positive++}
   }
   const err=Math.abs(sum-J)/Math.max(1,J);if(err>1e-7)throw Error("inverse sum "+err);maxIdentityError=Math.max(maxIdentityError,err);
   if(!(small>0))throw Error("no small residue sample");minSmallMass=Math.min(minSmallMass,small/J);cases++;
  }
 }
 return {channel_cases:cases,inverse_atoms:atoms,small_atoms:positive,min_small_atom_mass_fraction:minSmallMass,max_relative_inverse_mass_error:maxIdentityError,max_residue_bound_ratio:maxRatio,status:"PASS"}
}
console.log(JSON.stringify(check()));
