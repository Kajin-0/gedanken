function diagnostics(){
 const pi=Math.PI,a=.4,b=.02,K=4,N=512;
 const sinc=x=>Math.abs(x)<1e-12?1:Math.sin(pi*x)/(pi*x);
 const dsinc=x=>Math.abs(x)<1e-7?-pi*pi*x/3:(pi*x*Math.cos(pi*x)-Math.sin(pi*x))/(pi*x*x);
 const ker=t=>2*a*sinc(2*a*t)*sinc(2*b*t)**K;
 const dker=t=>2*a*(2*a*dsinc(2*a*t)*sinc(2*b*t)**K+sinc(2*a*t)*K*sinc(2*b*t)**(K-1)*2*b*dsinc(2*b*t));
 let err=0,derr=0,count=0;
 for(let j=0;j<=40;j++){let t=(j-20)*.319;for(let i=0;i<=16;i++){let x=(i-8)*.0375,rr=0,ii=0,dr=0,di=0;for(let k=-N;k<=N;k++){let c=Math.cos(2*pi*x*k),s=Math.sin(2*pi*x*k);let q=ker(t-k),dq=dker(t-k);rr+=q*c;ii+=q*s;dr+=dq*c;di+=dq*s;}let p=2*pi*x*t;err=Math.max(err,Math.hypot(rr-Math.cos(p),ii-Math.sin(p)));derr=Math.max(derr,Math.hypot(dr+2*pi*x*Math.sin(p),di-2*pi*x*Math.cos(p)));count++;}}
 let seed=20261208;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 let cross=0,ratio=0;
 for(let k=0;k<1000;k++){let m=0,M=1+Math.floor(rand()*20),v=Array.from({length:30},()=>rand()),v0=rand(),sum=0,upper=0;const an=n=>(1+Math.abs(n))**-4;for(let j=M;j<70;j++)for(let n=-50;n<=50;n++){let q=0;for(let l=Math.min(j,j+n);l<Math.max(j,j+n);l++){if(l===-1)q+=v0;else if(l>=0&&l<v.length)q+=v[l];}sum+=an(n)*q;}for(let n=-50;n<=50;n++)upper+=Math.abs(n)*an(n)*(v.reduce((a,b)=>a+b,0)+(Math.abs(n)>=M-m+1?v0:0));if(sum>upper+1e-12)throw Error("crossing bound");ratio=Math.max(ratio,sum/upper);cross++;}
 if(err>2e-8||derr>2e-8)throw Error("interpolation truncation tolerance");
 return {kernel:{a,b,K,N,spectralBand:[-.3,.3],plateau:[-.32,.32]},interpolationChecks:count,derivativeChecks:count,maxInterpolationError:err,maxDerivativeError:derr,crossingChecks:cross,maxCrossingRatio:ratio,seed:20261208,status:"PASS",scope:"finite deterministic floating-point sampling and finite combinatorial crossing checks, not proof of infinite-dimensional theorem"};
}
console.log(JSON.stringify(diagnostics(),null,2));
