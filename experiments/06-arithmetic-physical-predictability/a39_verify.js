function verify(){
 const B=1n<<80n;
 let checks=0, digitCases=0, eventCases=0, minimumMargin=null, maxMoveRatio=0;
 const test=x=>{if(!x)throw Error("diagnostic failure");checks++};
 // Exhaustively decode 12 binary flags with base-4 digits 0 or 2.
 // All quantities represented in exact fixed-point units of 2^-80.
 const n=12,weights=Array.from({length:n},(_,i)=>B/(1n<<BigInt(2*i+1)));
 for(let mask=0;mask<(1<<n);mask++){
  let partial=0n;for(let i=0;i<n;i++)if((mask>>i)&1)partial+=weights[i];
  const tail=weights[n-1]/3n;
  const noise=weights[n-1]/8n;
  for(const estimate of [partial-noise,partial+tail+noise]){
   let v=estimate;
   for(let i=0;i<n;i++){
    const bit=v>weights[i]*2n/3n?1:0;
    test(bit===((mask>>i)&1));
    const margin=v>weights[i]*2n/3n?v-weights[i]*2n/3n:weights[i]*2n/3n-v;
    if(minimumMargin===null||margin<minimumMargin)minimumMargin=margin;
    if(bit)v-=weights[i];
   }
   digitCases++;
  }
 }
 // Mock nested intervals with exact dyadic radii: tests scheduling and effective error budget,
 // not any spectral certificate search.
 for(let mask=0;mask<4096;mask++){
  let center=B/2n,radius=B/4n,states=[[center,radius]],events=0;
  for(let s=1;s<=12;s++){
   let old=center,oldr=radius;
   if((mask>>(s-1))&1){
    events++;
    const budget=B/(1n<<BigInt(s+3));
    let move=oldr/8n<budget?oldr/8n:budget;
    if(events%2===0)move=-move;
    center+=move;
    radius=oldr/8n<budget?oldr/8n:budget;
    const abs=move<0n?-move:move;
    test(abs+radius<oldr);
    test(abs<=budget);
    test(radius<=budget);
    maxMoveRatio=Math.max(maxMoveRatio,Number(abs)/Number(budget));
   }else{test(center===old&&radius===oldr);}
   states.push([center,radius]);
  }
  for(let t=0;t<states.length;t++){
   let diff=center-states[t][0];if(diff<0n)diff=-diff;
   test(diff<=B/(1n<<BigInt(t+3)));
   test(diff+radius<=states[t][1]);
  }
  eventCases++;
 }
 return {status:"PASS",checks,digitCases,eventCases,minimumDigitSeparationFixedPoint:minimumMargin.toString()+"/"+B.toString(),maxMoveToBudget:maxMoveRatio,scope:"exact integer base-4 digit and mock nested-event scheduling diagnostics; no physical spectral search or infinite witness simulated"};
}
console.log(JSON.stringify(verify(),null,2));
