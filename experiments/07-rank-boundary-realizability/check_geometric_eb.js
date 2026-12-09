// Deterministic exact matrix identities and exponent / scalar derivative checks.
console.log(JSON.stringify((function verify(){
 let seed=20261208;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%17-8};
 const H=[[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]];
 const mat=(f)=>Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>f(i,j)));
 const conj=(A)=>mat((i,j)=>H[i].reduce((s,x,k)=>s+x*H[j].reduce((t,y,l)=>t+A[k][l]*y,0),0));
 function F(x){let w=x.slice(1),q=w.reduce((s,z)=>s+z*z,0);return conj(mat((i,j)=>i===0||j===0?(i===j?20*x[0]**2:0):i===j?20*(w[i-1]**2+w[(i+1)%3]**2)+q:-20*w[i-1]*w[j-1]));}
 function DF(x,h){let w=x.slice(1),v=h.slice(1),q=2*w.reduce((s,z,i)=>s+z*v[i],0);return conj(mat((i,j)=>i===0||j===0?(i===j?40*x[0]*h[0]:0):i===j?40*(w[i-1]*v[i-1]+w[(i+1)%3]*v[(i+1)%3])+q:-20*(w[i-1]*v[j-1]+v[i-1]*w[j-1])));}
 let identity=0,kernel=0,rankCases=[0,0,0,0,0];
 for(let i=0;i<600;i++){
   let x=[rnd(),rnd(),rnd(),rnd()], h=[rnd(),rnd(),rnd(),rnd()];if(i%4===0)x=[0,0,0,0];if(i%4===1)x[0]=0;if(i%4===2)x=[x[0],0,0,0];
   let fx=F(x),fh=F(h),d=DF(x,h),sum=F(x.map((z,j)=>z+h[j]));
   for(let a=0;a<4;a++)for(let b=0;b<4;b++){if(sum[a][b]!==fx[a][b]+d[a][b]+fh[a][b])throw Error("quadratic identity");identity++;}
   let nullcols=[];if(!x[0])nullcols.push(0);if(x.slice(1).every(z=>z===0))nullcols.push(1,2,3);
   rankCases[4-nullcols.length]++;
   for(let k of nullcols)for(let a=0;a<4;a++){if(d[a].reduce((s,z,j)=>s+z*H[j][k],0)!==0)throw Error("kernel derivative");kernel++;}
 }
 // Choi regularization score from exact earlier witness: -9/4+(1/20)*(63/4).
 const regularizedScore=-9/4+63/80;if(regularizedScore>=0)throw Error("non-SOS gap");
 let ladders=0;
 for(let m of [1,2,3,4,8,16])for(let theta of [.01,.05,.1,.5,1]){
   let a=Array(m).fill(0);a[m-1]=1/16;for(let j=m-2;j>=0;j--)a[j]=theta*a[j+1]/4;
   let b=a.map(v=>theta*v);b.push(1/4);let beta=Math.min(...b);
   for(let k=1;k<=m;k++)if(!(b[k]>a[k-1]&&b[k]<=1/4))throw Error("rank gap ladder");
   if(!(beta>0&&2*Math.min(...b)-beta>0&&2*Math.max(...a)<1&&2*Math.max(...b)<1))throw Error("rate exponents");
   ladders++;
 }
 let cases=0,maxRatio=0;for(let M of [2,4,16,64,1024])for(let x of [1e-8,1e-5,.01,.1,.5,1])for(let k of [0,1,Math.floor(M/2),M]){
   const g=k/x-(M-k)/(M-x), g2=-k/(x*x)-(M-k)/((M-x)**2);
   const val=Math.abs(g*g+g2)*x*x/((k+1)**2);if(val>4+1e-12)throw Error("relative scalar second derivative");maxRatio=Math.max(maxRatio,val);cases++;
 }
 return {quadratic_centers:600,exact_quadratic_entries:identity,exact_kernel_derivative_entries:kernel,rank_counts:rankCases,regularized_choi_witness:regularizedScore,threshold_ladders:ladders,finite_scalar_relative_derivatives:cases,max_scaled_scalar_second_derivative:maxRatio,status:"PASS"};
})(),null,2));
