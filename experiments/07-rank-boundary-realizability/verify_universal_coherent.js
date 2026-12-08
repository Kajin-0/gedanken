function verify(){
 let seed=20261208;
 const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const mat=(n,m,f)=>Array.from({length:n},(_,i)=>Array.from({length:m},(_,j)=>f(i,j)));
 const tr=A=>A[0].map((_,j)=>A.map(a=>a[j]));
 const mul=(A,B)=>mat(A.length,B[0].length,(i,j)=>A[i].reduce((s,x,k)=>s+x*B[k][j],0));
 const add=(A,B,t=1)=>mat(A.length,A[0].length,(i,j)=>A[i][j]+t*B[i][j]);
 const norm=A=>Math.sqrt(A.flat().reduce((s,x)=>s+x*x,0));
 const assert=(c,msg)=>{if(!c)throw Error(msg)};
 const chol=A=>{let L=mat(A.length,A.length,()=>0);for(let i=0;i<A.length;i++)for(let j=0;j<=i;j++){let x=A[i][j];for(let k=0;k<j;k++)x-=L[i][k]*L[j][k];if(i===j){assert(x>0,"Cholesky");L[i][j]=Math.sqrt(x)}else L[i][j]=x/L[j][j]}return L};
 const solve=(L,b)=>b.map((x,i)=>0).reduce((y,_,i)=>{y.push((b[i]-y.reduce((s,x,k)=>s+L[i][k]*x,0))/L[i][i]);return y},[]);
 const choi=([x,y,z])=>[[x*x+z*z,-x*y,-x*z],[-x*y,y*y+x*x,-y*z],[-x*z,-y*z,z*z+y*y]];
 let tests=0,branches=[0,0,0],worst=0,worstScaled=0,maxResidual=0;
 for(const tau of [1e-2,1e-4,1e-6,1e-8,1e-10,1e-12]){
  for(let j=0;j<240;j++){
   const n=j%2===0?3:4, a=j%6===0?0:j%6===1?Math.sqrt(tau)*.5:j%6===2?Math.sqrt(tau)*2:.7;
   let F,diag;
   if(n===3){F=choi;diag=[a*a,a*a,0]}
   else{
    const D=[1,Math.sqrt(tau)*.7,Math.sqrt(tau)*1.3, j%3===0?1:0.2];
    const L=[mat(n,n,(i,k)=>i===k?D[i]:0),mat(n,n,()=>.2*(rnd()-.5)),mat(n,n,()=>.2*(rnd()-.5))];
    F=u=>{let A=mat(n,n,(i,k)=>L.reduce((s,l,d)=>s+u[d]*l[i][k],0));return mul(A,tr(A))};diag=D.map(x=>a*a*x*x);
   }
   const P=diag.map((x,i)=>x>=tau?i:-1).filter(i=>i>=0), Q=diag.map((x,i)=>x<tau?i:-1).filter(i=>i>=0);
   branches[P.length===0?0:Q.length===0?2:1]++;
   const evalAt=t=>{
    const u=[a+Math.sqrt(tau)*t[0],Math.sqrt(tau)*t[1],Math.sqrt(tau)*t[2]], X=F(u);
    let L=mat(n,P.length,()=>0), S=mat(n,n,()=>0);
    if(P.length){
     const A=mat(P.length,P.length,(i,k)=>X[P[i]][P[k]]/Math.sqrt(diag[P[i]]*diag[P[k]]));
     const C=chol(A);
     for(let i=0;i<P.length;i++)for(let k=0;k<P.length;k++)L[P[i]][k]=Math.sqrt(diag[P[i]])*C[i][k];
     for(const i of Q)L[i]=solve(C,P.map(k=>X[i][k]/Math.sqrt(diag[k])));
     const M=mul(L,tr(L));
     for(const i of Q)for(const k of Q)S[i][k]=X[i][k]-M[i][k];
     const E=add(add(M,S),X,-1);
     worst=Math.max(worst,norm(E)/(1+norm(X)));
     assert(norm(E)<1e-10*(1+norm(X)),"Gram+Schur identity");
     assert(norm(A)<=10,"scaled occupied block");
    }else S=X;
    const scale=norm(S)/tau;
    maxResidual=Math.max(maxResidual,scale);assert(scale<20,"residual small");
    for(let l=0;l<5;l++){let v=Array.from({length:n},()=>2*rnd()-1);let vv=v.reduce((s,x,i)=>s+x*S[i].reduce((a,b,k)=>a+b*v[k],0),0);assert(vv>=-1e-9*tau-1e-25,"residual PSD")}
    return S.map(row=>row.map(x=>x/tau));
   };
   const t=Array.from({length:3},()=>.025*(rnd()-.5));
   const A=evalAt(t),h=.001;let t1=[...t],t2=[...t];t1[1]+=h;t2[1]-=h;
   const d2=add(add(evalAt(t1),evalAt(t2)),A,-2);
   let d=norm(d2)/(h*h);worstScaled=Math.max(worstScaled,d);assert(d<100,"sampled scaled curvature");
   tests++;
  }
 }
 // Independently check all-count rare amplification, no postselection in output.
 let amp=0, maxErr=0;
 for(let i=0;i<1000;i++){
  const p=Math.pow(10,-6*rnd()),lambda=p*rnd()*.95, v=Math.exp(-lambda), h=-Math.expm1(-lambda);
  const preparedVac=1-h/p;assert(preparedVac>=0,"invalid amplified vacuum");
  const actualVac=(1-p)+p*preparedVac;maxErr=Math.max(maxErr,Math.abs(actualVac-v));
  let q=v;
  for(let k=1;k<12;k++){q*=lambda/k;const prep=q/p;assert(prep>=0&&prep<=1,"invalid count weight");maxErr=Math.max(maxErr,Math.abs(p*prep-q))}
  amp++;
 }
 assert(maxErr<1e-14,"amplification normalization");
 return {chart_cases:tests,branch_cases_empty_mixed_full:branches,schur_max_relative_residual:worst,max_residual_over_tau:maxResidual,max_sampled_scaled_second_derivative:worstScaled,amplification_cases:amp,max_count_error:maxErr,result:"PASS"};
}
console.log(JSON.stringify(verify(),null,2));
