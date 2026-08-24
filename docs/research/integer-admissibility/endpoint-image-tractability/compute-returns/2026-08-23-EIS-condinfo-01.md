# EIS Conditional Information 01 — Compute Return

Date: 2026-08-23

Status: completed finite probe outcome; supporting evidence only

Preregistration:
[`2026-08-23-EIS-condinfo-01.md`](../preregistrations/2026-08-23-EIS-condinfo-01.md)

## Compute Statement

The probe exactly reconciled $3622$ pinned nonzero collision pairs and emitted
$7244$ oriented endpoints. All predecessor hashes, $245$ selected atlas
records and their $244$ global-frontier coordinate classes, $5034$ roots,
pair orientations, and `EIS-R27` centered-carry identities passed. It analyzed
the determinant and four nearby moduli on each of seven rows: $35$ panels,
$16$ feature subsets, all $24$ block orders, and $362530$ complete
conditioning cells.

Every statistic was conditioned on the common context
$\mathcal B=(s,\text{reuse class})$, where $s\in\{+,-\}$ is the endpoint
role. For $a\in\{\mathrm{obs},\mathrm{sh}\}$ and a dependency block $B$, put
$B^{\rm obs}:=B$, let $B^{\rm sh}$ be its preregistered within-context cyclic
shift, and put

```math
\begin{aligned}
\Delta_{\rm Col}^{a}(B)
&:=\operatorname{Col}(R_M\mid\mathcal B)
-\operatorname{Col}(R_M\mid\mathcal B\vee B^a),\\
\Delta_H^{a}(B)
&:=H(R_M\mid\mathcal B)-H(R_M\mid\mathcal B\vee B^a).
\end{aligned}
```

Define the observed-minus-shifted gains

```math
\Gamma_{\rm Col}(B)
:=\Delta_{\rm Col}^{\rm obs}(B)-\Delta_{\rm Col}^{\rm sh}(B),
\qquad
\Gamma_H(B)
:=\Delta_H^{\rm obs}(B)-\Delta_H^{\rm sh}(B),
```

where the shifted control preserves block marginals within each common-
context stratum.

## Shifted-Block Controls

The exact collision ranges and sign counts, together with reconstructible
base-$2$ entropy ranges, were:

| modulus class | block | $\Gamma_{\rm Col}$ range | signs $(-,0,+)$ | $\Gamma_H$ range (bits) | signs $(-,0,+)$ |
|---|---|---:|---:|---:|---:|
| $M=D$ ($7$ panels) | critical | $[-268,-24]$ | $(7,0,0)$ | $[0.041666667,0.158461093]$ | $(0,0,7)$ |
| $M=D$ | cyclic | $[-4,16]$ | $(1,2,4)$ | $[-0.007407407,0.003355705]$ | $(4,2,1)$ |
| $M=D$ | jet-carry | $[8,68]$ | $(0,0,7)$ | $[-0.041916168,-0.013422819]$ | $(7,0,0)$ |
| $M=D$ | core | $[0,8]$ | $(0,5,2)$ | $[-0.005772006,0]$ | $(2,5,0)$ |
| $M\ne D$ ($28$ panels) | critical | $[-156,-12]$ | $(28,0,0)$ | $[0.020833333,0.108062365]$ | $(0,0,28)$ |
| $M\ne D$ | cyclic | $[-2,4]$ | $(4,8,16)$ | $[-0.003703704,0.001677852]$ | $(16,8,4)$ |
| $M\ne D$ | jet-carry | $[2,16]$ | $(0,0,28)$ | $[-0.017964072,-0.003703704]$ | $(28,0,0)$ |
| $M\ne D$ | core | $[0,2]$ | $(0,20,8)$ | $[-0.001443001,0]$ | $(8,20,0)$ |

The $D$-primality split comprised three prime-$D$ rows and four composite-$D$
rows, hence $3+12$ prime-row determinant/nearby panels and $4+16$
composite-row panels. Critical retained sign pattern $(-,+)$ for
$(\Gamma_{\rm Col},\Gamma_H)$ on every panel in each split, while jet-carry
retained $(+,-)$. For the two nonuniform blocks, exact sign-count triples
$(-,0,+)$ were:

| $D$ type | modulus class | cyclic $\Gamma_{\rm Col}/\Gamma_H$ | core $\Gamma_{\rm Col}/\Gamma_H$ |
|---|---|---:|---:|
| prime | $M=D$ | $(0,1,2)/(2,1,0)$ | $(0,2,1)/(1,2,0)$ |
| prime | $M\ne D$ | $(0,4,8)/(8,4,0)$ | $(0,8,4)/(4,8,0)$ |
| composite | $M=D$ | $(1,1,2)/(2,1,1)$ | $(0,3,1)/(1,3,0)$ |
| composite | $M\ne D$ | $(4,4,8)/(8,4,4)$ | $(0,12,4)/(4,12,0)$ |

Thus the critical and jet-carry blocks had opposite shifted-control rankings
under collision and Shannon entropy on every panel. Core statistics equaled
their shifted controls in $25/35$ panels; on the other ten,
$\Gamma_{\rm Col}>0$ but $\Gamma_H<0$. Cyclic signs were mixed.

## Order And Terminal Partitions

Let $\Delta_{\rm Col}^{\pi}(B)$ be the incremental collision reduction when
$B$ is inserted in order $\pi$. For every one of the $35\times4$ panel/block
combinations,

```math
\min_{\pi\in S_4}\Delta_{\rm Col}^{\pi}(B)=0,
\qquad
\max_{\pi\in S_4}\Delta_{\rm Col}^{\pi}(B)>0.
```

Put $\mathcal F_{\rm all}:=\mathcal B\vee\bigvee_B B$. This full four-block
partition attained conditional collision $N$ and maximum
conditional residue multiplicity $1$ on all $35$ panels. Its entropy did not
vanish. It was modulus-independent within a row and had the following recorded
values, exactly reconstructible from the retained cell histograms:

| $(n,u)$ | $N$ | full cells | maximum cell | $H(R_M\mid\mathcal F_{\rm all})$ (bits) |
|---:|---:|---:|---:|---:|
| $(17,10)$ | $540$ | $460$ | $5$ | $0.382102288337$ |
| $(18,11)$ | $1192$ | $962$ | $6$ | $0.461573406113$ |
| $(19,11)$ | $576$ | $466$ | $3$ | $0.418640364689$ |
| $(21,13)$ | $1386$ | $1282$ | $3$ | $0.157697276357$ |
| $(22,13)$ | $668$ | $664$ | $2$ | $0.0119760479042$ |
| $(23,13)$ | $718$ | $666$ | $3$ | $0.146949547360$ |
| $(23,14)$ | $2164$ | $1898$ | $8$ | $0.339309319729$ |

No endpoint had residue zero at any of the $35$ moduli. All $1680$ fixed
affine residue-label bijection checks passed.

## Artifacts And Scope Boundary

- operational manifest:
  `working_data/endpoint-image-tractability/EIS-condinfo-01-summary.md`;
- oriented endpoints:
  `working_data/endpoint-image-tractability/EIS-condinfo-01-endpoints.jsonl`,
  SHA-256 `82cc1351ec7438442e238644f08681b92ebd6ec17a3f88c762912ad2ef838`;
- complete cells:
  `working_data/endpoint-image-tractability/EIS-condinfo-01-cells.jsonl`,
  SHA-256 `02704f63ed572cd66ff0303b1af784c3e73743195f63e98b09eb365f198a0b7c`;
- subset table:
  `working_data/endpoint-image-tractability/EIS-condinfo-01-subsets.csv`,
  SHA-256 `8f79494f7b2cd133a5c15246812604c23bceec1b9fbf656160014a83d7dc6c35`;
- all orders and block summaries:
  `EIS-condinfo-01-orders.csv`, SHA-256
  `a59faf627230c37b291232a7af81b16f1ca77c80a30f48b2f5ea6c8194f4c279`,
  and `EIS-condinfo-01-blocks.csv`, SHA-256
  `02e39e5d68c7d2c1bae0b4bb98aa0c72a2633807311de13ca153003e777ea838`;
- shifted controls:
  `working_data/endpoint-image-tractability/EIS-condinfo-01-controls.csv`,
  SHA-256 `5b405243e52a4e202a83d887b67b2006ecc67f563affa42cebee9c9abb81a39c`.

This is exact finite postprocessing of selected nonzero collision fibers. It
contains no zero target, asymptotic entropy bound, cycle exclusion, or
promoted empirical or theoretical result.
