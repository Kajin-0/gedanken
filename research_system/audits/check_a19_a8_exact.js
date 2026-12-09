// Exact-rational finite identity diagnostics only; no proof of infinite limits.
function runChecks(){
  const assert=(b,msg)=>{if(!b)throw Error(msg)};
  const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a||1n};
  const q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b};const g=gcd(a,b);return [a/g,b/g]};
  const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
  const neg=a=>q(-a[0],a[1]), sub=(a,b)=>add(a,neg(b)), mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]), div=(a,b)=>q(a[0]*b[1],a[1]*b[0]);
  const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1], le=(a,b)=>a[0]*b[1]<=b[0]*a[1];
  const zero=q(0),one=q(1),two=q(2);
  const pow=(a,n)=>{let b=one;for(let i=0;i<n;i++)b=mul(b,a);return b};
  const mat=(a,b)=>a.map((row,i)=>b[0].map((_,j)=>row.reduce((s,v,k)=>add(s,mul(v,b[k][j])),zero)));
  const same=(a,b)=>a.every((r,i)=>r.every((v,j)=>eq(v,b[i][j])));
  const det=A=>sub(mul(A[0][0],A[1][1]),mul(A[0][1],A[1][0]));
  const inv=A=>[[A[1][1],neg(A[0][1])],[neg(A[1][0]),A[0][0]]];
  const A=(E,a,h,J,y)=>[[div(sub(sub(E,a),mul(h,q(y))),J),neg(div(one,J))],[J,zero]];
  let mixed=0,transfer=0,loss=0;
  for(let i=1;i<=19;i++)for(let j=0;j<20;j++){
    const p=q(i,20),r=q(j,20),k=sub(one,mul(r,r)),c=sub(one,mul(sub(one,r),p));
    const a=div(mul(k,mul(p,p)),sub(one,mul(c,c)));
    const b=div(mul(add(one,r),p),sub(two,mul(sub(one,r),p)));
    assert(eq(a,b),"geometric capture");
    assert(eq(sub(p,b),div(mul(mul(p,sub(one,r)),sub(one,p)),sub(two,mul(sub(one,r),p)))),"gap identity");
    assert(le(zero,b)&&le(b,p),"capture bound");
    for(const N of [1,2,5,20]){
      const finite=mul(b,sub(one,pow(c,2*N)));
      let series=zero;for(let n=0;n<N;n++)series=add(series,mul(mul(k,mul(p,p)),pow(c,2*n)));
      assert(eq(finite,series)&&le(finite,b),"finite capture");
      mixed++;
    }
  }
  for(let e=3;e<=21;e++)for(let a=4;a<=5;a++)for(let h=1;h<=3;h++)for(const J of [q(1),q(9,8),q(5,4)]){
    const E=q(e,2),A0=A(E,q(a),q(h),J,0),A1=A(E,q(a),q(h),J,1);
    assert(eq(det(A0),one)&&eq(det(A1),one),"SL2");
    assert(same(mat(inv(A0),A1),[[one,zero],[q(h),one]]),"relative shear");
    const normsq=A0.flat().reduce((s,v)=>add(s,mul(v,v)),zero);
    const normsq1=A1.flat().reduce((s,v)=>add(s,mul(v,v)),zero);
    assert(le(normsq,q(64))&&le(normsq1,q(64)),"Frobenius");
    // A0^{-1} sends the vertical line to a vector with nonzero horizontal component.
    assert(!eq(inv(A0)[0][1],zero),"distinct fixed lines");
    transfer++;
  }
  // Diagonal loss channel: choose rational amplitude roots, and rational stochastic
  // population outputs of decoder on vacuum and each excitation. Test population bound.
  for(let d=1;d<=5;d++)for(let s=0;s<=100;s++){
    let amps=[one],probs=[one];
    for(let i=1;i<=d;i++){const x=q((s+7*i)%11,10);amps.push(x);probs.push(mul(x,x))}
    const weights=Array.from({length:d+1},(_,i)=>q(1+((s+3*i)%13)));
    const total=weights.reduce(add,zero);const vacuum=weights.map(w=>div(w,total));
    let upper=vacuum[0],bound=one;
    for(let i=1;i<=d;i++){upper=add(upper,add(mul(sub(one,probs[i]),vacuum[i]),probs[i]));bound=add(bound,probs[i])}
    assert(le(upper,bound),"population upper");
    let coh=zero;for(let i=0;i<=d;i++)for(let j=0;j<=d;j++)if(i!==j)coh=add(coh,mul(amps[i],amps[j]));
    assert(eq(add(bound,coh),pow(amps.reduce(add,zero),2)),"fidelity square");
    loss++;
  }
  return {mixed_exact: mixed, transfer_exact:transfer, loss_exact:loss,total:mixed+transfer+loss,verdict:"PASS"};
}
console.log(JSON.stringify(runChecks()));
