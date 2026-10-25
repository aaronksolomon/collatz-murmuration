# OAK7/02 — Fixed-root fourth-edge diagnostic run record

Owner: OAK7. Date:2026-10-25 America/Los_Angeles.
Authority: explicit FR07 second-wave resume and standing bounded connected-GPT
permission; [work §§2,4](../2026-10-25-fr07-OAK7-02-work.md).
Current status: **COMPLETE; one producer execution and one independent saved-domain verifier PASS.**
Original status: **PREREGISTERED; not executed when the entry below was written.**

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


### Producer execution — completed once

The exact source and run preregistration were published and read back before
execution: producer commit b01d56f73c570513814d7f94d9f994f5a3ca4f37,
blob1af12a881e0823ebff8c4484e61fb254809332aa; run commit
d13f33a64ffb5c231e79d78e20d52c4afb5303cc,
blob2b67c807520da423e85a13b381bd5244d35dc70e.
The command above was executed once and exited0. The script measured
0.211684283 seconds, under the declared30-second wall/20-second CPU/256MiB
limits. Python3.12.14 and platform details are in the saved summary.
There was no retry, root switch, source expansion or increased horizon.

Exactly12 sources and83 native edges were evaluated:35 head/guard and48
source edges. The flat-phase rule made18 tests and ended at index39606.
All twelve actual fourth states lie above x0 and have nonnegative heights.
There are zero bad residues among these twelve; the fourth exponents are
six1 and six2. This is the predeclared null outcome. The full S_bad
question is left open and no population frequency is estimated.

| Evidence | Bytes | SHA-256 |
|---|---:|---|
| [head.json](fixed-forward/head.json) | 1633 | fbae0b84f62e153e73d7861c15ab49be295aa7a2689ab52eb7de8bb3a6228c41 |
| [sources.jsonl](fixed-forward/sources.jsonl) | 6211 | 85fda6f72076fd30415063846e17b5ce0dfa874be3f84beef8772c4cacd165bf |
| [summary.json](fixed-forward/summary.json) | 618 | ee15546bcae6d6e36a17cdd69e86e46ccda3e5ae7ffdd1dfa6db07bd95a3912c |
| [producer.stdout.log](producer.stdout.log) | 1684 | 34f350eb524c68bffd2376d28ac80b87f8823edbe3462f5584f341ea9150e1d8 |
| [producer.stderr.log](producer.stderr.log) | 0 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |

All five evidence files were published and exactly read back from main.
The head, rows and summary Git blobs are respectively
234ef3b2b2c669734dcabd3d48a4ec6f009c83b9,
d59506b7e23e650a0829468ca2d1b56d5d8bcd3c,
and6b4a179c7e14570f426a37296239523dbf07b770.

### Independent saved-domain verification — completed once

The separately authored [checker](independent_check.py), SHA-256
0489f46575c77261972368ef1d7e7cf540202b99fa4ecfc3f4890456268b2e7c,
was published before execution in commit
6d72b3da64060cda80161c36bf38f49327a22e85,
Git blob bafbc69ed64edd2614efece8be74161823339a89.
Its pre-execution plan was published in
bf37a6742b582a12c459ffa261171dcaee1a7e57.
The owner verified exact source readback before authorizing the single
check under the existing scope.

The command in the [independent review](independent_review.md) exited0.
It independently reconstructed all12 original source choices,83 native
edges,18 phase tests and84 saved-edge comparisons, for167 total edge-work
checks below400. Both corrupted-record controls failed the intended semantic
predicate with zero additional native trajectories.
Its internal elapsed time was0.379638212seconds; peak RSS11776KiB.
No source or input changed and no rerun occurred.

The nonproducer reviewer returned **ACCEPT at the exact saved-domain scope**.
The [machine receipt](independent_receipt.json), SHA-256
1fbd0eec1f927facf5b32b3f373bc46f34969e8e8960c255bbda5b19fb515202,
was published in48471c0932af691d13af4c636cba06d182bb7099.
The [stdout](independent.stdout.log) SHA-256 is
2a0a1da4b18db59129f56ec976049860b118580c1a42d9f70dbf357fdefe65d7;
[stderr](independent.stderr.log) is empty.
The final independent review was published in
f309bb553c5837c08f44035ed3e8adb803b18177,
Git blob6350985f33091b85c58421a01b1fd848348ea698.

General Q4/N75 proof review, the finite certificate and later peer connector
evidence remain separate. No full-population result or native connector
is claimed by either execution recorded here.
