# TOPAZ4 wave-2 fixed alignment and correction verification

Preregistered 2026-11-19, America/Los_Angeles, before implementation or
execution. Owner: TOPAZ4. Governing work:
[TOPAZ4/02](../2026-11-19-sr04-TOPAZ4-02-work.md).
Standing authorization is the active SR04 connected-research contract;
the wave-2 population has no old quality threshold or entrance cap.

## Domain and discriminator

This is fixed saved-object verification and finite scalar checking, not a
new source search or a replay of the recovery census.

Read the seven exact sources in the prior
`2026-11-18-sr04-TOPAZ4-01-files/phase-verification.json`, SHA-256
`8872cac1f9449f1371c75f025d4a66347c735bdb58f80f493eccf6ee867ffc45`,
and the one ONYX4 source in prior `peer-verification.json`, SHA-256
`3c7697a2dd6a0c29a8fd242fe7ddea87944264f4d5f46aba1abf6aa14d607520`.
These are exactly eight distinct supplied full-row sources. Independently
replay 485 steps for each, checking supplied words/endpoints, 306 odd inputs
and all 486 states above two. Retain exact roots, root/source ratios,
alignment gaps, full correction products, the first-66-odd correction
product, and the minimum among those first 66 odd states. Use rational
arithmetic for all comparisons; decimal logarithms are descriptive only.

For the five supplied AGATE4 phases, check P1–P7, the constant-count span,
the actual prefix $1001$, its numerator 11 and maximum 20, and the exact
alignment-gain ratio $1+11/(24x-3)$. Verify both unit-gap merger pairs at
their fixed actual endpoint; check the prefix-product source-ratio law
at their common time 3 and after the common 66th odd input. No additional
neighbor or phase is selected if a check is null or fails.

Replay exactly the ten displayed steps from the single short-row seed 9
in Entry 2.2. Check row (2,1) at cuts 0,1,8, exact reciprocal gains
$1/24$ and $1/8$, and the intervening changed count. This is a scoped
contiguity/sharpness control, not a 485/306 witness.

Check only the following fixed scalar predicates using the existing
$M=2256663$, $F=78457189112$, $g=(2^{485}-3^{306})/2^{485}$ and
$A=1+1/(3M)$:

- $0<g<1/768$ and the row/correction inequality
  $(1-g)A^{306}<1023/1024$.
- $3^{12}>2^{19}$, $3^{26}>32F$, and $3^{242}>2^{347}F$.
- $(1023/1024)A^q<1-g/2$ for exactly $q=66,138,306$.
- Positivity and descriptive values of the phase ceiling and propagated
  guard, and the prefix-alignment bounds for those same three $q$ values.

The last $q=306$ predicate tests whether a one-bit repair from a source
above B would require a low odd input within the changed prefix itself,
rather than only on the common future. It is a fixed sufficient test,
not an optimization of an alignment threshold.

## Outcomes

- Favored: all exact predictions pass. Preserve the named fixed objects,
  exact correction/ratio data and the supporting scalar comparisons; the
  general arguments remain analytic and require independent review.
- Adverse: record the first full failed input and actual outcome, stop the
  dependent uptake, and correct the affected assertion before new work.
- Null/non-firing: if the saved examples' gains remain tiny or their floors
  are far from equality, record that limited calibration. Do not infer
  sharpness, prevalence or absence of small-source aligned paths, and do
  not extend the source panel. The next analytic question remains the
  count-changing excursion or a later low state inside the changed prefix.

## Operation and preservation

Command from repository root:

```bash
python -u docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-19-sr04-TOPAZ4-02-files/verify_alignment_budgets.py
```

Python standard library only, one process. Ceilings: eight length-485
replays plus one ten-step control, at most 3,890 native transitions,
20 seconds internally and 4 MiB outputs. The connected execution tool
provides the platform run mechanism. Print progress and flush each completed
record immediately to `verification.jsonl`; preserve final
`verification.json`. Partial evidence remains after failure or interruption.
No generator, existing-census recomputation, installation or external job
is invoked. Status at preregistration: **not run**.

## Completed invocation — 2026-11-19

The registered command ran once after publication of this manifest and
the verifier. **PASS**: all thirteen records, exactly eight full-row replays
plus the single ten-step control, **3,890** transitions. Internal elapsed
time was **0.021622724 seconds**; Python **3.12.14**. Both saved-input hashes
matched. No adverse input, automatic retry or domain expansion occurred.

The fixed scalar tests at q=66,138,306 all passed. The saved phase gain
remained tiny (about 1.71921503529e-22 bits), so this is limited calibration,
not fixed-row sharpness or evidence of absent small-source targets.
Continuation is analytic: test count re-entry and the late native prefix
attachment, including a common-prehistory obstruction for an existing
coordinated-merger family. No further computation is scheduled by this run.

Preserved files:

| File | SHA-256 | Bytes |
|---|---|---:|
| `verify_alignment_budgets.py` | `6a22a612a643817c2bfc6763404c1b71b0f71dbb81e4585eea07866fb23ad024` | 15756 |
| `verification.json` | `e6ed9b49b7adf7ae5973b5bb6c036f1da5cecfbbe4b7b4882c8f3251ecfb8b32` | 88354 |
| `verification.jsonl` | `bb3224cc9faca5e47ad128d587dde67d7274f3ec225d4f245bf93ac215f00ac3` | 62531 |

The output files total 150,885 bytes, below the 4-MiB ceiling. The verifier
was published at commit `00306854fe645e008873557b72d4d966d3e03fb0` before
execution; the final JSON receipt was published at
`58425987f8d2c6222102d499386b68e5f11755c0`. General proofs are independently
reviewed separately; this run establishes only the registered finite checks.

## Second fixed consumer — peer full-row re-entry, preregistered before implementation

This separate discriminator became available after Entry 7's analytic
unit-depth theorem and the completed first run. ONYX4 published new actual
full-row count re-entries. The purpose is to pay Entry 7's target-row
attainment, not to expand the earlier null control or search a new family.

Source: ONYX4/02 Entry 4, inspected blob
`c3946c4553710b8b76c487bc0889d7931935a508`; exact occurrence list
`2026-11-19-sr04-ONYX4-02-files/delay-windows.jsonl`, blob
`bcbaccc1923fca5abc1ed1d18ae9fdb1d4bb1a36`.
Select exactly its first two inter-plateau gaps for seed 9780657630:

| Offset | Source | Endpoint |
|---:|---:|---:|
| 5 | 24757289630 | 24731994809 |
| 7 | 18567967223 | 18548996107 |
| 9 | 41777926253 | 41735241242 |
| 11 | 31333444690 | 31301430932 |

Save these four source records with their provenance as
`peer-reentry-inputs.json`. Independently replay exactly 485 steps from
each source, check its supplied endpoint/numerator, 306 odd inputs and
all 486 states above two. Preserve the complete word/states, own root,
root/source ratio, correction product, exact alignment gap and descriptive
bonus. Check the first 87 odd inputs against M, using the incoming
peer completed-tail proof discussed below.

For pairs 5→7 and 9→11 check the actual two-step overlap, including both
endpoints' intermediate states; derive the interior count directly from
outgoing/incoming parities. Check the prescribed words 01/10 and 10/01,
the exact recurrences (3E+1)/4 and (3E−1)/4, and the exact alignment-ratio
identities of Entry 7. This fixes respectively an adverse307 return and a
favorable305 return. Decimal logs are descriptive; all decisions are rational.
Also check only the scalar 3^221>2^349 for ONYX4's completed-tail consumer;
its analytic proof uses the already checked 3^12>2^19 and 3^5>2^7.

Command from repository root:

```bash
python -u docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-19-sr04-TOPAZ4-02-files/verify_peer_reentry.py
```

Limits: one Python standard-library process, exactly four supplied sources,
at most **1940 native transitions**, 20 seconds internally and 4 MiB outputs.
Flush each record to `peer-reentry-verification.jsonl` and retain final
`peer-reentry-verification.json`. No additional source, offset, gap or
trajectory extension is admitted by this registration.

Favored outcome: preserve actual full-row examples of both theorem directions,
with exact tiny or large gains as attained. Adverse: save the first full
failed input, stop the dependent uptake and correct the issue. Null or tiny
gain: retain that calibration; do not enlarge the panel, infer strong
alignment, or treat these paths as new TOPAZ constructions. No claim of
peer-independent source discovery is intended. The unresolved discriminator
is stronger alignment through an actual deeper excursion or a new native
changed-prefix attachment, not more enumeration of this panel.

Status at this second preregistration: **not implemented or run**.

### Completed second invocation

The registered command ran once after publication of the verifier at commit
`7c0d97cabca82a31d0cc40c20fc25230108e2fd5`. **PASS**: seven records,
exactly four 485-step replays and **1,940** native transitions. Internal
elapsed time was **0.013161914 seconds**. The two actual count sequences
were 306→307→306 and 306→305→306. Their exact gap-ratio predicates
passed, with descriptive alignment changes −1.89728824145e-8 and
+1.12777220200e-8 bits respectively. The input hash matched.

The gains are small, so the registered null/tiny-gain disposition applies:
preserve target-row attainment of both directions and do not expand the
panel. All four sources lie below B. No recovery census, seed-to-offset
prehistory, additional gap or source was replayed.

| File | SHA-256 | Bytes |
|---|---|---:|
| `verify_peer_reentry.py` | `ebbdbdd0f22d7f3eb9a53d2d79a19cd3b8a43ff54608a8a0cb1cddd7d5dbf0d7` | 17396 |
| `peer-reentry-inputs.json` | `9fb28c10a12879211987179527386fb47de61b23fb93a026ec83fe086aa593b1` | 1891 |
| `peer-reentry-verification.json` | `2539fd76748fce2b3b5be7ec5166b01534d731ffdcb520e87db77786fd5a0648` | 56629 |
| `peer-reentry-verification.jsonl` | `c3b79a4efe20377e9fa10dd89baecc261e7668ba218a484be0f17b1023c884d4` | 54512 |

The second receipts total 111,141 bytes. Across the two separately
preregistered invocations, native transitions total **5,830**. The
completed-tail 3^221>2^349 scalar passed; the first-87 theorem itself
uses the inherited certificate and analytic proof, separately reviewed.
