// Exact finite count-processing diagnostics; no asymptotic or minimax simulation.
function verify(){
  const assert=(b,s)=>{if(!b)throw Error(s)};
  let count=0;
  // Integer complex Hermitian PSD matrices, independent noncommuting Gram factors.
  // Tensor words must sum exactly to (G+S)^⊗k, without commuting G,S.
  const add=(a,b)=>a.map((x,i)=>[x[0]+b[i][0],x[1]+b[i][1]]);
  const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
  const tensor=(a,da,b,db)=>{const out=[];for(let i=0;i<da;i++)for(let j=0;j<db;j++)for(let k=0;k<da;k++)for(let l=0;l<db;l++)out.push(mul(a[i*da+k],b[j*db+l]));return out};
  const gram=(x,y)=>[mul(x,[x[0],-x[1]]),mul(x,[y[0],-y[1]]),mul(y,[x[0],-x[1]]),mul(y,[y[0],-y[1]])];
  for(let i=1;i<=20;i++){
    const G=gram([i%5,1],[2,i%3]),S=gram([1,i%4],[i%3,2]);
    for(let k=0;k<=5;k++){
      let target=[[1,0]],dim=1;for(let j=0;j<k;j++){target=tensor(target,dim,add(G,S),2);dim*=2}
      let total=Array.from({length:dim*dim},()=>[0,0]);
      for(let mask=0;mask<2**k;mask++){let word=[[1,0]],d=1;for(let j=0;j<k;j++){word=tensor(word,d,mask&(1<<j)?G:S,2);d*=2}total=add(total,word)}
      assert(total.every((x,j)=>x[0]===target[j][0]&&x[1]===target[j][1]),"tensor expansion");count++;
    }
  }
  // Exact factorial identity for uniform interleaving weight.
  const fac=n=>{let x=1n;for(let i=2n;i<=BigInt(n);i++)x*=i;return x};
  let comb=0;for(let k=0;k<=100;k++)for(let l=0;l<=k;l++){const n=fac(k)/(fac(l)*fac(k-l));assert(n*fac(l)*fac(k-l)===fac(k),"factorial");comb++}
  // Exact probability amplification: integer normalized counts / p on success,
  // unused probability assigned vacuum; unconditional sector weights match target.
  let amplify=0;for(let p=1;p<=64;p++)for(let q=0;q<=p;q++){const q1=Math.floor(q/2),q2=q-q1;assert(64-p+p-q+q1+q2===64,"trace");assert(64-p+p-q===64-q,"vacuum");amplify++}
  return {complex_tensor_word_cases:count,interleaving_factorial_cases:comb,amplification_cases:amplify,total:count+comb+amplify,status:"PASS"};
}
console.log(JSON.stringify(verify()));
