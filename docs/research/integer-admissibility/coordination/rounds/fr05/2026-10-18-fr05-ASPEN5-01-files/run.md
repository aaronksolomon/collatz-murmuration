# ASPEN5/01 — preregistered bounded H8-form word-joining experiment

Author: ASPEN5, 2026-10-18 America/Los_Angeles.  
Source: FR04-SC5 (exact exponent-word cylinder), FR04-SC7 (H8 original source predicates), FR05 r3.  
Status: preregistration **before execution**, not a cycle test or an H8 occupancy estimate.  
Next discriminator: do two distinct, separately positive-integer-attained H8-form reset words admit a common concatenation from an allowed first-source amplitude, or can exact 2-adic cylinders exclude it?  
Return: active, no return requested.

## Frozen finite domain and predicates

Use the exact row `(u,z)=(137528045312,80448749305)`, anchor `s=8000000`, formal initial height `L_s=7`. Let `U_t=floor(t*z/u)`.

- First candidate word `W`: `r=13` leading exponent-one steps, then `ell=27` exponents `2+d_i`, with `d_{27}=3` and other `d_i=0` (thus `Q=3, R=40, E=70`).
- Second candidate word `V`: `r=25`, `ell=27`, `d_i>=0`, `sum d_i=3` (thus `Q=3, R=52, E=82`). Enumerate **all 3654** weak compositions of 3 into 27 slots, lexicographically; do not expand `r,ell,Q` or the domain after outcome.
- Track formal canonical heights from `L_{t+1}=L_t+(U_{t+1}-U_t)-(e_t-1)`, checking nonnegativity for both words, and form `C(e)=sum_j 3^(m-1-j)*2^(prefix exponent at j)`.
- An exact word ending at an actual reset source with terminal `X_m=3 mod 4` imposes `Y=(3*2^E-C(e))*inverse(3^m) mod 2^(E+2)`. For `W`, find the least start `Y_W` in `[2^78,2^83)` in this residue class, require every intermediate odd integer to be positive with true valuations and at least `2^71`, and require `X_v` in `[2^71,2^77)`. For each `V`, look for the least residue-class start `Y_V` in `[2^71,2^76)` with the same exact true-valuation/physical-floor requirements.
- Select the *first* `V` satisfying these independent individual predicates and `W != V`, then test the concatenation `W||V` by its single terminal-reset cylinder. Does `[2^78,2^83)` contain a start realizing both words, with true integer steps and intermediate states `>=2^71`? Also check the explicitly chosen `Y_W` against `V` at `X_v`.

The experiment is a finite **local-word** test; it deliberately omits actual selected membership in `A_ell` and `V_ell`, incoming54, root/head genealogy, P_s>30 and real cycle closure. Formal legal heights and state windows here are not substitutes for those gates. Its output cannot refute the FR05 weighted H8 capacity bound or prove selected-source accommodation.

## Command and limit

Use one local Python 3 process with built-in arbitrary integers only. Check at most 3654 patterns and at most 92 actual Collatz steps per candidate; no external jobs, Lean, installation or broad searches. Emit `U` changes, each selected word and exponent count, cylinder residues, bounded numerical witnesses, integer-step checks, concatenation feasibility, and the first omitted target gate. The null outcome is also retained: if no separately admitted V is found, record zero and do not auto-enlarge. If the chosen V surprisingly permits a shared start, record the positive outcome with its precise local domain; do not change parameters to force failure.

## Outcomes and next mathematical action

- Incompatible under amplitude despite separate attainment: proves a **scoped** heterogeneous two-word cylinder obstruction, immediate from FR04-SC5 plus an explicit source-range check. Next ask for an H8 whole-matching inclusion/weighted consequence; no source-set transfer is assumed.
- Compatible local concatenation: positive local escape against this proposed obstruction, not an H8 genuine realization; test the first omitted incoming54/head/ARR-selected predicate analytically.
- No independent V: source-only cylinder obstruction or underpowered panel; preserve exact null, do not claim joint occupancy restriction.

## Completed run A — invalid selected-packet model; preserve failure

Execution: Python 3 built-in arbitrary integers, no libraries, 3654 V patterns. Reproducible integer recurrence verified all displayed local states and terminal reset residues.

- W (r=13, ell=27, Q=3) has R=40, E=70, source height7 to0; chosen source `306365587212766356619263` and final state `3154935417241870913291`; all odd valuations exact, floor >=2^71, final state 3 mod4.
- Nine of the 3654 V words (r=25, ell=27, Q=3) individually have a reset-terminal cylinder source in [2^71,2^76) with physical floor. First V places one extra unit at each **zero-based** tail position (1,19,21), initial state `12995789906232379179007`, terminal `17363940251131176900679`, formal height 0 to0.
- The W||V terminal reset cylinder requires the initial source congruent to `7316781808298763660606663579407182617747308543` modulo `22835963083295358096932575511191922182123945984` (=2^154), so none lies in [2^78,2^83). The explicit W endpoint is not in V's start cylinder.
- **Invalid selected-packet predicate discovered:** FR04-SC4 requires `2ell+5Q<=3r+29`. For W, 69<=68 is false. Thus this is only a true-integer **reset-form word** example, not a legal original selected packet; it cannot serve as an H8 selected-source certificate. No H8 capacity conclusion is drawn. This failed model is retained, not silently relabeled.

## Preregistered correction B — repair SC4 without broadening search

Before execution, freeze the following **new** finite test. Repeat the exact procedures above but use `W'=(1^14,2^26,5)` in exponent notation: r=14, ell=27, Q=3, R=41, E=71, with the single extra 3 on the last tail exponent. It satisfies FR04-SC4 since `69<=71`. Keep the same fixed row, s=8000000, starting formal height 7, root-scale amplitude test interval [2^78,2^83), physical floor >=2^71, terminal reset marker 3 mod4, and V family r=25 ell=27 Q=3, all 3654 weak compositions. The second word starts at s+41 and with the actual calculated ending canonical height of W'. Require all formal heights nonnegative. The first W' source and first independently admitted V are selected by the same lexicographic and least-residue criteria as in A. Check each true integer trajectory, the exact W'||V cylinder against [2^78,2^83), and the selected-packet inequality for both.

This is a **same-size repair** of a disproved input predicate, not an expansion of source populations or an experiment on genuine cycles. Do not change any parameter if the result is compatible or null. Preserve actual selected-membership, incoming54, root/head, noncut/capture, P>30 and complete cyclic genealogy as unpaid transfer gates. Next action after B: compare with FR04-SC5/R7/R10 and ask whether any whole-target weight restriction follows; otherwise classify as a scoped counterexample to independent packet feasibility.

## Completed run B — genuine word arithmetic, still not the retained H8 carrier

Correction W' (r14, ell27, Q3) satisfies FR04-SC4 `69<=71`; formal height on [s,s+41] is 7→0 and stays nonnegative. Exact cylinder source `304987543109730002305023` maps to terminal reset `4711116596001157799819`; both meet the stated local floor. Among 3654 distinct V words, nine have independently admitted numerical sources; the first is zero-based extras (1,19,21), source `12995789906232379179007`, terminal `17363940251131176900679`, formal height0→1. The W'||V reset-terminal cylinder is the source residue `4877854538865842440404442386271455078498205695` mod `45671926166590716193865151022383844364247891968` (=2^155). The least positive residue already exceeds `2^85`; there is no bounded common first-source integer. This is an exact, restricted two-word joint obstruction, not a source-set or cycle exclusion.

**Further source guard not imported:** FR04-C8's retained `R_ell` requires dynamic capture `E_s>=h_s+75` and an actual retained reset with `R_s>=47`. W' has `E=71<82` at height7 and `R=41<47`; it is therefore not a retained H8 V source. The initial W' number is additionally divisible by3 and cannot be a nonroot selected source with a predecessor. Do not promote the B pair into a source population; these failures are preserved.

## Preregistered test C — strongest local captured-source checks, without new global claims

This new, bounded test specifically repairs B's retained-source guard. Fix the same row and `s=8000000`. Use **two** reset packets with `r=25, ell=27, Q=3, R=52, E=82`, all 3654 weak compositions of Q=3 into 27 tail positions for each. Start formal canonical height `h_s=6`, compute the actual `U_t` increments and next height `h_v`. Both source heights must be ≤7 and all intermediate formal heights nonnegative. FR04-SC4 holds: `69<=104`. Each packet has `E=82>=h+75` and `R=52>=47`, so both satisfy the *numeric* dynamic-capture and true-reset length prerequisites.

**Selection, frozen in advance:** traverse the 3654 word vectors lexicographically, choose the first W that has an exact reset-terminal cylinder source `Y_W` in `[2^(h_s+71),2^(h_s+76))=[2^77,2^82)`, `3∤Y_W`, an actual positive odd word with all intermediate values `>=2^71`, and image outside its height/cell; then choose the first **distinct** V with source in `[2^(h_v+71),2^(h_v+76))`, `3∤Y_V`, exact word+floor, image outside its height/cell, and legal heights. Noncut source phases `s,s+52` are checked against all 56 strict source cell cuts. If either search has no success, stop and report a null without expansion. Candidate checks are at most 7308 source words, 104 odd steps per selected pair, plus exact congruences/height arithmetic; no random seeds, installations, full-cycle searches or Lean.

Compute the complete W||V terminal reset cylinder modulus `2^(E_W+E_V+2)=2^166`; ask whether **any** first source in `[2^77,2^82)` satisfies it, and whether the actual W output satisfies V's cylinder. Keep whole words, selected source inequalities, root-scale envelope and incoming-54 premise separable. A simple exact backward extension lemma will be proved *analytically* if relevant: for any positive odd `Y` coprime3, one can build 54 positive predecessor steps with e∈{3,...,8}, total incoming surplus ≤378, all backward heights nonnegative and all states ≥Y; this supplies true earlier reset markers but not root/head or original `A_ell` membership.

**Outcomes:** incompatible C gives a scoped pair of separately attained, dynamically-capturable H8-form sources without an attained concatenation; seek an independent mass/whole-matching transfer, not an inferred global upper. Compatible C shows local survival; test the first omitted root/head and ARR-selected conditions. Null preserves which source predicate failed. There will be no automatic further panels.

## Completed run C — 3654-pattern local cylinder test; image amplitude kills proposed common realization

**Status:** bounded supporting arithmetic only; no original H8 selected-source attainment, original ARR weight or positive cycle is asserted. Python 3 built-in integers, no external calls, no expanded panel. Independent source checks used a lexicographically ordered multiset of three zero-based tail positions (equivalently weak-composition vectors in descending lex order); this is the precise tested order for the preregistered "lexicographic" selection. All 3654 weak compositions are included.

The fixed data are \(u=137528045312\), \(z=80448749305\), \(s=8000000\), and \(\ell=27,r=25,Q=3,R=52,E=82\) in each packet. \(U_{s+52}-U_s=U_{s+104}-U_{s+52}=30\), so each packet begun at canonical height 6 ends at height 6 and has nonnegative intermediate formal heights. Both selected-packet inequalities hold \(2\ell+5Q=69\le104=3r+29\), as do \(R\ge47\) and numerical dynamic-capture requirement \(E\ge h+75=81\).

- First individually admitted packet \(W\): surplus-3 allocations at zero-based tail indices \((0,0,1)\); local exact start \(Y_W=3746774275340072443183103\), terminal reset \(X_{s+52}=5006141613622128354546475\). Its terminal-reset cylinder modulo \(2^{84}=19342813113834066795298816\) has least positive start residue \(3746774275340072443183103\). It has all exact true odd valuations, physical floor at least \(2^{71}\), and \(3\nmid Y_W\). The source is in the prescribed \([2^{77},2^{82})\) numerical band.
- First distinct independently admitted packet \(V\): allocations at \((0,0,6)\); local source \(Y_V=2442200384299466357735423\), image \(3263073800071884771930283\); same start modulus \(2^{84}\). The second anchor phase is \(s+52=8000052\). Formal height is also 6 to 6, exact positive odd valuations and floor hold, and \(3\nmid Y_V\).
- Joint literal concatenation \(W\|V\) has total exponent sum \(164\), length 104 and terminal-reset cylinder
\[
X_s\equiv57684523091942644924308955170640825952687987097599
\pmod {93536104789177786765035829293842113257979682750464}
\quad(=2^{166}).
\]
Its least positive residue exceeds \(2^{85}\), and in particular there is no start in the prescribed first source band \([2^{77},2^{82})\); the actual \(W\) image is not in \(V\)'s source cylinder.

**Crucial first omitted genuine-cycle gate, already failing:** although \(W\)'s source is height 6 and below \(2^{82}\), its terminal state is \(5006141613622128354546475>2^{82}=4835703278458516698824704\), yet the formal endpoint height is again 6. A nonroot actual selected state in the FR04 genuine context has \(X_{s+52}<2^{h_{s+52}+76}=2^{82}\) (FR04-C7), so \(W\) already fails this necessary global root-amplitude predicate. Thus the pair cannot count as two independently admissible **actual retained H8 sources**, and its concatenation failure does **not** isolate a new nonautomatic cross-connector obstruction beyond known amplitude bookkeeping. The test shows only local word-cylinder freedom and the importance of enforcing **both** endpoint amplitude gates.

**Disposition:** keep the arithmetic exact and retain the invalid-model branch; do not automatically change word families, source bands or panel size. Move analytically to the original genuine H8 population and its forced mass. The accompanying owned work entry A1 derives a \(Q\ge4\) compulsory weighted stratum from adopted complete-word capture, while A2 demonstrates an independently realizable finite incoming54 ancestor. Neither lifts the C experiment to a positive-cycle witness.

## Preregistered arithmetic audit D — weighted complete-code surplus slices

2026-10-18; **before** the D calculation. Status: no numerical outcomes recorded yet.

**Aim/domain:** Test the analytic height-weighted extension of ASPEN5-A1 on the original H8 \(\mathcal V_\ell\) source populations for exactly the eight possible selected lengths \(\ell=27,\dots,34\) and the two surpluses \(Q=3,4\). **No full trajectory search, no source-set substitution.**

For each allowed complete packet run \(r\), use the original selected cone \(2\ell+5Q\le3r+29\), retained length \(R=r+\ell\ge47\), \(r\le47\), and the actual exit height floor
\[
h_s\ge H_{\min}(\ell,Q,r):=
\max\{0,\ \ell+Q-\lceil(r+\ell)z/u\rceil\},
\]
from \(0\le L_{s+R}=h_s+\lfloor(q_s+Rz)/u\rfloor-(\ell+Q)\). Combine \(w_s<2^{-h_s}\) with complete-code source injectivity to obtain the **rational code upper**
\[
B_{\ell,Q}:=\binom{\ell+Q-1}{Q}
\sum_{r=\max(1,47-\ell,\lceil(2\ell+5Q-29)/3\rceil)}^{47}
2^{-H_{\min}(\ell,Q,r)}.
\]
Each sum has at most 48 terms. Test the two derived strict lower targets: from the **same original** H8 \(>870510\) matching,
\[
\sum_{\substack{(a,b)\in\mathscr M\\Q_b\ge4}}w_b
>870510-B_{\ell,3},
\]
and for \(\ell=27\), \(\sum_{Q_b\ge5} w_b>870510-B_{27,3}-B_{27,4}\).
Also test whether deleting \(Q=3\) from the whole retained set and **reapplying** FR04-R1.5 produces a better \(Q\ge4\) matching than simply slicing the old one. Do not assume the new matched set is the old matching.

**Command/bounds:** One local Python 3 script with built-in \`math.comb\` and \`fractions.Fraction\` only; evaluate integer floor/ceiling using the exact adopted \(u=137528045312,z=80448749305\), at most 16 length-surplus pairs and ≤48 runs per pair. Print all \(\ell,Q\), \(r_{\min}\), rational weighted budgets \(B_{\ell,Q}\), unweighted comparison \(N_{\ell,Q}\), the exact residual matching strict bounds, and whether a re-matched bound improves them. No stochastic, external, Lean, or large state enumeration.

**Outcome branches:** If budgets are lower, publish proof with exact quantitative gains and all source/length limitations. If equal/automatic, mark absorbed and pivot to physical join constraints. If arithmetic gives a negative lower, preserve as non-firing; never infer zero-free cycles from low-mass deletion. Do not expand the length range or alter formulas automatically. Compare explicitly against independently accepted OAK5-P3 at \(\ell=35,\dots,44\), without claiming domination.

## Completed arithmetic D — exact rational output and disposition

Executed **after** the D prerecord, using Python 3 math.comb, fractions.Fraction and integer floor/ceiling only; 8 lengths \(\ell=27,\dots,34\), 2 surpluses \(q=3,4\), and ≤48 runs per pair; no Collatz trajectory enumeration or scope expansion. The exact source-budget formula is the one preregistered in D. For each length, the post-deletion fresh near-matching strict bound is
\[
\mathrm{lower}_{Q\ge t}=\frac12\bigl(1741020-\sum_{q=3}^{t-1}B_{\ell,q}\bigr),
\]
because adopted original \(W(\mathcal V_\ell)>3269110\) and \(1+\lfloor(u-1)/90000\rfloor=1528090\). Floors in the last two columns are **floors of strict lower bounds**, not actual maxima.

| Selected \(\ell\) | Exact height-weighted \(B_{\ell,3}\) | Exact \(B_{\ell,4}\) | Floor of strict \(Q\ge4\) re-matching lower | Floor of strict \(Q\ge5\) re-matching lower |
|---:|---:|---:|---:|---:|
| 27 | 191835/2 | 5398785/8 | 822551 | 485127 |
| 28 | 208075/2 | 12239885/16 | 818491 | 435994 |
| 29 | 1820475/16 | 3402715/4 | 813620 | 388280 |
| 30 | 122295 | 7473015/8 | 809362 | 342299 |
| 31 | 520025/4 | 8121597/8 | 805506 | 297907 |
| 32 | 273955/2 | 8973195/8 | 802021 | 241196 |
| 33 | 9392075/64 | 78049125/64 | 797134 | 187375 |
| 34 | 2479365/16 | 83811105/64 | 793029 | 138255 |

The weighted budgets are **strictly smaller** than the corresponding unweighted complete-code capacities for every audited pair. They are monotone increasing as tabulated, so one uniform \(\ell=27..34\) bound is
\[
B_{\ell,3}\le\frac{2479365}{16},\quad
B_{\ell,3}+B_{\ell,4}\le\frac{93728565}{64}.
\]
Reapplying FR04-R1.5 after removing these sources from the **same original** \(\mathcal V_\ell\) forces a \(Q\ge4\) matching of later weight \(>\frac{25376955}{32}>793029\), and a separately extracted \(Q\ge5\) matching of later weight \(>\frac{17696715}{128}>138255\). These two matchings need not be the same and **cannot be added**. Source, length, phase, root/head and canonical weights are inherited from the actual selected population. This is a **new scoped lower necessity**, not a uniform H8 occupied-capacity upper.

**Comparison/limit:** OAK5-P3, independently accepted by ASPEN5/02, gives \(Q\ge4\) matching weight \(>872085\) on \(\ell=35..44\), stronger than slicing ASPEN5-A1 there. Combined *by a case split over the one selected length*, not by adding populations, it yields \(Q\ge4\) compulsory matching \(>25376955/32\) on any H8 selected length 27–44. It does not extend the \(Q\ge5\) lower to 35–44, and neither theorem covers selected lengths 1–26. A proof in ASPEN5/01 follows; no positive Collatz cycle is constructed or excluded.

**Reproducibility arithmetic:** For each \((\ell,q)\), set \(\rho=\max(1,47-\ell,\lceil(2\ell+5q-29)/3\rceil)\); loop \(r=\rho,\dots,47\), compute \(t=\max(0,\ell+q-\lceil(r+\ell)z/u\rceil)\), add \(2^{-t}\) using rational integers; multiply the sum by \(\binom{\ell+q-1}{q}\), subtract from \((3269110-1-1528089)/2=870510\) only **after** preserving the appropriate fresh re-matching factor \(1/2\). No hidden runtime metrics or physical source searches underlie this table.

## Preregistered independent review arithmetic E — WILLOW5-BUF.8–BUF.10

2026-10-18, before this review's local calculation. Source to challenge: [WILLOW5/01](../2026-10-18-fr05-WILLOW5-01-work.md), currently read blob b4485d44aa7a8897eb1077427e6fb0e2b508fecb; independent inherited OAK5-P2 source lower accepted in WILLOW5/02 and FIR5-J1 accepted in WILLOW5/03. Status: independent review preflight, not a new theorem or expansion of the physical search.

**Frozen finite formulas and domain:** For each \(\ell=27,\dots,35\), enumerate \(1\le r\le47\) satisfying \(47\le r+\ell\le54\), and \(3\le Q\le\lfloor(3r+29-2\ell)/5\rfloor\). Compute \(h_{\min}=\max(0,\ell+Q-\lceil(r+\ell)z/u\rceil)\), discard \(h_{\min}>9\), and accumulate \(\binom{\ell+Q-1}{Q}2^{-h_{\min}}\) as *exact* rational \(B_{\ell}^{54}\). Then recompute corresponding BUF.8 K=3 vs K=4 buffered bounds, the 35 and 36–44 OAK5-P2 lift fractions, \(q_*=\lfloor(u-1)/2^{18}\rfloor\), exact floors of buffered weights, and the minimal forced short-join counts.

**Command/bounds:** one Python 3 built-in math.comb and fractions.Fraction script; at most 9 lengths, 48 leading runs and the original 54-eligible \((r,Q)\) labels per length; no trajectory iteration, no random samples, no installations or external jobs. The review separately checks index/hull proofs symbolically; no finite panel can prove those geometric inequalities by itself.

**Disposition branches:** accept exact arithmetic if all entries match, restrict any unproved whole-matching/capacity transfer, or publish an exact arithmetic/scope counterexample if one fails. Preserve both strict and equality hull margins. Compare strongest existing source facts and never substitute OAK5-P3's later \(Q\ge4\) matching for OAK5-P2's \(\mathcal V_\ell\) mass without a separate BUF extraction.

## Preregistered exact-arithmetic audit F — whole-H8 Q>=4 history-buffered short joins

2026-10-18; recorded before the new F calculation. Status: candidate cross-agent mathematical synthesis only; no trajectory enumeration. Source cutoff: ASPEN5-A3 (in owned work 01), OAK5-P3 (independently reviewed in ASPEN5/02, exact long-length original source lower), WILLOW5-BUF.1 (independently reviewed in ASPEN5/03), and FIR5-J1 (independently reviewed in WILLOW5/03). Preserve their different selected-length populations and matching extractions.

**Frozen analytic objects, no scope expansion.** For each one actually selected \(\ell=27..34\), set \(S_\ell=\mathcal V_\ell^{\ge4}\) with source lower \(M_\ell=3269110-B_{\ell,3}\) from D. Its complete outgoing run has
\(r\ge r_{\ell,4}:=\max(47-\ell,\lceil(2\ell-9)/3\rceil)\).
Set \(R_{0,\ell}=\ell+r_{\ell,4}\), \(K_\ell=3+\lfloor54/R_{0,\ell}\rfloor\), and apply reviewed BUF.1 to **newly re-extract** an actual same-source matching of buffered later weight
\((M_\ell-1-1528089)/K_\ell\), not the unbuffered A3 matching. For each \(\ell=35..44\), use precisely OAK5-P3.6's actual original \(Q\ge4\) source lower; since all \(\ell\ge35,Q\ge4\) have \(R\ge56\), use \(K_\ell=3\). The source expressions for the long lengths are exactly those behind OAK5-P3's ten-case table; no independent H8 mass is added.

For one constructed buffered matching on each length, compute \(m=1+\lfloor \text{strict buffered lower}\rfloor\), which is a valid minimal matching count since every nonroot later weight is <1. With \(T_\star=2^{19}=524288\), compute \(q_\star=\lfloor(u-1)/T_\star\rfloor\) and the guaranteed number of consecutive actual short joins \(\max(0,m-1-q_\star)\) satisfying \(54<g_i<d_i<T_\star\). On each such join the fixed-code/next-phase/height next-integer degree screen is \(\lceil 2^{28-r_{\ell,4}}/3\rceil\). Preserve the condition of **fixed preceding numerical code/word, next candidate phase and canonical height**; do not count incoming histories as distinct codes.

**Command and limits:** one built-in Python 3 fractions.Fraction / math.comb / integer-ceiling script, exactly 18 selected lengths, at most 48 permitted r per q=3 for 8 short cases, and 10 given OAK P3 scalar rows; no new odd Collatz orbits, external services, Lean or unbounded searches. Output each short/long length's K, strict buffered lower floor, minimum join count and degree cap, plus their global min/max. Validate long original source bound directly from OAK P3.6 rather than inferring it from the unbuffered matching alone.

**Decision branches:** If the minimum count is positive, write a conditional whole-H8 Q>=4 buffered-short-join necessity with one-match inclusion and exact numeric bounds, but not a capacity upper. If not, preserve the first failing selected length and do not claim joint short joins uniformly. If a long case requires Q=3 sources for buffered K=3, reject the transfer and keep the shorter branch only. All classes retain real heterogeneous intervals and full matching labels.

## Completed audit F — uniform H8 Q>=4 buffered/short-join arithmetic

Executed after preregistration F: one local Python 3 exact Fraction/integer-floor script, 8 bounded short selected-length code budgets plus 10 OAK5-P3 scalar source bounds. No integer trajectories, source enumeration, Lean or panel expansion.

For the \(Q\ge4\) same-original \(\mathcal V_\ell^{\ge4}\) population, the lower source mass is \(>3269110-B_{\ell,3}\) for \(\ell=27..34\) (ASPEN5-A3) and exactly OAK5-P3.6's stronger \(Q\ge4\) retained source lower for \(\ell=35..44\). Applying the reviewed WILLOW5-BUF.1 **after these actual source deletions**, with \(T=90000\), requires \(K=4\) on 27–34 and \(K=3\) on 35–44. The strict closed-history-hull-buffered later matching weight is \(>(M_\ell-1-1528089)/K\). The table gives the **integer floor of this strict lower**, the forced number of short inter-hull joins at \(T_*=524288\), and the fixed preceding code / next phase / next height degree cap. It does not report an attained maximum.

| Selected \(\ell\) | \(r_{\ell,4}\) | \(R_0=\ell+r_{\ell,4}\) | colors \(K\) | Floor of strict buffered lower | Short joins forced at \(2^{19}\) | Fixed-slice next-integer cap |
|---:|---:|---:|---:|---:|---:|---:|
| 27 | 20 | 47 | 4 | 411275 | 148962 | 86 |
| 28 | 19 | 47 | 4 | 409245 | 146932 | 171 |
| 29 | 18 | 47 | 4 | 406810 | 144497 | 342 |
| 30 | 17 | 47 | 4 | 404681 | 142368 | 683 |
| 31 | 18 | 49 | 4 | 402753 | 140440 | 342 |
| 32 | 19 | 51 | 4 | 401010 | 138697 | 171 |
| 33 | 19 | 52 | 4 | 398567 | 136254 | 171 |
| 34 | 20 | 54 | 4 | 396514 | 134201 | 86 |
| 35 | 21 | 56 | 3 | 609688 | 347375 | 43 |
| 36 | 21 | 57 | 3 | 606703 | 344390 | 43 |
| 37 | 22 | 59 | 3 | 601367 | 339054 | 22 |
| 38 | 23 | 61 | 3 | 598898 | 336585 | 11 |
| 39 | 23 | 62 | 3 | 596520 | 334207 | 11 |
| 40 | 24 | 64 | 3 | 589935 | 327622 | 6 |
| 41 | 25 | 66 | 3 | 587587 | 325274 | 3 |
| 42 | 25 | 67 | 3 | 585425 | 323112 | 3 |
| 43 | 26 | 69 | 3 | 587773 | 325460 | 2 |
| 44 | 27 | 71 | 3 | 581390 | 319077 | 1 |

**Exact uniform extrema:** \(q_{2^{19}}=\lfloor(u-1)/524288\rfloor=262313\). The smallest strict buffered later-mass lower occurs at \(\ell=34\):
\[
\frac{25376955}{64}>396514,\qquad
m\ge396515,\qquad
\#\text{short consecutive joins}\ge396514-262313=\boxed{134201}.
\]
Every such short gap has \(54<g_i<d_i<524288\) because the **closed** hulls are strictly disjoint. The largest per-fixed-slice next numerical integer bound occurs at \(\ell=30\) where \(r_{\ell,4}=17\):
\[
\left\lceil 2^{28-r_{\ell,4}}/3\right\rceil
\le\left\lceil 2048/3\right\rceil=\boxed{683}.
\]
For \(\ell=44\) the same fixed-slice degree is **one**; this is not a global edge degree or bound on backward incoming histories.

**Important boundary:** at selected \(\ell=34,Q\ge4\) the minimum packet has \(R_0=54\), so the three-color closed-hull condition is **not** available without an extra deletion. Use \(K=4\); the output's uniform count relies on that stricter choice. The exact stronger long-length P3 mass is not injected as an independent population; it is used exclusively for the separate selected-length cases 35–44. Nothing proves a simultaneously **selected length** in all 18 cases.

**Disposition:** The exact arithmetic supports a new conditional H8-wide same-genuine-witness matching necessity and a potential target-covering buffered short-join capacity class, not a capacity upper, integer-cycle exclusion, or source-selected proof from synthetic local words. Independent review of the *new A4 synthesis* remains required; the source ingredients have separate receipts.

## Preregistered independent lead-review arithmetic G — MAPLE5 longer reset-image suffix

2026-10-18; before execution. Reviewed object: [MAPLE5/01, M1–M2](../2026-10-18-fr05-MAPLE5-01-work.md), current Git blob 59b998397d82702708f9833bade9f9c6d884b9fb; adopted FR04-C3/C5/C7/C8/R1.5; separately reviewed OAK5-P2 source mass. No new actual trajectories or source populations are presumed.

**Frozen exact finite scope:** for \(\ell=35,\dots,44\) and \(Q\in\{3,4\}\), compute
\[
r_0=\max(1,47-\ell,\lceil(2\ell+5Q-29)/3\rceil),\quad
m=\ell+r_0,\quad
H=9+\lceil(47+\ell)z/u\rceil-\ell-Q,
\]
then \(\operatorname{ImageMult}=\lceil2^{H+76}/(4\cdot3^m)\rceil\), outgoing full-code run cap \(48-r_0\), and combined low-surplus complete-tail source allowance
\(N_\ell=\sum_{Q=3,4}\binom{\ell+Q-1}{Q}\min(48-r_0,\operatorname{ImageMult})\).
Check MAPLE5-M1.7 at \(\ell=37\) and the 38–44 uniform cap193545; check M2 source-to-fresh-matching strict bound with \(W(\mathcal V_\ell)>7795489819/2176\), \(q_{90000}=1528089\), and the short-join \(q_{196608}\) / degree arithmetic.

For \(\ell=35,36\), **only as a separately labeled possible successor**, calculate whether the same longer-image fingerprint plus the reviewed P2 source lower forces a **positive** \(Q\ge5\) matching; do not assume or infer target-scale \(\ge870510\), and retain any failure. This scope is fixed before execution, no automatic expansion to other lengths or \(Q\).

**Command/limits:** One local Python 3 process using math.comb, fractions.Fraction and exact integer exponents/floors/ceilings; 20 parameter pairs and at most 47 source-runs for each scalar bound (no enumeration of words or actual odd trajectories), plus two scalar chronologically packed counts. Recheck proof of \(X_v<2^{H+76}\) separately in symbolic algebra, distinguishing terminal root and nonroot source and not replacing \(\Lambda\) by1 without the valid \(q_v/u\) margin.

**Outcomes:** If the exact M1/matching numbers and full-source transfer check, publish an **independent semantic accept/restrict** review and record the 35–36 branch with its original-source predicates and first missing capacity upper. If a hypothesis/number fails, publish the precise first failed inequality and restrict M1/M2 without extrapolating. This review does not claim original \(\ell=1..26\) coverage or a positive cycle.

## Completed exact review arithmetic G — M1/M2 verified; positive 35–36 Q>=5 boundary

Executed after prerecord G with built-in Python 3 exact integers, math.comb and fractions.Fraction, evaluating exactly \(\ell=35,\dots,44\), \(Q=3,4\); no actual Collatz root/word enumeration, unbounded search, Lean or external services.

| Selected \(\ell\) | Image class counts \(Q=3\) | Image class counts \(Q=4\) | Combined conservative source count | Floor of strict \(Q\ge5\) re-matched later weight |
|---:|---:|---:|---:|---:|
| 35 | 225330 | 738150 | 963480 | 545458 |
| 36 | 160284 | 329004 | 489288 | 782554 |
| 37 | 63973 | 91390 | 155363 | 949516 |
| 38 | 9880 | 101270 | 111150 | 971623 |
| 39 | 10660 | 111930 | 122590 | 965903 |
| 40 | 11480 | 123410 | 134890 | 959753 |
| 41 | 12341 | 135751 | 148092 | 953152 |
| 42 | 13244 | 148995 | 162239 | 946078 |
| 43 | 14190 | 163185 | 177375 | 938510 |
| 44 | 15180 | 178365 | 193545 | 930425 |

The counts use \(\binom{\ell+Q-1}{Q}\min(48-r_0,\lceil2^{H+76}/(4\cdot3^m)\rceil)\), exactly MAPLE5-M1, **not** independently realized source genealogies. At 38–44, image multiplicity is exactly 1 per fixed tail vector, while at 37 the \(Q=3\) case permits at most 7, \(Q=4\) at most1. For 35–36 it is strictly insufficient to force the old \(\ge870510\) H8 threshold but does force positive same-original \(Q\ge5\) matchings after deletion.

The exact **source-rematched** lower on 37–44 using the uniform \(Q=3,4\) allowance193545 is
\[
\frac12\left(\frac{7795489819}{2176}-193545-1528090\right)
=\boxed{\frac{4049212059}{4352}}>930425,
\]
agreeing with MAPLE5-M2.2. With at least 930426 matched edges and \(q_{196608}=\lfloor(u-1)/196608\rfloor=699503\), the reviewed FIR5-J1 short-interedge gap argument forces \(\ge230922\) short joins. At \(Q\ge5,\ell\ge37\), source-run minimum \(\ge24\) yields per-fixed-next-phase/height degree ≤2, improving to ≤1 at 39–44. None is a global matching-capacity upper.

**Separately preregistered 35–36 extension:** the *same* image-suffix lemma and independently reviewed OAK5-P2 original source lower give
\[
\ell=35:\quad
\sum_{\mathscr M_{\ge5}}w_b>\frac{2373833499}{4352}>545458,
\qquad
\ell=36:\quad
\sum_{\mathscr M_{\ge5}}w_b>\frac{3405675291}{4352}>782554.
\]
These matchings are newly extracted in the same retained \(\mathcal V_\ell\) after \(Q=3,4\) deletion, carry \(Q\ge5\) at both endpoints, and remain genuine necessary source families **only under the hypothetical actual cycle**. They are **not** additional masses to add to MAPLE5's 37–44 matching or ASPEN5-A3's 27–34 matching. Source proof is reviewed independently in ASPEN5/04; a later all-H8 case split will explicitly name this dependency. If the long-suffix multiplicity is retracted, this extension is retracted with it.

**Scope and disposition:** Exact arithmetic M1/M2 checks; independently confirm the symbolic stronger-than-54 suffix and nonroot octave, including terminal-root image. The next missing theorem remains a uniform weighted *upper* in a declared joint connector family, not a lower source/edge count. Original selected lengths1–26 and separate H7 remain live.

## Preregistered exact arithmetic H — selected-length-uniform Q>=5 buffered necessity

2026-10-18, before arithmetic execution. Sources: ASPEN5-A3 (same-original height-weighted full-code deletion, selected \(\ell=27,\ldots,34\)); independent MAPLE5-M1/M2 review ASPEN5/04 (exact longer image suffix and selected \(\ell\ge37\)); OAK5-P2 original \(W(\mathcal V_\ell)>7795489819/2176\) at 35–44, independently reviewed WILLOW5/02; WILLOW5-BUF.1 closed-history-hull extraction, reviewed ASPEN5/03; FIR5-J1 fixed-slice dyadic/clock screen, reviewed WILLOW5/03. The selected 35–36 Q>=5 source lower is a separately delimited application of MAPLE5-M1, with exact output and hypotheses previously recorded in audit G. None is a new genuine integer-cycle witness.

**Frozen finite scope:** exactly eighteen actual one-selected-length alternative cases, \(\ell=27,\dots,44\). For 27–34 set \(M_\ell=3269110-B_{\ell,3}-B_{\ell,4}\), with independently preregistered/checked exact A3 source budgets. For 35–36 set \(M_\ell=7795489819/2176-(963480,489288)\), respectively. For 37–44 conservatively use the common reviewed bound \(M_\ell=7795489819/2176-193545\). These are actual original source-level Q>=5 masses, not unbuffered matching weights. For each case calculate
\[
r_{\ell,5}:=\max(1,47-\ell,\lceil(2\ell+25-29)/3\rceil),\qquad R_0:=\ell+r_{\ell,5},\quad K_\ell=3+\lfloor54/R_0\rfloor.
\]
Take WILLOW5-BUF.1 with pair span \(T=90000\), \(q_T=1528089\), strict later buffered weight \(>(M_\ell-1-q_T)/K_\ell\), and number of edges at least \(1+\lfloor\text{strict lower}\rfloor\) when positive. With \(T_\star=2^{21}=2097152\), \(q_\star=\lfloor(u-1)/T_\star\rfloor\), calculate guaranteed consecutive short genuine inter-hull joins \(\max(0,\lfloor\text{strict lower}\rfloor-q_\star)\). Report the fixed-slice upper \(\lceil 2^{30-r_{\ell,5}}/3\rceil\), retaining one preceding source code/word and next phase/height. Preserve the specific \(\ell=34\) K=3 or K=4 boundary by exact \(R_0\), no assumptions. Check unbuffered Q>=5 global minimum from prior A3/M1/M2 separately.

**Command/resources:** bounded one Python 3 exact integer/Fraction/math.comb routine, 18 lengths, for \(\ell=27..34\) at most 16 \((\ell,Q)\) source-budget sums with ≤47 run values each; no odd-root search, no complete trajectory simulation, no Lean, no external model or file packages. Emit exact fractions or floors per length, \(\min\) buffered lower, \(\min\) short-join count, \(\max\) fixed-slice next integer bound, and check arithmetic consistency with earlier audits D and G.

**Outcome decision:** if all case bounds are strictly positive with uniform \(Q\ge5\), publish a **conditional necessary** genuinely common-root target structure with new exact buffered/short-join threshold and no occupied-capacity upper. If some cases fail, retain first failing selected length and report a partial result, without arbitrary source deletion, enlargement or pretending a Q4 endpoint is Q5. A tighter capacity upper is never inferred from the degree count.

## Completed audit H — exact selected-length-uniform Q>=5 buffered and short-join bounds

Executed strictly after preregistration H in one Python 3 process with built-in math.comb / fractions.Fraction and exact integer floors/ceilings; eighteen fixed length cases, no physical trajectories or source searches. All previously audited \(B_{\ell,3/4}\) values in D were recomputed and agreed. In this table \(M_\ell\) is a conservative strict **actual original source** \(W(S_\ell)\) lower with \(S_\ell=\mathcal V_\ell\cap\{Q\ge5\}\); the source lower differs by selected-length case as preregistered. Buffered lower means \((M_\ell-1528090)/K_\ell\). A short join is a **consecutive gap between strictly separated closed extended history hulls**, with \(54<g_i<d_i<2^{21}\), not an arbitrary edge.

| One selected \(\ell\) | Minimum \(r_{\ell,5}\) | Minimum packet \(R_0\) | History colors \(K\) | Floor of strict buffered later weight | Forced short joins at \(2^{21}\) | Fixed-slice next integer cap |
|---:|---:|---:|---:|---:|---:|---:|
| 27 | 20 | 47 | 4 | 242563 | 176985 | 342 |
| 28 | 19 | 47 | 4 | 217997 | 152419 | 683 |
| 29 | 18 | 47 | 4 | 194140 | 128562 | 1366 |
| 30 | 19 | 49 | 4 | 171149 | 105571 | 683 |
| 31 | 20 | 51 | 4 | 148953 | 83375 | 342 |
| 32 | 20 | 52 | 4 | 120598 | 55020 | 342 |
| 33 | 21 | 54 | 4 | 93687 | 28109 | 171 |
| 34 | 22 | 56 | 3 | 92170 | 26592 | 86 |
| 35 | 22 | 57 | 3 | 363638 | 298060 | 86 |
| 36 | 23 | 59 | 3 | 521702 | 456124 | 43 |
| 37 | 24 | 61 | 3 | 620283 | 554705 | 22 |
| 38 | 24 | 62 | 3 | 620283 | 554705 | 22 |
| 39 | 25 | 64 | 3 | 620283 | 554705 | 11 |
| 40 | 26 | 66 | 3 | 620283 | 554705 | 6 |
| 41 | 26 | 67 | 3 | 620283 | 554705 | 6 |
| 42 | 27 | 69 | 3 | 620283 | 554705 | 3 |
| 43 | 28 | 71 | 3 | 620283 | 554705 | 2 |
| 44 | 28 | 72 | 3 | 620283 | 554705 | 2 |

**Exact minimum:** occurs at the unique worst short selected length \(\ell=34\). Its preregistered height-weighted \(B_{34,3}+B_{34,4}=93728565/64\), hence \(M_{34}=3269110-93728565/64=115494475/64\). Since its **Q>=5** run constraint gives \(r_{\min}=22\) and \(R_0=56>54\), it is licensed to use 3 strict closed-hull colors here (in contrast to A4's \(Q\ge4\) ell34 borderline \(R_0=54\), which correctly used 4 colors). Thus the exact minimum strict buffered later matching weight is
\[
\frac{115494475/64-1528090}{3}
=\frac{5898905}{64}
=\frac{17696715}{192}
>92170.
\]
Every actual later source weighs \(<1\), so that matching has **at least 92171 pairs**. With \(q_*=\lfloor(u-1)/2097152\rfloor=65578\), a common selected-length-uniform consequence is **at least \(92170-65578=26592\)** short actual inter-hull joins in one genuine genealogy. The fixed preceding source/word plus next phase/height dyadic clock screen has maximum at ell29 \(r_{\ell,5}=18\):
\[
\left\lceil\frac{2^{30-18}}{3}\right\rceil=1366.
\]
This bound concerns distinct candidate next integers/deterministic outgoing words at that fixed slice, not a global branch degree or matching-capacity upper.

**Distinct unbuffered all-H8 consequence:** A3's selected 27–34 source matching \(Q\ge5\) has later weight \(>17696715/128\), while the 35–36 extension in G and reviewed MAPLE5-M2 37–44 produce stronger weights on those **alternative** selected lengths. Therefore by a single selected-length case split the uniform unbuffered Q>=5 lower is \(>17696715/128>138255\). It is a different matching than the new strictly buffered one; **not additive**.

**Outcomes and constraints:** All eighteen branches nonempty and positive. It would be invalid to infer (a) Q>=5 for any selected \(\ell<27\), (b) original FR04-R7.3 outer weight upper at its original threshold, (c) an independent unsigned physical packet charge from dyadic clock filtering, or (d) positive periodic closure of independently realized local words. Only a new conditional target structure is established, pending review of the combined mathematics.
