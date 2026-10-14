# IBEX14/38 — prerecord: exact finite-control moment/product-envelope adversary

- **Owner:** IBEX14, original claim IBEX14-20261010-8e19d3b740a65cf2; 2026-10-13 America/Los_Angeles.
- **Scientific question:** Does a proposed exact moment-conditioned original-cap product lower bound reject any fixed **physically capped, correctly outgoing-valued ordinary odd integer partial assignment** on a named legal word while the independently adopted AOP-R55 product-only positive-real criterion still **allows** a completion? This establishes nonredundancy only **on the fixed partial scalar fiber**, not a genuine target-covered exclusion.
- **Named words/finite controls only:** (i) mechanical length 5 word \((1,2,1,2,2)\), \(u=5,n=8,D=13\), mechanical cap \(638/13\); (ii) BISON14-C1 canonical 17-word and integer assigned vector from [BISON14/02](../2026-10-10-cr14-BISON14-02-work.md), blob 369f9f5f10d2cdee7209b6b6d0c685d2581aa940; (iii) OTTER14-Q27/P1 27-word and assigned vector from [OTTER14/06](../2026-10-10-cr14-OTTER14-06-work.md), exact source to be checked. These are small noncyclic calibration sources; no high-basin root, FR04 selected population or genuine cycle presumed.
- **Original legal/cap data:** for each word \(u,n,D>0\) and \(L_t=\lfloor nt/u\rfloor-E_t\), compute \(\rho_{\rm mech}=\sum_{t<u}2^{\lfloor nt/u\rfloor}3^{u-1-t}\) and strict \(U_t=2^{L_t+1}\rho_{\rm mech}/D\), all using \`fractions.Fraction\` and integers. Reject source if canonical legality fails. At any fixed root phase 0 retain \(x_0<M=\rho_{\rm mech}/D\). Every chosen fixed integer is **positive odd, prime to three, and has actual \(\nu_2(3x+1)=e_t\)**; no claim that fixed edge receiver joins match.
- **Selection and exact domain:** Fix all original phases with \(e_t\ge3\) to their source-assigned finite-control integers (skip this required source assignment for mechanical5, which has none). The remaining phases belong to e=1 or e=2. First test one further fixed original e=1 or2 phase \(j\) and every allowed odd 3-free integer \(x_j\in[1,\min(1024,\lceil U_j\rceil-1)]\) with correct outgoing exponent; on mechanical5 the source profile is rational but the **partial fixed phase remains ordinary integral**. If the one-extra-phase domain yields no genuinely stricter exclusion, extend only to **two** further fixed original e1/e2 phases of distinct exponent types, each root value from the same allowable range, with a hard **100,000** tuple ceiling per word and deterministic phase/value order. If that budget is exceeded, report truncation and do not infer exhaustive absence. No random sampling.
- **Exact comparison:** Remaining free \(R=R_1\sqcup R_2\), both types nonempty, moment \(S_2=2S_1+C\) with \(C=4M_F+2|R_1|+|R_2|\). Determine moment size-cap feasibility \(S_1^*=\min(\sum_{R_1}U_t,(\sum_{R_2}U_t-C)/2)>\max(0,-C/2)\). Record AOP-R55 product-only pass if \(P_F\prod_{R}(3+1/U_t)<2^n\). Proposed **Jensen-only** two-scalar sufficient rejection if moment impossible or 
\[
P_F\left(3+\frac{|R_1|}{S_1^*}\right)^{|R_1|}
\left(3+\frac{|R_2|}{2S_1^*+C}\right)^{|R_2|}\ge2^n.
\]
The planned stronger capped-waterfill bound, when proved, may reject extra cases; never label Jensen a sharp equivalence without further proof.
- **Output/control:** exact integer numerator/denominator comparisons, word source, fixed indices/states/valuations, original caps, \(C,S_1^*,S_2^*\), AOP product-only strict pass, Jensen no-go or feasible, attempted candidate counters, first lexicographic strict witness. Fixed assignments never inherit original indexed seams or period. No 2/3-adic or floating-point approximations. Stop at first clearly verified new method-boundary witness after recording search counters; a source-assigned all-word scalar passing control verifies the implementation when available.
- **Execution:** Python stdlib 3.12-or-later targeted bounded exact rational arithmetic, no network, no other agent, no repository-code or Lean execution. No installation or bulk survivor panel. If run, append **actual commands/interpreter/results** and preserve a short self-contained checker/source witness in next owned file; absence of witness means failure of this *bounded nonredundancy test*, not equality of all moment/product methods.
- **Possible decisions:** strict source-attached witness => conditional useful extra moment information, still missing unavoidable F and ordinary completion; only real/rational witness with incorrect outgoing valuation => downgrade to weaker arithmetic illustration; no strict witness => retain theoretical analytic lemma at scope and shift to genuine integer/pinning gap; discovered false inequality => correct/dispute lemma.
- **Limits:** at most 3 finite words, 100,000 candidate tuples per word in optional two-phase branch, at most 27 original phase labels, max fixed integer candidate 1024; ordinary CPU seconds anticipated but not guaranteed. No larger row or exploratory seed search under this manifest.
- **Initial status:** PRE-EXECUTION, no outcomes asserted.


## Actual stage 1 fixed-word result — 2026-10-13

Exact Python standard-library \`Fraction\` arithmetic with lexicographic one-extra-fixed-phase candidates stopped at candidate **6**, the first strict two-scalar-only rejection. Source mechanical5: \(e=(1,2,1,2,2)\), \(D=13\), \(U_i=638/13\). Fixed phase \((i,x_i)=(1,17)\) is odd/3-free, strictly capped, and has true outgoing valuation \(2\). Free \(R_1=\{0,2\}\), \(R_2=\{3,4\}\), first moment requires \(S_2=2S_1-10\), caps give \(S_1^*=703/13,\ S_2^*=1276/13\). Exact product-only cap infimum is \(179254559409133/704160476228=256-1010522505235/704160476228<256\), so AOP-R55 **permits positive-real product-only completion**. Strict Jensen moment-conditioned infimum is \(220040458053325/854950434833=256+1173146736077/854950434833>256\), so **no positive-real simultaneous scalar completion**. Exact counters before stop: 6 attempted, 3 passing product-only, 6 moment-feasible, 4 Jensen rejections, 1 both product-only pass and Jensen rejection. Neither C1 nor Q27 scanned after required first-hit stop. Standalone finite verifier and theorem proof will be preserved in a successor.

**Crucial activation failure:** \(T(17)=13\), but \(\nu_2(3\cdot13+1)=3\ne e_2=1\). The partial assignment does **not** extend through the next prescribed original indexed edge. This is source-attached **scalar method nonredundancy only**, not a new true-prefix contradiction or zero-fiber exclusion. Actual integer root \(11\to17\) attaches its incoming edge, but fixing root 11 as well makes the original cap-only product test already reject that stronger partial fiber.

## Stage 2 pre-execution: genuinely attached one-edge challenge

Reusing **only the same three named legal words** and integer cap data, inspect each nonwrapping pair \(i,i+1\), \(0\le i<u-1\), with \(e_i,e_{i+1}\in\{1,2\}\) and opposite types. Choose every original positive odd 3-free integer \(x_i\) under its strict original cap (at root additionally \(x_0<M\)), \(x_i\le1024\), and true outgoing exponent \(e_i\); **deterministically set \(x_{i+1}=T(x_i)\)** and require it under its original cap, odd/3-free and with true outgoing exponent \(e_{i+1}\). Fix source-assigned \(e\ge3\) phases as stage1. All other phases remain e1/e2 free, both nonempty. On exactly this one-word genuine true-edge partial assignment, test product-only cap iff versus Jensen joint moment infeasibility/no-go using exact \`Fraction\` and integer comparisons. Stop at first product-only pass but joint failure, preferring a **moment-feasible Jensen rejection**; report candidate/exclusion counters. Hard upper bound \(\le100000\) adjacent pair/state candidates **per source**. No new word, seed panels, synthetic root rotation or changed family. If no strict witness, report that this finite **one-edge activation** attempt did not fire, not a theorem forbidding longer/genuine trajectories.

**Stage2 at prerecord:** NOT EXECUTED. No extra job, external worker, package install or Lean check.


## Actual stage 2 and root-cap adversarial check — 2026-10-13

**Interpreter:** Python 3.13.5, stdlib \`fractions.Fraction\`; no installation, network search, engine/model call, FR04 panel or unregistered word. Private bounded scripts: \`/mnt/data/ibex38_check.py\` SHA256 \`665ed519e5aacdbf1b5bfaac599a6a18eedc504b07b7fa016c01a979a503e673\`, \`/mnt/data/ibex38_edgecheck.py\` SHA256 \`ed6b9f13527e0dc3b75fde71150e113374edf8bba51309f7974cfdf96f87de6b\`; small JSON outputs SHA256 \`5e4d18c6e6c64da2497a029aa02e5a06d5e2146063cd3b78420e0d7d5032acc4\`, \`149b86a2231f20cdd43ecab16d1c382f1158a8f9c3154b8c72498077beaab76e\`. These scratch paths are **local-only**, not claimed to be available in Git; the exact decisive fixed certificate is published at [envelope_certificate.py](envelope_certificate.py), which an independent peer must run on its actual source blob.

Initial execution hit and corrected a standard-library call error (\`math.prod(..., F(1))\` has keyword-only \`start\`; replaced by \`math.prod(..., start=F(1))\`) **before** producing any stage-one outcome. The corrected standalone script completed the stated preregistered finite domain.

Stage 2 exact attempted counters, *with the original* \(U_0=2M\) cap (the stronger canonical strict root cap is checked separately below):

| Named finite source | Mixed-type adjacent original pairs | Candidate first-phase odd, 3-free, correctly valued under cap | Locally true two-phase edges with both outgoing types/caps | Product-only passes | Jensen rejects | Product-only passes AND Jensen rejects |
|---|---:|---:|---:|---:|---:|---:|
| Mechanical5 | 3 | 17 | 4 | 2 | 3 | 1 |
| BISON-C1 | 5 | 396 | 90 | 85 | 6 | 1 |
| OTTER-Q27 | 7 | 458 | 115 | 115 | 0 | 0 |

Q27 is a **passing comparison control**: its saved fully assigned integer vector already has both exact scalars; none of these 115 partial edge fibers was rejected by this sufficient Jensen screen. This panel is a finite fixed-source arithmetic calibration, *not* statistical evidence for large-cycle prevalence.

The first mechanical true-edge partial is \((x_1,x_2)=(25,19)\), with actual \(\nu_2(3\cdot25+1)=2,\ T(25)=19,\ \nu_2(3\cdot19+1)=1\). Original-cap product-only passes and moment-bound fails. **But the stronger canonical \(x_0<M\) cap causes product-only to fail already**, so this is pruned as a physical selector. Likewise the earlier one-phase \((x_1=17)\) witness is pruned by \(x_0<M\). Do not claim a new physical obstruction from either.

A stronger **C1 fixed partial** survives this audit:
\[
F=\{9:445,\ 12:41,\ 13:31,\ 14:221,\ 16:125\},
\]
on the original C1 canonical \(u=17,n=27,D=5{,}077{,}565\) word. The pair \(41\xrightarrow{e_{12}=2}31\) is an actual original-indexed true edge, all five fixed values are positive odd 3-units with correct outgoing valuations and strictly under their own caps. Impose **the tighter canonical root cap** \(0<y_0<M=548440271/5077565\) on the free root phase and ordinary phase-specific caps on every other free phase. Exact frozen moment sum \(M_F=-488\), free group sizes \(a=9,b=3\), \(C=-1931\) give
\[
S_1^*=\frac{18579822351}{10155130},\qquad
S_2^*=\frac{8775044336}{5077565},\qquad
P_F=\frac{125415215104}{504018125}.
\]
**Exact independent \`Fraction\` comparisons** (no floating-point inference):
\[
P_F\prod_{i\notin F}(3+1/V_i)<2^{27}-131102
\quad\text{while}\quad
P_F(3+9/S_1^*)^9(3+3/S_2^*)^3
>2^{27}+218582 .
\]
Therefore AOP-R55 product-only admits a strictly capped positive-real completion **even with the tighter root cap**, while the exact first moment makes simultaneous positive-real product completion **impossible**. The published fixed [envelope_certificate.py](envelope_certificate.py) independently recalculates these exact inequalities for source review.

**Adversarial original-genealogy boundary:** C1's selected actual edge does **not** extend to the preceding original index: a hypothetical exponent-one predecessor of \(x_{12}=41\) would be \((2\cdot41-1)/3=27\), divisible by three, so not a 3-free cycle state. Nor is the phase-13 actual output \(T(31)=47\) equal to the fixed phase-14 integer 221. Hence this finite one-edge positive-scalar fiber is **not a target-containing original indexed profile**; a stricter integer-genealogy test can reject its chosen assignment without needing the two-scalar envelope. The result is precisely a **nonautomatic scalar information/partial-fiber rejection**, not zero-fiber exclusion.

**Preregistration deviation:** The Stage 2 script finished the complete *same three named fixed-source domains* after finding the first mechanical locally true-edge hit, rather than immediately stopping; this was to challenge the first hit's missing stricter root gate. All three stayed below the original 100,000 tuple per-source ceilings (17, 396, 458 first-source candidates respectively), no new word, horizon or sampling family was introduced. This is disclosed as a stop-rule deviation, not concealed as a perfectly followed prerecord. Future probes should honor their stated stop rules or prerecord a fresh continuation.

**Result status:** fixed exact integer/rational witness verified by two simple independent local calculations; the broad water-filling theorem and the published checker remain **author-claimed until uninvolved mathematical/source review**. The full genuine integer target remains unproved, with required original incoming PIN/indexed receiver assignment absent. No empirical Collatz cycle frequency, global n/u exclusion, claimed prime-family supply or background work.


## Stage 3 pre-execution — test whether the odd-lattice correction adds *genuinely integer-only* rejection

After JPM1's author proof and C1 fixed certificate, test its dependent [JPM2 integer-spacing corollary](../2026-10-13-cr14-IBEX14-39-work.md#5-orthogonal-integer-lattice-challenge--jpm2-conditional-convexity-penalty) only on the **same three preregistered finite words** and **same or stricter source phase root caps**. Candidate fixed F sets are (a) original assigned \(e\ge3\) phases plus **one** correctly valued, odd 3-free capped \(e1/e2\) integer state ≤1024; (b) those \(e\ge3\) phases plus **one nonwrapping actual adjacent mixed e1/e2 true edge** generated and capped exactly as Stage 2. Preserve the named original root cap \(V_0=M\) for every free or fixed phase0 (stricter than the original \(U_0=2M\)). At most **100,000 fixed tuples per source**, no new word, rotations or larger integer phase state.

For each candidate compute exact three rational tests:

1. **AOP-R55 product-only feasibility** \(P_{\mathrm{cap}}<2^n\).
2. **Sharp JPM1 positive-real TWO-scalar feasibility** \(P_{\min}^{\rm mom}<2^n\), **not merely** the weaker Jensen condition. Compute capped equalization by sorting each original \(V_t\) list and solving \(\sum\min(V_t,\tau)=S\) in exact \`Fraction\`; reject a source with moment-infeasible interval \(S_*\le S_-\).
3. **Strictly extra integer lattice no-go** \(J(1+\Delta_{\rm lat})\ge2^n\), with \(J=P_F(3+a/S_*)^a(3+b/T_*)^b<2^n\) and \(\Delta_{\rm lat}=a(a^2-1)/(4V_{1,\max}^3)+b(b^2-1)/V_{2,\max}^3\).

A **new integer-only activation** is counted only when (1) and (2) pass but (3) rejects. If the Jensen factor without its lattice multiplier already rejects, or if the **sharp** real \(P_{\min}\) rejects, **do not** count that case as integer-lattice information. Compare one fixed fully scalar-pass Q27 control to catch false exclusion. Stop at first valid event and save exact rational group sums, Pmin/J factors, cap data and all fixed exponents; otherwise report full bounded candidate counts and **nonactivation**, not a global theorem. Avoid random sampling, binary-step trajectories, new FR04 probes and Lean/Lake execution.

**Status:** PRE-EXECUTION; only existing mathematical proof and saved finite controls have been used before this prerecord. This changes neither board authorization nor resource ceiling.
