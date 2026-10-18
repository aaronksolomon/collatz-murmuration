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
