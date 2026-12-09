// Boundary observability: deterministic finite Pauli-space checks, seed 20261209.
console.log(JSON.stringify((function verify(){
 let seed=20261209;const rng=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
 const norm=x=>Math.sqrt(x.reduce((s,v)=>s+v*v,0)), cn=x=>Math.hypot(norm(x[0]),norm(x[1])),dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
 const map=(x,f)=>[x[0].map(f),x[1].map(f)],sub=(x,y)=>[x[0].map((v,i)=>v-y[0][i]),x[1].map((v,i)=>v-y[1][i])],add=(x,y)=>[x[0].map((v,i)=>v+y[0][i]),x[1].map((v,i)=>v+y[1][i])],scale=(x,t)=>map(x,v=>t*v);
 const cp=(x,k)=>map(x,(v,i)=>i<k?v:0),cq=(x,k)=>map(x,(v,i)=>i>=k?v:0);
 const iw=(x,w)=>[x[1].map(v=>-w*v),x[0].map(v=>w*v)];
 let cases=0,cutChecks=0,rankChecks=0,weightChecks=0,schurChecks=0,maxIntertwinerRatio=0,maxCrossError=0,maxResidualViolation=0,maxSchurViolation=0,maxRankViolation=0,minFloorRatio=Infinity,maxWeightRatio=0;
 for(const n of [2,3,4,5])for(const J of [[.5,.5,1],[1,-.7,.23],[.1,1.5,-.8]]){
  const N=4**n,pows=Array.from({length:n+1},(_,i)=>4**i),h=J.reduce((s,x)=>s+Math.abs(x),0),c=2*h,b=2*Math.SQRT2*Math.min(...J.map(Math.abs)),weights=new Float64Array(N),dst=[],coef=[];
  for(let k=0;k<N;k++)for(let j=0;j<n;j++)if(Math.floor(k/pows[j])%4)weights[k]++;
  for(let j=0;j<n-1;j++)for(let a=1;a<=3;a++){
   let d=new Int32Array(N),v=new Float64Array(N);
   for(let k=0;k<N;k++){let p=Math.floor(k/pows[j])%4,q=Math.floor(k/pows[j+1])%4,ap=p!==0&&p!==a,aq=q!==0&&q!==a;if(ap===aq)continue;let o=ap?p:q,sign=(o-a+3)%3===1?1:-1;d[k]=k+((p^a)-p)*pows[j]+((q^a)-q)*pows[j+1];v[k]=-2*J[a-1]*sign;}
   dst.push(d);coef.push(v);
  }
  const row=new Float64Array(N),col=new Float64Array(N);
  for(let z=0;z<dst.length;z++)for(let k=0;k<N;k++)if(coef[z][k]){let l=dst[z][k],v=Math.abs(coef[z][k])/(weights[k]+1);if(Math.abs(weights[k]-weights[l])!==1)throw Error("weight step");row[l]+=v;col[k]+=v;}
  for(let k=0;k<N;k++){maxSchurViolation=Math.max(maxSchurViolation,row[k]-2*c,col[k]-2*c);if(row[k]>2*c+1e-12||col[k]>2*c+1e-12)throw Error("Schur");schurChecks+=2;}
  function K(x){return x.map(a=>{let y=new Float64Array(N);for(let z=0;z<dst.length;z++)for(let k=1;k<N;k++)if(coef[z][k]&&a[k])y[dst[z][k]]+=coef[z][k]*a[k];return y;});}
  function rankHead(r,R){let out=[new Float64Array(N),new Float64Array(N)];for(let z=0;z<R;z++){let v=[new Float64Array([1]),new Float64Array([0])];for(let i=0;i<r;i++){let u0=rng()*2-1,u1=rng()*2-1,w0=rng()*2-1,w1=rng()*2-1;if(i===0){w0=-u1;w1=u0;}let a=Math.hypot(u0,u1),d=Math.hypot(w0,w1);u0/=a;u1/=a;w0/=d;w1/=d;let re=[w0*u0+w1*u1,w0*u1+w1*u0,0,w0*u0-w1*u1].map(t=>t/Math.SQRT2),im=[0,0,w1*u0-w0*u1,0].map(t=>t/Math.SQRT2),l=v[0].length,next=[new Float64Array(4*l),new Float64Array(4*l)];for(let j=0;j<4;j++)for(let k=0;k<l;k++){next[0][j*l+k]=v[0][k]*re[j]-v[1][k]*im[j];next[1][j*l+k]=v[0][k]*im[j]+v[1][k]*re[j];}v=next;}let s=2*rng()-1;for(let k=0;k<v[0].length;k++){out[0][k]+=s*v[0][k];out[1][k]+=s*v[1][k];}}out[0][0]=out[1][0]=0;return out;}
  for(let r=1;r<n;r++)for(let trial=0;trial<24;trial++){
   let gamma=[.05,1,20,200][trial%4],w=(2*rng()-1)*10*c*n,D=new Float64Array(N);
   for(let k=0;k<N;k++)for(let j=r;j<n;j++)if(Math.floor(k/pows[j])%4)D[k]+=gamma;
   let R=1+trial%4,mode=trial%3,kcap=1+trial%Math.min(3,n),A;
   if(mode===0){A=rankHead(r,R);let s=10**(-1-trial%7);for(let j=pows[r];j<N;j++){A[0][j]=s*(rng()*2-1)/Math.sqrt(N);A[1][j]=s*(rng()*2-1)/Math.sqrt(N);}}
   else{A=[new Float64Array(N),new Float64Array(N)];for(let j=1;j<N;j++)if(mode!==1||weights[j]<=kcap){let s=j<pows[r]?1:10**(-trial%8);A[0][j]=s*(2*rng()-1);A[1][j]=s*(2*rng()-1);}}
   A=scale(A,1/cn(A));let KA=K(A),weighted=map(A,(v,i)=>v*(weights[i]+1)),kn=cn(KA),wn=cn(weighted);if(kn>2*c*wn+1e-10)throw Error("weight");maxWeightRatio=Math.max(maxWeightRatio,kn/(2*c*wn));weightChecks++;
   let f=sub(sub(KA,map(A,(v,i)=>v*D[i])),iw(A,w)),e=cn(f),qr=cn(cq(A,pows[r]));
   for(let j=1;j<=r;j++){
    let B=cp(A,pows[j]),Z=cq(A,pows[j]),q=cn(Z),CB=cq(K(B),pows[j]),khB=cp(K(B),pows[j]),E=sub(cq(K(CB),pows[j]),cq(K(khB),pows[j])),cnB=cn(B),cbn=cn(CB),a2=cn(cp(cq(A,pows[j-1]),pows[j]))**2;
    let exact=0;for(let k=pows[j-1];k<pows[j];k++){let p=Math.floor(k/pows[j-1])%4;exact+=4*J.reduce((s,v,i)=>s+(i+1!==p?v*v:0),0)*(A[0][k]**2+A[1][k]**2);}
    maxCrossError=Math.max(maxCrossError,Math.abs(cbn*cbn-exact));if(Math.abs(cbn*cbn-exact)>1e-10)throw Error("cross");
    maxIntertwinerRatio=Math.max(maxIntertwinerRatio,cn(E)/(5*c*c*Math.max(cnB,1e-30)));if(cn(E)>5*c*c*cnB+1e-10)throw Error("intertwiner");
    let gj=j===r?gamma:0,bound=2*c*e+(6*c*c+gj*c)*q;maxResidualViolation=Math.max(maxResidualViolation,cbn*cbn-bound);if(cbn*cbn>bound+1e-10||b*b*a2>cbn*cbn+1e-10)throw Error("residual");
    cutChecks++;
   }
   let m=r;
   if(mode===0){m=Math.min(r,Math.ceil(Math.log2(2*R)));let q=cn(cq(A,pows[r-m]));maxRankViolation=Math.max(maxRankViolation,.5-q*q);if(q*q<.5-1e-10)throw Error("rank projection");rankChecks++;}
   const L0=2*(1+6*c*c/(b*b)),Lr=L0+2*gamma*c/(b*b),logFloor=Math.log(gamma/4)-2*Math.log(Lr)-2**m*Math.log(2)-2*(2**m-2)*Math.log(L0);
   let erank=Math.min(c,c*c/gamma,Math.exp(logFloor));
   let B=mode===1?4*c*(kcap+2):2*c*(r+1),P=(1+B/b)**(m-1)*(1+(B+gamma)/b),elinear=gamma/(8*P*P),floor=Math.max(erank,elinear);
   if(e<floor-1e-12)throw Error("floor");minFloorRatio=Math.min(minFloorRatio,e/floor);cases++;
  }
 }
 return {configurations:cases,local_cut_checks:cutChecks,rank_limited_configurations:rankChecks,weighted_norm_checks:weightChecks,schur_row_column_checks:schurChecks,max_intertwiner_ratio:maxIntertwinerRatio,max_crossing_squared_error:maxCrossError,max_positive_residual_violation:maxResidualViolation,max_positive_schur_violation:maxSchurViolation,max_positive_rank_violation:maxRankViolation,max_weighted_norm_ratio:maxWeightRatio,min_sampled_residual_over_floor:minFloorRatio,status:"PASS"};
})(),null,2));
