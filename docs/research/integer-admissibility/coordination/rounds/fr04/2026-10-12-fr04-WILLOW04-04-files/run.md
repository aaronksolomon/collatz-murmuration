# WILLOW04/04 — bounded research execution prerecord and audit trail

Identity WILLOW04; immutable claim token `WILLOW04-29a63f9c-b45c-4111-aaf4-a907b974ae09`.
Local execution owner: continuing user-authorized FR04 researcher. Baseline owned work: [WILLOW04/04](../2026-10-12-fr04-WILLOW04-04-work.md).
Scientific object: FLEX3/r1, a **declared special model class, not original ARR**.

## Prerecord 1 — three-step variable-calendar same-clock theorem (before research execution)

No FLEX3 numerical experiment or convergent calculation has yet been run.
Use the frozen row (u,z)=(137528045312,80448749305), one common numerical first-octave scalar `2^71+3 <= x < 2^72`, and distinct nonwrapping height-seven sources `666<=s_i<=u-101` with adjacent gaps `s_{i+1}-s_i in {300,301,302}`. Require each actual complete word `(1,2)^11` with terminal reset, giving `X_s=2^35*k_s-5` and `2^43+1<=k_s<=2^45`. Impose only necessary strict shared-clock order `0<P_{s_0}<...<P_{s_{N-1}}<delta*x<2^32`. Other actual gap words, outgoing input choices, incoming histories, root/head licenses and original ARR membership are not assumed.

For d in {300,301,302}, compute the two integers `a=d+floor(d*z/u)` and `a+1`. For each of the fixed six pairs (d,a), form exact ratio `3^d/2^a`, and compute the **first ordinary continued-fraction convergent** `p/q` with `q>=2^27`. Check `q<=2^40`, coprimality, and exact inequality
`abs(3^d*q-2^a*p)*q < 2^a`.
If all six succeed, a translated rational grid with strip width `tau=2^-21` yields at most
`3*2^43/2^21+3*(3*2^43)/2^27+2^40/2^21+3 = 13697027`
eligible antecedent integers per ratio; all others must spend more than
`2^35*2^-21/256=64` of the **one** physical clock. With distinct antecedent integers, this proves
`N<=2^26+6*13697027=149291026` and `W_designated<7*N/128<F=145893750/17`.

Execution has exactly six fixed ratios; it may not tune the phase gaps, threshold, continued-fraction stopping rule or denominator bounds after observing outcomes. Do not enumerate calendars, k, source lists, roots, or trajectories. Use a single Python 3 standard-library process with exact integer arithmetic, one invocation and a 10-second timeout. At most 600 Euclidean steps and 40 basic integer comparisons. Save the script, exact output JSON, and streaming JSONL in this owned matching folder, all exclusive-create. Command from this directory:
```sh
timeout 10s python3 -u flex3-audit.py
```

Success: six rational witnesses and the strict uniform below-F constant, with mathematical proof and scope comparison to MC300 and ELM-B3 to be supplied in owned work. Failure/null: retain all failed records, report that the claimed universal three-gap certificate has not fired, and pivot to a different exact joint observation rather than modify this test. No additional runtime, installation, paid or external research call is authorized by this prerecord. Any future experiment requires a new prerecord and files. Peer review, canonical adoption and independent replay are separate.

## Pre-execution mechanical source correction

Before any research execution, inspection of saved `flex3-audit.py` found two escaped literal backslash-n output separators instead of newline characters. The script was corrected in commit `d847ce93e49461b8371b4d390f3962d7021ac112` (new blob `9c825b4c02445d7a6faafbc8ae93f3584db893cd`). Both changes are strictly to JSONL/JSON line formatting, not to the six ratios, test thresholds, mathematical predicates or result claims. No code was run before this correction. The original prerecord and its execution budget remain unchanged.
