# IBEX2/01 bounded run record

Created: 2026-09-25 07:45 -07:00 (America/Los_Angeles). Owner: IBEX2.  
Purpose: bounded same-author falsification of IB2–IB5 in [innovation-admission.md](results/innovation-admission.md); not an independent review or a root census.  
State at first publication: preregistered; no research execution yet. No new dependencies, external jobs, paid calls or expanded resources.

## Domain, predicate and limits

1. Exact three-state count fibers: reduced displacement pairs `(1,1),(1,2),(2,1),(1,3),(3,1),(2,3),(3,2)`; numbers of components `m=3..8`; common positive label pairs `(9,20),(3,2),(2,4),(4,2)`. Enumerate at most `3^8=6561` assignments for any one pair/m system. Retain only exact profile-by-profile resource balance. Test all nonempty subsets of the available count levels (at most 31).
2. Compare the claimed adjacent-permitted-level support value with the exact conditional support obtained by maximizing across every possible pair of permitted count levels, using layer supports independently maximized over the enumerated deterministic configurations. Test directions from a fixed deterministic collection: all `{-1,0,1}^m` directions for `m<=4`, and at most 24 seeded integer directions for larger m. Test count means at permitted levels and at the one-third, one-half and two-thirds mixtures of every pair of permitted levels. Handle `Delta=0` separately by comparison with the largest permitted level.
3. Check the actual `9,0,-20` six-component cut on every deterministic balanced profile and its claimed counterexample using rational arithmetic.
4. Check the three-step Green identity on denominator triples in `{2,4}^3`, source triples in `{1,2}^3`, and a fixed small rational input set. This tests algebra, not original odd-port feasibility.
5. Check the exact binary-height physical count identity on core mechanical rows with `2<=u<=10`, `0<z<u`, `gcd(u,z)=1`, and `2^(u+z)-3^u>1`. Enumerate binary heights with `L_0=L_u=0` and retain legal profiles. No root or anchor-tuple search.

Numeric method: Python standard library integer arithmetic and `fractions.Fraction`; deterministic enumeration and seeded direction generation. No floating LP, probabilistic acceptance criterion or unbounded loop. Any discrepancy terminates the run and is preserved; domain expansion requires a new recorded decision.

## Intended command and artifacts

Environment: installed CPython 3, standard library only. Record exact Python version and code SHA-256 in the output.

```text
python3 2026-09-25-cr04-IBEX2-01-files/code/admission_audit.py --out 2026-09-25-cr04-IBEX2-01-files/data/admission-audit.json
```

Local execution has a 45-second process limit. Checkpoints after each displacement pair go to the sibling `admission-audit.jsonl`; terminal counters, explicit counterexample values, runtime and code hash go to the JSON output. The published code, JSON and checkpoint file are the evidence package; unexecuted files are not evidence. Append the actual outcome and hashes here after completion.

## Outcome

Pending execution at preregistration. All current theorem statuses remain author analytic candidates pending independent review.
