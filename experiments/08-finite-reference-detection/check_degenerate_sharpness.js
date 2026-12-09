// Exact and physical detector diagnostics.
console.log(JSON.stringify((function verify(){
 const A=[.75,.25,.25,.25],B=[.25,.25,.25,.75],Am=[.75,-.25,-.25,.25],Bm=[.25,-.25,-.25,.75],add=(a,b)=>a.map((x,i)=>x+b[i]),mul=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]],tp=a=>[a[0],a[2],a[1],a[3]],tr=a=>a[0]+a[3];
 function h(a,b){const s=add(a,b),u=s[0],v=s[1],w=s[3],y=(2*b[1]-v*(b[0]/u+b[3]/w))/(u+w-v*v*(1/u+1/w)),x=(b[0]-v*y)/u,z=(b[3]-v*y)/w;return 2*(tr(b)-b[0]*x-2*b[1]*y-b[3]*z);}
 const P0=(h(A,B)+h(Am,Bm))/8;if(Math.abs(P0-3/16)>1e-14)throw Error("baseline");
 let exact=0,rows=[],maxRotErr=0,detectorCases=0,outcomes=0,maxQFIErr=0,maxProbErr=0,maxAdvErr=0;
 for(let p of [1n,2n,3n,7n,11n])for(let q of [13n,29n,100n,1000n,1000000n,1000000000n]){
  if(p>=q)continue;const d=p*p+q*q,U=[q*q-p*p,-2n*p*q,2n*p*q,q*q-p*p],N=add(mul([3n,1n,1n,1n],U),[3n,-1n,-1n,1n].map(x=>x*d)),T=[2n*q*(p+3n*q),-2n*p*(p+3n*q),2n*p*(q-p),2n*q*(q-p)];
  if(N.some((x,i)=>x!==T[i])||N[0]*N[3]-N[1]*N[2]!==4n*(p+3n*q)*(q-p)*d||(N[0]+N[3])**2n+(N[1]-N[2])**2n!==64n*q*q*d)throw Error("exact rotation identity");exact++;
 }
 for(let t of [.1,.03,.01,.003,.001,.0001,.00001,.000001,.0000001]){
   const angle=2*Math.atan(t),d=1+t*t,U=[(1-t*t)/d,-2*t/d,2*t/d,(1-t*t)/d],Y=add(mul(A,U),Am),det=Y[0]*Y[3]-Y[1]*Y[2],nn=Math.hypot(tr(Y),Y[1]-Y[2]),P=add(mul(Y,tp(Y)),[det,0,0,det]).map(x=>x/nn),ell=t*t/(4*Math.sqrt(d)*(Math.sqrt(d)+1)),P1=h(P,add(B,Bm))/8,drop=P0-P1;
   maxRotErr=Math.max(maxRotErr,Math.abs(nn-2/Math.sqrt(d)));
   if(det<=0||drop<=0||Math.abs(drop/angle-1/32)>.01||Math.abs(ell/(angle*angle)-1/32)>.001)throw Error("asymptotic");
   rows.push({theta:angle,loss:ell,potential_drop:drop,drop_over_loss:drop/ell,drop_over_sqrt_loss:drop/Math.sqrt(ell)});
 }
 for(let g of [2,3,4,5,6,7,8,12,16,32,64,100,1000]){
   const m=BigInt(g);if(2n*(m+1n)*(m-1n)**2n+2n*(m-1n)*(m+1n)**2n!==4n*m*(m*m-1n))throw Error("exact QFI");
   const p=(1+1/g)/4,q=(1-1/g)/4,s=Math.sqrt(1-1/(g*g)),psi=[Math.sqrt(q),Math.sqrt(p),Math.sqrt(p),Math.sqrt(q)],Es=[0,1,g,g+1],mean=psi.reduce((z,x,i)=>z+x*x*Es[i],0),Q=4*psi.reduce((z,x,i)=>z+x*x*(Es[i]-mean)**2,0),r=Math.SQRT1_2,proj=[[1,0,0,0],[0,r,r,0],[0,r,-r,0],[0,0,0,1]];
   let probs=[];
   for(let k=0;k<4;k++){let R=[0,0,0,0];for(let signal=0;signal<2;signal++){const v=[0,1].map(a=>r*[0,1].reduce((z,b)=>z+proj[k][2*signal+b]*psi[2*a+b],0));R=add(R,[v[0]*v[0],v[0]*v[1],v[1]*v[0],v[1]*v[1]]);}let prob=tr(R);probs.push(prob);let qout=4*g*g*(R[1]/prob)**2;maxQFIErr=Math.max(maxQFIErr,Math.abs(Q-qout)/Q);maxProbErr=Math.max(maxProbErr,Math.abs(prob-.25));if(Math.abs(Q-qout)>1e-10*Math.max(1,Q)||Math.abs(prob-.25)>1e-13)throw Error("conditional QFI");outcomes++;}
   const v=[0,1].map(a=>[0,1].reduce((z,i)=>z+[0,1].reduce((zz,b)=>zz+r*proj[1][2*i+b]*psi[2*a+b],0),0)),eta=v[0]**2+v[1]**2,adv=eta-probs[1];
   maxAdvErr=Math.max(maxAdvErr,Math.abs(adv-s/4));if(Math.abs(adv-s/4)>1e-13||Math.abs(Q-(g*g-1))>1e-10*Math.max(1,Q))throw Error("detector advantage");detectorCases++;
 }
 return {exact_rational_rotation_cases:exact,rotation_asymptotic_cases:rows.length,rotation_rows:rows,max_nuclear_norm_error:maxRotErr,exact_qfi_identity_cases:detectorCases,physical_detector_configurations:detectorCases,conditional_outcomes_checked:outcomes,max_relative_qfi_error:maxQFIErr,max_null_probability_error:maxProbErr,max_advantage_error:maxAdvErr,status:"PASS"};
})(),null,2));
