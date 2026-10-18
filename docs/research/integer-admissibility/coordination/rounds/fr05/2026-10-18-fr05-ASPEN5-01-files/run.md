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
