# EIS Hard-Survivor Frontier 01

Date: 2026-08-22

Status: completed normally; every correctness gate passed

Governing compute direction:
[`IA12-CDIR-01`](../../compute-directions/IA12-CDIR-01.md), Phase 02

Phase-01 source:
[`EIS-atlas-01 compute return`](../compute-returns/2026-08-21-EIS-atlas-01.md)

## Structural Question

Among the exact Phase-01 necklaces, which coordinate classes are not
dominated simultaneously in target proximity, full-$D$ collision pressure,
and cyclic critical concentration?

The output is an exact nondominated witness set. No scalar weighting,
averaging, clustering, or theory-route selection is permitted.

## Pinned Input

Read only
`working_data/endpoint-image-tractability/EIS-atlas-01-necklaces.jsonl`:

```text
SHA-256 3cee0a809e77e61872ffa1ee802b42175db4e9488ad1a024e6b558632bd618a6
records 124462
```

The seven rows and all serialized fields retain the Phase-01 definitions.
This round generates no new Collatz numerators and performs no larger-row or
relaxed-modulus search.

## Exact Hardness Coordinates

For a serialized necklace $\mathfrak N=[w]$, let $r_j$ be its complete rooted
residue orbit, let $m_j$ be the full-$D$ multiplicity of $r_j$, and let
$c_\vartheta$ be the number of its roots of critical type $\vartheta$. Define

```math
\begin{aligned}
C(\mathfrak N)&:=\frac{D}{\gcd(D,\rho(w))},\\
G(\mathfrak N)&:=
\frac1D\min_j\min\{r_j,D-r_j\},\\
F_{\max}(\mathfrak N)&:=\frac1n\max_jm_j,\\
F_{\mathrm{exc}}(\mathfrak N)&:=
\frac1n\sum_j(m_j-1),\\
T_{\max}(\mathfrak N)&:=\frac1n\max_\vartheta c_\vartheta,\\
T_{\mathrm{cnt}}(\mathfrak N)&:=
\frac{|\{\vartheta:c_\vartheta>0\}|}{z+1}.
\end{aligned}
```

These are stored and compared as integers or exact rational pairs. Hardness
means smaller $C$, smaller $G$, larger $F_{\max}$, larger
$F_{\mathrm{exc}}$, larger $T_{\max}$, and smaller $T_{\mathrm{cnt}}$.

The gap $G$ uses the complete rotation orbit and is therefore independent of
the chosen root. $C$ records exact divisor contact, while $G$ remains
informative when $D$ is prime and $C=D$ for every nonzero necklace. The two
fiber coordinates distinguish one high-multiplicity hit from collision
pressure spread across several roots. The two critical coordinates
distinguish one large reused type from total type concentration.

## Dominance And Equivalence

A coordinate record $A$ dominates $B$ exactly when $A$ is no worse in all six
displayed directions and is strictly better in at least one. Rational
comparisons use cross multiplication; floating point is forbidden.

Two records are coordinate-equivalent when all six exact values agree.
Retain the lexicographically first canonical necklace as the class
representative, record the exact class multiplicity, and leave every member
reconstructible in the pinned Phase-01 stream.

Construct independent frontiers for:

1. the complete seven-row panel;
2. all rows with prime $D$;
3. all rows with composite $D$; and
4. each of the seven individual $(n,u)$ rows.

Primality is decided exactly by deterministic trial division through
$\lfloor\sqrt D\rfloor$.

## Correctness Gates

Require:

1. the input SHA-256 and record count match the pinned values;
2. every Phase-01 record has positive denominators and the stored target
   cofactor agrees with $D/\gcd(D,\rho)$;
3. every record enters exactly the global, primality, and row strata expected
   from its exact parameters;
4. no two final classes in one stratum dominate one another;
5. a second input pass verifies that every record is equal to or dominated by
   at least one final class in each of its three strata; and
6. final class multiplicities and provisional add/equivalent/remove events
   reconcile with processed-record counters.

Any failed gate terminates the probe while preserving its streamed event and
checkpoint state.

## Streaming And Outputs

Output prefix:
`working_data/endpoint-image-tractability/EIS-frontier-01`.

The probe refuses overwrites and streams:

- `EIS-frontier-01-events.jsonl`, recording every provisional addition,
  coordinate equivalence, dominance rejection, and removal;
- `EIS-frontier-01-checkpoint.json`, with pass, record counters, and current
  skyline sizes;
- `EIS-frontier-01-frontier.jsonl`, the final exact classes and
  representatives after the first pass;
- `EIS-frontier-01-strata.csv`, final stratum counts and verification totals;
- `EIS-frontier-01-summary.md`, the operational manifest; and
- `EIS-frontier-01.log`, containing stdout and stderr.

Progress and checkpoints occur at most every $1{,}000$ input records or two
seconds. The second-pass coverage verification also streams progress.

- session: `eis_frontier_01`;
- wrapper: `tools/run_eis_pareto_frontier.zsh`;
- launch:
  `screen -dmS eis_frontier_01 /bin/zsh tools/run_eis_pareto_frontier.zsh`.

## Outcome Boundary

The resulting frontier is exact only for the pinned seven-row atlas and the
six displayed coordinates. A surviving class is a finite diagnostic
pseudocounterexample, not evidence for a cycle. A dominated class is removed
only relative to these coordinates, not excluded mathematically. This round
does not promote an empirical or theoretical result and does not authorize
Phase 03.

## Completion Record

The detached session completed normally on 2026-08-22. The factual return is
[`2026-08-22-EIS-frontier-01.md`](../compute-returns/2026-08-22-EIS-frontier-01.md),
and the operational manifest is
`working_data/endpoint-image-tractability/EIS-frontier-01-summary.md`.
