// T33 exact integer diagnostics; run with node check_t33.js
// Synthetic formal series test graded truncation, not the actual-chain uniform spectral-flow theorem.
function checkT33(){
const assert=(p,m)=>{if(!p)throw Error(m)};
let hop=0,delta=[0,0,0];
for(const L of [6,8,10,12,14,16]){
 const mask=(1<<L)-1,bit=(x,i)=>(x>>i)&1;
 for(let x=0;x<=mask;x++){
  let n=0;for(let i=0;i<L;i++)n+=bit(x,i);if(n!==L/2)continue;
  const energy=y=>{let u=0;for(let j=0;j<L;j++)u+=bit(y,j)*bit(y,(j+1)%L);return u};
  let e=energy(x);
  for(let i=0;i<L;i++){let j=(i+1)%L;if(bit(x,i)===bit(x,j))continue;
   let de=energy(x^(1<<i)^(1<<j))-e;assert(Math.abs(de)<=1,"hop grading");delta[de+1]++;hop++;
  }
 }
}
let coefficientChecks=0,zeroChecks=0,nonzero=0;
for(const R of [3,4,8])for(let seed=1;seed<=3;seed++){
 const N=R+3,O=R-1;
 const zero=d=>Array.from({length:O+1},()=>Array(d).fill(0n));
 const scalar=()=>Array(O+1).fill(0n);
 const dot=(v,w)=>{let z=scalar();for(let k=0;k<=O;k++)for(let l=0;l<=k;l++)for(let i=0;i<v[0].length;i++)z[k]+=v[l][i]*w[k-l][i];return z};
 const times=(a,v)=>{let z=zero(v[0].length);for(let k=0;k<=O;k++)for(let l=0;l<=k;l++)for(let i=0;i<v[0].length;i++)z[k][i]+=a[l]*v[k-l][i];return z};
 const sub=(v,w)=>v.map((a,k)=>a.map((x,i)=>x-w[k][i]));
 const run=d=>{
  let w=zero(d);w[0][0]=1n;
  for(let k=1;k<=O;k++)for(let i=0;i<Math.min(d,k+1);i++)w[k][i]=BigInt((seed*13+k*7+i*11)%7-3);
  const D=dot(w,w);
  const Q=v=>sub(times(D,v),times(dot(w,v),w));
  const Y=v=>{let z=zero(d);for(let k=0;k<=O;k++)for(let i=0;i<d;i++){
    z[k][i]=BigInt(i+1)*v[k][i];
    if(k){z[k][i]+=BigInt((i+seed)%3-1)*v[k-1][i];
      if(i>0)z[k][i]+=BigInt(1+(i+seed)%3)*v[k-1][i-1];
      if(i+1<d)z[k][i]+=BigInt(1+(i+1+seed)%3)*v[k-1][i+1];
    }
  }return z};
  const C=v=>Q(Y(Y(Q(v))));
  const D2=scalar();for(let k=0;k<=O;k++)for(let l=0;l<=k;l++)D2[k]+=D[l]*D[k-l];
  let b=Q(Y(Y(w))), stages=[b];
  for(let rep=0;rep<R-1;rep++)for(let k=1;k<=R;k++){
    b=sub(C(b),times(D2.map(x=>BigInt(k*k)*x),b));stages.push(b);
  }
  return stages;
 };
 let full=run(N),short=run(R);
 for(let stage=0;stage<full.length;stage++)for(let k=0;k<=O;k++)for(let i=0;i<N;i++){
   const x=full[stage][k][i],y=i<R?short[stage][k][i]:0n;
   assert(x===y,"exact coefficient transfer");
   coefficientChecks++;if(x!==0n)nonzero++;
   if(stage===full.length-1){assert(x===0n,"vanishing polynomial");zeroChecks++}
 }
}
return {hopChecks:hop,energyChanges:delta,syntheticCases:9,coefficientChecks,nonzeroIntermediateCoefficients:nonzero,vanishingChecks:zeroChecks};
}
console.log(JSON.stringify(checkT33(),null,2));
