// Exact exterior-power and affine reverse-simulation algebra checks.
console.log(JSON.stringify((function verify(){
 let seed=20261208;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return BigInt(seed%5)-2n};
 const mat=(n,m,f)=>Array.from({length:n},(_,i)=>Array.from({length:m},(_,j)=>f(i,j)));
 const trn=A=>mat(A[0].length,A.length,(i,j)=>A[j][i]);
 const mul=(A,B)=>mat(A.length,B[0].length,(i,j)=>A[i].reduce((s,x,l)=>s+x*B[l][j],0n));
 const det=A=>A.length===0?1n:A.length===1?A[0][0]:A[0].reduce((s,x,j)=>s+(j%2?-1n:1n)*x*det(A.slice(1).map(row=>row.filter((_,l)=>l!==j))),0n);
 function comb(n,k,start=0,p=[]){if(k===0)return [p];let o=[];for(let i=start;i<=n-k;i++)o.push(...comb(n,k-1,i+1,p.concat(i)));return o}
 let cases=0,entries=0,linear=0,minSuccess=1,reverse=0;
 for(let k=1;k<=4;k++)for(let q=1;q<=3;q++)for(let trial=0;trial<4;trial++){
  const B=mat(q,k,rand),L=mat(k,k,rand),A=mul(L,trn(L)).map((row,i)=>row.map((x,j)=>x+(i===j?1n:0n))),V=mat(k+q,k,(i,j)=>i<k?(i===j?1n:0n):B[i-k][j]),X=mul(mul(V,A),trn(V)),idx=comb(k+q,k),dA=det(A);
  const w=idx.map(I=>det(I.map(i=>V[i])));let sum=0n,one=0n;
  for(let a=0;a<idx.length;a++){
   sum+=w[a]*w[a];let I=idx[a],nq=I.filter(i=>i>=k).length;
   if(nq===0){if(w[a]!==1n)throw Error("vacuum");one+=w[a]*w[a];linear++;}
   if(nq===1){let missing=Array.from({length:k},(_,i)=>i).find(i=>!I.includes(i)),j=I[k-1]-k,sign=(k-1-missing)%2?-1n:1n;if(w[a]!==sign*B[j][missing])throw Error("linear minor");one+=w[a]*w[a];linear++;}
   for(let b=0;b<idx.length;b++){let actual=det(I.map(i=>idx[b].map(j=>X[i][j])));if(actual!==dA*w[a]*w[b])throw Error("exterior rank one");entries++;}
  }
  let normB=B.flat().reduce((s,x)=>s+x*x,0n);if(one!==1n+normB||sum!==det(mul(trn(V),V)))throw Error("norm");
  let trace=X.reduce((s,row,i)=>s+row[i],0n),p=Number(dA*one)/Number(trace**BigInt(k));if(!(p>0&&p<=1+1e-12))throw Error("success");minSuccess=Math.min(minSuccess,p);
  let C=mat(k,2*k,(i,j)=>j<k?L[i][j]:(i===j-k?1n:0n)),Y=mul(V,C),Z=mul(Y,trn(Y));for(let i=0;i<k+q;i++)for(let j=0;j<k+q;j++){if(Z[i][j]!==X[i][j])throw Error("reverse Kraus gram");reverse++;}
  cases++;
 }
 return {graph_cases:cases,exact_exterior_matrix_entries:entries,exact_zero_one_minors:linear,exact_reverse_gram_entries:reverse,min_example_success_probability:minSuccess,status:"PASS"};
})(),null,2));
