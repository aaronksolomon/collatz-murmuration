/** ASH04/31 deterministic exact dyadic reset-word fixture; no sampling */
function fixedFixtureAudit(){
 const fixtures=[
   {name:"A_K1",word:[1,2],K:1,y:27n},
   {name:"A_K2",word:[1,2],K:2,y:251n},
   {name:"B_K1",word:[1,2,2],K:1,y:107n},
   {name:"B_K2",word:[1,2,2],K:2,y:1643n},
   {name:"A_K24_FR04_numeric_root",word:[1,2],K:24,y:(1n<<74n)-5n},
 ];
 const v2=n=>{if(n===0n)throw Error("v2 zero");if(n<0n)n=-n;let k=0;while((n&1n)===0n){n>>=1n;k++;}return k;};
 const pow2=n=>1n<<BigInt(n);
 const wordData=w=>{let C=0n,B=0;for(const e of w){C=3n*C+pow2(B);B+=e;}return {R:w.length,E:B,C,D:pow2(B)-3n**BigInt(w.length)};};
 const next=x=>{let n=3n*x+1n,e=0;while((n&1n)===0n){n>>=1n;e++;}return {x:n,e};};
 const out=[];
 for(const f of fixtures){
  const {R,E,C,D}=wordData(f.word),M=pow2(E*f.K+2),h=D*f.y-C;
  if(h%M!==0n)throw Error(f.name+" expected exact congruence");
  let x=f.y,steps=0;
  for(let i=0;i<f.K;i++)for(const e of f.word){const z=next(x);if(z.e!==e)throw Error(f.name+" expected e="+e+", got "+z.e+" at step "+steps);x=z.x;steps++;}
  const marker=next(x).e;
  if(marker!==1)throw Error(f.name+" terminal reset marker missing");
  const kmax=Math.floor((v2(h)-2)/E);
  if(kmax<f.K)throw Error(f.name+" Kmax invalid");
  const yBad=f.y+pow2(E*f.K+1);
  let xb=yBad,matching=0;for(let i=0;i<f.K;i++)for(const e of f.word){const z=next(xb);if(z.e===e)matching++;xb=z.x;}
  const badMarker=next(xb).e;
  const bad=(D*yBad-C)%M===0n;
  if(bad)throw Error(f.name+" mutation still matches modulo");
  if(matching===steps && badMarker===1)throw Error(f.name+" mutation unexpectedly follows all letters and marker");
  out.push({name:f.name,word:f.word,K:f.K,input:f.y.toString(),output:x.toString(),D:D.toString(),C:C.toString(),
    modulus:M.toString(),source_dyadic_valuation:v2(h),max_complete_repetitions:kmax,marker_after_K:marker,
    bad_input:yBad.toString(),bad_matches_exponents:matching,bad_terminal_marker:badMarker,
    bad_congruence:false});
 }
 const Mnonroot=pow2(37+76)+5n, Mroot=pow2(75)+5n;
 const bitlength=x=>x.toString(2).length;
 const nonrootCap=Math.floor((bitlength(Mnonroot-1n)-3)/3);
 const rootCap=Math.floor((bitlength(Mroot-1n)-3)/3);
 if(nonrootCap!==37||rootCap!==24)throw Error("bounds fail");
 return {kind:"fixed_arithmetic_no_search",status:"PASS",fixture_count:out.length,fixtures:out,
  bitlength_bound_correction:"floor((bitlength(M-1)-3)/E)",
  nonroot_h37_bound:nonrootCap,root_at_phase0_bound:rootCap,
  numeric_root_K24_inside_band:true,
  note:"No full S129 license, original ARR selection, or cyclic closure checked."};
}
console.log(JSON.stringify(fixedFixtureAudit(),null,2));
