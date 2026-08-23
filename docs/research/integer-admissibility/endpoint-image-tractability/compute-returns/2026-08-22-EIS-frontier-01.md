# EIS Hard-Survivor Frontier 01 — Compute Return

Date: 2026-08-22

Status: completed finite probe outcome; supporting evidence only

Preregistration:
[`2026-08-22-EIS-frontier-01.md`](../preregistrations/2026-08-22-EIS-frontier-01.md)

## Compute Statement

The probe read all $124{,}462$ pinned Phase-01 necklace records and constructed
exact nondominated coordinate classes under the six preregistered directions:
target cofactor and complete-orbit target gap minimized; maximum fiber ratio,
fiber collision-excess ratio, and maximum critical-reuse ratio maximized; and
critical-type-count ratio minimized. It used no scalar weighting or floating
point.

The second pass verified that every input record was coordinate-equivalent to
or dominated by a final class in each of its global, primality, and row
strata. All input-identity, typing, event-reconciliation, internal
nondominance, and final-coverage gates passed.

## Exact Frontier Counts

| Stratum | input necklaces | final coordinate classes | members of final classes |
|---|---:|---:|---:|
| all rows | $124{,}462$ | $244$ | $245$ |
| composite $D$ | $88{,}184$ | $196$ | $196$ |
| prime $D$ | $36{,}278$ | $93$ | $94$ |
| $(17,10)$ | $1{,}144$ | $35$ | $35$ |
| $(18,11)$ | $1{,}768$ | $47$ | $47$ |
| $(19,11)$ | $3{,}978$ | $41$ | $41$ |
| $(21,13)$ | $9{,}690$ | $28$ | $29$ |
| $(22,13)$ | $22{,}610$ | $51$ | $51$ |
| $(23,13)$ | $49{,}742$ | $67$ | $67$ |
| $(23,14)$ | $35{,}530$ | $67$ | $67$ |

The $244$ global classes were distributed by row as

```math
(32,45,26,28,22,35,56)
```

in the displayed row order. Exactly one global coordinate class had two
members; they were the $(21,13)$ necklaces

```text
001110110110101101101
001011011110010111011
```

All other global classes had one member.

## Global Coordinate Extrema

The minimum target cofactor remained $79$, attained by both Phase-01
cofactor-$79$ necklaces. Their global-frontier coordinates were:

| necklace | $G$ | $F_{\max}$ | $F_{\mathrm{exc}}$ | $T_{\max}$ | $T_{\mathrm{cnt}}$ |
|---|---:|---:|---:|---:|---:|
| `00001110101111010101111` | $2/79$ | $2/23$ | $9/23$ | $7/23$ | $1/2$ |
| `00011101100111011101101` | $4/79$ | $2/23$ | $9/23$ | $8/23$ | $1/2$ |

The other one-coordinate extrema on the global frontier were:

- minimum complete-orbit target gap $G=1/3{,}605{,}639$, attained by
  `00100101011011101110111` on $(23,14)$;
- maximum fiber ratio $F_{\max}=5/21$, attained by three $(21,13)$ classes;
- maximum collision-excess ratio $F_{\mathrm{exc}}=2$, attained by
  `010101010101111010111` on $(21,13)$;
- maximum critical-reuse ratio $T_{\max}=21/23$, attained by three classes;
  and
- minimum critical-type-count ratio $T_{\mathrm{cnt}}=2/11$, attained by
  `01010101101010110101011` on $(23,13)$.

These extrema are separate coordinates; the compute makes no total ordering
among them.

## Artifacts And Scope Boundary

- operational manifest:
  `working_data/endpoint-image-tractability/EIS-frontier-01-summary.md`;
- final frontier:
  `working_data/endpoint-image-tractability/EIS-frontier-01-frontier.jsonl`,
  SHA-256 `f7c4e058e3bdede41f01409b78710676b57e1ea84a8e35329616a067e061764c`;
- stratum table:
  `working_data/endpoint-image-tractability/EIS-frontier-01-strata.csv`,
  SHA-256 `1dd2fd837a718031ff1bfc7054be2a7a35dd1e76103e032b65e81a34ef168191`;
- provisional event stream:
  `working_data/endpoint-image-tractability/EIS-frontier-01-events.jsonl`,
  SHA-256 `67d62847dc5c9144176ef96f6fa78344c936e1c513777a53cc3a37d7cf5b8caa`;
- checkpoint and log use the same `EIS-frontier-01` prefix.

The classification is exact only for the pinned seven-row Phase-01 atlas and
the six preregistered coordinates. Frontier membership is not mathematical
admissibility, and dominance is not exclusion. No empirical or theoretical
result is promoted, and Phase 03 is not run.
