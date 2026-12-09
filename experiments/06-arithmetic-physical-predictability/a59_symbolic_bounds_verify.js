function verify(){
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a||1n};
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>Q(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),neg=a=>Q(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),pow=(a,k)=>Q(a[0]**BigInt(k),a[1]**BigInt(k)),lt=(a,b)=>a[0]*b[1]<b[0]*a[1],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],str=a=>a[0]+"/"+a[1];
 let checks=0;const test=(x,l)=>{if(!x)throw Error(l);checks++};
 const a=Q(1,100000000),L=10n**16n,D=4n*L*L,Z=Q(1,4),parent=Q(9,1000000);
 test(!lt(mul(Q(L+1n),pow(a,2)),Q(1)),"Fejer side bound");
 test(eq(div(Q(L*L),Q(D)),Q(1,4)),"seed quadratic correction");
 let exp5=Q(1),term=Q(1);for(let i=1;i<=6;i++){term=mul(term,Q(5,i));exp5=add(exp5,term);}
 test(lt(Q(100),exp5),"exp(5)>100");
 //  e<4 follows from sum_{n>=2}1/n! <= sum_{n>=2} 2^{-(n-1)}=1.
 test(16n*L===2n*8n*L,"symbolic A exponent");
 const lost=mul(Q(1,2),mul(Q(4),a)),diag=sub(Q(1,20),mul(Q(3),lost)),coef=mul(Q(21),lost),P=mul(Q(3),coef);
 test(lt(Q(1,21),diag),"moment Gram diagonal dominance");
 test(lt(P,Q(1,500000)),"repair sup margin");
 const movement=add(lost,mul(Z,Q(1,500000)));
 test(lt(movement,Q(1,1000000)),"displacement");
 test(lt(add(movement,Q(1,10000000)),parent),"strict nesting");
 test(lt(Q(1,10000000),Q(1,64)),"event 3 stage radius");
 // K=4096 A^3, D_F=100 K^2 A. All A>=1.
 test(eq(Q(4096),pow(Q(64),2)),"active block norm");
 test(eq(Q(4096),pow(Q(16),3)),"resource cube");
 test(lt(Q(8),Q(9)),"sqrt(8)<3");
 test(lt(Q(32),Q(36)),"bad endpoint sqrt bound <6");
 const seedErr=Q(1,100),truncErr=Q(1,100),badComplete=Q(3,1000),badEndpoint=Q(6,1000),active=Q(1,32),scale=Q(3,4),round=Q(1,100);
 const baseErr=add(add(seedErr,truncErr),badEndpoint),baseSuffix=add(add(add(Q(1),seedErr),truncErr),add(badComplete,active));
 const endpoint=add(add(sub(Q(1),scale),mul(scale,baseErr)),round),suffix=add(mul(scale,baseSuffix),round),resource=add(mul(scale,Q(1,16)),round);
 test(lt(endpoint,Q(29,100)),"endpoint");
 test(lt(suffix,Q(81,100)),"suffix");
 test(lt(resource,Q(6,100)),"resource");
 // eps_b=1/[10^6 (KA)^2], r=eps_b/1600, KA>=1.
 test(lt(Q(1,1600000000),Q(1,10000000)),"radius bound");
 const ballInc=Q(16,1600000000);
 test(lt(add(pow(Q(29,100),2),ballInc),Q(1,4)),"ball endpoint");
 test(lt(add(pow(Q(81,100),2),ballInc),Q(1)),"ball suffix");
 test(lt(add(Q(1,18),Q(1,100)),Q(1,8)),"P3");
 // Small exact test of moment repair mechanics (NOT the giant bad set):
 // illustrative piecewise constant u=.5 except tiny rational interval [0,1/100000000] where u=1/1000.
 const pol=[[Q(1)],[Q(0),Q(4)],[Q(-1,2),Q(0),Q(24)]];
 const prod=(x,y)=>{const z=Array.from({length:x.length+y.length-1},()=>Q(0));for(let i=0;i<x.length;i++)for(let j=0;j<y.length;j++)z[i+j]=add(z[i+j],mul(x[i],y[j]));return z;};
 const int=(v,x,y)=>v.reduce((s,c,i)=>add(s,mul(div(c,Q(i+1)),sub(pow(y,i+1),pow(x,i+1)))),Q(0));
 const I0=Q(-1,4),I1=Q(1,4),B0=Q(0),B1=a,base=Q(1,2),depth=sub(base,Q(1,1000));
 const intU=v=>sub(mul(base,int(v,I0,I1)),mul(depth,int(v,B0,B1)));
 const G=pol.map(x=>pol.map(y=>intU(prod(x,y)))),rhs=pol.map(x=>sub(mul(base,int(x,I0,I1)),intU(x)));
 const A=G.map((row,i)=>[...row,rhs[i]]);
 for(let j=0;j<3;j++){let d=A[j][j];for(let k=j;k<4;k++)A[j][k]=div(A[j][k],d);for(let i=0;i<3;i++)if(i!==j){let c=A[i][j];for(let k=j;k<4;k++)A[i][k]=sub(A[i][k],mul(c,A[j][k]));}}
 const c=A.map(row=>row[3]);for(let i=0;i<3;i++)test(eq(G[i].reduce((s,x,j)=>add(s,mul(x,c[j])),Q(0)),rhs[i]),"toy exact moment correction");
 return {status:"PASS",checks,scope:"Exact rational arithmetic for symbolic uniform inequalities and a separate small toy moment-repair calculation. Does not expand giant polynomial, evaluate its giant exceptional set, materialize its exact moments or execute the infinite construction.",parameters:{a:str(a),L:String(L),D:String(D),A:"2^(16 L)",K:"4096 A^3",truncationDegree:"100 K^2 A",baseDegree:"8 D L",floor:"1/(10^6 (K A)^2)",radius:"floor/1600"},bounds:{rawL1Movement:str(movement),endpoint:str(endpoint),suffix:str(suffix),ell3:str(resource),ballSquaredIncrement:str(ballInc),positivityUpper:str(add(Q(1,18),Q(1,100)))}};
}
console.log(JSON.stringify(verify(),null,2));
