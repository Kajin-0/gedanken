// Deterministic log-domain constituent arithmetic diagnostics.
const logadd=(a,b)=>{let m=Math.max(a,b);return m+Math.log(Math.exp(a-m)+Math.exp(b-m));};
const lf=n=>{let s=0;for(let j=2;j<=n;j++)s+=Math.log(j);return s;};
const logtail=(n,x)=>{let v=0;for(let j=1;j<n;j++)v=logadd(v,j*Math.log(x)-lf(j));return -x+v;};
let cases=0,maxExcess=-Infinity;let worst={};
for(let d=2;d<=16;d++)for(let ell of [1,2,4,8,16,32,64,128,256,512,768,1024,2048,4096,8192]){
 let x=Math.exp(ell/64)*Math.pow(d,-1/16);
 let actual=40*Math.log(2)+logadd(logtail(d,x),lf(d+19)-lf(d-1)+logtail(d+20,x));
 let bound=40*Math.log(2)+logadd(d*Math.log(2),(d+20)*Math.log(2)+lf(d+19)-lf(d-1))-x/2;
 if(actual>bound+1e-8)throw Error("tail");
 if(actual-bound>maxExcess){maxExcess=actual-bound;worst={d,ell};}cases++;
}
let momentCases=0,minRatio=1;
for(let k of [1,2,4,8,16])for(let L of [1,10,1000])for(let H of [1,1.001,1.01,1.1,2,4,8,16,32,64,128,256,1024,1e4,1e6]){
 let logx=H===1?-Infinity:H+Math.log1p(-Math.exp(1-H));
 let logden=k*Math.log(L*H);
 let val=logadd(1,logx-logden);
 let lower=Math.max(1,H-logden);
 if(val+1e-9<lower)throw Error("moment");
 minRatio=Math.min(minRatio,val/H);momentCases++;
}
let cross=[];for(let d of [2,3,8,16]){let a=Math.pow(d,-1/16)/2;let lo=1,hi=1e5;for(let j=0;j<100;j++){let mid=(lo+hi)/2;let f=Math.log(mid)+mid/8-a*Math.exp(mid/64);if(f>0)lo=mid;else hi=mid;}cross.push({d,ell:hi,log10_s_min:hi/Math.log(10)});}
console.log(JSON.stringify({tail_cases:cases,max_log_excess:maxExcess,worst,moment_cases:momentCases,min_sampled_moment_ratio:minRatio,illustrative_envelope_crossings:cross,status:"PASS",notes:"Gamma-tail majorant (not exact polynomial or error); crossings omit prefactors and all other proof constants; not certified practical onset."},null,2));
