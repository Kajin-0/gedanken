function verify(){
 const D=1n<<16n,Q=1n<<48n;
 let checks=0,cases=0,maxWidth=0;
 const test=b=>{if(!b)throw Error("diagnostic failure");checks++};
 // Enclose |a|^(2+1/n), a=(x+iy)/D, using exact integer comparisons.
 function enclose(x,y,n){
  const s=x*x+y*y, a=BigInt(2*n),b=BigInt(2*n+1);
  if(s>D*D)throw Error("outside diagnostic unit disk");
  const rhs=s**b*Q**a,den=D**(2n*b);
  let l=0n,r=Q+1n;
  while(r-l>1n){const m=(l+r)/2n;if(m**a*den<=rhs)l=m;else r=m}
  test(l**a*den<=rhs);test(r**a*den>rhs);
  return [l,l**a*den===rhs?l:r];
 }
 for(let n=1;n<=12;n++){
  const cutoff=Q/(1n<<BigInt(2*n+1)); // (2^-n)^(2+1/n)
  // 8 equal nonzero real coefficients, well inside or outside the requested bound.
  for(let k=1;k<=8;k++){
   const a=D/(1n<<BigInt(n+5)),b=D/(1n<<BigInt(n-1));
   const good=enclose(a,a/2n,n),bad=enclose(b,0n,n);
   test(BigInt(k)*good[1]<cutoff);test(bad[0]>cutoff);
   maxWidth=Math.max(maxWidth,Number(good[1]-good[0])/Number(Q));cases++;
  }
 }
 // Exact finite binary digit decoding: the unknown tail is bounded by weight/3.
 const N=10,den=1n<<BigInt(2*N+10),weights=Array.from({length:N},(_,i)=>den/(1n<<BigInt(2*i+1)));
 for(let mask=0;mask<1<<N;mask++){
  let p=0n;for(let i=0;i<N;i++)if(mask&(1<<i))p+=weights[i];
  for(let r of [p,p+weights[N-1]/3n]){
   for(let i=0;i<N;i++){
    const bit=3n*r>2n*weights[i];test(bit===Boolean(mask&(1<<i)));if(bit)r-=weights[i];
   }
  }
 }
 return {status:"PASS",checks,resourceCases:cases,digitMasks:1<<N,maxCoefficientPowerEnclosureWidth:maxWidth,scope:"exact integer enclosures for finite rational coefficient power sums and digit decoding; not spectral search, infinite-chain simulation, or independent proof"}
}
console.log(JSON.stringify(verify(),null,2));
