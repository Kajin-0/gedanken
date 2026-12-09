function verify(){
 const z=(a=0,b=0)=>[a,b],add=(a,b)=>z(a[0]+b[0],a[1]+b[1]),sc=(a,s)=>z(a[0]*s,a[1]*s),mul=(a,b)=>z(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]),cj=a=>z(a[0],-a[1]),abs=a=>Math.hypot(...a),dot=(a,b)=>a.reduce((s,v,i)=>add(s,mul(cj(v),b[i])),z()),n2=a=>dot(a,a)[0],va=(a,b)=>a.map((v,i)=>add(v,b[i])),vs=(a,s)=>a.map(v=>sc(v,s));
 let seed=20261208,checks=0,maxIdentity=0,maxBudgetError=0,maxQuietRatio=0,maxCutoffRatio=0,maxCrossRatio=0,maxDuhamel=0;
 const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const test=(x,label)=>{if(!x)throw Error("diagnostic failure "+label);checks++};
 for(let k=0;k<120;k++){
 const gamma=.4+2*rnd(),eta=k%2===0?0:.6+1.4*rnd(),a=.25+.7*rnd(),b=.3+.6*rnd(),n=4,L=6+3*rnd(),N=600,dt=L/N,M=400,Wn=40,T=M*dt,W=Wn*dt;
 const U=Array.from({length:N},()=>z(2*rnd()-1,2*rnd()-1));
 const gen=(v,K,rev)=>[add(mul(z(0,-1),add(sc(v[1],a),mul(K,v[3]))),sc(v[0],(rev?1:-1)*gamma/2)),add(mul(z(0,-1),add(sc(v[0],a),sc(v[2],b))),sc(v[1],(rev?1:-1)*eta/2)),add(mul(z(0,-1),sc(v[1],b)),sc(v[2],(rev?1:-1)*eta/2)),mul(z(0,-1),mul(cj(K),v[0]))];
 const step=(v,h,K,rev)=>{const x=gen(v,K,rev),y=gen(va(v,vs(x,h/2)),K,rev),q=gen(va(v,vs(y,h/2)),K,rev),w=gen(va(v,vs(q,h)),K,rev);return va(v,vs(va(va(x,vs(y,2)),va(vs(q,2),w)),h/6))};
 let init=[z(rnd()-.5,rnd()-.5),z(rnd()-.5,rnd()-.5),z(rnd()-.5,rnd()-.5),z()];init=vs(init,1/Math.sqrt(n2(init)));
 const f=[init],rv=Array(N+1);rv[N]=[z(),z(),z(),z(1)];
 for(let i=0;i<N;i++)f.push(step(f[i],dt,U[i],false));
 for(let i=N-1;i>=0;i--)rv[i]=step(rv[i+1],-dt,U[i],true);
 const en=(v,l,h)=>{let s=0;for(let i=l;i<h;i++)s+=dt*(abs(v[i][0])**2+abs(v[i+1][0])**2)/2;return s};
 const E=en(f,0,N),Er=en(rv,0,N);
 maxBudgetError=Math.max(maxBudgetError,gamma*E-1,gamma*Er-1);
 test(gamma*E<=1+1e-4&&gamma*Er<=1+1e-4,"port budgets");
 let best=Infinity,j=M;for(let i=M/2;i<=M;i++){const obj=abs(f[i][0])**2+en(f,i-Wn,i)/W;if(obj<best){best=obj;j=i}}
 maxQuietRatio=Math.max(maxQuietRatio,best*gamma*T/4);test(best<=4/(gamma*T)+1e-5,"quiet sample");
 const V=(s,q)=>[sc(add(sc(q[0],Math.cos(b*s)),mul(z(0,-Math.sin(b*s)),q[1])),Math.exp(-eta*s/2)),sc(add(mul(z(0,-Math.sin(b*s)),q[0]),sc(q[1],Math.cos(b*s))),Math.exp(-eta*s/2))];
 // Check forward Duhamel at selected cut, composite trapezoid.
 const q0=init.slice(1,3),qfree=V(j*dt,q0);let old=[z(),z()],recent=[z(),z()];
 for(let i=0;i<j;i++){
  const x0=V((j-i)*dt,[sc(f[i][0],a),z()]),x1=V((j-i-1)*dt,[sc(f[i+1][0],a),z()]);
  const x=vs(va(x0,x1),dt/2).map(v=>mul(z(0,-1),v));if(i<j-Wn)old=va(old,x);else recent=va(recent,x);
 }
 const qpred=va(qfree,va(old,recent)),qerr=Math.sqrt(n2(va(qpred,vs(f[j].slice(1,3),-1))));maxDuhamel=Math.max(maxDuhamel,qerr);test(qerr<.001,"forward Duhamel");
 const rr=rv[j].slice(1,3),tail=abs(dot(rr,f[j].slice(1,3))),crossOld=abs(dot(rr,old)),crossRecent=abs(dot(rr,recent));
 // Analytic upper bounds on kernel integrals over [0,L]; infinite if eta=0, finite L sufficient for this diagnostic.
 const K0=eta>0?2*a*a/eta*(1-Math.exp(-eta*L/2)):a*a*L;
 const KW=eta>0?2*a*a/eta*(Math.exp(-eta*W/2)-Math.exp(-eta*L/2)):a*a*(L-W);
 const fTail=eta>0?a*Math.sqrt(n2(q0)*(Math.exp(-eta*j*dt)-Math.exp(-eta*L))/eta):a*Math.sqrt(n2(q0)*(L-j*dt));
 const oldBd=KW/gamma,recentBd=K0*Math.sqrt(en(f,j-Wn,j)/gamma),bdTail=fTail/Math.sqrt(gamma)+oldBd+recentBd;
 maxCrossRatio=Math.max(maxCrossRatio,crossOld/Math.max(oldBd,1e-12),crossRecent/Math.max(recentBd,1e-12));
 test(crossOld<=oldBd+.001&&crossRecent<=recentBd+.001,"cross estimate");test(tail<=bdTail+.001,"tail estimate");
 const cap=abs(f[N][3]),prefix=Math.max(...f.slice(0,M+1).map(v=>abs(v[3])));
 const resid=abs(add(dot(rv[j],f[j]),sc(f[N][3],-1)));maxIdentity=Math.max(maxIdentity,resid);test(resid<1e-6,"reciprocity");
 const ft2=eta>0?a*Math.sqrt(n2(q0)*(Math.exp(-eta*T/2)-Math.exp(-eta*L))/eta):a*Math.sqrt(n2(q0)*(L-T/2));
 const err=2/Math.sqrt(gamma*T)+ft2/Math.sqrt(gamma)+KW/gamma+2*K0/gamma*Math.sqrt(W/T);
 test(cap<=prefix+err+.002,"finite horizon bound");maxCutoffRatio=Math.max(maxCutoffRatio,Math.max(0,cap-prefix)/err);
 }
 // elementary bound for Fourier transform of semicircle: use Simpson in theta (smooth)
 let maxBesselRatio=0;for(let j=0;j<100;j++){let x=Math.exp(Math.log(1)+j*Math.log(1000)/99),N=24000,s=0;for(let i=0;i<=N;i++){let th=Math.PI*i/N;s+=(i===0||i===N?1:i%2?4:2)*Math.cos(x*Math.cos(th))*Math.sin(th)**2}s*=2/(3*N);let ratio=Math.abs(s)*x**1.5/5;maxBesselRatio=Math.max(maxBesselRatio,ratio);test(ratio<=1+1e-6,"semicircle bound")}
 return {status:"PASS",seed:20261208,cases:120,losslessTailCases:60,dampedTailCases:60,semicircleCases:100,checks,maxIdentity,maxBudgetError,maxQuietRatio,maxCutoffRatio,maxCrossRatio,maxDuhamel,maxBesselRatio,scope:"finite 3-site plus memory RK4 and trapezoid, finite-interval kernel bounds for lossless tails; semicircle Simpson diagnostics; not certified integration or infinite-chain optimal control"};
}
console.log(JSON.stringify(verify(),null,2));
