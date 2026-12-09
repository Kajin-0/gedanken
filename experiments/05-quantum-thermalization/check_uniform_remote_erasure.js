// Deterministic Pauli-space residual and finite Zeno diagnostics.
console.log(JSON.stringify((function verify(){
let seed=20261208;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
const norm=x=>Math.sqrt(x.reduce((s,v)=>s+v*v,0)),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
function chain(n,r,J,gamma){
 const N=4**n,pows=Array.from({length:n+1},(_,i)=>4**i),h=J.reduce((s,x)=>s+Math.abs(x),0),b=2*Math.SQRT2*Math.min(...J.map(Math.abs));
 const dest=[],coef=[],D=new Float64Array(N);
 for(let i=0;i<n-1;i++)for(let a=1;a<=3;a++){
  let ds=new Int32Array(N),cs=new Float64Array(N);
  for(let k=0;k<N;k++){
   let p=Math.floor(k/pows[i])%4,q=Math.floor(k/pows[i+1])%4,ap=p!==0&&p!==a,aq=q!==0&&q!==a;
   if(ap===aq)continue;
   let x=p^a,y=q^a,opp=ap?p:q,sign=(opp-a+3)%3===1?1:-1;
   ds[k]=k+(x-p)*pows[i]+(y-q)*pows[i+1];cs[k]=-2*J[a-1]*sign;
  }
  dest.push(ds);coef.push(cs);
 }
 for(let k=0;k<N;k++)for(let i=r;i<n;i++)if(Math.floor(k/pows[i])%4)D[k]+=gamma;
 function K(x){let y=new Float64Array(N);for(let z=0;z<dest.length;z++){let d=dest[z],c=coef[z];for(let k=1;k<N;k++)if(c[k]&&x[k])y[d[k]]+=c[k]*x[k];}return y;}
 function G(x){let y=K(x);for(let i=0;i<N;i++)y[i]-=D[i]*x[i];return y;}
 function project(x,j){let y=x.slice();y.fill(0,pows[j]);return y;}
 function qnorm(x,j){return norm(x.slice(pows[j]));}
 function evolve(x,t,gen,rate){let steps=Math.max(1,Math.ceil(t*rate/.25)),dt=t/steps;let y=x.slice();for(let s=0;s<steps;s++){let v=y.slice(),out=y.slice();for(let k=1;k<=18;k++){v=gen(v);for(let i=0;i<N;i++){v[i]*=dt/k;out[i]+=v[i];}}y=out;}return y;}
 return {N,pows,h,b,K,G,D,project,qnorm,evolve};
}
let cases=0,inject=0,recurrence=0,zeno=0,maxInjectionError=0,maxProjectionViolation=0,maxRecurrenceViolation=0,maxZenoViolation=0,minZenoNorm=1,minSampledResidualRatio=Infinity;
for(let n of [2,3,4,5])for(let r=1;r<n;r++)for(let J of [[.5,.5,1],[1,-.7,.23],[.1,1.5,-.8]]){
 let gamma=0.1+5*rnd(),{N,pows,h,b,K,G,D,project,qnorm}=chain(n,r,J,gamma),B0=4*h*(r+1),C0=1+B0/b,Cr=1+(B0+gamma)/b,P=C0**(r-1)*Cr,eps0=gamma/(4*P*P);
 for(let t=0;t<12;t++){
  let X=new Float64Array(N),Y=new Float64Array(N);
  for(let i=1;i<N;i++){let scale=i<pows[r]?1:10**(-t/2);X[i]=(2*rnd()-1)*scale;Y[i]=(2*rnd()-1)*scale;}
  let nm=Math.hypot(norm(X),norm(Y));X=X.map(x=>x/nm);Y=Y.map(x=>x/nm);
  let w=(2*rnd()-1)*4*h*(r+1),GX=G(X),GY=G(Y);
  let e=Math.hypot(norm(GX.map((v,i)=>v+w*Y[i])),norm(GY.map((v,i)=>v-w*X[i])));
  if(e+1e-10<eps0)throw Error("resolvent");
  minSampledResidualRatio=Math.min(minSampledResidualRatio,e/eps0);
  let qr=Math.hypot(qnorm(X,r),qnorm(Y,r)),loss=dot(X,X.map((v,i)=>D[i]*v))+dot(Y,Y.map((v,i)=>D[i]*v));
  if(loss+1e-10<gamma*qr*qr||loss>e+1e-10)throw Error("dissipation");
  for(let j=1;j<=r;j++){
   let U=project(X,j),V=project(Y,j),KU=K(U),KV=K(V);
   let out=Math.hypot(norm(KU.slice(pows[j],pows[j+1])),norm(KV.slice(pows[j],pows[j+1]))),exact=0;
   for(let k=pows[j-1];k<pows[j];k++){let p=Math.floor(k/pows[j-1])%4;exact+=4*J.reduce((s,v,i)=>s+(i+1!==p?v*v:0),0)*(X[k]**2+Y[k]**2);}
   maxInjectionError=Math.max(maxInjectionError,Math.abs(out*out-exact));
   if(Math.abs(out*out-exact)>1e-10)throw Error("injection identity");inject++;
   let QX=X.map((v,i)=>v-U[i]),QY=Y.map((v,i)=>v-V[i]),qj=Math.hypot(norm(QX),norm(QY)),layer=Math.hypot(norm(X.slice(pows[j-1],pows[j])),norm(Y.slice(pows[j-1],pows[j]))),l=Math.hypot(norm(K(QX).slice(pows[j],pows[j+1])),norm(K(QY).slice(pows[j],pows[j+1])));
   maxProjectionViolation=Math.max(maxProjectionViolation,l-2*h*(j+1)*qj);
   let bound=e+(2*h*(j+1)+Math.abs(w)+(j===r?gamma:0))*qj;
   maxRecurrenceViolation=Math.max(maxRecurrenceViolation,b*layer-bound);
   if(l>2*h*(j+1)*qj+1e-10||b*layer>bound+1e-10)throw Error("recurrence");recurrence++;
  }
  cases++;
 }
}
for(let n of [2,3,4])for(let r=1;r<n;r++)for(let gamma of [.5,2,10,40]){
 const J=[.5,.5,1],{N,pows,h,K,G,project,qnorm,evolve}=chain(n,r,J,gamma);
 let A=new Float64Array(N);for(let i=1;i<pows[r];i++)A[i]=2*rnd()-1;A=A.map(v=>v/norm(A));
 const head=x=>project(K(project(x,r)),r),t=gamma/(8*h*h);
 const Y=evolve(A,t,G,2*h*(n-1)+gamma*(n-r)),Z=evolve(A,t,head,2*h*Math.max(1,r-1));
 let tail=qnorm(Y,r),diff=norm(project(Y,r).map((v,i)=>v-Z[i])),ny=norm(Y);
 maxZenoViolation=Math.max(maxZenoViolation,tail-2*h/gamma,diff-4*h*h*t/gamma,1-4*h*h*t/gamma-ny);minZenoNorm=Math.min(minZenoNorm,ny);
 if(tail>2*h/gamma+1e-9||diff>4*h*h*t/gamma+1e-9||ny+1e-9<1-4*h*h*t/gamma)throw Error("zeno");
 zeno++;
}
return {resolvent_configurations:cases,crossing_identity_checks:inject,local_recurrence_checks:recurrence,finite_zeno_orbits:zeno,max_crossing_squared_norm_error:maxInjectionError,max_positive_projection_violation:maxProjectionViolation,max_positive_recurrence_violation:maxRecurrenceViolation,max_positive_zeno_violation:maxZenoViolation,min_zeno_endpoint_norm:minZenoNorm,min_sampled_residual_over_certified_floor:minSampledResidualRatio,status:"PASS"};
})(),null,2));
