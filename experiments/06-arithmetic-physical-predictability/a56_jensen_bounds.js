function verify(){
 const D=10n**24n;
 const rootFloor=(x,k)=>{let l=0n,h=1n;while(h**BigInt(k)<=x)h*=2n;while(h-l>1n){let m=(h+l)/2n;if(m**BigInt(k)<=x)l=m;else h=m}return l};
 const ceilDiv=(a,b)=>(a+b-1n)/b;
 const rows=[];let checks=0;
 const test=(x,l)=>{if(!x)throw Error(l);checks++};
 for(let n=1;n<=10;n++){
  const nB=BigInt(n),scale=4n**nB;
  const root=rootFloor(scale*D**3n,3);
  test(root**3n<=scale*D**3n&&(root+1n)**3n>scale*D**3n,"cube interval");
  const lo=D+3n*scale*root-4n*D*scale,hi=D+3n*scale*(root+1n)-4n*D*scale,den=4n*D,p=2n*nB+1n;
  test(lo>0n,"positive Jensen lower");
  const lower=lo**p/den**p+1n,upper=ceilDiv(hi**p,den**p);
  test(lower<=upper,"interval");
  const simpleNum=(2n**nB-1n)**2n,simpleDen=4n,simpleLower=simpleNum**p/simpleDen**p+1n;
  rows.push({stage:n,parsevalIntegerLower:String(simpleLower),jensenIntegerLower:String(lower),thresholdUpperCeil:String(upper),log10Lower:Math.log10(Number(String(lower).slice(0,15)))+String(lower).length-Math.min(15,String(lower).length)});
 }
 const x=(7n**7n*D**9n)/(2n**7n),root=rootFloor(x,9);
 test(root**9n*2n**7n<=7n**7n*D**9n&&(root+1n)**9n*2n**7n>7n**7n*D**9n,"ninth root");
 const lo=9n*root-14n*D,hi=9n*(root+1n)-14n*D,den=4n*D;
 const first=lo**3n/den**3n+1n;test(first>=8n,"event-specific bound");
 return {status:"PASS",checks,rows,event1:{rawL1Displacement:"1/16",thetaMass:"7/16",weightedResidualEnergyUpper:"1/8",coefficientCountLower:String(first),thresholdUpperCeil:String(ceilDiv(hi**3n,den**3n))},scope:"exact BigInt rational root enclosures and integer lower bounds; no feasible polynomial search or matching upper bound"};
}
console.log(JSON.stringify(verify(),null,2));
