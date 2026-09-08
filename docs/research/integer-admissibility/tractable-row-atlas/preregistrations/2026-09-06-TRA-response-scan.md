# TRA Response-Coordinate Dominance Scan

Date: 2026-09-06

Status: completed at the prescribed first counterexample; the original
selection and stop rules below are unchanged. Execution is recorded in the
shared TRA operational manifest.

## Predicate And Adverse Selection

Reuse the exact `RR-R9`/`RR-R10` transcript and response-box definitions
of [the first response-box preregistration](./2026-09-06-TRA-response-box.md).
For each transcript let
$c_t:=|\operatorname{BoxInt}_t|$. The primary falsification predicate is

```math
c_0>0\quad\land\quad\min_{1\le t<u}c_t=0.
```

This is an empty-coordinate rejection that the root coordinate cannot
supply. Also record strict candidate-count narrowing
$\min_{1\le t<u}c_t<c_0$; narrowing alone does not stop the scan.
Ground-truth endpoint membership validates certificates only after the
box computation. No membership label enters the classifier.

Exact parent panel, in this order:

1. Every one of the 99 legal parents on $(n,u,z)=(13,8,5)$, including
   $L=0$, in increasing source profile index.
2. The first 128 source-order nonzero parents on $(21,13,8)$ satisfying
   $3^t<2^{j_t(L)}$ for at least one $1\le t<u$; take all if fewer
   qualify. This reverses at least one prefix response gain. The greatest
   legal parents used earlier have $j_t(L)=t$ and no such prefix.

For each selected parent classify all legal children $K\le L$, including
the diagonal, at each precision $b=0,1,2$. Within a precision, classes are
ordered lexicographically by their truncated relative-height vector.
Before classification, stream every selected parent index, bridge,
height, adverse prefix set and selection rule. No source profiles are
generated, no numerical random sampling is used, and there is no seed.

The full source contains the exact selected row populations 99 and 9,690.
Reconstruct each numerator from the legal bridge; check determinant,
consecutive row indices, canonical/flat fiber consistency, and row counts.
Each grouping must partition its full contained-child population; both
coordinate extrema must be attained profiles. The reused response tool
checks cyclic transfer, all exact dyadic divisions, and response/endpoint
integrality. Diagonal children remain positive neutrality controls.

## Dispositions

| Branch | Discriminator | Preserved payload and conclusion |
|---|---|---|
| `RD-A` | First primary falsification | Stop after exact validation; parent, child interval, population, all boxes and positive removed-cell weights; finite counterexample to root-coordinate rejection dominance |
| `RD-C` | Strict count narrowing without primary falsification | Preserve first exact narrowing witness and continue; candidate-count ordering is false, rejection dominance remains unrefuted |
| `RD-N` | Full declared scan completes without primary falsification | Exact finite conditional dominance on the selected parents/precisions; preserve the worst unresolved proper class; no universal theorem |
| `RD-V` | Hash, map, transfer or neutral-control failure | Preserve first failure and stop invalid |
| `RD-X` | Resource/signal cap | Preserve completed classes and current row, parent, precision and counters; report partial domain only |

For decisive or first-narrowing witnesses independently verify the cell
expansion from `RR-R11`, using the direct Green matrix rather than the
response recurrence. Retain both interval mass vectors and all positive
cell coefficients. The worst surviving proper class is selected by greatest
precision, then greatest population; ties retain the first encountered.

This scan tests a specific finite observation family. A negative outcome
does not prove root-coordinate dominance for arbitrary parents or other
response states. It tests relative neutrality, not uniqueness or exclusion
of the absolute zero fiber.

## Source And Execution

Pinned source:
`working_data/endpoint-image-tractability/EIS-circuits-01-profiles.csv`.
SHA-256:
`eb9c1fbf97eb94809402350a828f2137c43d7552ca732270f3bf838e756835d9`.

Implementation: `tools/probe_tra_response_scan.py`; focused tests:
`tests/test_probe_tra_response_scan.py`; wrapper:
`tools/run_tra_response_scan.zsh`.

```bash
screen -dmS tra_response_scan /bin/zsh tools/run_tra_response_scan.zsh
```

Prefix: `working_data/tractable-row-atlas/TRA-response-scan-01`.
Limits: 60 seconds, 1 GiB peak RSS, 64 MiB streamed output, 50,000 classes.
The wrapper redirects both streams to the prefix's `.log`. Output paths
must not exist. Status: `screen -ls`, log, and `checkpoint.json`.

Streams: accepted `profiles.csv`, `classes.csv`, selected `parents.jsonl`,
source hashes, exact class witnesses, per-parent terminal counters, events,
and failures. Atomic checkpoint and one operational summary retain command,
session, limits, exact selection and partial/terminal status. Heartbeats
and flushing occur within approximately 1.5 seconds, including scans of
excluded candidates; chunk boundaries also flush accepted records.
