# OAK7/02 — independent saved-domain numerical review

Reviewer: `/root/prior_scope`, an internal helper in OAK7's continuing lineage.
Date: 2026-10-25. Current status: **ACCEPT the exact saved twelve-source numerical
certificate; independent implementation PASS.** The pre-execution plan below is
preserved, followed by publication receipts and the single-run outcome.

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

## Exact pre-execution publication receipt

The owner reported publication and exact remote readback of the verifier before
execution: commit `6d72b3da64060cda80161c36bf38f49327a22e85`, Git blob
`bafbc69ed64edd2614efece8be74161823339a89`, matching SHA-256
`0489f46575c77261972368ef1d7e7cf540202b99fa4ecfc3f4890456268b2e7c`.
The pre-execution review plan was published in commit
`bf37a6742b582a12c459ffa261171dcaee1a7e57`.
The owner then authorized the single bounded execution below, with unchanged
saved domain and resource limits.

## Single execution and numerical verdict

**ACCEPT at the exact saved-domain scope.** The independently authored checker
was executed once, unchanged from its published source, with this command from
the owned artifact directory:

```bash
timeout --signal=TERM --kill-after=2s 30s python -S -u independent_check.py \
  > independent.stdout.log 2> independent.stderr.log
```

The process exited **0** and returned
`PASS_INDEPENDENT_SAVED_DOMAIN_VERIFICATION`. Its internally measured elapsed
time was 0.379638211999918 seconds and peak resident memory was 11,776 KiB.
Python was 3.12.14 with `-S -u`, on the Linux platform recorded in the receipt.
No limit was increased, no second execution occurred, and stderr is empty.

| Verified quantity | Result |
|---|---:|
| Reconstructed original sources | 12 |
| Phase candidates examined | 18 |
| Native edge evaluations | 83: 35 head/guard, 48 source edges |
| Saved-edge comparisons, including one corrupted edge | 84 |
| Combined conservative edge-work count | 167 of at most 400 |
| Corrupted-record controls rejected | 2 |
| Additional native edges from corrupted inputs | 0 |
| Saved sources in residue 59 modulo128 | 0 |
| Fourth exponent equal to1 / equal to2 | 6 / 6 |
| Fourth states strictly above the fixed root | 12 |
| Nonnegative saved canonical-height profiles | 12 |

The independently reconstructed indices are
`30802,31604,32404,33204,34004,34804,35604,36406,37206,38006,38806,39606`.
Their source residues modulo128 have counts `27:4`, `91:2`, `123:6`.
Every saved source integer, exact least-source choice, clock floor, clock
increment floor, phase, exponent, successor, indexed height and fourth-state
difference agreed with the independent reconstruction. The positive head control
agreed with its exact ordinary-integer closed form and S129 `(r,s)=(2,2)` label.

The changed-source control was rejected by the least-source comparison before
any edge evaluation. The changed-successor control was rejected at the first
saved successor comparison. Both controls bypassed the original file-hash gate
and therefore tested the semantic comparison, not just byte identity.

### Preserved exact artifacts

| File | SHA-256 |
|---|---|
| `independent_check.py` | `0489f46575c77261972368ef1d7e7cf540202b99fa4ecfc3f4890456268b2e7c` |
| `independent_receipt.json` | `1fbd0eec1f927facf5b32b3f373bc46f34969e8e8960c255bbda5b19fb515202` |
| `independent.stdout.log` | `2a0a1da4b18db59129f56ec976049860b118580c1a42d9f70dbf357fdefe65d7` |
| `independent.stderr.log` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

All three input SHA-256 values were rechecked after execution and remain equal
to the preregistered values above. This review did not read, import, modify or
execute `fixed_forward.py`; its reported producer hash was compared only with
the already published run-record pin.

### Scope of acceptance

The result is **exactly twelve passing original O7-F records at one explicit
finite-head input**. It does not establish that the full-population set
`S_bad` is empty, estimate a population frequency, or certify a native connector
between the records. A finite native root/head and its observed canonical
conditions are not all-future canonical/root licensing, global filter-mass
attainment, original ARR selection, full native closure or a cycle.

The four-edge formulas were checked at these twelve saved inputs. Their general
Q4 theorem and the incoming75 extension retain the separate analytic review;
this numerical verdict neither duplicates nor supplies that review. Earlier
source-provenance and finite-head assistance is disclosed in the opening scope.
The final review and output artifacts are ready for publication by the owner.
