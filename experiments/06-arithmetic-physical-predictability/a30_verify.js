function verify(){
 let seed=20261208;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const z=(n,m)=>Array.from({length:n},()=>Array(m).fill(0)),I=n=>z(n,n).map((r,i)=>r.map((_,j)=>+(i===j))),tr=A=>A[0].map((_,j)=>A.map(r=>r[j])),mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((v,x,k)=>v+x*B[k][j],0))),add=(A,B,c=1)=>A.map((r,i)=>r.map((v,j)=>v+c*B[i][j])),sc=(A,c)=>A.map(r=>r.map(x=>x*c)),err=(A,B)=>Math.max(...A.flatMap((r,i)=>r.map((v,j)=>Math.abs(v-B[i][j])))),frob=A=>Math.sqrt(A.flat().reduce((a,v)=>a+v*v,0));
 const inv=A=>{let n=A.length,X=A.map((r,i)=>[...r,...I(n)[i]]);for(let j=0;j<n;j++){let k=j;for(let l=j+1;l<n;l++)if(Math.abs(X[l][j])>Math.abs(X[k][j]))k=l;[X[j],X[k]]=[X[k],X[j]];let d=X[j][j];if(Math.abs(d)<1e-8)throw Error("singular");X[j]=X[j].map(v=>v/d);for(let l=0;l<n;l++)if(l!==j){let d=X[l][j];X[l]=X[l].map((v,k)=>v-d*X[j][k]);}}return X.map(r=>r.slice(n))};
 let gram=0,unitary=0,columns=0,source=0,checks=0,peakRatio=0;const test=(v,tol)=>{if(v>tol)throw Error(`error ${v} > ${tol}`);checks++};
 for(let k=0;k<24;k++){
  const n=4,d=1+k%3,m=n+d,N=6,dt=.005,end=N+.5,width=.4,w1=.4+rnd(),w2=.4+rnd(),port=t=>[[Math.cos(w1*t)/Math.sqrt(2)],[Math.sin(w1*t)/Math.sqrt(2)],[Math.cos(w2*t)/Math.sqrt(2)],[Math.sin(w2*t)/Math.sqrt(2)]];
  const coeff=Array.from({length:N},()=>[Array.from({length:d},()=>rnd()*2-1)]);const norm=coeff.reduce((s,v)=>s+frob(v),0);for(let j=0;j<N;j++)coeff[j]=sc(coeff[j],.65/norm);
  const a=t=>{let j=Math.round(t)-1,v=t-j-1;return j>=0&&j<N&&Math.abs(v)<width/2?sc(coeff[j],(1+Math.cos(2*Math.PI*v/width))/width):z(1,d)};
  let y=[z(n,d),I(d),I(m)],t=end;
  const deriv=(t,[S,M,W])=>{const e=port(t),A=a(t),B=sc(mul(A,inv(M)),-1),EB=mul(e,B),G=[...z(n,n).map((r,i)=>[...r,...EB[i]]),...sc(tr(EB),-1).map(r=>[...r,...Array(d).fill(0)])];return [sc(mul(e,A),-1),sc(mul(tr(B),mul(tr(e),S)),-1),mul(G,W)]};
  const combine=(y,k,c)=>y.map((x,i)=>add(x,k[i],c));
  while(t>1e-10){let h=-Math.min(dt,t),k1=deriv(t,y),k2=deriv(t+h/2,combine(y,k1,h/2)),k3=deriv(t+h/2,combine(y,k2,h/2)),k4=deriv(t+h,combine(y,k3,h));y=y.map((x,i)=>add(x,add(add(k1[i],k2[i],2),add(sc(k3[i],2),k4[i])),h/6));t+=h;let [S,M,W]=y;let g=err(add(mul(tr(S),S),mul(tr(M),M)),I(d));gram=Math.max(gram,g);let u=err(mul(tr(W),W),I(m));unitary=Math.max(unitary,u);let c=err(W.map(r=>r.slice(n)),[...S,...M]);columns=Math.max(columns,c);let B=sc(mul(a(t),inv(M)),-1),aNorm=frob(a(t));if(aNorm>1e-12)peakRatio=Math.max(peakRatio,frob(B)*Math.sqrt(1-.65**2)/aNorm);test(g,2e-6);test(u,2e-6);test(c,2e-6);}
  const target=z(n,d);let exact=target;for(let j=0;j<N;j++){let integral=z(n,d),h=width/1000;for(let i=0;i<1000;i++){let t=j+1-width/2+(i+.5)*h;integral=add(integral,mul(port(t),a(t)),h)}exact=add(exact,integral)}const e=err(y[0],exact);source=Math.max(source,e);test(e,2e-6);
 }
 return {status:"PASS",seed:20261208,cases:24,checks,maxGramError:gram,maxFullUnitaryError:unitary,maxReverseColumnError:columns,maxSourceIntegralError:source,maxPeakBoundRatio:peakRatio,scope:"real rotating-port finite-dimensional ODE diagnostics, not construction or numerical validation of infinite spectral witness"};
}
console.log(JSON.stringify(verify(),null,2));
