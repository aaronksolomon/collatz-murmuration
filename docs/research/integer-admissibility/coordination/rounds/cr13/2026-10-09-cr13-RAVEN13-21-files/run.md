# RAVEN13/21 bounded experiment prerecord

2026-10-09 America/Los_Angeles. Agent RAVEN13, continuing claim token RAVEN13-6e451a807fb2e3c4195d9ad602e6c2a1.

Scientific test: enumerate binary exponent words of length s=1..14; for each compute exact past-word residue r_s = (2^-sum(e)) * rho(e) mod 3^s. Retain windows where the least nonnegative residue is odd. Build directed de Bruijn graph with length-(s-1) vertices. Check whether there is a directed nonconstant cycle; this tests a proposed word-only parity PIN1 obstruction, without phase physical caps or integer cycle existence. Stop if the first witness appears; preserve its letters and the complete lower-s census. Distinguish finite evidence from a universal theorem.

Scope: at most 2^14 words per s; Python 3 standard library; 45 second runtime limit, deterministic exact arithmetic, no network or installations. Command: python3 raven13_pin_graph.py. Store script and result alongside this prerecord, then a mathematical work interpretation. No actual cycles assumed or sought.

## Preregistered discriminator extension before second run

The initial exact allowed-window SCC census stopped at s=5 and produced the nonconstant cyclic exponent witness \`21111221\` (cyclic length 8, mean exponent 11/8), whose determinant \(2^{11}-3^8<0\). This **does not** satisfy the positive-row gate \(D>0\). Before further execution, extend the **same** binary past-residue graph test to require every returned nonconstant cyclic witness to satisfy \(2^{\sum e}>3^{|e|}\) and \(0<\sum(e-1)<|e|\) (the true positive-row parameter gate), and compute the exact *maximum cycle mean* separately in each nontrivial strongly connected component using integer-weighted Karp dynamic programming, rational comparisons, and independent exact-product verification of any candidate witness.

Scope remains s≤12 (≤4096 words at largest s) with at most one initial SCC computation and one Karp run per SCC per s, cumulative DP operation ceiling 15 million and runtime 45s. If a positive-cycle max mean is found, construct a nonconstant SCC cycle by a deterministic positive-adjusted-weight Bellman–Ford predecessor walk and check every cyclic length-s window's residue odd and exact integer D>0 before accepting; otherwise report every tested s and its exact maximum rational mean (with integer numerator/denominator), no extrapolation. All cycles are **formal exponent words**, not Collatz integer orbits; additional canonical phase/physical-cap/factor-diversity criteria remain separate. This is a critical-gate transfer test, not a new endpoint-divisibility computation.


## Preregistered exact-witness audit and asymptotic feasibility check before third run

The second bounded run found the **first** positive-row nonconstant parity-only SCC witness at past precision s=7: cyclic exponent word \`221212\`, least length u=6, total exponent n=10, D=2^10−3^6=295>0. All length-7 cyclic windows have odd least 3-adic residues by the current exact program. Prior s=5 and6 nonconstant SCC maximum means are exactly 11/8 and 15/11, both below log2(3). This test **does not** enforce physical state caps; its observed s>u makes it an information-class counterexample, not an actual-cycle admissibility claim.

Before the third bounded run: on this fixed s=7 graph, independently print the six exact residues for the witness and the SCC size/within-SCC in/out degrees of the positive-component vertices. Check whether the SCC has a choice point (more than one internal successor edge), which would permit infinitely many **primitive** cyclic positive-row formal words by splicing two loops, or consists of only one primitive 6-cycle with repetitions. Additionally calculate the exact word numerator rho, its rational root and state-physical caps **on this single witness** as a diagnostic of why it fails the much stronger physical PIN1 test. No inference about large-scale root/canonical adequacy is permitted. This adds at most 1,024 binary candidate cyclic words of length ≤10 to inspect for the smallest positive witness if needed; fixed s=7, finite domain, deterministic pure Python, runtime under 45s, no new rows or paid jobs. Save exact output and code. If no branching, say plainly the s=7 model may be a purely finite obstruction to parity-only logic.


## Preregistered fourth test: positive, primitive, length-qualified PIN graph

The exact s=7 positive SCC is a single isolated primitive six-cycle with no branching. Its primitive word has u=6<s=7, so the first positive determinant does NOT refute a physical PIN theorem whose source requires s<u. Before further execution, inspect s=8..12 for a **nonconstant primitive positive-D cyclic binary word of period u>s** whose every cyclic length-s least normalized 3-adic residue is odd. This tests the genuinely licensed-length structural implication while leaving physical caps, full endpoint and actual integer trajectories unchecked.

Compute allowed de Bruijn graphs and each nontrivial SCC's exact maximum cycle mean, node/edge counts and branching within each SCC. For a positive-mean SCC, seek a verified primitive cycle of u in [s+1,4s+20] via deterministic cycle-plus-SCC-excursion, with an additional bounded brute-force scan over primitive binary words up to u=16 (≤65536 candidates). Verify exact D=2^sum e−3^u>0, every cyclic length-s residue odd, and primitivity. If none found report the finite negative result and precise existence gap, without extrapolating. Resource cap: s<=12, at most 15 million integer DP operations, 45 seconds, pure Python standard library, no network/install/paid work; preserve source and exact outcomes.


## Preregistered controlled extension s=13..16

The exact finite certificate for s=1..12 found no nonconstant primitive positive-determinant word of period u>s when **all cyclic length-s least 3-adic residues are odd**. The only nonconstant positive SCCs have single primitive cycles of period six (s=7) and seven (s=12), respectively. This is a finite exact result, not an all-s theorem.

Test the same **precisely unchanged** graph predicate and exact maximum cycle mean at s=13,14,15,16, with at most 2^16=65536 windows at any s, exact integer Karp DP operation ceiling 20 million and <=45s, Python stdlib. Inspect all positive SCCs: their size, edges/branching, whether a cyclic word of primitive period u>s may exist. For a branching positive SCC, try a bounded explicit cycle+detour generator of length <=4s+20 and verify all cyclic PIN residues odd and exact D>0. If no actual primitive positive u>s witness is generated, report that limitation; do not deduce a uniform result merely from a positive SCC. Stop on first exact counterexample or cap, and preserve source/output. This is a falsification/transfer test of the promising finite selector, not a numerical constant search or a cycle computation.


## Preregistered fifth run: exact length-qualified falsifier and physical-gate audit

The s=13..16 SCC extension found **no positive branching SCC** but at s=15 found a positive *simple* SCC of 19 vertices/edges, exact cycle mean 31/19, with u=19>s=15. This is the first (in tested increasing s) counterexample to the stronger proposed general rule that every nontrivial positive SCC must have period <s. The other first positive components are s=7/12 with shorter primitive periods.

Before performing the final exact arithmetic audit, extract the unique s=15 19-edge cycle in its strongly connected component, report an explicit primitive cyclic exponent word and independently verify every cyclic 15-past residue is odd, n=31, D=2^31−3^19>0, u>s, and that its SCC has exactly one internal edge per vertex. Reroot this word canonically by testing all 19 rotations against E_t<=floor(tn/u), calculate the licensed ordinary mechanical cap M=rho_mech/D, numerical cyclic rational root, and whether this particular formal word's least PIN representatives actually satisfy the **much stronger physical interval and oddness gates** r_t<2^(L_t+1)M. Also test the strongest local R4 height-shell past-factor distinctness on the same word, at each s_h=ceil(log_3(2^(h+1)M))<u. No claim of full integer closure or actual large-basin membership. Total one 19-letter word plus at most 19 rotations and 19 phase pins; exact Python integer arithmetic, <=45 sec. Record exact failing index/value, the first physical gate not retained, and the bounded s<=16 verified theorem's changed status. This is a **hard falsifier of parity-only extrapolation**, not an actual Collatz cycle or a generic R4-cap result.


## Exact completed run record — 2026-10-09 PDT

**Environment:** Python 3.13.5, stdlib only, deterministic exact integer modular inverses and rational fractions; all commands executed locally, no network, downloads, package installations, paid tools or external jobs. Every completed run met its previously recorded word/DP/time caps. Published self-contained reproducer scripts/JSON:
\`raven13_pin_language_certificate.py\` / \`raven13_pin_language_certificate_output.json\`, \`raven13_pin_language_extension.py\` / \`raven13_pin_language_extension_output.json\`, and \`raven13_pin_language_counterexample.py\` / \`raven13_pin_language_counterexample_output.json\`.

**Run 1:** s=1..5 first nonconstant SCC at s=5, smallest extracted parity-only cyclic word \`21111221\`; its mean exponent is 11/8, so D<0. This invalidates immediate "odd PIN residues imply all 2" but not the positive-row selector.

**Run 2:** extended exact Karp SCC maximum means on s=1..7. s=5 nonconstant max 11/8, s=6 max 15/11, both below log2(3). First nonconstant positive-mean SCC occurs s=7 with mean 5/3 and primitive \`221212\` (u=6,n=10,D=295>0). Its u<s makes it inadmissible for the intended source condition s<u.

**Run 3:** s=7 component has exactly six vertices and six edges, no branching. All six exact odd length-seven residues were [361,271,407,1399,2099,481]. A scan of primitive positive cyclic words u=2..6 found the first accepted u=6 rotations. The canonical legal rotation \`121222\` has heights (0,0,0,1,0,0,0), rational root 1213/295, ordinary M=1357/295. It remains a formal noninteger word.

**Run 4:** complete s=1..12 finite graph certificate plus exact s=13..16 continuation. All s=1..14 nonconstant positive SCCs (only s7 period6, s12 period7) are isolated simple cycles with primitive period u<s; no length-qualified primitive positive word can arise there. s15 reveals a **simple SCC of 19 vertices/edges with mean 31/19**, so the stronger all-s period<precision conjecture is false. s16 has no nonconstant positive SCC; 2^16=65,536 local binary windows is the maximum enumerated length. s13..16 exact DP operations: 2,913, below 20 million cap.

**Run 5:** extracted the unique s15 component word \`2222211122212221211\` and its canonical rotation \`1112221222121122222\`, with u=19, n=31, D=985222181, height Hmax=1 and primitive itinerary, s=15<u. Every one of 19 cyclic length-15 least residues is odd; all are **outside the actual local physical cap** at that precision. At minimal physical depths s0=3 and s1=4, only **6/19** original phases pass both PIN1 occupancy and oddness. Example failure phase t=1 has L=0, physical s_t=3 and r=2 even. Full height-shell R4 distinctness also fails: 4/9 distinct at h=0, 12/19 at h=1. Canonical rho mod D=373065490 nonzero, so no integer endpoint.

**Falsifier preserved:** a canonically legal primitive positive-D word with s<u and all uniform PIN-parity labels odd, but no physical PIN occupancy, factor-shell injection or endpoint. The first missing gate is **actual phasewise representative size/oddness at the physically licensed depth**, not simply higher uniform parity precision. No claim about a real nontrivial Collatz integer cycle, generic exclusion, external novelty or uniform s>16 behavior follows.

**Data integrity:** all three serialized exact output files and runnable source files were created in this owned directory and can be rerun independently. The computational certificate awaits an **uninvolved** code/semantic audit; author checking and repeated scripts are not external proof acceptance.
