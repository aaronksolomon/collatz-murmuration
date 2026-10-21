# OAK6/02 independent preregistration: ASH6/02 root-cap verification

Author: OAK6. Date: 2026-10-21 (America/Los_Angeles).
Remit: independent noncoauthor arithmetic review of ASH6/02 against ASH6/01 conditional analytic formulas and FR05-R1.3; no positive-cycle search and no new mathematical scope.
Source pins: ASH6/02 blob `e7112afcddadba392a043216102946aad48c87e7`; ASH6/01 blob `aa3dfa71ba19f0e392780de82f55936797547f69`; ASH6 v2 code blob `09abb87788078581c47951edd4b099256a893e9d` inspected only to define independent cross-check; FR05-results blob `ea9a2907295bac758170fd6421dd9e4d02934bba`.
Status: **pre-execution registration**. Next discriminator: reproduce exact `B_{32,75}`, `B_{33,75}`, `B_{34,75}` adaptive and outward position capacities; verify all displayed coarse root ceilings against the entire four-band disjunction and strongest valid FR05 baseline. Return: source-scoped noncoauthor ACCEPT / RESTRICT / DISPUTE on the new arithmetic, with full failure tuple if any.

## Finite domain, observation and acceptance test

Fixed row `u=137528045312`, `z=80448749305`, `ell=31..40`, dyadic root bands `J=72..75`, runs `r=1..47`, source heights `h=0..9`; 18,800 potential strata (some empty). Compute the original `q_c,q_-,q_+`, `H=min(h+J,r+2ell)`, `K=2^(h+J-H)`, phase secant `b(v)`, and exact compulsory lower `c0*x`. Use **independent first-crossing dynamic programming** over the prior positive-letter length and cumulative surplus to count each saturated stopped-code inventory `N(L,q)`, rather than copying the author's binomial evaluation. Check its direct combinatorial recurrence for all requested inputs, including negative surplus budgets.

For `ell=31..33` compute exact A.4 adaptive source upper. For `ell=34..40` compute the independently reproduced B.6 upper by *outward rounding each positive reciprocal* to `2^-32` before multiplication by code counts, with exact `Fraction` throughout. Retain `K*b(v)` branch exactly. Do not infer that an unoccupied stratum attains `h+J`. Check `ell=34,J=72` equals FR05's valid `h+72` bound, and `ell>=35` has `H=h+J` on every nonempty stratum and reproduces valid FR05 `h+J` bounds. 

For each length, test the candidate rational ceiling `T_ell * 2^71` in ASH6/02 (32:15779/1000; 33:12772/1000; 34:10334/1000; 35:8361/1000; 36:5027/1000; 37:4067/1000; 38:2460/1000; 39:1481/1000; 40:1193/1000). The implication is universally across `J=72,73,74,75`: if `x\in[2^(J-1),2^J)` and the genuine selected mass is `>c0*x`, then `x<(1+B_ell,J)/c0`. The global ceiling holds if every band's intersection with `x\ge T_ell*2^71` and `x\le(1+B_ell,J)/c0` is empty. Use exact rational inequalities, not rounded decimals; preserve all counterexamples.

## Command, finite limits, evidentiary separation

Execute one deterministic local CPython3 program `python3 oak6_verify_ash02.py`, using only `math`, `fractions`, built-in caching. No randomization, network, installs, remote compute, trajectory/root enumeration, Lean checks, or other external jobs. Bound: 40 band/length rows × 470 strata, DP over at most 90 positive-letter prefix indices and at most 50 surplus coordinates (strictly bounded by observed cone budgets); dyadic reciprocals at K<=8 for viable `ell>=34`. Stop after one run. Record code, exact outputs and verification check counts in matching evidence directory. Interpret independent arithmetic agreement as *conditional numerical* acceptance only, not physical integer/source admission or global Collatz exclusion.

## Outcome — executed, independently reproducible

**Disposition: PASS** on the preregistered conditional arithmetic checks, subject to the separate analytic hypotheses/source inclusion of ASH6/01. The actual command was `python3 /mnt/data/oak6_verify_ash02.py` on CPython3 (standard library). Published exact program: [`oak6_verify_ash02.py`](oak6_verify_ash02.py), Git blob `32b3c276d7bf40f4edfdec50068dab08f160ac0e`, SHA-256 `4dbe25bf221b84eae99cad33592f753738b2383ebdfedebce936b102660a71b8`, 6,134 UTF-8 bytes. Independently compared remote Git blob with local `git hash-object`: exact equality. No code installations, root enumeration, full trajectory scans or Lean/formal execution.

Printed success counts: **40** length-band rows; **18,800** potential `(ell,J,r,h)` strata; **918** unique first-crossing DP `(L,q)` inputs; **5/5** exact rational anchors matched author ASH6/02, including the larger valid FR05 length34 baseline; **9/9** rational global root ceilings verified for all four bands; **6** nonuniform viable stop strata at `ell=34,J=75`. Zero failed assertions. Independent count method: DP over legal *preceding* surplus vectors, with **one** saturated terminal crossing code if the remaining surplus budget permits any crossing, never enumerating full words.

Exact matched anchors:
* `(32,75)` adaptive = `8851717082969595534341/61612564299776`;
* `(33,75)` adaptive = `7164636441121534179869/61612564299776`;
* `(34,75)` adaptive = `2899384173399510922025/30806282149888`;
* `(34,75)` outward positional = `389030998577834535823684552569/4134749198284922814464`;
* `(34,75)` valid FR05 = `2390164644104456904351/7701570537472`.

All claimed rational ceilings `x/2^71` matched as strictly necessary (and only conditional): `ell32<15779/1000`, `33<12772/1000`, `34<10334/1000`, `35<8361/1000`, `36<5027/1000`, `37<4067/1000`, `38<2460/1000`, `39<1481/1000`, `40<1193/1000`.

Exact output for each of the 40 rows is regenerable by the published source as local `/mnt/data/oak6_ash02_exact_results.json`. Its content was not required as a permanent GitHub dataset: source and exact anchors suffice for reproduction. These are *strict root restrictions on a hypothetical positive integer cycle in the original selected-population context*, not a length exclusion, selected mass theorem beyond FR05, or construction of a genuine orbit.

The audit source uses no ASH6 binomial formula for `N(L,q)`, and recomputes the accepted **best valid** FR05 caps from original `h+72` at 34 and attained `h+J` at 35–40. The mixed-stop viability restriction was applied only where positive code inventory exists. Numerical acceptance is by a noncoauthor; scientific adoption/integration remains separate.

