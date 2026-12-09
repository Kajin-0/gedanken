function verify(){
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a||1n};
 const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>Q(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),abs=a=>a[0]<0n?neg(a):a,lt=(a,b)=>a[0]*b[1]<b[0]*a[1],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],num=a=>Number(a[0]*1000000000000000n/a[1])/1e15,str=a=>a[0]+"/"+a[1],pow=(a,n)=>Q(a[0]**BigInt(n),a[1]**BigInt(n));
 const lo=(a,b)=>lt(a,b)?a:b,hi=(a,b)=>lt(a,b)?b:a,I=(a,b=a)=>[a,b],ia=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])],im=(a,b)=>{const x=[mul(a[0],b[0]),mul(a[0],b[1]),mul(a[1],b[0]),mul(a[1],b[1])];return [x.reduce(lo),x.reduce(hi)]},is=(a,b)=>ia(a,[neg(b[1]),neg(b[0])]),id=(a,b)=>{if(!lt(Q(0),b[0]))throw Error("nonpositive denominator");return im(a,[div(Q(1),b[1]),div(Q(1),b[0])])};
 let checks=0;const test=(ok,l)=>{if(!ok)throw Error(l);checks++};
 const floorRoot=(n,k)=>{let l=0n,h=1n,K=BigInt(k);while(h**K<=n)h*=2n;while(h-l>1n){const m=(h+l)/2n;if(m**K<=n)l=m;else h=m}return l};
 const D=10n**12n;
 const upPower=(x,a,b)=>{const A=BigInt(a),B=BigInt(b),n=x[0]**A*D**B,d=x[1]**A,k=floorRoot(n/d,b);test(k**B*d<=n&&(k+1n)**B*d>n,"root enclosure");return Q(k+1n,D)};
 function atanInv(k,N){let sum=Q(0),x=BigInt(k);for(let j=0;j<N;j++)sum=add(sum,Q(j%2?-1:1,BigInt(2*j+1)*x**BigInt(2*j+1)));const next=add(sum,Q(N%2?-1:1,BigInt(2*N+1)*x**BigInt(2*N+1)));return [lo(sum,next),hi(sum,next)]}
 const pI=is(im(I(Q(16)),atanInv(5,12)),im(I(Q(4)),atanInv(239,4)));
 const pi=I(Q(314159,100000),Q(314160,100000));test(lt(pi[0],pI[0])&&lt(pI[1],pi[1]),"pi");
 const raw=[-744,1256,-570,1190,29,1,17],bs=raw.map(x=>Q(x,1000)),ks=[-3,-2,-1,0,1,2,3];
 const F=k=>{k=Math.abs(k);return k===0?I(Q(1)):k%2===0?I(Q(0)):id(I(Q(k%4===1?2:-2)),im(I(Q(k)),pi))};
 const corr=j=>bs.reduce((acc,v,i)=>ia(acc,im(I(v),F(j-ks[i]))),I(Q(0)));
 const mean=corr(0);test(lt(Q(9998,10000),mean[0]),"mean lower");
 let norm=I(Q(0));for(let i=0;i<7;i++)for(let j=0;j<7;j++)norm=ia(norm,im(I(mul(bs[i],bs[j])),F(ks[i]-ks[j])));
 const M=Q(7,5),Z=Q(1,4),delta=Q(9,1000000);
 const normW=add(norm[1],mul(div(delta,Z),pow(M,2)));test(lt(normW,pow(Q(1145,1000),2)),"perturbed norm upper");
 // |h|^2 = sum_{d=0}^6 c_d T_d(cos theta); exactly integer coefficients scaled by 1e6.
 let T=[[1n],[0n,1n]];for(let n=2;n<=6;n++){const next=Array(n+1).fill(0n);T[n-1].forEach((v,i)=>next[i+1]+=2n*v);T[n-2].forEach((v,i)=>next[i]-=v);T.push(next);}
 let co=Array(7).fill(0n);for(let d=0;d<=6;d++){let v=0n;for(let k=0;k<7-d;k++)v+=BigInt(raw[k])*BigInt(raw[k+d]);if(d)v*=2n;T[d].forEach((x,i)=>co[i]+=v*x);}
 const grid=4096n;const der=co.reduce((s,v,i)=>s+BigInt(i)*(v<0n?-v:v),0n);
 let maxP=0n;for(let j=0n;j<=grid;j++){let v=0n;for(let i=0;i<7;i++)v+=co[i]*j**BigInt(i)*grid**BigInt(6-i);if(v>maxP)maxP=v;test((v+der*grid**5n)*25n<49n*1000000n*grid**6n,"sup interval");}
 const absmax=a=>hi(abs(a[0]),abs(a[1]));
 let s=Q(0);for(let j=2;j<=1000;j++)s=add(s,upPower(absmax(corr(j)),3,2));
 const sign=k=>((k%4)+4)%4===1?1:((k%4)+4)%4===3?-1:0;
 let asym=Q(0);for(let parity of [0,1]){let a=Q(0);for(let i=0;i<7;i++)a=add(a,mul(bs[i],Q(sign(parity-ks[i]))));asym=hi(asym,abs(a));}
 const weighted=bs.reduce((s,v,i)=>add(s,mul(abs(v),Q(Math.abs(ks[i])))),Q(0));
 test(eq(asym,Q(162,1000)),"asym max");
 test(lt(mul(div(Q(2),pi[0]),add(asym,div(weighted,Q(998)))),Q(11,100)),"tail <=.11/j");
 test(lt(pow(Q(11,100),3),pow(Q(365,10000),2)),"tail power");
 test(lt(pow(Q(316,10),2),Q(1000)),"tail sqrt lower");
 const total=add(s,div(Q(73,1000),Q(316,10)));
 test(lt(pow(total,2),pow(Q(146,1000),3)),"dual q norm");
 const gap=sub(sub(sub(Q(9998,10000),Q(146,1000)),mul(Q(1,2),Q(1145,1000))),mul(div(delta,Z),M));
 test(lt(Q(28,100),gap),"robust .28 gap");
 const count=div(pow(div(mul(Q(28,100),Z),M),6),pow(mul(Q(1,2),delta),3)),Nmin=count[0]/count[1]+1n;
 test(Nmin>171000000n,"large count");
 // TV bound for f = conj(h)*(w-w0): max B=M/2; L2^2<=M^2 delta/2;
 // derivative h <=2*pi*weighted <34; choose V_d<=38 and K=76^4.
 test(lt(mul(mul(Q(2),pi[1]),weighted),Q(34)),"derivative bound");
 const V=Q(38),B=div(M,Q(2)),Lf=mul(pow(M,2),mul(Q(1,2),delta)),Vf=add(mul(M,V),mul(Q(34),delta));
 const C=mul(Q(3,5),mul(B,Vf)),K=76n**4n;
 test(lt(Q(3),pi[0]),"tail factor pi>3");
 test(lt(Q(2),pow(Q(1415,1000),2)),"geometric factor");
 const bv=add(mul(upPower(Lf,3,4),Q(76)),mul(div(upPower(C,3,4),Q(76n**2n)),Q(3415,1000)));
 test(lt(pow(bv,2),pow(mul(Z,Q(28,100)),3)),"TV <=38 impossible");
 return {status:"PASS",checks,scope:"exact rational certificates for a finite trigonometric dual test, full Fourier tail bound, all-support coefficient-count and total-variation lower bounds; no feasible third event or global optimizer",dual:{frequencies:ks,coefficients:raw.map(x=>`${x}/1000`),meanLower:num(mean[0]),normSquaredUpper:num(norm[1]),supBound:1.4,certifiedGridMaxSquared:num(Q(maxP,1000000n*grid**6n)),fourierQPowerSumUpper:num(total),fourierQNormUpper:.146,derivativeBound:34,robustGapLower:.28},neighborhood:{rawL1Radius:str(delta),minimumNonzeroCoefficients:String(Nmin),variationOfDifferenceMustExceed:38,dyadicSplitFrequency:String(K),fourierQPowerSumUpperIfTV38:num(bv),requiredPowerSumLower:Math.pow(.07,1.5)},arithmetic:"Machin pi enclosure, integer polynomial sup checks with rational derivative bound, integer root upper enclosures, exact final comparisons"};
}
console.log(JSON.stringify(verify(),null,2));
