function a38(){
 const abs=n=>n<0n?-n:n,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){let t=a%b;a=b;b=t}return a||1n};
 const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d}let g=gcd(n,d);return[n/g,d/g]},add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>Q(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),ab=a=>Q(abs(a[0]),a[1]),lt=(a,b)=>a[0]*b[1]<b[0]*a[1],min=(a,b)=>lt(a,b)?a:b,num=a=>Number((a[0]*(10n**24n))/a[1])/1e24,Z=Q(0),O=Q(1),pow2=n=>Q(1n,1n<<BigInt(n)),fmt=a=>a[0]+"/"+a[1];
 const C=(a=Z,b=Z)=>[a,b],ca=(a,b)=>C(add(a[0],b[0]),add(a[1],b[1])),cs=(a,b)=>ca(a,C(neg(b[0]),neg(b[1]))),cm=(a,b)=>C(sub(mul(a[0],b[0]),mul(a[1],b[1])),add(mul(a[0],b[1]),mul(a[1],b[0]))),scale=(a,b)=>C(mul(a[0],b),mul(a[1],b)),conj=a=>C(a[0],neg(a[1])),l1=a=>add(ab(a[0]),ab(a[1]));
 const atan=(q,n)=>{let x=Q(1,q),xx=mul(x,x),t=x,s=Z;for(let k=0;k<n;k++){s=add(s,div(t,Q(2*k+1)));t=neg(mul(t,xx))}return s};
 function pi(bits){let n=bits+8,p=sub(mul(Q(16),atan(5,n)),mul(Q(4),atan(239,n))),D=1n<<BigInt(bits+4);return Q(p[0]*D/p[1],D)}
 function expPhase(x,k,P,bits){let y=mul(x,Q(k));let n=y[0]/y[1],r=sub(y,Q(n));if(lt(Q(1,2),r))r=sub(r,O);if(lt(r,Q(-1,2)))r=add(r,O);let th=mul(mul(Q(2),P),r),s=C(O),t=C(O),rem=O,N=0;
 // Taylor remainder bounded by 4^(N+1)/(N+1)! on real arguments |theta|<4.
 do{N++;t=scale(cm(t,C(Z,th)),Q(1,N));s=ca(s,t);rem=mul(rem,Q(4,N))}while(!lt(mul(rem,Q(4,N+1)),pow2(bits)));
 return s}
 const mass=w=>w.reduce((s,[a,b,c])=>add(s,mul(sub(b,a),c)),Z);
 const positivity=(w,k)=>w.reduce((s,[a,b,c])=>add(s,div(sub(b,a),add(O,mul(Q(k),c)))),Z);
 function cert(w,path,tol,bits=40){
  const P=pi(bits),eps=pow2(bits),z=mass(w),cache=new Map();cache.set(0,C(z));
  function mom(k){if(k<0)return conj(mom(-k));if(cache.has(k))return cache.get(k);let s=C();for(const [a,b,c] of w){let d=cs(expPhase(b,k,P,bits),expPhase(a,k,P,bits));s=ca(s,scale(C(d[1],neg(d[0])),div(c,mul(Q(2*k),P))))}cache.set(k,s);return s}
  // Each interval Fourier integral error <= 6*eps/|k| before weighting. Sum weights <= cell count.
  const momentError=mul(Q(6*w.length),eps);
  function upper(poly){let s=C(),A=Z;for(const [j,a] of poly){A=add(A,l1(a));for(const [k,b] of poly)s=ca(s,cm(cm(conj(a),b),mom(k-j)))}return {value:add(s[0],mul(momentError,mul(A,A))),A}}
  let radius=O,slack=O;
  for(let i=0;i<path.length;i++){let u=upper(path.slice(i)),g=sub(z,u.value);if(!lt(Z,g))return{pass:false,reason:"suffix"};slack=min(slack,g);radius=min(radius,div(g,mul(Q(2),add(O,mul(u.A,u.A)))))}
  let u=upper([[0,C(Q(-1))],...path]),g=sub(mul(mul(tol,tol),z),u.value);if(!lt(Z,g))return{pass:false,reason:"endpoint"};slack=min(slack,g);radius=min(radius,div(g,mul(Q(2),add(mul(tol,tol),mul(u.A,u.A)))));
  return {pass:true,radius,slack,endpointUpper:u.value,mass:z}
 }
 const w=[[Q(-1,4),Q(-1,16384),pow2(30)],[Q(-1,16384),Q(1,16384),Q(1,2)],[Q(1,16384),Q(1,4),pow2(30)]];
 let checks=0,rows=[],prior=O;
 const test=x=>{if(!x)throw Error("diagnostic failure");checks++};
 for(let n=1;n<=4;n++){
  let tol=pow2(n),a=sub(O,pow2(n+2)),path=[[n,C(a)]],r=cert(w,path,tol,36);test(r.pass);
  let k=1n;while(!lt(positivity(w,k),pow2(n+1)))k*=2n;
  let posRadius=div(sub(pow2(n),positivity(w,k)),Q(2n*k)),radius=min(min(r.radius,posRadius),min(div(prior,Q(2)),pow2(n)));
  test(lt(Z,radius));test(lt(radius,prior));test(lt(add(positivity(w,k),mul(Q(k),radius)),pow2(n)));
  // Independent monomial inequality: |a exp(i theta)-1|^2 <= (1-a)^2 + a(2pi n x)^2.
  let m2=w.reduce((s,[l,h,v])=>add(s,mul(v,div(sub(mul(mul(h,h),h),mul(mul(l,l),l)),Q(3)))),Z),err=add(mul(mul(sub(O,a),sub(O,a)),mass(w)),mul(mul(a,mul(Q(44*n,7),Q(44*n,7))),m2));
  test(lt(err,mul(mul(tol,tol),mass(w))));
  rows.push({stage:n,m:n,tolerance:num(tol),radius:num(radius),radiusExact:fmt(radius),positivityK:k.toString(),normalizedSquaredErrorUpper:num(div(r.endpointUpper,r.mass)),independentSquaredErrorUpper:num(div(err,r.mass))});prior=radius;
 }
 test(!cert(w,[[1,C(Q(2))]],Q(1,2),36).pass);
 test(!cert(w,[[1,C(Q(0))]],Q(1,2),36).pass);
 return {status:"PASS",checks,stages:rows,scope:"exact rational Fourier moment and nested certificate checks on a synthetic finite-stage center; not execution of unbounded dense search or construction of the limiting density"}
}
console.log(JSON.stringify(a38(),null,2));
