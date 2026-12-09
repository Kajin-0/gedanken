// T46 exact BigInt real-space projected-defect path audit. Node.js compatible.
const L=64, mask=(1n<<64n)-1n;let A=0n;for(let i=0;i<L;i+=2)A|=1n<<BigInt(i);let B=mask^A;
const bit=(x,i)=>Number((x>>BigInt((i+L)%L))&1n);
const flip=(x,i)=>x^(1n<<BigInt(i))^(1n<<BigInt((i+1)%L));
const U=x=>{let y=x&(((x<<1n)&mask)|(x>>63n));let n=0;while(y){y&=y-1n;n++}return n};
const adj=x=>{let a=[];for(let i=0;i<L;i++)if(bit(x,i)!==bit(x,i+1)){let y=flip(x,i);if(U(y)===1)a.push(y)}return a};
const choose=(n,k)=>{let b=1n;for(let i=1;i<=k;i++)b=b*BigInt(n-i+1)/BigInt(i);return b};
let checks=0,maxSupport=0;for(let g of [A,B]){let v=new Map([[flip(g,0),BigInt(bit(g,1)-bit(g,0))]]);for(let k=0;k<=12;k++){for(let r=0;r<L;r++){let d=r>L/2?r-L:r;let got=(v.get(flip(g,r))||0n)*BigInt(bit(g,r+1)-bit(g,r));let want=0n;if(k%2===0&&Math.abs(d)<=k&&(k+d)%2===0){let m=k/2;want=choose(2*m,m)/BigInt(m+1)*choose(k,(k+d)/2)}if(got!==want)throw Error(`k=${k},r=${r},got=${got},want=${want}`);checks++}maxSupport=Math.max(maxSupport,v.size);let w=new Map();for(let [x,c] of v)for(let y of adj(x))w.set(y,(w.get(y)||0n)-c);v=w}}
console.log({L,maxOrder:12,checks,maxSupport,result:"PASS"});
