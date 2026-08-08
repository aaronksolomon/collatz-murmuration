# Probe Adversarial Reading — Proof Audit

Date: 2026-08-05

Status: claim-by-claim audit complete

Source:
[`probe-adversarial-reading-theory-return-2026-08-05.txt`](./snapshots/probe-adversarial-reading-theory-return-2026-08-05.txt),
SHA-256
`0894e6de598bccb8b53bcf4080ac127d1917ee1390ca4ab9727593183a5ef60a`.

## Disposition

| Received claim | Audit status | Repository disposition |
|---|---|---|
| Legal inverse-top criterion and snap–lift lattice equivalence | Proved | `APS-R11` |
| Equality with the nearest top-debt residual | Proved after an explicit odd-cokernel and nearest-cell argument | `APS-R11` |
| Nonnegative parity-pinned, height-free collision state | Proved | `APS-R11` |
| Uniform state bound and polynomial specialization | Proved using positive Green monotonicity and `CC-R11` | `APS-R11` |
| Minimal-height parent emits a nonzero collision residual | Proved with the fixed-row minimality and height-zero boundary explicit | `APS-R11` |
| Residual-free valuation-defect transport | Proved for positive nearest-shadow coordinates | `APS-R12` |
| Residual-wall parity, coherent-transition, and low-valuation gates | Proved | `APS-R12` |
| Collision-source positive/zero-state dichotomy and wall alphabet | Proved with an exact ceiling replacing asymptotic notation | `APS-R13` |
| Rank-one collision forces positive state and dense $J\cup\operatorname{supp}\mathbf q^{\mathrm{snap}}$ | Proved | `APS-R13` |
| APS-R10 is neither legally inverse-top-liftable nor in the required residual class | Proved | `APS-R10a` |
| Predecessor-support tomography (received (41)–(43)) | Not proved as stated | Not promoted |
| Proper-window reconstruction radius $O(\log n)$ | Not proved by the return | Not promoted |
| Residual-collision exclusion closes the positive problem | Conditional on the established height-zero/nontrivial boundary | Recorded as `APS-C4`, not a theorem |
| Valuation-coherence rigidity | Conjectural | Work ledger only |
| Rank-one/fixed-rank/dense proof order | Strategy proposal | Work ledger only |

The finite absence of repeated quotient states or proper signature periods in
the `186` rank-six support-realizable records falsifies those predicates only
on the stated panel. It does not prove that every high-rank extraction theorem
fails; the return's broader language is retained only as strategic assessment.

## Verified Repairs

### Root endpoint

The received inverse-lift statement allowed an arbitrary subset of maximum
phases. A rooted bridge must retain $K_0^+=K_u^+=0$, so the promoted statement
requires $0\notin J$. This is automatic for an actual positive-height parent
top set but is necessary when the peeled child has height zero.

### Collision-state notation

The received integer vector $s$ conflicts with the APS correction-rank symbol
$s$. The promoted vector is therefore
$\mathbf s^{\mathrm{col}}$, with source
$\mathbf c^{\mathrm{col}}:=\mathbf e^J+2\mathbf q^{\mathrm{snap}}$.
The residual rank is
$r_{\mathrm{snap}}:=|\operatorname{supp}\mathbf q^{\mathrm{snap}}|$.

### Top-debt equivalence

For

```math
b_t^J=e_t^J-2^{a_t}e_{t+1}^J,
```

one has

```math
\mathsf A\mathbf e^J=-\mathbf e^J-2\mathbf b^J.
```

Hence
$\mathbf e^J+2\mathbf q^{\mathrm{snap}}\in\mathsf A\mathbb Z^u$
is equivalent to
$2(\mathbf q^{\mathrm{snap}}-\mathbf b^J)\in\mathsf A\mathbb Z^u$.
The cokernel has odd order $D$, so multiplication by $2$ is invertible. If
$\mathbf q^{\mathrm{top}}(J)=\mathbf b^J-\mathsf A\operatorname{nint}
(\mathsf A^{-1}\mathbf b^J)$, the two residuals have preimages in the open
nearest-integer cube $(-1/2,1/2)^u$. Two such preimages differing by an
integer vector are equal. This proves the received equality criterion rather
than merely equality of lattice classes.

### Polynomial envelope scope

Positive Green monotonicity gives

```math
0<\mathsf A^{-1}\mathbf e^J
\le\mathsf A^{-1}\mathbf1
\le
\frac{2}{3(2^{\varepsilon_{n,u}/u}-1)}\mathbf1.
```

`CC-R11` applies on every positive row and yields

```math
2^{\varepsilon_{n,u}/u}-1
>10^{-3}n^{-14.3},
```

which justifies the received coarse polynomial envelope.

## Rejected Overstatement

The received support tomography treats the preceding nonzero term of the
character as uniquely least $3$-adically after including
$\nu_3(c_{\operatorname{pred}(r)})$. The collision alphabet
$-6\le c_t\le7$ contains coefficients divisible by $3$. An earlier adjacent
unit coefficient can therefore tie a predecessor coefficient with
$\nu_3(c)=1$; cancellation is not excluded. Strictly decreasing character
weights alone do not prove (41). Consequently the claimed support-distance
bound and the asserted $O(\log n)$ proper-window reconstruction do not enter
the results layer.

## Scope Boundary

`APS-R11`–`APS-R13` reduce a minimal inverse-top collision to a bounded-source,
polynomial-state circuit and classify its source-free and zero-state pieces.
They do not exclude a collision. The proposed residual-collision exclusion,
valuation-coherence rigidity, fixed-rank classification, and dense holonomy
remain open. The return's proposed proof order is preserved in the active work
ledger without changing canonical IA directions.
