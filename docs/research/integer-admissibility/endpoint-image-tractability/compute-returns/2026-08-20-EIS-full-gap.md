# EIS Full-Space Two-Step-Gap — Compute Return

Date: 2026-08-20

Status: complete finite probe outcome; supporting evidence only

## Compute Statement

At

```math
p_*=rac{137{,}528{,}045{,}312}{217{,}976{,}794{,}617},
```

the matrix-free probe optimized the explicit witness

```math
\widehat\Gamma(M)
:=1-\|A_1A_0v_M\|_2,
\qquad
v_M\in\mathbf1^\perp,
\qquad
\|v_M\|_2=1,
```

over the pinned panel

```math
M\in\{5,7,17,31,65,127,257,511,1025,2047,4097,8191,
16385,32767,65537,131071\}.
```

It also completed two seeded random-conjugacy null solves per modulus. All
$16$ actual and $32$ null records passed their residual gates. Dense SVDs at
$M\le31$ agreed with the matrix-free values to at most
$2.3\times10^{-16}$.

## Exact Statistics

The actual witness decreased at every successive modulus in the ordered
panel, from

```math
\widehat\Gamma(5)=0.25221869702986555
```

to

```math
\widehat\Gamma(131071)=0.017439367166016795.
```

For the two pinned strata,

```math
\frac{\widehat\Gamma(131071)}{\widehat\Gamma(7)}
=0.0875734\ldots,
```

and

```math
\frac{\widehat\Gamma(65537)}{\widehat\Gamma(5)}
=0.0758581\ldots.
```

Both descriptive terminal-to-initial one-eighth flags were met. For
$M\ge1024$, zero records fell below $10^{-2}$, $10^{-3}$, $10^{-4}$, or
$10^{-6}$, so the pinned $10^{-3}$ falsification trigger was not met.

At the terminal minus modulus, the two null bounds were

```math
0.074582278981059846,
\qquad
0.074592549477910941,
```

while the actual bound was $0.017439367166016795$. At the terminal plus
modulus, the null bounds were
$0.074568182008122985$ and $0.074644331864445301$, while the actual bound was
$0.019132819141545077$.

The largest actual symmetric residual was below $3.6\times10^{-12}$; the
largest null residual was below $8.3\times10^{-12}$.

## Artifacts And Scope Boundary

- actual rows: `working_data/endpoint-image-tractability/EIS-gap-02-rows.csv`,
  SHA-256
  `3c8c692d8c4655a78db1b6d36c5757e585d4eeaf58ba1e229f3e73cf457f3060`;
- null rows: `working_data/endpoint-image-tractability/EIS-gap-02-nulls.csv`,
  SHA-256
  `314898a016a05f30e9c2ea92b84e80f336962237347630c2b5ab807ff06d01e2`;
- events: `working_data/endpoint-image-tractability/EIS-gap-02-events.jsonl`,
  SHA-256
  `df70b84bd07a7330d50eb3028f23db279432a6585f5846e1d1d5b4f1c7dd169b`;
- terminal checkpoint:
  `working_data/endpoint-image-tractability/EIS-gap-02-checkpoint.json`,
  SHA-256
  `dde4a78d52a77eb65260892122d57fa7882d2656453b53645f8ae75f8c62c2d7`;
- log: `working_data/endpoint-image-tractability/EIS-gap-02.log`, SHA-256
  `2ebe1050cf22ee6cf45e754a750d8dd9d5103ba4dc0dd3bc300f851e113aaae3`;
  and
- manifest: `working_data/endpoint-image-tractability/EIS-gap-02-summary.md`.

Each $\widehat\Gamma(M)$ is an explicit upper bound on the true two-step gap.
The finite panel does not prove convergence to zero, an asymptotic rate,
fixed-weight coefficient behavior, or a full-$D$ endpoint conclusion.
