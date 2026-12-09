function verify(){
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a||1n};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>Q(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),pow=(a,k)=>Q(a[0]**BigInt(k),a[1]**BigInt(k)),lt=(a,b)=>a[0]*b[1]<b[0]*a[1],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],abs=a=>a[0]<0n?neg(a):a,str=a=>a[0]+"/"+a[1];
 const min=(a,b)=>lt(a,b)?a:b;let checks=0;const test=(x,l)=>{if(!x)throw Error(l);checks++};
 const rows=[];
 for(let n=1;n<=12;n++){
   const eps=Q(1,2n**BigInt(n)),eta=eps,theta=div(eps,Q(32)),rho=sub(Q(1),mul(Q(5),theta)),round=min(div(theta,Q(4)),div(eta,Q(4)));
   const endpoint=add(add(sub(Q(1),rho),mul(rho,mul(Q(3),theta))),round),suffix=add(mul(rho,add(Q(1),mul(Q(4),theta))),round),resource=add(mul(rho,div(eta,Q(2))),round);
   test(lt(Q(0),rho),"positive scale");test(lt(endpoint,eps),"endpoint strict");test(lt(suffix,Q(1)),"suffix strict");test(lt(resource,eta),"resource strict");
   // Toy A=3, not actual seed, check integer K recipe enforces both active and resource bounds.
   const A=Q(3),ceil=x=>(x[0]+x[1]-1n)/x[1],x=ceil(div(mul(Q(2),A),theta)),y=ceil(div(mul(Q(2),A),eta)),K=4n*(x*x+y**BigInt(2*n+1)+1n);
   test(!lt(Q(K),pow(div(mul(Q(2),A),theta),2)),"active margin");test(!lt(Q(K),pow(div(mul(Q(2),A),eta),2*n+1)),"resource margin");
   rows.push({n,endpointOverTolerance:str(div(endpoint,eps)),suffixUpper:str(suffix),resourceOverBudget:str(div(resource,eta))});
 }
 const Padd=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>add(a[i]||Q(0),b[i]||Q(0)));
 const Pscale=(a,c)=>a.map(x=>mul(x,c));
 const Pmul=(a,b)=>{let z=Array.from({length:a.length+b.length-1},()=>Q(0));for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]=add(z[i+j],mul(a[i],b[j]));return z};
 const integrate=(p,a,b)=>p.reduce((s,x,i)=>add(s,mul(div(x,Q(i+1)),sub(pow(b,i+1),pow(a,i+1)))),Q(0));
 const pol=[[Q(1)],[Q(0),Q(4)]];
 for(let n=2;n<=8;n++)pol.push(Pscale(Padd(Pscale(Pmul([Q(0),Q(4)],pol[n-1]),Q(2*n-1)),Pscale(pol[n-2],Q(-(n-1)))),Q(1,n)));
 const I0=Q(-1,4),I1=Q(1,4),c0=[Q(1,2),Q(1,4)],badL=Q(-1,20),badR=add(badL,Q(1,1000000)),floor=Q(2,5),e=Q(1,10000),Z=Q(1,4);
 const int0=p=>integrate(Pmul(p,c0),I0,I1);
 const intU=p=>sub(int0(p),integrate(Pmul(p,Padd(c0,[neg(e)])),badL,badR));
 const d=sub(int0([Q(1)]),intU([Q(1)])),momentCases=[];
 for(let M of [0,2,4,8]){
   const dim=M+1,ps=pol.slice(0,dim),lam=div(mul(floor,Q(1,2)),Q(2*M+1)),bound=div(mul(Q(2*dim),d),lam);
   test(lt(mul(Q(dim),d),div(lam,Q(2))),"Gram margin");
   const G=ps.map(a=>ps.map(b=>intU(Pmul(a,b)))),rhs=ps.map(p=>sub(int0(p),intU(p))),B=G.map((a,i)=>[...a,rhs[i]]);
   for(let j=0;j<dim;j++){
     test(lt(Q(0),B[j][j]),"positive pivot");
     const pivot=B[j][j];for(let k=j;k<=dim;k++)B[j][k]=div(B[j][k],pivot);
     for(let i=0;i<dim;i++)if(i!==j){const v=B[i][j];for(let k=j;k<=dim;k++)B[i][k]=sub(B[i][k],mul(v,B[j][k]));}
   }
   const c=B.map(a=>a[dim]),sum=c.reduce((s,x)=>add(s,abs(x)),Q(0));
   test(lt(sum,bound),"repair coefficient sum");
   for(let i=0;i<dim;i++)test(eq(G[i].reduce((s,x,j)=>add(s,mul(x,c[j])),Q(0)),rhs[i]),"moment repair exact");
   test(lt(add(d,mul(Z,bound)),Q(1,1000)),"displacement majorant");
   momentCases.push({degree:M,coefficientSumBound:str(bound),rawLoss:str(d)});
 }
 // Finite base-4 digit interval separation: tails strictly below next threshold.
 const digitCases=1024;
 for(let bits=0;bits<digitCases;bits++){
  let value=Q(0);for(let i=0;i<10;i++)if((bits>>i)&1)value=add(value,Q(2,4n**BigInt(i+1)));
  for(let i=0;i<10;i++){
   const lam=Q(2,4n**BigInt(i+1)),threshold=mul(Q(2,3),lam),tail=div(lam,Q(3)),err=div(lam,Q(6)),bit=(bits>>i)&1;
   const unlistedTail=Q(2,3n*4n**10n);
   test(bit?lt(threshold,sub(value,err)):lt(add(add(value,unlistedTail),err),threshold),"digit separation with arbitrary unlisted tail");
   if(bit)value=sub(value,lam);
  }
 }
 return {status:"PASS",checks,scope:"exact scalar stage-margin checks, toy finite moment repair for nonconstant positive parent, and finite base-four digit decoding; no huge block materialization or infinite construction",stageCases:rows,momentCases,digitCases};
}
console.log(JSON.stringify(verify(),null,2));
