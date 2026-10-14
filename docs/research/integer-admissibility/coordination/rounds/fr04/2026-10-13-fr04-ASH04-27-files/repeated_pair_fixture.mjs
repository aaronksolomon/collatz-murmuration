/** Single fixed prescribed K=24 root-prefix correctness fixture. Not an empirical search. */
function checkRepeated(){
 const K=24;
 const U=137528045312n,Z=80448749305n;
 const x=(1n<<74n)-5n;
 const exps=[],states=[x],cum=[0],heights=[0];
 const oddstep=y=>{let v=3n*y+1n,e=0;while((v&1n)===0n){v>>=1n;e++;}return {v,e};};
 for(let j=0;j<2*K;j++){
  const {v,e}=oddstep(states[j]);if(e!==(j%2===0?1:2))throw Error("wrong exponent at "+j+": "+e);
  exps.push(e);states.push(v);cum.push(cum.at(-1)+e);
  heights.push((j+1)+Number(BigInt(j+1)*Z/U)-cum.at(-1));
 }
 const checkMarker=oddstep(states[2*K]).e;
 const shift=(()=>{let d=7153n*x+1568693n,n=0;while((d&1n)===0n){d>>=1n;n++;}return n;})();
 const supports=heights.flatMap((h,j)=>h>0?[j]:[]);
 const firstHead=cum.findIndex(v=>v>=34);
 for(let j=0;j<=2*K;j++){
  const expectedEven=j%2===0?4n*9n**BigInt(j/2)*8n**BigInt(K-j/2)-5n:null;
  if(expectedEven!==null && states[j]!==expectedEven)throw Error("closed form failed at "+j);
  if(heights[j]<0||heights[j]>9)throw Error("height not locally legal "+j);
  if(states[j]<x)throw Error("below root at "+j);
  if(j>0 && !(states[j]>(1n<<BigInt(heights[j]))*x && states[j]<(1n<<BigInt(heights[j]+1))*x))throw Error("floor wrong at "+j);
 }
 const gcd=(a,b)=>{while(b){const t=a%b;a=b;b=t;}return a;};
 const f=(n,d=1n)=>{const g=gcd(n,d);return [n/g,d/g];};
 const add=(a,b)=>f(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
 let total=[0n,1n];
 for(let j=0;j<2*K;j++)total=add(total,f(2n**BigInt(cum[j]),3n**BigInt(j)));
 const t=f(8n**BigInt(K),9n**BigInt(K));
 const expected=f(15n*(t[1]-t[0]),t[1]);
 if(total[0]!==expected[0]||total[1]!==expected[1])throw Error("mass formula wrong");
 const clock=f(total[0],3n*total[1]);
 const endpoint=states.at(-1);
 const defect=endpoint-x;
 if(defect!==4n*(9n**BigInt(K)-8n**BigInt(K)))throw Error("defect formula wrong");
 const allRootClassBits=[2,5,8,10,13,16,18,21,24,27,29,32,35,37,40,43];
 if(checkMarker!==1||!allRootClassBits.includes(shift)||firstHead!==23)throw Error("marker/head shift unexpected");
 const repr=arr=>arr.map(i=>i.toString());
 const eligibleResetStarts=[];
 for(let j=2;j<2*K;j+=2){if(exps[j]!==1||exps[j-1]!==2||exps[j+1]!==2||states[j+2]%4n!==3n)throw Error("nonroot packet incomplete");eligibleResetStarts.push({phase:j,height:heights[j]});}
 return {kind:"one_explicit_root_numeric_prefix_not_genuine_cycle",
  root:x.toString(),K,first_shift_bit:shift,first_canonical_height_support:supports[0],head_crossing_phase:firstHead,
  reset_marker_exponent_at_phase48:checkMarker,observed_odd_steps:2*K,
  starting_integer:x.toString(),ending_integer:endpoint.toString(),endpoint_defect: defect.toString(),
  min_height:Math.min(...heights),max_height:Math.max(...heights),min_state:states.reduce((m,v)=>v<m?v:m,x).toString(),
  exact_normalized_mass:repr(total),exact_normalized_clock:repr(clock),
  completed_nonroot_reset_packet_count:eligibleResetStarts.length,
  completed_nonroot_reset_packet_sources:eligibleResetStarts,
  original_ARR_selection:"UNOBSERVED",full_S129_license:"UNOBSERVED",global_cyclic_closure:"NOT_ESTABLISHED_AND_FINITE_ENDPOINT_DIFFERS"};
}
console.log(JSON.stringify(checkRepeated(),null,2));
