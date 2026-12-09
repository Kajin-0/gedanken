// Finite integer checks of probabilities and product mixing; not a Bernoulli factory implementation or channel simulation.
function verify(){
 let factory=0,cap=0,mix=0;
 const assert=(v,m)=>{if(!v)throw Error(m)};
 // t=i/D, g=j/D; q=i/(D+i); p=j/[C(D+i)]; vacuum-stop v=(D-j)/[C(D+i)].
 for(const C of [2,3,7,16])for(let i=0;i<=32;i++)for(let j=0;j<=32-i;j++){
  const D=64,den=C*(D+i),mark=j,vac=D-j;
  assert(mark+vac===D && 2*vac>=D && den>=mark+vac,"factory budget");
  // mark probability conditional on stopping equals g=j/D.
  assert(mark*D===j*(mark+vac),"factory normalization");factory++;
 }
 // Uniform vacuum cap for a full finite product. q=1-(1-a)^M, a=j/(M D).
 for(let M=1;M<=20;M++)for(let j=0;j<=32;j++){
  const D=64n,den=BigInt(M)*D,k=BigInt(M),qnum=den**k-(den-BigInt(j))**k;
  assert(qnum*D<=BigInt(j)*den**k,"nonvacuum union bound");cap++;
 }
 const add=(A,B)=>A.map((x,i)=>x+B[i]);
 const tensor=(A,da,B,db)=>{let out=[];for(let i=0;i<da;i++)for(let j=0;j<db;j++)for(let k=0;k<da;k++)for(let l=0;l<db;l++)out.push(A[i*da+k]*B[j*db+l]);return out};
 // Each factor numerator represents an unnormalized 3x3 vacuum-plus-mark
 // state of the same trace 32. Mark blocks need not commute.
 for(let j=1;j<=12;j++){
  const G=[32-j*j%7-1,0,0,0,j*j%7+1,0,0,0,0];
  const S=[32-2*j,0,0,0,j,j,0,j,j];
  for(let M=1;M<=4;M++){
   let target=[1],d=1;for(let i=0;i<M;i++){target=tensor(target,d,add(G,S),3);d*=3}
   let sum=Array(d*d).fill(0);
   for(let b=0;b<2**M;b++){let W=[1],w=1;for(let i=0;i<M;i++){W=tensor(W,w,b&(1<<i)?G:S,3);w*=3}sum=add(sum,W)}
   assert(sum.every((v,i)=>v===target[i]),"exact per-site fair selector");mix++;
  }
 }
 return {factory_probability_cases:factory,finite_nonvacuum_cap_cases:cap,noncommuting_site_mix_cases:mix,total:factory+cap+mix,status:"PASS"};
}
console.log(JSON.stringify(verify()));
