function verify(){
 let seed=20261208>>>0;function rnd(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
 const c=(r,i=0)=>[r,i],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],cj=a=>[a[0],-a[1]],sc=(a,s)=>[a[0]*s,a[1]*s],ab=a=>Math.hypot(...a),re=(a,b)=>a[0]*b[0]+a[1]*b[1],phase=()=>{let t=2*Math.PI*rnd();return [Math.cos(t),Math.sin(t)]};
 const G=(p,a,r)=>Math.hypot(ab(a),re(p,a)/r)/Math.hypot(ab(p),r);
 let checks=0, maxIdealRatio=0,maxPerturbRatio=0,maxControlRatio=0,maxRelaxedBoundRatio=0, nearSingularCases=0, maxNRatio=0;
 const test=(q,msg)=>{if(!q)throw Error(msg);checks++};
 const rows=[];
 for(const rho of [.05,.2,.5,.8,.95,.99,.999,.99999,.99999999]){
   const d=1-rho*rho,eps=d*(1-rho)/32,x=rho*eps/d;
   let localMax=0,localBound=0;
   for(let k=0;k<10000;k++){
     let q=rnd(),n=(k%3===0?1:Math.sqrt(rnd())),p=sc(phase(),n*Math.sqrt(q)),m=sc(phase(),n*Math.sqrt(1-q));
     if(k%101===0){p=c(0);m=c(n)}else if(k%103===0){p=c(n);m=c(0)}
     const d0=2*rnd()-1,d1=2*rnd()-1,b=sc(phase(),rnd()),op=Math.abs((d0+d1)/2)+Math.hypot((d0-d1)/2,ab(b));
     const alpha=mul(c(0,-1),add(sc(p,d0),mul(b,m))),mp=mul(c(0,-1),add(mul(cj(b),p),sc(m,d1)));
     test(Math.abs(re(p,alpha)+re(m,mp))<1e-12,"tangent");
     const lam=rho*(k%2===0?1:rnd()),E=ab(p)**2+Math.max(0,1-ab(m)**2-ab(p)**2)*(k%2===0?1:rnd()),rl=Math.sqrt(1-lam*lam*E),pa=sc(p,lam),aa=sc(alpha,lam);
     const ideal=G(pa,aa,rl),rD=Math.sqrt(rl*rl-2*rho*eps-(rho*eps)**2),pD=add(pa,sc(phase(),rho*eps)),actual=G(pD,aa,rD);
     test(ideal<=lam*op+1e-12,"ideal scaling");test(rD>0,"positive memory");test(actual<=(1+16*x)*ideal+2e-12,"multiplicative perturbation");test(actual<=op+2e-12,"physical cap");
     if(ideal>1e-16)maxPerturbRatio=Math.max(maxPerturbRatio,actual/ideal);
     if(lam*op>1e-16)maxIdealRatio=Math.max(maxIdealRatio,ideal/(lam*op));
     maxControlRatio=Math.max(maxControlRatio,actual/op);localMax=Math.max(localMax,actual/op);localBound=Math.max(localBound,actual/(rho*(1+16*x)*op));
     maxRelaxedBoundRatio=Math.max(maxRelaxedBoundRatio,actual/(rho*(1+16*x)*op));
     if(rho>.999)nearSingularCases++;
   }
   rows.push({rho,epsilon:eps,analyticRatioBound:rho*(1+16*x),maxTestedRatio:localMax,maxTestedOverBound:localBound});
 }
 // Exact rational Cantor moment recurrence and monic Gram-Schmidt.
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a||1n};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b};const d=gcd(a,b);return [a/d,b/d]};
 const qa=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),qm=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),qd=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),qn=a=>Q(-a[0],a[1]),qs=(a,b)=>qa(a,qn(b)),st=a=>`${a[0]}/${a[1]}`,eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 function bin(n,k){let b=1n;for(let j=1;j<=k;j++)b=b*BigInt(n-j+1)/BigInt(j);return b}
 const moments=[Q(1)];
 for(let k=1;k<=24;k++){
    let s=Q(0);for(let j=0;j<k;j++)if((k-j)%2===0)s=qa(s,qm(Q(bin(k,j)*2n**BigInt(k-j)),moments[j]));
    moments.push(qd(s,Q(3n**BigInt(k)-1n)));
 }
 test(eq(moments[2],Q(1,2)),"Cantor m2");test(eq(moments[4],Q(7,20)),"Cantor m4");for(let j=1;j<25;j+=2)test(eq(moments[j],Q(0)),"symmetry");
 function inner(a,b){let s=Q(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)s=qa(s,qm(qm(a[i],b[j]),moments[i+j]));return s}
 const pol=[],hs=[],bonds=[];
 for(let n=0;n<=11;n++){
    let p=Array.from({length:n+1},(_,i)=>Q(i===n?1:0));
    for(let j=0;j<n;j++){let ratio=qd(inner(p,pol[j]),hs[j]);for(let k=0;k<pol[j].length;k++)p[k]=qs(p[k],qm(ratio,pol[j][k]));}
    for(let j=0;j<n;j++)test(eq(inner(p,pol[j]),Q(0)),"exact orthogonality");
    let h=inner(p,p);test(h[0]>0n,"positive Gram norm");test(eq(inner(p,[Q(0),...p]),Q(0)),"zero diagonal");pol.push(p);hs.push(h);
    if(n)bonds.push(st(qd(h,hs[n-1])));
 }
 return {status:"PASS",checks,tangentCases:90000,nearSingularCases,maxIdealRatio,maxPerturbRatio,maxControlRatio,maxRelaxedBoundRatio,rows,cantor:{moments:moments.slice(0,11).map(st),firstSquaredBonds:bonds.slice(0,6),positiveOrthogonalNorms:hs.length},scope:"Deterministic floating-point adversarial local tangent comparisons and exact rational Cantor moments/Gram-Schmidt. Does not simulate infinite damping or execute the full compact upper solver; no independent proof."}
}
console.log(JSON.stringify(verify(),null,2));
