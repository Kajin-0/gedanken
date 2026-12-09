// Deterministic spectral, SLD and root-fidelity identity diagnostics.
console.log(JSON.stringify((function verify(){
 let seed=20261208;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296*2-1;};
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),add=(a,b)=>a.map((x,i)=>x+b[i]),norm=a=>Math.sqrt(dot(a,a)),outer=(a,b)=>a.map(x=>b.map(y=>x*y)),I=[[1,0],[0,1]],E=[[1,0],[0,0]],D=[[2,0],[0,1]],c=1/3;
 const mul=(a,s)=>a.map(row=>row.map(x=>x*s)),plus=(a,b)=>a.map((row,i)=>row.map((x,j)=>x+b[i][j])),tr=a=>a[0][0]+a[1][1],det=a=>a[0][0]*a[1][1]-a[0][1]*a[1][0],bil=(u,A,v)=>dot(u,A.map(row=>dot(row,v))),trprod=(A,B)=>A.reduce((s,row,i)=>s+row.reduce((t,x,j)=>t+x*B[j][i],0),0);
 function blocks(v,h,good){
  const s=dot(v,v), ds=2*dot(v,h),P=outer(v,v),dP=plus(outer(v,h),outer(h,v));
  return good?[[mul(E,c*s),mul(E,c*ds),true,false],[plus(mul(I,s),P),plus(mul(I,ds),dP),false,true]]:[[mul(P,c),mul(dP,c),true,true],[mul(D,s),mul(D,ds),false,false]];
 }
 function qfi(v,h,good){let q=0;if(norm(v)===0)return 0;for(const [A,B,rankone,rot] of blocks(v,h,good)){
   let u=rot?v.map(x=>x/norm(v)):[1,0],w=[-u[1],u[0]],vs=[u,w],l=[bil(u,A,u),rankone?0:bil(w,A,w)];
   for(let i=0;i<2;i++)for(let j=0;j<2;j++)if(l[i]+l[j]>0)q+=2*bil(vs[i],B,vs[j])**2/(l[i]+l[j]);
 }return q;}
 function fid(v,w,good){const A=blocks(v,[0,0],good),B=blocks(w,[0,0],good);return A.reduce((s,[X,,rankone],i)=>s+Math.sqrt(Math.max(0,trprod(X,B[i][0])+2*Math.sqrt(rankone?0:Math.max(0,det(X)*det(B[i][0]))))),0);}
 let qerr=0,serr=0,ferr=0,quarticMax=0,zero=0,checks=0;
 for(let i=0;i<1200;i++){
  let v=[rnd(),rnd()],w=[rnd(),rnd()],h=[rnd(),rnd()];if(i%20===0)v=[0,0];if(i%17===0)w=[0,0];
  let a=qfi(v,h,true),b=qfi(v,h,false);qerr=Math.max(qerr,Math.abs(a-b));if(Math.abs(a-b)>1e-10)throw Error("QFI");
  for(let j=0;j<2;j++){const X=blocks(v,h,true)[j][0],Y=blocks(v,h,false)[j][0];serr=Math.max(serr,Math.abs(tr(X)-tr(Y)),Math.abs(det(X)-det(Y)));if(Math.abs(tr(X)-tr(Y))>1e-10||Math.abs(det(X)-det(Y))>1e-10)throw Error("spectrum");}
  let s=norm(v)*norm(w),x=s===0?0:Math.min(1,Math.abs(dot(v,w))/s),pred=s*8*(1-x)**2/(9*(Math.sqrt(8+x*x)+(8+x)/3));
  let measured=fid(v,w,true)-fid(v,w,false);ferr=Math.max(ferr,Math.abs(pred-measured));if(Math.abs(pred-measured)>1e-10||measured< -1e-10)throw Error("fidelity");
  if(s===0)zero++;checks++;
 }
 // Exact rational identity after clearing denominator.
 let exact=0;for(let j=0n;j<=1000n;j++){let n=1000n;if(9n*(8n*n*n+j*j)-(8n*n+j)**2n!==8n*(n-j)**2n)throw Error("identity");exact++;}
 for(let theta of [.001,.002,.01,.02,.05,.1,.2]){let x=Math.cos(theta);let gap=8*(1-x)**2/(9*(Math.sqrt(8+x*x)+(8+x)/3));let rat=gap/theta**4;if(rat>1/20)throw Error("quartic");quarticMax=Math.max(quarticMax,rat);}
 return {matrix_cases:checks,zero_endpoint_cases:zero,exact_rational_identity_cases:exact,local_angle_cases:7,max_sld_qfi_difference:qerr,max_spectral_trace_determinant_difference:serr,max_root_fidelity_gap_residual:ferr,max_gap_over_angle_fourth:quarticMax,analytic_small_angle_limit:1/27,regularized_choi_witness:-117/80,status:"PASS"};
})(),null,2));
