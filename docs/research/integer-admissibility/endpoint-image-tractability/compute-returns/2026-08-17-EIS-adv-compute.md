# EIS Adversarial Interval Compute Return

Date: 2026-08-17

Status: completed sampled probe outcome; supporting evidence only

## Domain And Method

The fixed panel contained $46$ distinct coprime positive rows selected from
$16$ size bands

```math
n\in\{31,47,63,95,127,191,255,383,511,767,1023,1535,2047,
4095,9999,19999\}
```

by the preregistered diagonal, middle, and near-critical rules. The run drew
$18{,}518$ exact uniform ordered legal-profile pairs and evaluated
$3{,}880{,}000$ legal single-phase adversarial proposals. Exactly
$1{,}758{,}923$ proposals were accepted. Seed: `20260817`.

Every retained pair was decomposed into the connected components of its
meet--join skew interval, and the signed component weights were checked
against its exact endpoint difference modulo $D$. The run completed
$22{,}330$ retained interval analyses:

```math
18{,}518\text{ support-}2\text{ checks},\qquad
3{,}736\text{ support-}3\text{ checks},\qquad
76\text{ support-}4\text{ checks}.
```

## Exact Counters

```math
\boxed{
\begin{aligned}
\text{full-}D\text{ endpoint collisions}&=0,\\
\text{retained signed circuits in the checked support}&=0,\\
\max\operatorname{bitlength}\gcd(D,E_D(I)-E_D(J))&=20.
\end{aligned}}
```

The largest retained proper gcds were:

| mode | $(n,u,z)$ | gcd | bits | bits/$\operatorname{bitlength}D$ |
|---|---:|---:|---:|---:|
| adversarial | $(255,152,103)$ | $688097$ | $20$ | $0.078431$ |
| adversarial | $(95,59,36)$ | $627119$ | $20$ | $0.210526$ |
| adversarial | $(31,16,15)$ | $178327$ | $18$ | $0.580645$ |
| adversarial | $(511,321,190)$ | $132505$ | $18$ | $0.035225$ |
| uniform | $(1535,922,613)$ | $68593$ | $17$ | $0.011075$ |

The maximum retained gcd bit length by size band was:

| $n$ | 31 | 47 | 63 | 95 | 127 | 191 | 255 | 383 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| bits | 18 | 16 | 11 | 20 | 13 | 8 | 20 | 5 |

| $n$ | 511 | 767 | 1023 | 1535 | 2047 | 4095 | 9999 | 19999 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| bits | 18 | 16 | 15 | 17 | 14 | 14 | 13 | 11 |

The largest component count in a retained interval was $261$. Exactly $44$
of $22{,}330$ retained intervals had more than the fixed $128$ checked
components. Their circuit checks were restricted to the preregistered
smallest-component cap; no statement is made about relations using omitted
components or support above the recorded check depth.

The completed wall time recorded by the checkpoint was
$1137.4573935000226$ seconds. The first launch, `EIS-adv-01`, stopped before
sampling because Python's default integer-string limit rejected the largest
determinant metadata. The corrected `EIS-adv-02` run explicitly enabled exact
high-row integer serialization and completed without an identity failure.

## Artifacts

- preregistration:
  `docs/research/integer-admissibility/endpoint-image-tractability/preregistrations/2026-08-17-EIS-adv-prereg.md`
- operational manifest:
  `working_data/endpoint-image-tractability/EIS-adv-02-summary.md`
- retained analyses:
  `working_data/endpoint-image-tractability/EIS-adv-02-samples.csv`, SHA-256
  `7377c8cffffe7899604e6321ed7a5d71bfded6cce2e87a7e98d44da198e2424a`
- row summaries:
  `working_data/endpoint-image-tractability/EIS-adv-02-rows.jsonl`, SHA-256
  `c2990ca4e92be9ad2dba6b799c5a0df6f99aeb1fb980839123a1773918c7ea25`
- best records:
  `working_data/endpoint-image-tractability/EIS-adv-02-best.jsonl`, SHA-256
  `910425468f49e244e3d29cecfa8ba444e312c57be998936e4027fbd3015d2281`
- distinct witness stream: empty, SHA-256
  `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- checkpoint:
  `working_data/endpoint-image-tractability/EIS-adv-02-checkpoint.json`,
  SHA-256
  `5cafa3870c865d463e5a1afc90bc3e95122e5cc3b9c9da23bc175753bfb74241`
- detached log:
  `working_data/endpoint-image-tractability/EIS-adv-02.log`, SHA-256
  `14757b9b24e5769fcf2e77755c0af328822e4402658802d92d7eac68c4fd013c`

The outcome is finite and sampled. Adversarial records are discovery records,
not frequency estimates. No zero-avoidance, asymptotic collision, or
full-modulus theorem is asserted.
