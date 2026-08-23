# EIS Two-Step-Gap Pilot — Compute Return

Date: 2026-08-20

Status: complete finite probe outcome; supporting evidence only

## Compute Statement

At

```math
p_*=rac{137{,}528{,}045{,}312}{217{,}976{,}794{,}617},
```

the pilot computed the best $W_0$-fixed quotient witness

```math
\Gamma(M)
=1-\sqrt{1-p_*(1-p_*)\lambda_*(M)}
```

for the pinned $12$-modulus panel

```math
M\in
\{5,7,17,31,65,127,257,511,1025,2047,4097,8191\},
```

together with four seeded random-conjugacy null replicates per modulus.

All $12$ actual records and all $48$ null records passed the permutation,
orbit-cover, quotient-symmetry, constant-kernel, mean-zero, and eigen-residual
gates. The maximum observed eigen-residual was below $4.1\times10^{-15}$.

## Exact Statistics

```math
\min_M\Gamma(M)
=\Gamma(511)
=0.15166212064111917,
```

```math
\max_M\Gamma(M)
=\Gamma(5)
=0.35358179100082077.
```

For $M\ge1024$,

```math
\min\Gamma(M)
=\Gamma(1025)
=0.15586202411111516.
```

The preregistered criterion

```math
M\ge1024,
\qquad
\Gamma(M)<10^{-3}
```

was met by zero moduli. The terminal-to-initial ratios were

```math
\frac{\Gamma(8191)}{\Gamma(7)}
=0.782134\ldots
```

for the minus stratum and

```math
\frac{\Gamma(4097)}{\Gamma(5)}
=0.697556\ldots
```

for the plus stratum; neither was at most $1/8$.

Relative to the four-replicate null median, the actual witness was smaller
at $3$ moduli, larger at $3$, and equal at $6$.

## Artifacts And Scope Boundary

- rows: `working_data/endpoint-image-tractability/EIS-gap-01-rows.csv`,
  SHA-256
  `8e20b0bab06439f74e0c95efe09d41d353049fb73f47f751dc4489e2d7012c25`;
- nulls: `working_data/endpoint-image-tractability/EIS-gap-01-nulls.csv`,
  SHA-256
  `52be38ee34e12389cc8b611f73bc910779c65a5b16dbd3f6047531e702999168`;
- events: `working_data/endpoint-image-tractability/EIS-gap-01-events.jsonl`,
  SHA-256
  `7242b9ab56b8c1b8e404b7bcfa9b6b10da54b30f9f7626e506dbfcc3b2357454`;
- terminal checkpoint:
  `working_data/endpoint-image-tractability/EIS-gap-01-checkpoint.json`,
  SHA-256
  `f769a4e11d01a5240fff120ee589ba0a9f4278e2b4be95e534943c311596d0a8`;
- log: `working_data/endpoint-image-tractability/EIS-gap-01.log`, SHA-256
  `94ff25b80c9916e858cdd214aa027ff40b5c142750a12058988b85c7f6942b42`;
  and
- operational manifest:
  `working_data/endpoint-image-tractability/EIS-gap-01-summary.md`.

$\Gamma(M)$ is an upper bound on the true two-step gap obtained from the
$W_0$-fixed subspace. Failure of the finite trigger supplies no lower bound
on the true gap, no asymptotic statement, no fixed-weight coefficient bound,
and no full-$D$ endpoint conclusion.
