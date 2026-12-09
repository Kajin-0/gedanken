function verify(){
 let seed=20261208, checks=0,maxScaleRatio=0,maxPerturbRatio=0,edgeCases=0;
 const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const test=(q,l)=>{if(!q)throw Error(l);checks++};
 const dot=(a,b)=>a[0]*b[0]+a[1]*b[1],norm=a=>Math.hypot(...a),scale=(a,s)=>a.map(v=>v*s),add=(a,b)=>a.map((v,i)=>v+b[i]),mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],cj=a=>[a[0],-a[1]],mi=a=>[a[1],-a[0]],rand=()=>[2*rnd()-1,2*rnd()-1];
 const G=(p,a,r)=>Math.hypot(norm(a),dot(p,a)/r)/Math.hypot(norm(p),r);
 for(let i=0;i<12000;i++){
   let p=rand(),m=rand();let y=Math.hypot(norm(p),norm(m));const size=i%7===0?1:i%7===1?1e-10:rnd();p=scale(p,size/y);m=scale(m,size/y);
   if(i%13===0){m=[0,0];p=scale(p,1/Math.max(1,norm(p)));edgeCases++}
   if(i%17===0){p=[0,0];m=scale(m,1/Math.max(1,norm(m)));edgeCases++}
   let a=2*rnd()-1,d=2*rnd()-1,c=rand(),K=Math.abs((a+d)/2)+Math.hypot((a-d)/2,norm(c));
   let alpha=mi(add(scale(p,a),mul(c,m))),mp=mi(add(mul(cj(c),p),scale(m,d)));
   let rho=i%11===0?1-1e-9:.01+.989*rnd(),lambda=i%5===0?rho:rho*rnd(),h=Math.sqrt(1-rho*rho)/2,gamma=10**(-4+8*rnd());
   const E=1-dot(m,m)-rnd()*Math.max(0,1-dot(m,m)-dot(p,p)),rl=Math.sqrt(1-lambda*lambda*E);
   let pp=scale(p,lambda),aa=scale(alpha,lambda),g0=G(pp,aa,rl),gB=lambda*K;
   test(Math.abs(dot(p,alpha)+dot(m,mp))<1e-13,"real tangent");
   test(g0<=gB+1e-11,"scaled generator");if(gB>1e-12)maxScaleRatio=Math.max(maxScaleRatio,g0/gB);
   let eps=Math.min(1e-3,h*h/(rho*Math.sqrt(1+gamma)))*(.01+.98*rnd()),delta=rho*Math.sqrt(1+gamma)*eps;
   const z=scale(rand(),eps/Math.sqrt(2)),rd=Math.sqrt(Math.max(0,rl*rl-(2*delta+delta*delta)*rnd())),pd=add(pp,scale(z,-rho)),ad=add(aa,scale(z,rho*gamma/2));
   const C1=2*rho/(h*h)+(1/(h*h*h)+1/(h*h))*3*rho*Math.sqrt(1+gamma)/(2*h),C2=rho*gamma/(2*h);
   const gp=G(pd,ad,rd),major=C1*eps*K+C2*norm(z);
   test(rd>=h,"memory lower");test(gp<=g0+major+1e-9,"explicit perturbation");
   maxPerturbRatio=Math.max(maxPerturbRatio,Math.max(0,gp-g0)/Math.max(major,1e-100));
 }
 // Exact rational finite-cylinder coverage by partition into endpoints and intervening cells.
 // Coordinates represented on an integer lattice; doubled representatives avoid floats.
 function covered(dim,lo,hi,boxes){
   const reps=Array.from({length:dim},(_,i)=>{
     const s=[...new Set([lo,hi,...boxes.flatMap(b=>b[i]||[]).filter(x=>x>=lo&&x<=hi)])].sort((a,b)=>a-b),v=[];
     for(let j=0;j<s.length;j++){v.push(2*s[j]);if(j+1<s.length)v.push(s[j]+s[j+1])}return v;
   });
   let cells=0;function walk(pt){if(pt.length===dim){cells++;return boxes.some(b=>pt.every((x,i)=>!b[i]||(2*b[i][0]<x&&x<2*b[i][1])))}return reps[pt.length].every(x=>walk([...pt,x]));}
   return {ok:walk([]),cells};
 }
 const covers=[
  {d:1,b:[ [[-1,6]],[[4,11]] ],want:true},
  {d:1,b:[ [[-1,5]],[[5,11]] ],want:false}, // uncovered singleton at 5
  {d:1,b:[ [[0,11]] ],want:false}, // uncovered left endpoint
  {d:2,b:[ [[-1,6],null],[[4,11],[-1,6]],[[4,11],[4,11]] ],want:true},
  {d:2,b:[ [[-1,5],null],[[5,11],null],[null,[-1,5]],[null,[5,11]] ],want:false}, // isolated missing point
  {d:3,b:[ [null,[-1,6],null],[null,[4,11],[-1,6]],[null,[4,11],[4,11]] ],want:true},
  {d:3,b:[ [null,[-1,5],null],[null,[5,11],null],[null,null,[-1,5]],[null,null,[5,11]] ],want:false}
 ];
 let coverCells=0;for(const c of covers){let x=covered(c.d,0,10,c.b);test(x.ok===c.want,"strict cylinder cover");coverCells+=x.cells}
 for(let i=0;i<200;i++){let n=2+Math.floor(rnd()*7),k=2+Math.floor(rnd()*7),d=2,boxes=[];for(let a=0;a<n;a++)for(let b=0;b<k;b++)boxes.push([[a*10-1,(a+1)*10+1],[b*10-1,(b+1)*10+1]]);let max=Math.min(n,k)*10;let x=covered(d,0,max,boxes);test(x.ok,"overlapping tiled cover");coverCells+=x.cells}
 return {status:"PASS",seed:20261208,checks,tangentCases:12000,zeroComponentCases:edgeCases,maxScaleRatio,maxPerturbRatio,exactCylinderCases:207,representativeCellsVisited:coverCells,scope:"floating point adversarial tangent/scale perturbation with extreme gamma and rho, exact integer finite-cylinder coverage including missing endpoints/singletons; not execution of A52 infinite compactness search or independent proof"};
}
console.log(JSON.stringify(verify(),null,2));
