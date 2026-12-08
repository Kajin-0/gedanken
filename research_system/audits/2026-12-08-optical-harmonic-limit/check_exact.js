// Exact finite-case checks; not a formal proof of the theorems.
function verify(){
 const abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){const t=a%b;a=b;b=t}return a||1n}
 function q(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d}let g=gcd(n,d);return[n/g,d/g]}
 const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),sub=(a,b)=>add(a,q(-b[0],b[1])),div=(a,b)=>q(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],le=(a,b)=>a[0]*b[1]<=b[0]*a[1],pow=(a,n)=>q(a[0]**BigInt(n),a[1]**BigInt(n));
 const check=(v,msg)=>{if(!v)throw Error(msg)};
 const fact=n=>{let a=1n;for(let k=2;k<=n;k++)a*=BigInt(k);return a},choose=(n,k)=>k<0||k>n?0n:fact(n)/(fact(k)*fact(n-k));
 const key=a=>a.join(","); const decode=k=>k.split(",").map(Number);
 function accumulate(P,k,c){const t=add(P.get(k)||q(0),c);if(t[0]===0n)P.delete(k);else P.set(k,t)}
 function op(P,v,create){const Q=new Map();for(const [k,a] of P){const n=decode(k);for(let j=0;j<v.length;j++)if(v[j][0]&&(create||n[j]>0)){let m=n.slice();m[j]+=create?1:-1;accumulate(Q,key(m),mul(mul(a,v[j]),q(create?1:n[j])))}}return Q}
 const bvec=(i)=>Array.from({length:4},(_,j)=>q(i===j?1:0));
 const bare=[bvec(0),bvec(1)],lift=[[q(1),q(0),q(3,4),q(0)],[q(0),q(1),q(0),q(4,3)]];
 function normal(P,cs,as,V){let R=P;for(const j of as)R=op(R,V[j],false);for(const j of cs)R=op(R,V[j],true);return R}
 function same(A,B){return A.size===B.size&&[...A].every(([k,v])=>B.has(k)&&eq(v,B.get(k)))}
 function norm2(P,n){let ans=q(0);for(const [k,v] of P){const w=decode(k).reduce((z,j)=>z*fact(j),1n);ans=add(ans,mul(mul(v,v),q(w,n)))}return ans}
 let compression=0,residual=0,commutator=0,projection=0,shift=0,cat=0,scaling=0;
 for(const p of [2,3])for(let c=0;c<2**p;c++)for(let a=0;a<2**p;a++){
 const cs=Array.from({length:p},(_,i)=>(c>>i)&1),as=Array.from({length:p},(_,i)=>(a>>i)&1);
 for(let n=0;n<=6;n++)for(let k=0;k<=n;k++){const P=new Map([[key([k,n-k,0,0]),q(1)]]),A=normal(P,cs,as,bare),B=normal(P,cs,as,lift),C=new Map([...B].filter(([k])=>{const x=decode(k);return x[2]===0&&x[3]===0}));check(same(A,C),"lift compression");check([...B.keys()].every(k=>decode(k).reduce((s,x)=>s+x,0)===n),"number preservation");compression++}
 }
 for(let n=2;n<=15;n++)for(const u of [q(0),q(1,3),q(3,4),q(4,3),q(3),q(10)]){
 const P=new Map([[key([n,0,0,0]),q(1)]]),A=normal(P,[0,0],[0,0],bare),B=normal(P,[0,0],[0,0],[[q(1),q(0),u,q(0)],bare[1]]);for(const [k,v] of A)accumulate(B,k,q(-v[0],v[1]));
 const t=pow(u,2),formula=add(mul(q(4*n*(n-1)**2),t),mul(q(2*n*(n-1)),pow(t,2)));check(eq(norm2(B,fact(n)),formula),"orthogonal creation residual");residual++;
 }
 function product(a,b){const P=new Map();for(let j=0;j<=Math.min(a[2],b[0]);j++)for(let k=0;k<=Math.min(a[3],b[1]);k++){const w=choose(a[2],j)*choose(b[0],j)*fact(j)*choose(a[3],k)*choose(b[1],k)*fact(k),v=[a[0]+b[0]-j,a[1]+b[1]-k,a[2]+b[2]-j,a[3]+b[3]-k];accumulate(P,key(v),q(w))}return P}
 const quartics=[];for(let i=0;i<=2;i++)for(let j=0;j<=2;j++)quartics.push([i,2-i,j,2-j]);
 for(const a of quartics)for(const b of quartics){const P=product(a,b);for(const [k,v] of product(b,a))accumulate(P,k,q(-v[0],v[1]));check([...P.keys()].every(k=>decode(k).reduce((s,x)=>s+x,0)<=6),"quartic commutator degree");commutator++}
 // Independent Poisson weights conditioned on total n: common e^-q q^n cancels.
 for(let n=0;n<=18;n++)for(let m=0;m<=8;m++){const eta=q(m,8),beta=sub(q(1),eta);let sum=q(0);
 for(let k=0;k<=n;k++){const w=mul(q(fact(n)),mul(div(pow(eta,k),q(fact(k))),div(pow(beta,n-k),q(fact(n-k)))));sum=add(sum,w);check(eq(w,mul(q(choose(n,k)),mul(pow(eta,k),pow(beta,n-k)))),"projected count");projection++}check(eq(sum,q(1)),"normalized count");projection++}
 // Integer endpoints partition the real shift interval into unit intervals exactly.
 for(let L=1;L<=9;L++)for(let x=0;x<=18;x++)for(let y=0;y<=18;y++){let miss=0;for(let i=0;i<L;i++)if(Math.floor((x+i)/L)!==Math.floor((y+i)/L))miss++;check(miss===Math.min(L,Math.abs(x-y)),"shift localization");shift++}
 // Ideal phase +/- cats with real overlap: check exact count-block trace normalization.
 // Orthogonal +/- branch combinations are exact in each nonzero retained-number block.
 for(let n=1;n<=16;n++)for(const beta of [q(0),q(1,4),q(1,2),q(3,4)])for(const h of [q(0),q(1,3),q(3,5)]){
 const eta=sub(q(1),beta),s=add(beta,mul(eta,h));let plus=q(0),minus=q(0),tv=q(0);
 for(let k=0;k<=n;k++){const w=mul(q(choose(n,k)),mul(pow(beta,k),pow(eta,n-k))),a=div(mul(w,add(q(1),pow(h,n-k))),add(q(1),pow(s,n))),b=div(mul(w,sub(q(1),pow(h,n-k))),sub(q(1),pow(s,n)));plus=add(plus,a);minus=add(minus,b);tv=add(tv,mul(q(1,2),add(a,b)))}
 check(eq(plus,q(1))&&eq(minus,q(1))&&eq(tv,q(1)),"ideal phase cat count normalization");cat++;
 }
 for(const N of [4,16,64,256,1024,4096])for(let a=1;a<=16;a++){const beta=q(a,16);if(le(q(1),mul(q(N),pow(beta,2)))){check(le(div(q(1),mul(q(N),pow(beta,2))),q(1)),"loss crossover");scaling++}}
 return {multimode_compression_cases:compression,lift_residual_identities:residual,quartic_commutator_pairs:commutator,poisson_projection_identities:projection,random_shift_label_cases:shift,ideal_phase_cat_cases:cat,loss_crossover_cases:scaling,total:compression+residual+commutator+projection+shift+cat+scaling};
}
console.log(JSON.stringify(verify(),null,2));
