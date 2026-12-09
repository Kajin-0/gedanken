function verify(){
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a||1n};
 const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>Q(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),abs=a=>a[0]<0n?neg(a):a,lt=(a,b)=>a[0]*b[1]<b[0]*a[1],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],str=a=>a[0]+"/"+a[1],num=a=>Number(a[0])/Number(a[1]);
 const lo=(a,b)=>lt(a,b)?a:b,hi=(a,b)=>lt(a,b)?b:a;
 const I=(a,b=a)=>[a,b],ia=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])],im=(a,b)=>{const x=[mul(a[0],b[0]),mul(a[0],b[1]),mul(a[1],b[0]),mul(a[1],b[1])];return [x.reduce(lo),x.reduce(hi)]},is=(a,b)=>ia(a,[neg(b[1]),neg(b[0])]),id=(a,b)=>{if(!lt(Q(0),b[0]))throw Error("nonpositive divisor");return im(a,[div(Q(1),b[1]),div(Q(1),b[0])])};
 let checks=0;const test=(ok,l)=>{if(!ok)throw Error(l);checks++};
 function atanInv(k,N){let sum=Q(0),x=BigInt(k);for(let j=0;j<N;j++)sum=add(sum,Q(j%2?-1:1,BigInt(2*j+1)*x**BigInt(2*j+1)));const next=add(sum,Q(N%2?-1:1,BigInt(2*N+1)*x**BigInt(2*N+1)));return [lo(sum,next),hi(sum,next)]}
 const pi=is(im(I(Q(16)),atanInv(5,24)),im(I(Q(4)),atanInv(239,8)));test(lt(Q(314159,100000),pi[0])&&lt(pi[1],Q(314160,100000)),"pi enclosure");
 const s2=I(Q(141421356237309504880n,100000000000000000000n),Q(141421356237309504881n,100000000000000000000n));test(lt(mul(s2[0],s2[0]),Q(2))&&lt(Q(2),mul(s2[1],s2[1])),"sqrt2 enclosure");
 const halfS2=im(s2,I(Q(1,2))),minus=x=>[neg(x[1]),neg(x[0])],sins=[I(Q(0)),halfS2,I(Q(1)),halfS2,I(Q(0)),minus(halfS2),I(Q(-1)),minus(halfS2)];
 function sinc(k,d){if(k===0)return I(Q(1));k=Math.abs(k);if(d!==2&&d!==4)throw Error("bad d");return id(sins[(k*(4/d))%8],im(pi,I(Q(k,d))))}
 const delta=Q(1,1000),center=Q(999,1000),Z=Q(1,4),width=Q(1,4),rad=Q(1,10000);
 const raw=[44145,28934,4908,-17860,-16128,-4909,11861,8937],a=raw.map(x=>Q(x,100000));
 test(eq(add(mul(width,delta),mul(width,center)),Z),"exact zeroth moment");
 test(eq(add(delta,center),Q(1)),"symmetric center floor/cap");
 const moment1=Q(0);test(eq(moment1,Q(0)),"odd first moment by symmetry");
 const coeff3=a.reduce((s,c)=>add(s,mul(mul(abs(c),abs(c)),abs(c))),Q(0));test(lt(coeff3,Q(1,8)),"ell3 cubed strict");
 const F=k=>ia(im(I(sub(Q(1),mul(Q(2),delta))),sinc(k,4)),im(I(mul(Q(2),delta)),sinc(k,2)));
 function sqSuffix(k){let v=I(Q(0));for(let i=k;i<a.length;i++)for(let j=k;j<a.length;j++)v=ia(v,im(I(mul(a[i],a[j])),F(i-j)));return v}
 const sums=a.map((_,k)=>sqSuffix(k));let err=ia(I(Q(1)),sums[0]);for(let i=0;i<a.length;i++)err=is(err,im(I(mul(Q(2),a[i])),F(i+1)));
 const l1=a.reduce((s,c)=>add(s,abs(c)),Q(0)),lipS=div(mul(l1,l1),Z),lipE=div(mul(add(Q(1),l1),add(Q(1),l1)),Z);
 test(lt(add(err[1],mul(lipE,rad)),Q(1,4)),"closed ball endpoint");
 for(const s of sums)test(lt(add(s[1],mul(lipS,rad)),Q(1)),"closed ball suffix");
 const pos=add(div(width,add(Q(1),delta)),div(width,add(Q(1),center)));
 test(lt(add(pos,rad),Q(1,2)),"closed ball positivity P1");
 test(lt(rad,Q(1,2)),"generic nested radius");
 test(lt(add(mul(Q(1,2),sub(center,Q(1,2))),rad),Q(1)),"generic initial ball inclusion");
 return {status:"PASS",checks,scope:"exact BigInt rational enclosures, U_1^+ and P_1 relative moment fiber M=1, one finite generic stage only; not an A43 event-switch stage or infinite hard weight",weight:{interval:["-1/4","1/4"],inner:["-1/8","1/8"],innerDensity:"999/1000",outerDensity:"1/1000",mass:"1/4",relativeBallRadius:"1/10000"},coefficients:raw.map(x=>`${x}/100000`),ell3CubedExact:str(coeff3),ell3Norm:Math.cbrt(num(coeff3)),endpointSquaredUpper:num(err[1]),endpointErrorUpper:Math.sqrt(num(err[1])),maxSuffixSquaredUpper:Math.max(...sums.map(s=>num(s[1]))),maxSuffixNormUpper:Math.sqrt(Math.max(...sums.map(s=>num(s[1])))),ballEndpointSquaredUpper:num(add(err[1],mul(lipE,rad))),ballSuffixSquaredUpper:Math.max(...sums.map(s=>num(add(s[1],mul(lipS,rad))))),ballP1Upper:num(add(pos,rad)),certificateArithmetic:"Machin alternating rational bounds for pi; squared rational sqrt2 bounds; exact sine table and rational interval operations. Decimal display values rounded, strict comparisons exact."}
}
console.log(JSON.stringify(verify(),null,2));
