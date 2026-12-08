// Exact finite checks; not formal proof of the full theorems.
function verify(){
const P=1009,mod=x=>((x%P)+P)%P;
function inv(x){let y=1,n=P-2;while(n){if(n&1)y=mod(y*x);x=mod(x*x);n>>=1}return y}
function rank(M,labels,offsets,steps,bonds){
 const L=labels.length,S=M*M,D=2*L*S,idx=(k,i,j,t)=>2*(k*S+i*M+j)+t;
 const A=new Int32Array(D),B=new Int32Array(D);
 for(let k=0;k<L;k++){for(let i=0;i<M;i++){A[idx(k,i,i,1)]=mod(offsets[i]+steps[i]*labels[k][i]);if(i+1<M){A[idx(k,i,i+1,1)]=mod(bonds[i]);A[idx(k,i+1,i,1)]=mod(bonds[i])}}B[idx(k,0,0,1)]=1}
 function bracket(X,Y){const Z=new Int32Array(D);for(let k=0;k<L;k++)for(let i=0;i<M;i++)for(let j=0;j<M;j++){let re=0,im=0;for(let l=0;l<M;l++){const a=idx(k,i,l,0),b=idx(k,l,j,0);re+=X[a]*Y[b]-X[a+1]*Y[b+1]-Y[a]*X[b]+Y[a+1]*X[b+1];im+=X[a]*Y[b+1]+X[a+1]*Y[b]-Y[a]*X[b+1]-Y[a+1]*X[b]}const z=idx(k,i,j,0);Z[z]=mod(re);Z[z+1]=mod(im)}return Z}
 const basis=new Map(),queue=[];
 function add(v){for(let i=0;i<D;i++)if(v[i]){if(basis.has(i)){const b=basis.get(i),c=v[i];for(let j=i;j<D;j++)v[j]=mod(v[j]-c*b[j])}else{const a=inv(v[i]);for(let j=i;j<D;j++)v[j]=mod(v[j]*a);basis.set(i,v);queue.push(v);return}}}
 add(A.slice());add(B.slice());for(let i=0;i<queue.length;i++){add(bracket(A,queue[i]));add(bracket(B,queue[i]))}
 return basis.size
}
const cases=[];for(const M of [2,3]){const labels=Array.from({length:2**M},(_,k)=>Array.from({length:M},(_,i)=>(k>>i)&1));for(const kind of ["homogeneous","inhomogeneous"]){const offsets=Array.from({length:M},(_,i)=>2+i),steps=Array.from({length:M},(_,i)=>kind==="homogeneous"?2:2+i),bonds=Array.from({length:M-1},(_,i)=>1+i);const C=kind==="homogeneous"?2**M-1:2**M,expected=C*(M*M-1)+2,actual=rank(M,labels,offsets,steps,bonds);if(actual!==expected)throw Error("Lie rank "+M+" "+kind+" "+actual);cases.push({M,kind,expected,actual})}}
// Exact fermionic CAR on every computational basis vector. Mode g is the final bit.
function c(n,j,create){const bit=(n>>j)&1;if(bit===(create?1:0))return null;let parity=0;for(let k=0;k<j;k++)parity^=(n>>k)&1;return [n^(1<<j),parity?-1:1]}
function comp(n,i,ci,j,cj){const b=c(n,j,cj);if(!b)return null;const a=c(b[0],i,ci);return a?[a[0],a[1]*b[1]]:null}
let car=0,last=0,swap=0;
for(let m=1;m<=6;m++)for(let n=0;n<2**m;n++){for(let i=0;i<m;i++)for(let j=0;j<m;j++)for(const cj of [false,true]){const a=comp(n,i,false,j,cj),b=comp(n,j,cj,i,false),out=new Map();for(const v of [a,b])if(v)out.set(v[0],(out.get(v[0])||0)+v[1]);for(const [k,v] of out)if(v!==((cj&&i===j&&k===n)?1:0))throw Error("CAR");if(cj&&i===j&&out.get(n)!==1)throw Error("CAR identity");car++}
if(m>1&&n<2**(m-1))for(let j=0;j<m-1;j++)for(const create of [false,true]){const a=c(n,j,create),b=c(n+(1<<(m-1)),j,create);if(a===null?b!==null:(!b||b[0]!==a[0]+(1<<(m-1))||b[1]!==a[1]))throw Error("last factor");last++}}
// Exact capture telescoping identity for rational normalized two-mode rotations.
for(let k=1;k<=20;k++){const a=BigInt(2*k),b=BigInt(k*k-1),d=BigInt(k*k+1);if(a*a+b*b!==d*d)throw Error("rotation");for(let N=1;N<=12;N++){let num=0n;for(let j=0;j<N;j++)num+=a*a*b**BigInt(2*j)*d**BigInt(2*(N-j-1));if(num+b**BigInt(2*N)!==d**BigInt(2*N))throw Error("capture");swap++}}
return {lie_cases:cases,car,last_mode_factorization:last,capture_telescoping:swap,total:cases.length+car+last+swap};
}
console.log(JSON.stringify(verify(),null,2));
