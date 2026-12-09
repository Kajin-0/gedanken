// Exact integer certificate plus conservative scalar constants.
console.log(JSON.stringify((function verify(){
  const d=3, E=()=>Array.from({length:3},()=>Array(3).fill(0)), Z=()=>Array.from({length:9},()=>Array(9).fill(0));
  const H=[],D=[],F4=[],bounds=[];
  for(let i=0;i<3;i++){const A=E(),X=E(),Y=E();A[i][i]=4;A[(i+2)%3][(i+2)%3]=16;A[(i+1)%3][(i+1)%3]=1;for(let j=0;j<3;j++)if(j!==i)A[i][j]=A[j][i]=-4;X[i][i]=2;Y[i][i]=Y[(i+1)%3][(i+1)%3]=4;H.push(A);D.push(X);F4.push(Y);bounds.push(5);}
  for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){const A=E(),X=E(),Y=E();A[i][j]=A[j][i]=8;X[i][i]=X[j][j]=X[i][j]=X[j][i]=1;Y[i][i]+=2;Y[(i+1)%3][(i+1)%3]+=2;Y[j][j]+=2;Y[(j+1)%3][(j+1)%3]+=2;Y[i][j]=Y[j][i]=-2;H.push(A);D.push(X);F4.push(Y);bounds.push(2);}
  const C=Z();for(let k=0;k<6;k++)for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let a=0;a<3;a++)for(let b=0;b<3;b++)C[3*i+a][3*j+b]+=D[k][i][j]*H[k][a][b]; // C = 8 times quadratic coefficient
  const factors=[];let f=Array(9).fill(0);for(let i=0;i<3;i++)f[3*i+i]=2;factors.push(f);
  for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let g=Array(9).fill(0);let p=3*j+i,q=3*i+j;const forbid=i===(j+2)%3;g[p]=forbid?4:1;g[q]=forbid?1:4;factors.push(g);}
  let entries=0;for(let i=0;i<9;i++)for(let j=0;j<9;j++){if(C[i][j]!==2*factors.reduce((s,g)=>s+g[i]*g[j],0))throw Error("Gram certificate failed");entries++;}
  let value16=0;for(let k=0;k<6;k++){for(let i=0;i<3;i++){if(H[k][i].reduce((s,x)=>s+Math.abs(x),0)>4*bounds[k])throw Error("norm bound");for(let j=0;j<3;j++)value16+=H[k][i][j]*F4[k][j][i];}}
  if(value16!==-36)throw Error("target score mismatch");
  let seed=20261208;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed%21)-10;};let maxerr=0;
  for(let t=0;t<500;t++){let z=Array.from({length:9},rnd);let lhs=0;for(let i=0;i<9;i++)for(let j=0;j<9;j++)lhs+=z[i]*C[i][j]*z[j];let rhs=2*factors.reduce((s,g)=>s+g.reduce((v,x,i)=>v+x*z[i],0)**2,0);maxerr=Math.max(maxerr,Math.abs(lhs-rhs));if(lhs!==rhs||lhs<0)throw Error("quadratic identity");}
  const targetUpper=-2.25+.42*3,lip=2*21*1.02*100+21*100+21*.01*3,lower=-targetUpper/lip;
  if(!(lower>1/7000))throw Error("constant");
  return {exact_gram_entries:entries,integer_quadratic_checks:500,max_integer_error:maxerr,target_functional:value16/16,operator_norm_sum:bounds.reduce((s,x)=>s+x,0),score_upper:targetUpper,lipschitz_bound:lip,certified_r_times_error:lower,rounded_down:1/7000,status:"PASS"};
})(),null,2));
