function verify(){
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a||1n};
 const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>Q(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),abs=a=>a[0]<0n?neg(a):a,lt=(a,b)=>a[0]*b[1]<b[0]*a[1],num=a=>Number(a[0]*1000000000000000n/a[1])/1e15,str=a=>a[0]+"/"+a[1],pow=(a,n)=>Q(a[0]**BigInt(n),a[1]**BigInt(n));
 const lo=(a,b)=>lt(a,b)?a:b,hi=(a,b)=>lt(a,b)?b:a,I=(a,b=a)=>[a,b],ia=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])],im=(a,b)=>{const x=[mul(a[0],b[0]),mul(a[0],b[1]),mul(a[1],b[0]),mul(a[1],b[1])];return [x.reduce(lo),x.reduce(hi)]},is=(a,b)=>ia(a,[neg(b[1]),neg(b[0])]),id=(a,b)=>{if(!lt(Q(0),b[0]))throw Error("nonpositive denominator");return im(a,[div(Q(1),b[1]),div(Q(1),b[0])])};
 let checks=0;const test=(ok,l)=>{if(!ok)throw Error(l);checks++};
 const sqrtFloor=n=>{let l=0n,h=1n;while(h*h<=n)h*=2n;while(h-l>1n){let m=(h+l)/2n;if(m*m<=n)l=m;else h=m}return l};
 function atanInv(k,N){let sum=Q(0),x=BigInt(k);for(let j=0;j<N;j++)sum=add(sum,Q(j%2?-1:1,BigInt(2*j+1)*x**BigInt(2*j+1)));const next=add(sum,Q(N%2?-1:1,BigInt(2*N+1)*x**BigInt(2*N+1)));return [lo(sum,next),hi(sum,next)]}
 const pi=is(im(I(Q(16)),atanInv(5,24)),im(I(Q(4)),atanInv(239,8)));
 test(lt(Q(314159,100000),pi[0])&&lt(pi[1],Q(314160,100000)),"pi enclosure");
 const D=10n**18n,root=sqrtFloor(48n*D*D),sq48=I(Q(root,D),Q(root+1n,D));test(root*root<=48n*D*D&&(root+1n)**2n>48n*D*D,"sqrt48");
 const raw=[85745,-25918,-47301,30730,29218,-31394,-17737,30675,9259,-29272,-2200,27002,-3867,-23431,8048,19758,-11079,-16114,13370,12406,-15122,-8445,16390,3870,-16937,2053,14948,-7806,-10191,13398,-3166,-2848],a=raw.map(x=>Q(x,100000)),Z=Q(1,4),rad=Q(9,1000000),parent=Q(1,100000);
 function F(k){k=Math.abs(k);if(!k)return I(Q(1));if(k%2===0)return I(Q(0));return id(I(Q(k%4===1?2:-2)),im(I(Q(k)),pi))}
 function target(k){const c=[1,0,-1,0][k%4],s=[0,1,0,-1][k%4];return im(sq48,ia(id(I(Q(-c)),im(I(Q(2*k)),pi)),id(I(Q(s)),im(I(Q(k*k)),im(pi,pi)))))}
 const coeff3=a.reduce((s,c)=>add(s,pow(abs(c),3)),Q(0));test(lt(coeff3,Q(1)),"ell3");
 const sums=Array(a.length);let v=I(Q(0));
 for(let k=a.length-1;k>=0;k--){v=ia(v,I(pow(a[k],2)));for(let j=k+1;j<a.length;j++)v=ia(v,im(I(mul(Q(2),mul(a[k],a[j]))),F(j-k)));sums[k]=v;}
 let err=ia(I(Q(1)),sums[0]);for(let i=0;i<a.length;i++)err=is(err,im(I(mul(Q(2),a[i])),target(i+2)));
 const l1=a.reduce((s,c)=>add(s,abs(c)),Q(0)),lipS=div(pow(l1,2),Z),lipE=div(pow(add(Q(7,4),l1),2),Z);
 test(lt(Q(3),pow(Q(7,4),2)),"target sup");
 test(lt(add(err[1],mul(lipE,rad)),Q(1,4)),"event2 endpoint ball");
 for(const s of sums)test(lt(add(s[1],mul(lipS,rad)),Q(1)),"event2 suffix ball");
 test(lt(add(Q(1,6),mul(Q(4),rad)),Q(1,4)),"P2");
 test(lt(rad,parent)&&lt(rad,Q(1,32)),"strict nesting and stage2 radius");
 // Dual certificate for constant target at onset >=2, test h=1+z^2/5.
 const c=Q(1,5),Dq=10n**12n;
 const ceilPow32=x=>{const n=x[0]**3n*Dq**2n,d=x[1]**3n,k=sqrtFloor(n/d);test(k*k*d<=n&&(k+1n)**2n*d>n,"power enclosure");return k+1n};
 test(lt(div(Q(2),pi[0]),Q(637,1000)),"2/pi upper");
 let qSum=ceilPow32(c);
 for(let j=3;j<=1001;j+=2){
   const z=mul(Q(637,1000),sub(Q(1,j),Q(1,5*(j-2))));test(lt(Q(0),z),"odd coefficient positive");qSum+=ceilPow32(z);
 }
 test(lt(pow(Q(637,1000),3),pow(Q(51,100),2)),"tail coefficient power");
 test(31n*31n<1001n,"tail root lower");
 const qSumUpper=add(Q(qSum,Dq),Q(51,3100)),qUpper=Q(433,1000);
 test(lt(pow(qSumUpper,2),pow(qUpper,3)),"ell3/2 norm strict");
 const hSup=Q(6,5),r=parent,hNormSquared=add(Q(26,25),mul(div(r,Z),pow(hSup,2))),hNormUpper=Q(51,50);
 test(lt(hNormSquared,pow(hNormUpper,2)),"perturbed dual norm");
 const gap=sub(sub(sub(Q(1),qUpper),mul(div(r,Z),hSup)),mul(Q(1,2),hNormUpper));
 test(lt(Q(569,10000),gap),"positive robust gap");
 const lower=pow(div(mul(Q(569,10000),Z),hSup),6);
 const threshold=div(lower,pow(r,3)),Nmin=threshold[0]/threshold[1]+1n;
 test(Nmin>512n,"finite support obstruction");
 const nextThreshold=div(lower,pow(rad,3)),nextNmin=nextThreshold[0]/nextThreshold[1]+1n;
 // Stronger reference-only obstruction: min error >= (1-qUpper)/sqrt(26/25) > .55.
 test(lt(mul(pow(Q(55,100),2),Q(26,25)),pow(sub(Q(1),qUpper),2)),"reference error lower");
 return {status:"PASS",checks,event2:{target:"sqrt(48)*x",momentDegreeAtLeast:2,frequencyOnset:2,coefficients:raw.map(x=>`${-x}i/100000`),center:"w0=1/2",centerMovement:0,parentRadius:str(parent),radius:str(rad),ell3CubedExact:str(coeff3),ell3Norm:Math.cbrt(num(coeff3)),endpointSquaredUpper:num(err[1]),ballEndpointSquaredUpper:num(add(err[1],mul(lipE,rad))),maxSuffixSquaredUpper:Math.max(...sums.map(s=>num(s[1]))),ballSuffixSquaredUpper:Math.max(...sums.map(s=>num(add(s[1],mul(lipS,rad))))),ballP2Upper:num(add(Q(1,6),mul(Q(4),rad)))},lateConstantObstruction:{dual:"1+exp(4pi i x)/5",dualQPowerSumUpper:num(qSumUpper),dualQNormUpper:num(qUpper),referenceErrorLower:0.55,robustGapLower:0.0569,minimumNonzeroCoefficients:String(Nmin),parentRawL1Radius:str(r),secondBallMinimumNonzeroCoefficients:String(nextNmin),secondBallRawL1Radius:str(rad)},scope:"exact rational interval checks for second distinct fixed-budget requirement at onset2 and dual obstruction for constant target onset>=2 throughout first-event parent ball; not full schedule or optimum"};
}
console.log(JSON.stringify(verify(),null,2));
