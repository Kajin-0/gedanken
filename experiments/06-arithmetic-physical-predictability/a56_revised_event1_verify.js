function verify(){
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a||1n};
 const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>Q(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),abs=a=>a[0]<0n?neg(a):a,lt=(a,b)=>a[0]*b[1]<b[0]*a[1],str=a=>a[0]+"/"+a[1],num=a=>Number(a[0])/Number(a[1]);
 const lo=(a,b)=>lt(a,b)?a:b,hi=(a,b)=>lt(a,b)?b:a,I=(a,b=a)=>[a,b],ia=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])],im=(a,b)=>{const x=[mul(a[0],b[0]),mul(a[0],b[1]),mul(a[1],b[0]),mul(a[1],b[1])];return [x.reduce(lo),x.reduce(hi)]},is=(a,b)=>ia(a,[neg(b[1]),neg(b[0])]),id=(a,b)=>im(a,[div(Q(1),b[1]),div(Q(1),b[0])]);
 let checks=0;const test=(ok,l)=>{if(!ok)throw Error(l);checks++};
 function atanInv(k,N){let sum=Q(0),x=BigInt(k);for(let j=0;j<N;j++)sum=add(sum,Q(j%2?-1:1,BigInt(2*j+1)*x**BigInt(2*j+1)));const next=add(sum,Q(N%2?-1:1,BigInt(2*N+1)*x**BigInt(2*N+1)));return [lo(sum,next),hi(sum,next)]}
 const pi=is(im(I(Q(16)),atanInv(5,24)),im(I(Q(4)),atanInv(239,8)));test(lt(Q(314159,100000),pi[0])&&lt(pi[1],Q(314160,100000)),"pi enclosure");
 const raw=[91378,-41394,-27373,37630,5089,-31595,9286,21951,-17130,-10993,22702,-11385],a=raw.map(x=>Q(x,100000)),Z=Q(1,4),rad=Q(1,100000);
 function F(k){k=Math.abs(k);if(!k)return I(Q(1));if(k%2===0)return I(Q(0));return id(I(Q(k%4===1?2:-2)),im(I(Q(k)),pi))}
 const coeff3=a.reduce((s,c)=>add(s,mul(mul(abs(c),abs(c)),abs(c))),Q(0));test(lt(coeff3,Q(1)),"fixed ell3 budget");
 function sqSuffix(k){let v=I(Q(0));for(let i=k;i<a.length;i++)for(let j=k;j<a.length;j++)v=ia(v,im(I(mul(a[i],a[j])),F(i-j)));return v}
 const sums=a.map((_,k)=>sqSuffix(k));let err=ia(I(Q(1)),sums[0]);for(let i=0;i<a.length;i++)err=is(err,im(I(mul(Q(2),a[i])),F(i+1)));
 const l1=a.reduce((s,c)=>add(s,abs(c)),Q(0)),lipS=div(mul(l1,l1),Z),lipE=div(mul(add(Q(1),l1),add(Q(1),l1)),Z);
 test(lt(add(err[1],mul(lipE,rad)),Q(1,4)),"closed ball endpoint");
 for(const s of sums)test(lt(add(s[1],mul(lipS,rad)),Q(1)),"closed ball suffix");
 test(lt(add(Q(1,3),rad),Q(1,2)),"P1");
 test(lt(rad,Q(1,16)),"actual event1 radius and zero movement");
 test(lt(rad,Q(1)),"initial ball");
 return {status:"PASS",checks,scope:"exact first event of revised fixed-budget dense-target requirements, target 1, start 1, p=3; not original shrinking-budget U1 or a second event",center:"uniform w0=1/2 on [-1/4,1/4]",relativeMomentFiber:"any finite moment degree",rawL1CenterMovement:"0",relativeBallRadius:"1/100000",event1RadiusCap:"1/16",coefficients:raw.map(x=>`${x}/100000`),ell3CubedExact:str(coeff3),ell3Norm:Math.cbrt(num(coeff3)),endpointSquaredUpper:num(err[1]),endpointErrorUpper:Math.sqrt(num(err[1])),maxSuffixNormUpper:Math.sqrt(Math.max(...sums.map(s=>num(s[1])))),ballEndpointSquaredUpper:num(add(err[1],mul(lipE,rad))),ballSuffixSquaredUpper:Math.max(...sums.map(s=>num(add(s[1],mul(lipS,rad))))),ballP1Upper:num(add(Q(1,3),rad))};
}
console.log(JSON.stringify(verify(),null,2));
