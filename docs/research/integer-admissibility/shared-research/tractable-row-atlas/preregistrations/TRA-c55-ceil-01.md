# Carry-55 Canonical Transfer Audit

Date: 2026-09-09. Status: preregistered; user authorized item 1 of the
proposed local continuation. Governing scope: Work Entry 45, successful-tail
branch and PA-E/PA-G; TRA-05/TW remains the physical-transfer interface.

## Domain And Predicates

Use exactly the known carry-55 tails at $m\in\{5,14,15,146\}$ and
$2\le k\le32$. The $m=5$ cases are controls against the completed
`TRA-c55-01-ceilings.csv`. There is no tail-existence census.
For each pair let $\ell_0=\operatorname{TailLen}_m+3-m$, and form

```math
W=H_k^-1^m0^{\ell_0},\qquad
\widetilde W=0^6(101)^{k-2}1001101111H_{\mathrm{tail},m},\qquad
N_*=3k+7+m,\quad U=2k+3+m.
```

Audit equal composition, strict incoming order, one excursion and numerator
difference $441\cdot3^U$. Compute exact rational upper envelopes
$\operatorname{Need}_H(x)=\max(0,\max_i(\operatorname{OnePos}_i(H)-xi))$
over $3/2\le x\le2$, preserving every active affine piece and binding
one-position. Additional trailing zeros do not change this operator.

For each $H\in\{W,\widetilde W\}$ preserve the exact integer threshold

```math
\ell_H(x)=\max\{\ell_0,\lceil xU-N_*+\operatorname{Need}_H(x)\rceil\}.
```

Conditional on an already canonical compatible prefix and complete row
of slope $x=n/u$, this is necessary and sufficient for the full canonical
ceiling alone. Both words are compared on the common domain $\ell\ge\ell_0$.
Baseline-only slacks are exactly
$\ell_W(x)\le\ell<\ell_{\widetilde W}(x)$.
Split at every envelope breakpoint and integer threshold crossing; save
open intervals and singleton endpoints separately, so ceiling discontinuities
are exact. Record which cells intersect $\log_2 3<x<2$ using exact power
comparison for rational endpoints. A rational slope cell is not evidence
of an attainable row, canonical prefix or actual critical carrier.

## Branch Dispositions

- **CE-G, expected adverse branch:** baseline-only slack cells exist.
  Preserve their exact intervals, integer slack ranges and binding prefixes.
  PA-E asks whether the corresponding compatible physical baselines occur;
  failure of the chosen bypass does not exclude a baseline.
- **CE-Z:** thresholds agree throughout a declared pair/slope domain.
  Preserve the full envelope and rounding certificate. PA-G retains the
  positive-integer, critical, prior and closing-entrance obligations; this
  is only canonical-ceiling transfer on the stated domain.
- **CE-P:** all apparent gaps lie outside the positive-D slope interval.
  Preserve the exact power comparisons; terminate as a non-firing ceiling
  obstruction for positive-D transfer, leaving PA-G's other hypotheses.
- **CE-U:** resource cap. Preserve completed pairs, current pair, streamed
  cells and next cursor; export the exact uncovered domain, without a
  complete-envelope or maximum claim there.
- **CE-I:** word, control or independent prefix check disagrees. Preserve
  the failing identity and stop; repair that identity before further use.

The worst-case payload is a complete family of extra-slack inequalities,
not a physical counterexample. No branch activates the proposed physical
feasibility probe or a larger tail census.

## Verification And Execution

Focused tests check ceilings against direct integer prefix walks, including
rounding endpoints, and word construction against the known control and
supplied late witness. During the run independently verify every saved
cell representative by the direct one-position inequalities and every
affine envelope piece at its endpoints and midpoint. Replay the old 95
control pieces exactly. No full test suite.

Deterministic, no seed. Resource caps: 180 seconds, 64 MiB output, 3 GiB
RSS. Stream and flush each pair and at least every 1.5 seconds within
cell processing; preserve current pair and counters before the next chunk.
Tool: `tools/probe_tra_c55_ceil.py`; wrapper: `tools/run_tra_c55_ceil.zsh`.
Launch: `screen -dmS tra-c55-ceil-01 /bin/zsh tools/run_tra_c55_ceil.zsh`.
Status: `tail -n 3 working_data/tractable-row-atlas/TRA-c55-ceil-01.log`.
Exclusive output prefix `working_data/tractable-row-atlas/TRA-c55-ceil-01`:
`-pairs.csv`, `-envelopes.csv`, `-slacks.csv`, `-events.jsonl`,
`-checkpoint.json`, `.log`. Save the command and source hashes in events;
update the shared operational manifest, append one factual work entry and
add one compact section to the consolidated finite compute return.
