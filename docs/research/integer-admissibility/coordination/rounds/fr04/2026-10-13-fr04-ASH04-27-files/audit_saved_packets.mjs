/** Exact saved-data FR04 packet/connector ledger; no root search or Collatz cycle claim. */
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
function audit(data){
 const U=137528045312n,Z=80448749305n;
 const bgcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){const r=a%b;a=b;b=r;}return a;};
 const frac=(n,d=1n)=>{if(d<0n){n=-n;d=-d;} if(d===0n)throw Error("zero denominator");const g=bgcd(n,d);return [n/g,d/g];};
 const add=(a,b)=>frac(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
 const div=(a,b)=>frac(a[0]*b[1],a[1]*b[0]);
 const mul=(a,b)=>frac(a[0]*b[0],a[1]*b[1]);
 const repr=x=>[x[0].toString(),x[1].toString()];
 const weight=(B,i)=>frac(2n**BigInt(B[i]),3n**BigInt(i));
 const mass=(B,a,b,base)=>{const w=weight(B,base);let v=[0n,1n];for(let j=a;j<b;j++)v=add(v,div(weight(B,j),w));return v;};
 const oddstep=x=>{let n=3n*x+1n,e=0;while((n&1n)===0n){n>>=1n;e++;}return [n,e];};
 const ans=[];
 for(const raw of data){
  const x0=BigInt(raw.root), es=raw.exponents,N=es.length,states=[x0],B=[0],hs=[0]; 
  for(let j=0;j<N;j++){const [next,e]=oddstep(states[j]);if(e!==es[j])throw Error(`${raw.seed_id} exponent ${j} expected ${es[j]} actual ${e}`);states.push(next);B.push(B[j]+e);hs.push(j+1+Number(BigInt(j+1)*Z/U)-B[j+1]);}
  if(Number(raw.first_failure.phase)!==N)throw Error("witness final phase mismatch");
  if(states[N].toString()!==raw.first_failure.state)throw Error("witness terminal state mismatch");
  if(hs[N]!==raw.first_failure.height)throw Error("witness terminal height mismatch");
  const packets=[];
  for(let s=1;s<N;s++){
   if(es[s-1]<2||es[s]!==1)continue;
   let j=s;
   while(j<N&&es[j]===1)j++;
   if(j===N)continue;
   const r=j-s,p=j;
   while(j<N&&es[j]>=2)j++;
   if(j===N)continue;
   const ell=j-p,Q=es.slice(p,j).reduce((a,x)=>a+x-2,0);
   if(ell<=0)continue;
   const cone=2*ell+5*Q<=3*r+29;
   const good=hs[s]>=0&&hs[s]<=9&&r<=47&&ell<=44&&cone&&s>=54;
   packets.push({s,v:j,r,ell,Q,h:hs[s],cone,eligible_incoming54:good,source:states[s].toString(),image:states[j].toString(),E:B[j]-B[s]});
  }
  const byS=new Map(packets.map(p=>[p.s,p]));
  const pairReports=[];
  for(const pair of raw.same_length_positive_gaps){
   const {source_phase:s,reset_phase:v,next_source_phase:t,ell}=pair;
   if(!(s<v&&v<t&&t<N))throw Error("invalid saved pair");
   const src=byS.get(s),dst=byS.get(t);
   if(!src||!dst||src.v!==v||src.ell!==ell||dst.ell!==ell)throw Error(`${raw.seed_id} packet pair mismatch ${s},${t}`);
   const connector=es.slice(v,t);const surplus=connector.reduce((a,x)=>a+x-1,0);
   if(surplus!==pair.surplus||connector.some((x,i)=>x!==pair.word[i])||connector.length!==pair.word.length)throw Error("saved gap mismatch");
   const segments=packets.filter(p=>p.s>=v&&p.s<t).map(p=>({...p,
    relative_mass_to_gap_source:repr(mass(B,p.s,p.v,v)),
    passes_original_length:p.ell===ell}));
   if(!segments.length||segments[0].s!==v||segments.at(-1).v!==t)throw Error("gap reset partition failure");
   for(let i=1;i<segments.length;i++)if(segments[i-1].v!==segments[i].s)throw Error("gap overlap/hole");
   const packetMass=mass(B,s,v,s),gapMass=mass(B,v,t,s),totalMass=mass(B,s,t,s);
   const gapOverEarlier=div(gapMass,packetMass);
   const gapOverLater=mass(B,v,t,t);
   const replenishment=div(weight(B,t),weight(B,v));
   const clockReported=frac(BigInt(pair.clock[0]),BigInt(pair.clock[1]));
   const actualClock=div(mass(B,v,t,v),[3n,1n]);
   if(clockReported[0]!==actualClock[0]||clockReported[1]!==actualClock[1])throw Error(`${raw.seed_id} gap clock mismatch ${v},${t}`);
   if(add(packetMass,gapMass).some((x,i)=>x!==totalMass[i]))throw Error("mass partition failed");
   pairReports.push({
    ell,source_phase:s,reset_phase:v,next_source_phase:t,gap:t-v,actual_gap_exponent_surplus:surplus,
    gap_start_state:states[v].toString(),gap_end_state:states[t].toString(),endpoint_height:[hs[v],hs[t]],
    prior_packet_normalized_mass:repr(packetMass),
    connector_normalized_mass_to_prior_source:repr(gapMass),
    connector_over_prior_packet_mass:repr(gapOverEarlier),
    connector_mass_over_next_source_weight:repr(gapOverLater),
    connector_local_clock_over_gap_source_inverse_A:repr(actualClock),
    weight_replenishment_ratio_w_t_over_w_v:repr(replenishment),
    full_selected_interval_normalized_mass:repr(totalMass),
    omitted_reset_packets:segments,
    omission_count:segments.length,
    omitted_cone_fail:segments.filter(p=>!p.cone).map(p=>p.s),
    omitted_height_fail:segments.filter(p=>p.h>9||p.h<0).map(p=>p.s),
    omitted_different_length:segments.filter(p=>p.ell!==ell).map(p=>p.s)
   });
  }
  ans.push({seed_id:raw.seed_id,root:raw.root,head_necessary_shift:raw.shift,observed_odd_steps:N,
    failure:raw.first_failure,packet_count:packets.length,locally_eligible_with_incoming54:packets.filter(p=>p.eligible_incoming54).length,
    checked_same_length_examples:pairReports});
 }
 return {scope:"fixed_saved_CPR1_14_witness_replay_only_not_ARR_selected",source_git_blob:"c5e3bbc5a82c7084521b7fdcd2211f48fbfee98d",
  row:{u:U.toString(),z:Z.toString()},records:ans};
}
const source = process.argv[2];
if (!source) throw new Error("usage: node audit_saved_packets.mjs PATH_TO_PINNED_witnesses.json");
const raw=readFileSync(source);
const sha=createHash("sha1").update("blob "+raw.length+"\0").update(raw).digest("hex");
if(sha!=="c5e3bbc5a82c7084521b7fdcd2211f48fbfee98d")throw Error("witness source Git SHA mismatch: "+sha);
console.log(JSON.stringify(audit(JSON.parse(raw.toString("utf8"))),null,2));
