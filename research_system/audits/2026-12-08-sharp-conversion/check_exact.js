// Exact finite rational checks, not formal proof.
function verify(){
 const abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);while(b){let t=a%b;a=b;b=t}return a||1n}
 function q(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denom");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return[n/g,d/g]}
 const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>q(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>q(a[0]*b[1],a[1]*b[0]),pow=(a,k)=>q(a[0]**BigInt(k),a[1]**BigInt(k)),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],lt=(a,b)=>a[0]*b[1]<b[0]*a[1],sum=xs=>xs.reduce(add,q(0));
 const check=(ok,msg)=>{if(!ok)throw Error(msg)};
 function choose(n,k){if(k<0||k>n)return 0n;let c=1n;for(let i=1;i<=Math.min(k,n-k);i++)c=c*BigInt(n-i+1)/BigInt(i);return c}
 let contact=0,slack=0,majority=0,counts=0,thermal=0,filter=0;
 for(let m=1;m<=6;m++)for(let b=2;b<=8;b++){
   const t=q(1,b),v=[q(1),...Array.from({length:m},(_,i)=>pow(t,2**i))],S=sum(v.map(x=>mul(x,x)));
   // Off-diagonal block of the normalized signed projector secant.
   const X=v.map(x=>v.map(y=>div(mul(x,y),S)));
   for(let i=0;i<=m;i++)for(let j=i+1;j<=m;j++)check(eq(X[i][j],X[j][i]),"wedge");
   for(let i=1;i<m;i++)check(eq(X[i][i],X[0][i+1]),"chain");
   check(eq(X[m][m],div(pow(t,2**m),S)),"terminal");
   check(eq(add(X[0][1],X[1][0]),div(mul(q(2),t),S)),"target bias");
   check(!lt(q(4,3),S),"normalization");
   contact++;
 }
 for(let m=2;m<=12;m++){const p=2**m,a=q(1,2*(p-1));check(lt(mul(q(2),a),q(1,2)),"small-block slack");check(lt(mul(q(p,2),a),q(1,2)),"terminal slack");slack+=2}
 // Polynomial coefficients in Bernoulli probability x. Majority tail derivative
 // equals j*C(j-1,b)*x^b*(1-x)^b, for j=2b+1.
 for(let j=1;j<=39;j+=2){let b=(j-1)/2,poly=Array(j+1).fill(0n),rhs=Array(j).fill(0n);
   for(let k=b+1;k<=j;k++)for(let l=0;l<=j-k;l++)poly[k+l]+=choose(j,k)*choose(j-k,l)*(l%2?-1n:1n);
   for(let l=0;l<=b;l++)rhs[b+l]=BigInt(j)*choose(j-1,b)*choose(b,l)*(l%2?-1n:1n);
   check(rhs.every((v,i)=>v===BigInt(i+1)*poly[i+1]),"majority derivative");majority++;
   for(let a=0;a<=8;a++){let x=q(a,8),B=sub(mul(q(2),sum(poly.map((c,i)=>mul(q(c),pow(x,i))))),q(1));
     if(a>=4){const mu=sub(mul(q(2),x),q(1)),der=mul(q(BigInt(j)*choose(j-1,b)),pow(mul(x,sub(q(1),x)),b));check(!lt(B,mul(mu,der)),"majority elasticity");majority++}
   }
 }
 // Hypergeometric normalization and first two factorial moments, exact.
 for(let N=1;N<=15;N++)for(let M=1;M<=N;M++)for(let K=0;K<=N;K++){
   let z=0n,e=0n,f=0n;for(let l=0;l<=M;l++){const w=choose(K,l)*choose(N-K,M-l);z+=w;e+=BigInt(l)*w;f+=BigInt(l*(l-1))*w}
   const den=choose(N,M);check(z===den,"count normalization");check(e*BigInt(N)===BigInt(M*K)*den,"count mean");
   if(N>1){check(f*BigInt(N*(N-1))===BigInt(M*(M-1)*K*(K-1))*den,"count factorial moment");check(f*BigInt(N*N)<=BigInt(M*M*K*(K-1))*den,"factorial upper")}
   counts++;
 }
 // Filter w=(1-x^2)^3, exact integration of polynomial squares.
 const w=[1n,0n,-3n,0n,3n,0n,-1n],der=a=>a.slice(1).map((v,i)=>v*BigInt(i+1));
 function sqIntegral(a){let out=q(0);for(let i=0;i<a.length;i++)for(let j=0;j<a.length;j++)if((i+j)%2===0)out=add(out,q(2n*a[i]*a[j],i+j+1));return out}
 const I=[sqIntegral(w),sqIntegral(der(w)),sqIntegral(der(der(w)))];
 for(const [i,v] of [[0,q(2048,3003)],[1,q(1024,385)],[2,q(1024,35)]]){check(eq(I[i],v),"filter integral");filter++}
 check(eq(div(I[1],mul(q(2),I[0])),q(39,20)),"filter variance");filter++;
 check(eq(div(I[2],mul(q(4),I[0])),q(429,40)),"filter fourth moment");filter++;
 // Thermal Lagrange moment matching for exact rational node choices.
 for(let m=0;m<=8;m++){
   const x=Array.from({length:m+3},(_,i)=>q(i+1,m+4)),c=x.map((a,i)=>div(q(1),x.reduce((z,b,j)=>j===i?z:mul(z,sub(a,b)),q(1)))),d=c.map((a,i)=>mul(a,sub(q(1),x[i])));
   for(let k=0;k<=m;k++){check(eq(sum(d.map((a,i)=>mul(a,pow(x[i],k)))),q(0)),"thermal moments");thermal++}
   check(eq(sum(c),q(0)),"RLD");thermal++;
   check(eq(sum(d.map((a,i)=>mul(a,pow(x[i],m+1)))),q(-1)),"next moment");thermal++;
 }
 return {contact_secant_cases:contact,exponent_slack_checks:slack,majority_polynomial_and_elasticity_cases:majority,hypergeometric_cases:counts,filter_exact_identities:filter,thermal_moment_identities:thermal,total:contact+slack+majority+counts+filter+thermal};
}
console.log(JSON.stringify(verify(),null,2));
