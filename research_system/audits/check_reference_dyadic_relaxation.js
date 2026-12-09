// Exact cell-count and complex integer moment diagnostics; no physical sequential protocol.
function check(){
  let cuts=0,sector=0,positive=0,minRatio=Infinity;
  // a0=1/4, a=1/8, b^2=3/16. The quantity tested is the
  // signed-cell sum divided by n^2, before multiplying by b^2/k.
  for(let k=1;k<=7;k++){
    const N=2**k;
    for(let n=1;n<=N/2;n++)for(let start=0;start+2*n<=N;start++){
      let sum=0;
      for(let j=0;j<k;j++){
        const b=2**j;
        for(let c=Math.floor(start/b);c<=Math.floor((start+2*n-1)/b);c++){
          const l=Math.max(0,Math.min(start+n,(c+1)*b)-Math.max(start,c*b));
          const r=Math.max(0,Math.min(start+2*n,(c+1)*b)-Math.max(start+n,c*b));
          sum+=(l-r)**2;
        }
      }
      if(8*sum<n*n)throw Error("cut bound");minRatio=Math.min(minRatio,8*sum/(n*n));cuts++;
    }
  }
  // c=(1+i sqrt(3))/4, E c^n=real numerator /4^n.
  const moment=[1n];let x=1n,y=0n;
  for(let n=1;n<=32;n++){[x,y]=[x-3n*y,x+y];moment.push(x)}
  for(let k=3;k<=8;k++){
    const N=2**k,cut=N/4;
    for(let l=1;l<=Math.min(32,cut);l++){
      let sum=0n;
      for(let j=0;j<k;j++){
        const b=2**j,counts=new Map();
        for(let i=cut-l;i<cut+l;i++){
          const cell=Math.floor(i/b),v=counts.get(cell)||[0,0];v[i<cut?0:1]++;counts.set(cell,v);
        }
        // E (1+i sqrt3)^p(1-i sqrt3)^q = 4^min(p,q) moment[|p-q|]
        let val=1n;
        for(const [p,q] of counts.values())val*=4n**BigInt(Math.min(p,q))*moment[Math.abs(p-q)];
        if(val<0n)throw Error("reflection positivity");
        sum+=val;sector++;
      }
      if(sum<4n**BigInt(l))throw Error("high-order lower");positive++;
    }
  }
  return {equal_block_cuts:cuts,reflection_scale_cases:sector,positive_high_order_correlations:positive,min_cut_ratio_to_bound:minRatio,status:"PASS"};
}
console.log(JSON.stringify(check()));
