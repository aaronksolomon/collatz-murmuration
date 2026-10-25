# OAK7/02 — Fixed-root fourth-edge diagnostic run record

Owner: OAK7. Date:2026-10-25 America/Los_Angeles.
Authority: explicit FR07 second-wave resume and standing bounded connected-GPT
permission; [work §§2,4](../2026-10-25-fr07-OAK7-02-work.md).
Status: **PREREGISTERED; not executed when this entry was written.**

## Structural question and exact domain

Does the unchanged O7-F rounding rule produce a source that fails the
new exact fourth-native-edge guard on one fixed finite-head input?

Fix n=217976794617,u=137528045312,z=80448749305 and x=2^73−1.
Retain its actual first34 exponent-one edges and the next exponent one.
Construct EXACTLY the first12 sources of O7-F, with s0=30000, p0=4096,
the three-position flat-phase rule and least integer X>As(x+p_previous+4)
with X=27mod32 and3∤X. No source value, phase rule, or clock parameter
is changed to obtain an outcome.

For each source calculate precisely four native odd-accelerated edges.
Record whether X=59mod128, the actual exponents/states/canonical heights,
and whether its fourth state lies below this same x.
This is one fixed-input diagnostic, not a census of roots, heads,
populations, lengths, histories or row alternatives.

The root satisfies the numerical, surviving-S129 and finite-head input
predicates documented in work §4. No global filter-mass attainment, all-future
canonical condition, original ARR population or full cycle is presumed.

## Code and limits

Producer: [fixed_forward.py](fixed_forward.py).
Exact pre-execution SHA-256:
27350f22ef02b2bc1e7a9e333d1adfa8f96789df8c1c6272ae1e19eae2e59a4a.
Git blob:1af12a881e0823ebff8c4484e61fb254809332aa.

Only standard Python libraries. Run with Python -S -u. The program sets
256MiB address-space and20-second CPU limits; the platform launch adds
a30-second wall timeout and2-second termination grace.
The maximum source index is39624. Phase tests are at most36.
Exactly83 native edges are evaluated:35 head/guard edges and4×12 source
edges. The high fixed-row powers2^n and3^u are NEVER constructed; the
largest phase powers used are bounded by index39624.
The enormous full N is not evaluated or enumerated.

The script is parsed before execution only for syntax. That document/code
check is not recorded as a mathematical probe outcome.

Launch from the repository mirror with the platform-managed process/session:

```bash
timeout --signal=TERM --kill-after=2s 30s python -S -u \
  docs/research/integer-admissibility/coordination/rounds/fr07/2026-10-25-fr07-OAK7-02-files/fixed_forward.py \
  --output-dir docs/research/integer-admissibility/coordination/rounds/fr07/2026-10-25-fr07-OAK7-02-files/fixed-forward \
  > docs/research/integer-admissibility/coordination/rounds/fr07/2026-10-25-fr07-OAK7-02-files/producer.stdout.log \
  2> docs/research/integer-admissibility/coordination/rounds/fr07/2026-10-25-fr07-OAK7-02-files/producer.stderr.log
```

The platform process handle is the connected-environment equivalent of
detached launch/monitoring. The producer flushes one progress record and
one JSONL row after every source, preserving partial evidence before the
next source. It writes head.json first, then sources.jsonl and summary.json;
a caught failure produces failure.json. Logs and incomplete output remain
preserved on timeout/failure. There is no unbounded background operation.

Expected total evidence under200KiB. Preserve exact source, head.json,
all12 source rows, summary, both logs, exit/resource receipt and any failure.

## Predeclared validation and independent review

Each row must satisfy exact least-source rounding, its old packet/reset
marker, phase and clock bounds, the independently derived fourth-exponent
formula and height formula. The declared bad residue must agree with the
actual native fourth state being below x. The positive control is the
fixed head, checked against its closed form and exact clock.

An independently authored reviewer may verify this SAME saved12-row
certificate, recomputing the least-source arithmetic and native identities
without importing the producer. It may also reject two deliberately
corrupted saved-record controls (a changed source or a changed successor).
That is saved-domain validation, not an expanded search. Its limits are
the same30seconds/256MiB; at most400 same-domain edge-identity checks,
with no additional ordinary entrance root or native horizon.
Record reviewer code/receipt separately from the author's execution.
Analytic Q4/N75 review and finite numerical review remain distinct.

## Outcome tree and preservation

- **At least one bad source:** preserve its exact row and the entire12-source
  domain. This rejects the globally native extension of THIS fixed O7-F
  assignment at its finite admitted input. It does not exclude x as a cycle
  root by itself, an entire head class, selected1, or the row: a genuine
  cycle need not use these surrogate source placements. Next compare an
  analytically rebuilt control excluding the bad residue, keeping changes
  explicit and the root/head and original weights fixed.
- **No bad source among12:** preserve all12 passing native prefixes. Claim
  only this finite survival; do not infer S_bad is empty. Next analyze the
  guard's conditional full-mass capacity without extending the domain.
- **Formula/check/timeout failure:** preserve partial records and diagnose
  input, implementation or mathematical disagreement before using outputs.
  No automatic larger limits, extra roots, more sources or longer horizons.
- **Unexpected head failure:** preserve the failed exact finite-input claim;
  no substitute root is selected without a new stated discriminator.

All outcomes return to the explicit same-witness/discrete-admission question.
No residue equidistribution, random-survival interpretation, full-population
frequency claim, Lean check, installation or external-model job is selected.

## Execution and delivery receipts

Pending; append after execution. The preregistration above is preserved.
