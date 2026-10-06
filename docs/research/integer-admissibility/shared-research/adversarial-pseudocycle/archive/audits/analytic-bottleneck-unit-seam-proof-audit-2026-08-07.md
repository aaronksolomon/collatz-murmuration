# Analytic Bottleneck And Unit-Seam Proof Audit

Date: 2026-08-07

Status: claim-by-claim audit; verified analytic claims promoted as
`APS-R20`--`APS-R21`

## Source

[`analytic-bottleneck-unit-seam-theory-return-2026-08-07.txt`](./snapshots/analytic-bottleneck-unit-seam-theory-return-2026-08-07.txt),
SHA-256
`304c0f4fdc9610dccb0bed1d963525128aa43500f67c28f8c7e8ecc78bb73569`.

## Claim Disposition

| Received claim | Verdict | Repository action |
|---|---|---|
| Pseudo-parent identity and cokernel reduction | Proved | `APS-R20.1`--`APS-R20.4` |
| Exact zero-corridor endpoint factorization and seam charge | Proved | `APS-R20.5`--`APS-R20.6` |
| The $(17,10)$ extremizer has primitive unit charge | Exact finite certificate verified | Compute-support block under `APS-R20` |
| Fixed-support abstract unit-seam family | Proved under the strict received parameter band | `APS-R21` |
| Arbitrarily large transfer rows in the band | Proved by irrational-rotation density; no coprimality conclusion | `APS-R21.5` |
| First coprime member $(u,z,n)=(29,17,46)$ | Exact finite check | Work ledger only |
| Unbounded legal near-collision family | Open; not implied by the abstract family | Not promoted |
| Saturation of every linear/local framework | Strategic interpretation; valid only relative to explicitly listed transfer data | Work ledger only |
| Generic binary-mask nonvanishing | Conjectural | Work ledger only |
| Bi-decoder exclusion | Conjectural nonlinear reformulation of the remaining collision gate | Work ledger only |
| Residual-tower first-hit exclusion | Conjectural | Work ledger only |
| Prescribed seam, seam-hierarchy, and tower computations | Probe designs | Work ledger only |

## Verification Details

### 1. Canonical obstruction representative

With the canonical definitions from `APS-R1` and `APS-R18`,

```math
\mathsf A(2\mathbf m^{\mathrm{snap}}-\mathbf s^{\mathrm{par}})
=2(\mathbf v+\mathbf q^{\mathrm{snap}})
-(\mathbf e+2\mathbf q^{\mathrm{par}})
=\mathbf v^++2\Delta\mathbf q.
```

Thus $2[\Delta\mathbf q]=-[\mathbf v^+]$. The cokernel has odd order $D$,
so multiplication by two is invertible. If $[\Delta\mathbf q]=0$, then
$\mathsf A^{-1}\Delta\mathbf q$ is integral. The two centered quantizers put
it in $(-1,1)^u$, forcing it to vanish. This proves the equivalence promoted
as `APS-R20.4`.

### 2. Zero-corridor seam factorization

For $C_t=\operatorname{Char}_{a,t}(\Delta\mathbf q)$,

```math
2^{a_t+1}C_{t+1}-3C_t=D\Delta q_t.
```

On a zero interval $I=[p,q)$ of length $\ell$, interval contraction gives
$2^{N_I}C_q=3^\ell C_p$. Coprimality gives unique $h_I\in\mathbb Z$ with
$C_p=2^{N_I}h_I$ and $C_q=3^\ell h_I$. Applying the canonical IA-R1
contraction to $S=I^c$ gives $\Theta_S(\Delta\mathbf q)=h_I$.

For the exact $(17,10)$ extremizer, the durable mismatch row gives
$I=[16,11)$, $(\ell,N_I)=(12,19)$,
$C_{16}=524288=2^{19}$, and $C_{11}=531441=3^{12}$, hence $h_I=1$.

### 3. Abstract unit-seam interval audit

The received error band is exactly equivalent to

```math
\frac{64}{63}<R<\frac{28}{27},
\qquad
R:=\frac{3^{u-5}}{2^{n-8}}.
```

For the seam word $(1,-2,1,0,1)$ on the mechanical block `10101`, exact
recurrence reproduces all six displayed character numerators. Dividing by
$X=2^{n-8}$ reduces their strict centeredness to the six elementary
inequalities listed in the proof of `APS-R21`. Each follows from the strict
$R$ interval.

On the complementary zero-source factor, mechanical balancedness gives a
prefix multiplier below two. Since $R<28/27$ implies
$D=X(256-243R)>4X$, every complementary numerator is also strictly below
$D/2$. This completes the centeredness proof without numerical approximation.

### 4. Scope boundary

The abstract word $\boldsymbol\delta^\star$ is not proved to equal
$\mathbf q^{\mathrm{snap}}(K)-\mathbf q^{\mathrm{par}}(\mathbf e)$ for any
legal coupled pair. The promoted family therefore refutes only transfer-level
exclusions built from its stated properties. It does not refute a nonlinear
legal-decoder separation theorem and does not close positive integer
admissibility.
