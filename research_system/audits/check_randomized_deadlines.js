// Exact-integer finite diagnostics of randomized deadline corollary; not infinite computation.
function diagnostics(){
  let checks=0;
  const assert=(x)=>{if(!x)throw Error("diagnostic failure");checks++};
  // Deficit tail bound, integer-scaled fidelities on [1/4,1].
  let mixtures=0;
  for(let F=4;F<=16;F++)for(let a=4;a<=16;a++)for(let b=4;b<=16;b++)for(let w=0;w<=16;w++){
    const deficit=16*F-(w*a+(16-w)*b);
    if(deficit<=0)continue;
    // δ = deficit/(16*16), ε=δ/2. Tail event f <= F-δ/2.
    const tail=(32*(F-a)>=deficit?w:0)+(32*(F-b)>=deficit?16-w:0);
    assert(tail*2*(F-4)>=deficit); // 2*(F-floor)*P >= δ, after scaling.
    mixtures++;
  }
  let prefix=0;
  // Finite binary decision trees with unresolved mass: partial expected values
  // and computable residual bound; fidelity integer scaled by 16.
  for(let D=1;D<=8;D++){
    const N=2**D;const f=Array.from({length:N},(_,i)=>4+((i*37+D*11)%13));
    const total=f.reduce((a,b)=>a+b,0);let sum=0;
    for(let k=0;k<=N;k++){
      const missing=N-k;
      assert(sum+4*missing<=total&&total<=sum+16*missing);
      assert(12*missing>=0);
      if(k<N)sum+=f[k];prefix++;
    }
  }
  return {mixtures,prefix,checks,status:"PASS"};
}
console.log(JSON.stringify(diagnostics()));
