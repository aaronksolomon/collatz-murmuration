# TIGR2/01 bounded research run record

Owner: cr04/TIGR2/01. Phase A preregistered before execution at commit `adb658448f6149be5053433be697de49d520ce68`. The originally typed creation time `07:40` was an erroneous manual clock entry; execution's actual machine time was 07:33, AFTER publication of the preregistration. This correction changes no predicate, limits or execution order. Timezone: America/Los_Angeles. This record authorizes no expansion beyond the standing bounded-code permission.

## Registered phase A — root-forced corridor arithmetic

Domain/predicate: CR03-R1 restricted to SG4's height-one prefix-pair face, or an explicitly stated finite-prefix relaxation containing that face. Original rise-start anchors have height zero; their following anchors have height one; all fixed prefix/neighbor heights and their exact integer/unit tests are retained when used. Unknown pair coordinates range over the convex hull of (00),(10),(11), with the global count temporarily omitted only for rejection. No passing local trace will be called an R1 survivor. Local innovation coefficients and all tests use exact integer/Fraction arithmetic.

Discriminator: derive the exact necessary odd endpoint interval and inherited one-generation/predecessor residue tests from a supplied integer root. Seek an exhaustive prefix rejection certificate over a declared root range, or preserve survivors for the full BL/count test. The reported certificate must specify the mechanical-prefix slope interval, active-corridor prefix, terminal/root pin used, and remaining source/coverage boundary.

Command: `python3 code/root_prefix_audit.py --output data/root-prefix-audit.json`; command paths relative to this owned files directory. Environment: existing CPython 3, standard library only; no dependencies, network calls, paid services or external jobs.

Numeric limits/checkpoints: at most 32 active corridors and 512 temporal positions; exact rational local coefficient tables. Initial local residue periods at most 2^22 times 27, represented by compatible arithmetic progressions, not a dense Cartesian residue product. Root ceiling at most 2^40. At most 10,000,000 explicitly visited root candidates after any preliminary modular sieve; stop and report incomplete coverage rather than enlarge this limit. At most five row calibrations with u<=25,000. Per-phase terminal counts, stage survival counts, slope interval, source formulas and status written to the output. No open-ended enumeration or cycle search.

Intended evidence: reproducible exact code, complete compact stage counts and empty-survivor certificate if obtained; explicit surviving roots otherwise. Author computational checks are not independent mathematical review. If every root is rejected by the declared outer relaxation, the exact SG4/R1 source face is rejected for the same root class; passing the relaxation is not admission. Full BL and old-gate verification is required before any survivor claim.

## Outcomes

Not executed at initial preregistration. The following entries append outcomes without replacing that registered scope.

### Phase A completed

Executed CPython 3.13.5, 2026-09-25 07:33:01.996711 to 07:33:06.973844 -07:00. Code SHA-256 `528bcb30feb33f7f13c49f4f17e002419eef761cbacf64d0b40d297432e18308`. Root ceiling was reduced BEFORE the exhaustive lift from the allowed maximum 2^40 to 2^39 so that at most 10 million roots were visited. First-period inputs 32768; accepted residue classes 181; lifted visits 7029345. Stage counts 7029345, 51479, 538, 6, 0. All 641 Fraction-reference comparisons agreed. Status: completed empty prefix, not a passed local surrogate. Three bounded row calibrations were completed; only (24727,15601) satisfies all SG3 hypotheses among those three. Analytic result and exact table: results/root-prefix.md. Code/data publication follows before return; no independent review presumed.

## Registered phase B — remove the artificial SG4 source face

Registered 2026-09-25 07:38 -07:00, BEFORE phase B execution.

Domain/predicate: unchanged R1 on complete height-one all-rise corridors with the initial grid-rise pattern. Between consecutive rise starts p<q, allow EVERY plateau length K in {1,...,q-p-1}, rather than only SG4's three pair choices. The first-hidden height is the original successor prediction from anchor p+1; it restricts K to {1} or {2,...,q-p-1}. At the next anchor q, the original predecessor unit test selects last height 0 or 1; apply its corresponding K restriction to the SAME local interval. Also require the successor prediction at original anchor q+1 to lie in {0,1}. These are original clauses, not another propagation generation. Global histogram/correlations and other unused gates are explicitly omitted only in an OUTER relaxation used for rejection.

Root domain: g=1 and H=1 imply the permitted G25 classes {55,91,103} modulo108. With the original head/rise pins these give root classes {55,103,199} modulo216. Use at most 32 corridors, 512 mechanical positions and initial period at most 27*2^22, as in phase A. Maximum ceiling remains 2^40, automatically reduced before exhaustive lifting if needed. At most 2,500,000 additional lifted root visits, so the cumulative phase A+B lifted visits stay below the original 10-million cap. Reuse the same bounded row calibrations; no new row census or resource expansion.

Command: `python3 code/whole_corridor_audit.py --output data/whole-corridor-audit.json`. Environment: the same standard-library CPython; phase-A utilities may be imported from the owned code directory. Exact integer acceptance/rejection plus a separate direct Fraction recurrence check on bounded deterministic samples. Output required: complete or capped status, stage counts, exact local constants, prefix slope cell, surviving roots if any, and row coverage. Empty outer admission may reject WHOLE declared records; passing it still does not supply a common source or an R1 survivor.

### Phase B completed

Executed CPython 3.13.5, 2026-09-25 07:39:33.354454 to 07:39:36.128543 -07:00. Code SHA-256 `5c5af8440ffef891d94f13d43dff9c027dd62282e6255eb3a6cfd06a916d742f`; imports phase A's unchanged code. First period 28311552; 393216 head-compatible representatives; 4428 passing root/endpoint pairs. Reduced root ceiling 2^33; 1343490 lifted visits. Stage counts 1343490,14386,277,7,0. All 772 direct Fraction comparisons agreed. Complete empty prefix through the first five corridors, with the same slope cell [19/12,65/41). The row (24727,15601) has every root covered. Unlike phase A, this rejects the ENTIRE stated height-one all-rise record, not merely its SG4 face. A passing trace would still be only a local relaxation. Evidence: code/whole_corridor_audit.py and data/whole-corridor-audit.json, to be delivered before return. Aggregate phase A+B lifted visits: 8372835.

## Registered phase C — remove terminal and global-height restrictions

Registered after phase B, before phase C execution, on 2026-09-25 at approximately 07:45 -07:00; the publication commit fixes ordering.

Domain: unchanged R1, every terminal gap and arbitrary global height. Require the complete rise set THROUGH temporal edge 42 to be exactly {1,10,17,25,34,41}, with anchored heights zero at those starts and one at their successors, and L_0=L_1=0. No extra rise at 42 is permitted; therefore the final original successor at position43 has height0 or1. Between these consecutive rises, legal monotonicity gives exactly the same local height-one plateau alternatives as phase B, even if later profile heights are larger. Root classes use ONLY x=7 modulo8 and 3 not dividing x: residues {7,23} modulo24. G25, terminal pins beyond positivity/unit, the histogram and all remaining global gates are omitted only for rejection. No new model refinement is imposed.

Command: `python3 code/terminal_free_audit.py --output data/terminal-free-audit.json`. Import the unchanged phase A/B recurrence utilities. Standard-library CPython and exact arithmetic only. At most 32 corridors and 512 mechanical positions; initial period at most 27*2^22; root ceiling at most2^40 reduced BEFORE lifting. At most 1500000 additional lifted candidates, so the sum across A+B+C is at most9872835, below the original10-million cap. Reuse the same row calibrations, with no new row census. Output exact stage counts, root/endpoint residue hash, prefix slope cell, full used coefficient tables, bounded Fraction-reference comparisons and surviving roots or completed empty-prefix status. No further expansion is authorized by this entry.

Intended discriminator: whether a record-prefix obstruction survives across all terminal strata and without a globally height-one assumption. Absence may reject entire declared records; presence would be a surviving local trace, never a claimed R1 common source. Independent semantic and computational review remains required.

### Phase C completed; execution closed

Preregistration commit `0a339dc9fb503111def18793d1e7cd86474f4501` preceded execution at 2026-09-25 07:44:51.298949–07:44:52.672264 -07:00. The approximate displayed minute above is not the event-order evidence; the commit and machine receipt are. Code SHA-256 `ab998fb52d9c2bccd01aad9d280edd77fb4350c9b42baa82e968bef6b53a9129`. First period3145728; inputs262144; accepted root/endpoint pairs2952. Reduced root ceiling2^30; lifted visits1007616. Stage counts1007616,10848,214,5,0. All709 Fraction-reference comparisons agreed. Status: complete empty prefix, not a common-source survivor. All used mechanical indices are at most43. The same three row calibrations were reused, not expanded.

All A/B/C code and complete outputs have now been published at their registered paths. JSON formatting is losslessly compacted, with no omitted fields. GitHub blob hashes were compared to the executed local code and compacted local outputs; all six matched. The full manifest and analytic cyclic/base-height transfer are in [TIGR2/02](../2026-09-25-cr04-TIGR2-02-work.md). Cumulative lifted visits9380451 (the registered cap applies after the preliminary modular sieves); total direct Fraction comparisons2122. No new research execution was used for TP5/TP6. Independent review/replay and canonical integration remain pending. This run is closed; no unrecorded larger census is authorized.
