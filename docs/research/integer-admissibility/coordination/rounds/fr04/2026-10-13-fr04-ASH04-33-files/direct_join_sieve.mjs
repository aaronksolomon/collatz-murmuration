/** ASH04/33 exact finite necessary-connector sieve; no root enumeration or sampling. Node 20+ BigInt. */
function directJoinSieve(){
 const U=137528045312n,Z=80448749305n;
 const rootBandUpper=1n<<85n;
 const bit2=n=>1n<<BigInt(n);
 const inv=(a,m)=>{let r0=a%m,r1=m,s0=1n,s1=0n;while(r1){const q=r0/r1;[r0,r1]=[r1,r0-q*r1];[s0,s1]=[s1,s0-q*s1];}if(r0!==1n)throw Error("nonunit");return (s0%m+m)%m;};
 const results=[],summary=[];
 for(let ell=25;ell<=44;ell++){
  const rmin=Math.ceil((2*ell-14)/3);
  const H=9+Math.ceil(3*(47+ell)/5)-ell-3;
  const Mmod=bit2(rmin-1);
  let largestPossible=0,firstZeroAfter=0;
  const row=[];
  for(let K=1;K<=26;K++){
   const p=9n**BigInt(K);
   const terminalBound=(rootBandUpper+4n)/(4n*p);
   const d=H+74-3*K;
   const priorImageBound=d>=1?bit2(d)-1n:0n;
   const upper=terminalBound<priorImageBound?terminalBound:priorImageBound;
   const a=inv(p,Mmod);
   const N=upper>=a?(upper-a)/Mmod+1n:0n;
   if(N>0n)largestPossible=K;
   if(N>0n && (a*p-1n)%Mmod!==0n)throw Error("bad inverse");
   if(N>0n && 4n*a*p-5n >= rootBandUpper)throw Error("terminal not inside");
   row.push({ell,K,rmin,modulus:Mmod.toString(),H,d,terminal_m_bound:terminalBound.toString(),prior_image_m_bound:priorImageBound.toString(),effective_m_bound:upper.toString(),least_congruence_residue:a.toString(),candidate_m_count:N.toString(),first_candidate_m:N>0n?a.toString():null});
   if(K>=14 && N===0n && !firstZeroAfter)firstZeroAfter=K;
  }
  results.push(...row);
  summary.push({ell,rmin,H,largest_K_with_possible_integer_m:largestPossible,forbidden_from_K:largestPossible+1,last_small_counts:row.filter(r=>r.K>=15).map(r=>[r.K,r.candidate_m_count])});
 }
 if(results.length!==520)throw Error("count mismatch");
 return {scope:"analytic_dyadic_necessary_sieve_for_direct_1_2_connector_not_root_sample",fixed_row:{u:U.toString(),z:Z.toString()},target_range:{ell_min:25,ell_max:44,K_min:1,K_max:26},rows:results,summary};
}
console.log(JSON.stringify(directJoinSieve(),null,2));
