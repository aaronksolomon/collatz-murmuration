# EIS Critical-Type List — Compute Return

Date: 2026-08-21

Status: complete finite probe outcome; supporting evidence only

## Compute Statement

The exact census evaluated every rooted word on the seven-row panel

```math
(n,u)\in
\{(17,10),(18,11),(19,11),(21,13),(22,13),(23,13),(23,14)\}
```

and partitioned the target-zero fiber by the `EIS-R22` first-critical type
$\vartheta=(\sigma,k)$.  All threshold and row-hypothesis comparisons used
integer arithmetic.

## Exact Statistics

| $(n,u)$ | $D$ | rooted words | critical types | zero words | $\max_\vartheta H_D^{\mathrm{crit}}(\vartheta)$ |
|---:|---:|---:|---:|---:|---:|
| $(17,10)$ | 72,023 | 19,448 | 8 | 0 | 0 |
| $(18,11)$ | 84,997 | 31,824 | 8 | 0 | 0 |
| $(19,11)$ | 347,141 | 75,582 | 9 | 0 | 0 |
| $(21,13)$ | 502,829 | 203,490 | 9 | 0 | 0 |
| $(22,13)$ | 2,599,981 | 497,420 | 10 | 0 | 0 |
| $(23,13)$ | 6,794,285 | 1,144,066 | 11 | 0 | 0 |
| $(23,14)$ | 3,605,639 | 817,190 | 10 | 0 | 0 |

In total, $2{,}789{,}020$ rooted words and $65$ critical types were counted.
Every row attained the `EIS-R22b` upper count $z+1$ of feasible types.  Every
type had

```math
H_D^{\mathrm{crit}}(\vartheta)=0.
```

Hence the number of types with
$H_D^{\mathrm{crit}}(\vartheta)\ge3$ was zero, and the number with a
same-necklace triple was zero.  All coverage, critical-depth, type-count, and
critical-cylinder uniqueness gates passed.

## Artifacts And Scope Boundary

- zero records: `working_data/endpoint-image-tractability/EIS-crit-01-zero.csv`,
  SHA-256
  `6c14a41fd1dca4c45cf4f7cee551245dc8d4d1bc34a7c120b3774f18d29830fd`;
- type records: `working_data/endpoint-image-tractability/EIS-crit-01-types.csv`,
  SHA-256
  `a3e382abeb3d124ab336c292622401551765c14c616cc6565aa5e0746ab906f4`;
- row records: `working_data/endpoint-image-tractability/EIS-crit-01-rows.csv`,
  SHA-256
  `f31705601f627ae6fcdc6c9b022fee5b2ffb9888037739542132c36ed2460e99`;
- events: `working_data/endpoint-image-tractability/EIS-crit-01-events.jsonl`,
  SHA-256
  `ac6b2e6971bd27365cc079d1d2ad58edf6a374789865aebed3efe310fa48755e`;
- terminal checkpoint:
  `working_data/endpoint-image-tractability/EIS-crit-01-checkpoint.json`,
  SHA-256
  `d6ca054aec4323531545ec9817ac4c66781c511fd88ad5b0d24a2b99682bcc84`;
- log: `working_data/endpoint-image-tractability/EIS-crit-01.log`, SHA-256
  `de429032567bde8243e6194f843bc11a3805deb9fac5964c46b17ead56c17b3b`;
  and
- operational manifest:
  `working_data/endpoint-image-tractability/EIS-crit-01-summary.md`.

The zero CSV contains its schema header and no data rows.  The finite absence
of a target-zero word does not prove a uniform or asymptotic list-two bound
and is not promoted as a theoretical or empirical result.
