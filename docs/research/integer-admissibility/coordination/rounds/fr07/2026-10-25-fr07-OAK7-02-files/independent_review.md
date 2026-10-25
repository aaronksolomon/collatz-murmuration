# OAK7/02 — independent saved-domain numerical review

Reviewer: `/root/prior_scope`, an internal helper in OAK7's continuing lineage.
Date: 2026-10-25. Status: **pre-execution plan; no verifier outcome yet**.

The reviewer did not author or read the producer, did not coauthor the new
Q4/N75 proofs, and does not supply their analytic review. Earlier source-scope
assistance and the finite-head licensing comparison are disclosed. The owner
will publish the exact independently authored verifier before its execution.

## Scope and method

This check uses only the domain already authorized in `run.md`: the one root
`2^73-1`, its 35 saved native head/guard edges, the first 12 unchanged O7-F
sources, and exactly four native edges at each source. No producer import or
execution, new entrance, extra source, increased horizon, incoming75 expansion,
root/word census, or formal verification is included.

`independent_check.py` reconstructs every source index from the three-position
flat-phase rule. It computes multipliers and clocks with exact rational
arithmetic and obtains the least source by minimizing the next strict member
of each of the two progressions `59,91 mod96`. It independently evaluates the
same 83 native edges, compares all saved states and exponents, reconstructs
canonical heights, and checks the four-edge affine/valuation formulas only at
these saved inputs. It verifies the finite head's closed form, S129 first
support/shift, observed canonical-prefix inequality and exact clocks.

Two in-memory corruptions change a saved source and a saved successor. They
are tested against independently reconstructed expectations. The altered source
is rejected before any native evaluation; the successor mutation compares only
an already evaluated edge. Neither control starts a new integer trajectory.
Input hashes are checked separately, so these controls exercise semantic record
validation rather than merely failing the file hash.

Limits: external 30-second wall timeout with 2-second termination grace,
256MiB address space, 20-second soft CPU limit, and at most 400 combined native
edge evaluations / saved-edge comparisons. The intended check uses 83 native
evaluations and 84 saved-edge comparisons, including the successor corruption.
At most 36 phase tests and source index at most 39624 are permitted. No full-row
powers `2^n` or `3^u` are constructed.

## Pinned inputs

| File | SHA-256 |
|---|---|
| `fixed-forward/head.json` | `fbae0b84f62e153e73d7861c15ab49be295aa7a2689ab52eb7de8bb3a6228c41` |
| `fixed-forward/sources.jsonl` | `85fda6f72076fd30415063846e17b5ce0dfa874be3f84beef8772c4cacd165bf` |
| `fixed-forward/summary.json` | `ee15546bcae6d6e36a17cdd69e86e46ccda3e5ae7ffdd1dfa6db07bd95a3912c` |

Run scope read at SHA-256
`f24516014e602d835e71c52ec62fefee145d866ab4207fde9adec7bbe68145f2`.
Independent verifier: 14,887 UTF-8 bytes, SHA-256
`0489f46575c77261972368ef1d7e7cf540202b99fa4ecfc3f4890456268b2e7c`.
An AST-only syntax parse passed; no mathematical execution has occurred.
Owner publication receipt is pending and execution waits for that receipt.

Planned launch from this artifact directory:

```bash
timeout --signal=TERM --kill-after=2s 30s python -S -u independent_check.py \
  > independent.stdout.log 2> independent.stderr.log
```

## Outcome interpretation

PASS would verify the exact saved twelve-source outcome and its finite input,
not emptiness of the full-population bad set. Root numerical-window and S129
finite-head admission remain distinct from all-future canonical conditions,
global filter-mass attainment, original ARR membership, exact long connectors
and a complete integer cycle. No claim about those global predicates follows.

Failure or timeout will preserve the receipt and logs and identify the first
failed predicate. No automatic larger run is authorized.
