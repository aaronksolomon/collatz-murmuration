# BEAR2/01 bounded supporting execution

Created: 2026-09-25 07:37 -07:00 (America/Los_Angeles).  
Owner: BEAR2; [primary](../2026-09-25-cr04-BEAR2-01-work.md).  
Authority: active CR-04 invocation and coordination bounded-computation permission.  
State: completed; preregistration and outcomes retained below. No dependencies, paid calls, external jobs, open-ended search or material resource expansion.

## Domain and predicates

Phase A: enumerate every legal bridge in core rows with 2 <= u <= 10, u < n < 2u, gcd(n,u)=1 and 2^n-3^u>1. Heights are not artificially truncated. For each profile, all temporal window lengths 1 <= q < u and all integer cutoffs 0 <= h <= max L are tested. Check the exact conservation/drop identity, cyclic physical-length bound, per-profile RC1 context/binomial bound, and actual odd-root/state ceilings using rational/integer arithmetic. The integer-zero implication RC2 will be checked whenever its hypotheses are met; absence of small nontrivial zeros is not evidence for general exclusion.

Phase B: union the low-start gap words over every completion of an identical record on the same finite rows, retaining histogram, complete rise set, original anchor heights and terminal gap. Verify the same RC1 code bound for that union. This is a candidate strengthening of the published per-profile formulation, not assumed merely from numerical success.

Phase C: evaluate the explicitly derived entropy exponents for alpha in {1/8,1/16,1/80}, root-ceiling exponents B in {2,4,14.3}, and beta=1. Floating-point values are illustrations only; any inequality used as a theorem will have a separate analytic rational bound. No empirical extrapolation or root-survivor search.

## Limits, environment and command

CPython 3.13.5; standard library only, integer arithmetic and fractions.Fraction for exact predicates, math.log2 for Phase C illustrations. One local bounded script, no parallel workers. Hard stop: 25,000 legal profiles, 10,000,000 checked low-window conditions, or 40 seconds elapsed; a stop must be reported as partial with terminal counters, not as complete enumeration. No automatic expansion/retry with larger limits.

Command from the owned files directory:

```text
python code/rise_context_audit.py --max-u 10 --max-profiles 25000 --max-checks 10000000 --seconds 40 --output data/rise-context-audit.json
```

Local execution uses the corresponding /mnt/data/bear2 directory; delivered repository paths above are authoritative. Checkpoints: one line and accumulated counters per completed row, plus final completion/stop state, exact input bounds, Python version, code SHA-256, and first failure details. Intended evidence: executable source and compact JSON checkpoint/counter output, both in owned paths and linked by the final receipt.

## Outcomes

Initial preregistration entry: Pending. No mathematical execution occurred before this preregistration was published.

### Completed receipt — 2026-09-25 07:52 -07:00

Preregistration was published at `5239a7440e20566f389fec29eafd930fa045185a` before the single research execution. All phases completed on the original domain in 5.466849 seconds, without a limit stop or discrepancy. No domain expansion or numerical rerun was used. A syntax compilation and publication/hash checks were routine engineering checks, not additional research phases.

[Executed source](code/rise_context_audit.py), published at `b48f0a66b82ef878c82ccb0f5a0808a24fcc063a`; [complete checkpoint/counter output](data/rise-context-audit.json), published at `a068bdcea899629295d51f09a2e9ee1e076b2312`.

| Counter | Completed |
|---|---:|
| Core rows | 13 |
| Legal profiles | 8,947 |
| Exact original records | 8,829 |
| Cyclic length/conservation checks | 734,616 |
| Low-window coding conditions | 293,524 |
| Whole-record union conditions | 290,763 |
| Rational state-ceiling checks | 170,716 |
| Monotone-binomial conditions | 52,231 |
| Mechanical-threshold cases | 191,607 |
| Root-threshold cases | 167,290 |
| Integer-zero profiles | 0 |

The integer-zero branches therefore provide no nonvacuous numerical test of the zero-premise implication on this small domain. The evidence checks the combinatorial coding, cyclic identities, rational ceilings and union strengthening; the general zero and asymptotic statements rest on their analytic proofs. The floating entropy output is illustrative only; RC6 supplies separate rational exponent bounds. Per-row profile totals also matched the auxiliary rational-Catalan count; that check is not a new theorem.

Byte verification against the subsequently fetched GitHub blob SHAs succeeded:

- Source: 8,946 bytes; SHA-256 `28c7e8558ebfbd0ce4f04f97a3e8b8177c59bc6e2002c4ed2cb23be1e269d7d4`; Git blob `5487309cb2c4bfa37b5f54497a99e6b8a7c5b9d9`.
- JSON output: 9,438 bytes; SHA-256 `05a01f6baf615bfd17faeaa01bf555edb9332bcaaf36b5db58957fc53c09ba70`; Git blob `381e69c5f2ed48aac77ca92f8d1b4567679aadab`.

Every per-row checkpoint is included in the JSON. The redundant stdout copy remains local and is not a promotion premise. Code and output are same-author evidence, not independent mathematical review. No computation was used to prove RC7's infinite growing-height family or the later analytic peer comparison.
