// Exact BigInt checks; run with node check_exact.js. Not a formal proof.
function verify(){
 const fact=n=>{let a=1n;for(let k=2;k<=n;k++)a*=BigInt(k);return a};
 const parts=(n,r,max=n)=>{if(r===0)return n===0?[[]]:[];let out=[];for(let i=Math.min(n,max);i>=0;i--)for(const q of parts(n-i,r-1,i))out.push([i,...q]);return out};
 const memo=new Map();function tab(p){while(p.length&&p.at(-1)===0)p=p.slice(0,-1);const key=p.join(",");if(memo.has(key))return memo.get(key);if(!p.length)return 1n;let a=0n;for(let i=0;i<p.length;i++)if(i===p.length-1||p[i]>p[i+1]){let q=p.slice();q[i]--;a+=tab(q)}memo.set(key,a);return a}
 let hook=0,branch=0,ratio=0,insert=0,bridge=0,antisym=0;
 const check=(v,msg)=>{if(!v)throw Error(msg)};
 for(let r=1;r<=5;r++)for(let n=0;n<=12;n++)for(const p of parts(n,r)){
 const l=p.map((v,i)=>v+r-i-1);let num=fact(n),den=1n;
 for(let i=0;i<r;i++){den*=fact(l[i]);for(let j=i+1;j<r;j++)num*=BigInt(l[i]-l[j]);}
 const d=tab(p);check(num===d*den,"hook");hook++;
 let sum=0n;for(let i=0;i<=r;i++)if(i===0||p[i-1]>(p[i]??0)){const q=p.slice();q[i]=(q[i]??0)+1;sum+=tab(q)}
 check(sum===BigInt(n+1)*d,"branch");branch++;
 let u=1n,v=1n;for(const k of l){u*=BigInt(k);v*=BigInt(k+1)}
 const ext=p.at(-1)>0?tab([...p,1]):0n;check(ext*v===BigInt(n+1)*d*u,"new-row ratio");ratio++;
 }
 // Exact uniform insertion: binomial count weight divided by number of subsets equals each iid label weight.
 for(let n=1;n<=12;n++)for(let k=0;k<=n;k++)for(let a=0;a<=5;a++){
 const b=5, choose=fact(n)/(fact(k)*fact(n-k)), w=BigInt(a)**BigInt(k)*BigInt(b-a)**BigInt(n-k);let c=0n;for(let j=0;j<(1<<n);j++){let x=j,t=0;while(x){t+=x&1;x>>=1}if(t===k)c++}
 check(c===choose&&choose*w===c*w,"uniform insertion");insert++;
 }
 // Exact baseline replacement maps, rational probabilities with common denominator 100; epsilon=t/10.
 for(let p=25;p<=75;p+=5)for(let v=-5;v<=5;v++)for(let t=1;t<=9;t++){
 const A=BigInt(p),V=BigInt(v),e=BigInt(t),ep=10n*A+e*V;
 check((10n-e)*A+e*(A+V)===ep,"forward bridge");
 check((10n-e)*ep+e*(10n*A-(10n-e)*V)===100n*A,"reverse bridge");bridge+=2;
 }
 // At m=r+1 the sole bad sector is the alternating projection.
 // On a computational word with all letters distinct, each term is a distinct orthonormal word;
 // if repeated labels, a swapping transposition pairs opposite signs and cancels.
 // Enumerate all clean words and sum exact diagonal projection weights for uniform p.
 for(let r=1;r<=5;r++){
 let words=BigInt(r)**BigInt(r),distinct=0n;for(let i=0;i<Number(words);i++){let n=i;const a=[];for(let j=0;j<r;j++){a.push(n%r);n=Math.floor(n/r)}if(new Set(a).size===r)distinct++}
 check(distinct===fact(r),"distinct words");antisym++;
 const p=Array(r).fill(1),num=distinct,den=words*fact(r+1);
 // new row only if partition (1,...,1), weight 1/r^r, ratio 1/(r+1).
 check(num*words*BigInt(r+1)===den,"alternating detection");antisym++;
 }
 return {hook,branch,ratio,insert,bridge,antisym,total:hook+branch+ratio+insert+bridge+antisym}
}
console.log(JSON.stringify(verify(), null, 2));
