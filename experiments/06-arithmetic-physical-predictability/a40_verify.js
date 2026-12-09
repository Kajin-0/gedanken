function verify(){
  let seed=20261208;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
  const norm=a=>Math.hypot(...a),add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),scale=(a,x)=>a.map(v=>v*x),dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
  // SU(2) quaternion representation exp(-i t v.sigma).
  const prod=(a,b)=>[a[0]*b[0]-dot(a.slice(1),b.slice(1)),a[0]*b[1]+b[0]*a[1]+a[2]*b[3]-a[3]*b[2],a[0]*b[2]+b[0]*a[2]+a[3]*b[1]-a[1]*b[3],a[0]*b[3]+b[0]*a[3]+a[1]*b[2]-a[2]*b[1]];
  const exp=(a,t)=>{let r=norm(a),s=r?Math.sin(r*t)/r:t;return [Math.cos(r*t),...scale(a,s)]};
  const I=[1,0,0,0];let checks=0,maxCellRatio=0,maxGlobalRatio=0,maxNetRatio=0,maxNetNormRatio=0;
  const test=x=>{if(!x)throw Error("diagnostic failure");checks++};
  for(let k=0;k<500;k++){
    const drift=[2*rand()-1,2*rand()-1,2*rand()-1],kappa=.1+3*rand(),T=.1+3*rand(),cells=4+Math.floor(30*rand()),subcells=2+Math.floor(8*rand()),h=T/cells,M=norm(drift)+kappa;
    let fine=I,coarse=I;
    for(let i=0;i<cells;i++){
      let U=I,avg=[0,0,0];
      for(let j=0;j<subcells;j++){
        let v=[2*rand()-1,2*rand()-1,2*rand()-1];v=scale(v,kappa*rand()/norm(v));
        avg=add(avg,scale(v,1/subcells));U=prod(exp(add(drift,v),h/subcells),U);
      }
      let V=exp(add(drift,avg),h),err=norm(sub(U,V)),bound=M*M*h*h;
      test(err<=bound+1e-12);maxCellRatio=Math.max(maxCellRatio,err/bound);test(norm(avg)<=kappa+1e-12);
      fine=prod(U,fine);coarse=prod(V,coarse);
    }
    let err=norm(sub(fine,coarse)),bound=M*M*T*h;test(err<=bound+1e-12);maxGlobalRatio=Math.max(maxGlobalRatio,err/bound);
    // Traceless subfamily: shrink then round 3 real Pauli coordinates, exact norm in this subfamily.
    let v=[2*rand()-1,2*rand()-1,2*rand()-1];v=scale(v,kappa*rand()/norm(v));let delta=kappa*(.001+.5*rand()),step=delta/8;
    let v0=scale(v,1-delta/(2*kappa)).map(x=>Math.round(x/step)*step);
    test(norm(v0)<=kappa+1e-12);test(norm(sub(v,v0))<=delta+1e-12);
    maxNetRatio=Math.max(maxNetRatio,norm(sub(v,v0))/delta);maxNetNormRatio=Math.max(maxNetNormRatio,norm(v0)/kappa);
  }
  return {status:"PASS",seed:20261208,randomCases:500,checks,maxCellErrorToBound:maxCellRatio,maxGlobalErrorToBound:maxGlobalRatio,maxNetErrorToBound:maxNetRatio,maxNetNormToCap:maxNetNormRatio,scope:"finite SU(2) time-averaging and traceless rational-net diagnostics in floating point; not an implemented global optimizer or simulation of the infinite noncomputable-fidelity chain"};
}
console.log(JSON.stringify(verify(),null,2));
