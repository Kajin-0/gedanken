function verify(){
 let seed=20261208;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),norm=a=>Math.sqrt(dot(a,a)),mix=(a,b,l)=>a.map((v,i)=>l*v+(1-l)*b[i]),sc=(a,l)=>a.map(v=>v*l);
 const cadd=(a,b)=>[a[0]+b[0],a[1]+b[1]],cmul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],conj=a=>[a[0],-a[1]],cscale=(a,s)=>[a[0]*s,a[1]*s],cn=a=>Math.hypot(...a);
 const cost=(x,z,d)=>{let r=1-dot(x,x)-dot(z,z),q=1-dot(z,z);return (dot(d,d)+dot(x,d)**2/r)/q};
 let checks=0,maxConvexRatio=0,maxDualError=0,maxGeneratorError=0,maxSkewError=0,maxCompressionRatio=0,maxScaleRatio=0;
 const test=(ok)=>{if(!ok)throw Error("diagnostic failure");checks++};
 const randVec=n=>Array.from({length:n},()=>2*rnd()-1);
 function state(){let v=randVec(5);v=sc(v,(.02+.965*rnd())/norm(v));return [v.slice(0,2),v.slice(2),randVec(2)]}
 for(let k=0;k<6000;k++){
   const [x,z,d]=state(),[X,Z,D]=state(),l=rnd(),r=1-dot(x,x)-dot(z,z),q=1-dot(z,z),m=Math.sqrt(r),C=cost(x,z,d),Cmix=cost(mix(x,X,l),mix(z,Z,l),mix(d,D,l)),upper=l*C+(1-l)*cost(X,Z,D);
   maxConvexRatio=Math.max(maxConvexRatio,Cmix/upper);test(Cmix<=upper+1e-10);
   let v=d.map((v,i)=>(v+x[i]*dot(x,d)/r)/q);
   let dual=2*dot(v,d)-q*dot(v,v)+dot(x,v)**2;
   maxDualError=Math.max(maxDualError,Math.abs(dual-C));test(Math.abs(dual-C)<1e-9*Math.max(1,C));
   const rho=.01+.98*rnd(),scaled=cost(sc(x,rho),sc(z,rho),sc(d,rho));maxScaleRatio=Math.max(maxScaleRatio,scaled/(rho*rho*C));test(scaled<=rho*rho*C+1e-10);
   const y=[x,[m,0]],w=[d,[-dot(x,d)/m,0]],N=Math.sqrt(q),u=y.map(v=>cscale(v,1/N)),v2=w.map(v=>cscale(v,1/N));
   const inner=cadd(cmul(conj(u[0]),v2[0]),cmul(conj(u[1]),v2[1])),beta=inner[1],z2=v2.map((v,i)=>cadd(v,cmul([0,-beta],u[i])));
   const G=u.map((_,i)=>u.map((_,j)=>cadd(cadd(cmul(z2[i],conj(u[j])),cscale(cmul(u[i],conj(z2[j])),-1)),cmul([0,beta],cadd(cscale(cmul(u[i],conj(u[j])),2),[i===j?-1:0,0])))));
   let out=G.map(row=>cadd(cmul(row[0],y[0]),cmul(row[1],y[1]))),e=Math.max(...out.map((v,i)=>cn(cadd(v,cscale(w[i],-1)))));maxGeneratorError=Math.max(maxGeneratorError,e);test(e<1e-10);
   let skew=Math.max(...G.flatMap((row,i)=>row.map((v,j)=>cn(cadd(v,conj(G[j][i]))))));maxSkewError=Math.max(maxSkewError,skew);test(skew<1e-10);
   let squared=G.flat().reduce((s,v)=>s+cn(v)**2,0)/2;test(Math.abs(squared-C)<1e-9*Math.max(1,C));
   let phase=2*rnd()-1,other=(dot(d,d)+dot(x,d)**2/r+phase*phase)/q;maxCompressionRatio=Math.max(maxCompressionRatio,C/other);test(C<=other+1e-12);
 }
 return {status:"PASS",seed:20261208,randomCases:6000,checks,maxConvexRatio,maxDualError,maxGeneratorError,maxSkewError,maxCompressionRatio,maxScaleRatio,scope:"finite complex two-dimensional generator, convexity, dual identity and resource domination checks; not global numerical optimization or infinite witness simulation"};
}
console.log(JSON.stringify(verify(),null,2));
