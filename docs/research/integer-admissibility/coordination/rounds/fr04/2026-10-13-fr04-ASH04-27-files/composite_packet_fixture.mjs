/** One fixed FR04 word-cylinder K24 actual integer path, not a new seed search. */
function checkComposite(){
 const U=137528045312n,Z=80448749305n,K=24;
 const prefix=Array.from({length:27},()=>[1,2]).flat();
 const middle=Array.from({length:K},()=>[1,2]).flat();
 const word=[...prefix,1,2,2,2,...middle,1,2,2,2];
 const d=word.length,E=word.reduce((a,e)=>a+e,0);
 const M=1n<<BigInt(E+2);
 let C=0n,S=0;for(const e of word){C=3n*C+(1n<<BigInt(S));S+=e;}
 const mod=(a,n)=>((a%n)+n)%n;
 const inv=(a,m)=>{let [t,nt,r,nr]=[0n,1n,m,mod(a,m)];while(nr){const q=r/nr;[t,nt]=[nt,t-q*nt];[r,nr]=[nr,r-q*nr];}if(r!==1n)throw Error("not invertible");return mod(t,m);};
 const root=mod(inv(3n**BigInt(d),M)*(3n*(1n<<BigInt(E))-C),M);
 const states=[root],B=[0],heights=[0];let actual=[];
 for(let i=0;i<d;i++){let n=3n*states.at(-1)+1n,e=0;while((n&1n)===0n){n>>=1n;e++;}if(e!==word[i])throw Error("wrong word at "+i+":"+e);states.push(n);B.push(B.at(-1)+e);heights.push(i+1+Number(BigInt(i+1)*Z/U)-B.at(-1));actual.push(e);}
 const marker=(()=>{let n=3n*states.at(-1)+1n,e=0;while((n&1n)===0n){n>>=1n;e++;}return e;})();
 const allFloors=heights.every((h,i)=>i===0||(h>=0&&states[i]>(1n<<BigInt(h))*root&&states[i]<(1n<<BigInt(h+1))*root));
 const allMin=states.every(x=>x>=1n<<71n);
 const firstHead=B.findIndex(x=>x>=34);
 const firstSupport=heights.findIndex(h=>h>0);
 let shift0=7153n*root+1568693n,shift=0;while(!(shift0&1n)){shift0>>=1n;shift++;}
 const sel1={s:54,v:58,ell:3,r:1,Q:0,h:heights[54],source:states[54].toString(),image:states[58].toString()};
 const sel2={s:106,v:110,ell:3,r:1,Q:0,h:heights[106],source:states[106].toString(),image:states[110].toString()};
 const skipped=[];for(let j=0;j<K;j++){const s=58+2*j; if(word[s]!==1||word[s+1]!==2||word[s+2]!==1||word[s-1]<2)throw Error("bad skip"+s);skipped.push({s,h:heights[s]});}
 if(word.length!==110||E!==167||marker!==1||firstHead!==23||firstSupport!==7||shift!==10||!allFloors||!allMin||
    heights.some(h=>h<0||h>9)||root<=(1n<<75n)||skipped.length!==K)throw Error("candidate physical/root conditions wrong");
 if(root% (1n<<83n) !==(1n<<83n)-5n)throw Error("root modulo2^83");
 const gcd=(a,b)=>{while(b){[a,b]=[b,a%b];}return a;};
 const fr=(n,d=1n)=>{const g=gcd(n,d);return[n/g,d/g];};
 const add=(a,b)=>fr(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
 const div=(a,b)=>fr(a[0]*b[1],a[1]*b[0]);
 let mass=[0n,1n];
 for(let j=58;j<106;j++)mass=add(mass,fr(2n**BigInt(B[j]-B[58]),3n**BigInt(j-58)));
 const f=fr(8n**BigInt(K),9n**BigInt(K));const expected=fr(15n*(f[1]-f[0]),f[1]);
 if(mass[0]!==expected[0]||mass[1]!==expected[1])throw Error("mass mismatch");
 return {scope:"explicit_unlicensed_root_above_band_finite_actual_odd_path",
 root:root.toString(),root_exceeds_2_75:root>(1n<<75n),
 source_modulus_power: E+2,root_mod_2_83:mod(root,1n<<83n).toString(),
 odd_transitions:d,total_exponent_sum:E,terminal_next_reset_exponent:marker,
 required_head_first_crossing_34:firstHead,necessary_shift_bit:shift,first_positive_canonical_height_phase:firstSupport,
 h_min:Math.min(...heights),h_max:Math.max(...heights),floor_every_nonroot:allFloors,min_ge_2_71:allMin,
 first_selected_local:sel1,second_selected_local:sel2,
 observed_incoming54_for_both:true,skip_count:K,skip_phases:skipped,
 gap_surplus:word.slice(58,106).reduce((v,e)=>v+e-1,0),
 normalized_gap_mass:mass.map(String),normalized_gap_clock:fr(mass[0],3n*mass[1]).map(String),
 endpoint_defect: (states.at(-1)-root).toString(),
 original_ARR_selected:"UNOBSERVED",S129_full_root_license:"UNOBSERVED_AND_ROOT_OUTSIDE_NUMERIC_BAND",cyclic_closure:"FAILED_AT_FINITE_ENDPOINT"};
}
console.log(JSON.stringify(checkComposite(),null,2));
