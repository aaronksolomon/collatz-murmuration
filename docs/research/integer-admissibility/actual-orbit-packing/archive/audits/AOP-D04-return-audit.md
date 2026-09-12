# AOP Direction-04 Theory-Return Audit

Date: 2026-08-13

Status: claim-level audit and promotion record for the post-compute AOP return

The received return is preserved byte-for-byte in
[`snapshots/AOP-D04-return-20260813.txt`](./snapshots/AOP-D04-return-20260813.txt),
SHA-256
`ac546a5cde06ddd1a3f035cd3a4883be462ff96019f726d2a720d42e6efd8db9`.
This audit governs the normalized repository statements; the snapshot is
provenance only.

The scope correction is preserved in
[`snapshots/AOP-D04-criterion-repair-20260813.txt`](./snapshots/AOP-D04-criterion-repair-20260813.txt),
SHA-256
`b9a76e3913a0fc9887e38453ab28bc5fb6a4459b4459848a9cf4b944d0b7d5b9`.

## 1. Disposition

| Received claim | Audit status | Repository disposition |
|---|---|---|
| Exact positive first-hit solution lattice | proved | `AOP-R28.1`--`AOP-R28.5` |
| Exact first-hit budget and delay-support inequality | proved | `AOP-R28.6`--`AOP-R28.8` |
| The reported $K=5$ ratio champion has no positive starting state | exact finite verification | work ledger; no empirical-result promotion |
| Basin-amplified approximation bound and $K\ge72{,}057{,}431{,}991$ | proved conditional on the verified basin; directed arithmetic reproduced | `AOP-R29` |
| Optimizer pair matching is two independent nested-progression quotas | proved | `AOP-R30` |
| Actual block recurrence forces the explicit transition-count floor | proved | `AOP-R31.1`--`AOP-R31.6` |
| Every fixed transition count is eventually excluded and $\tau_{\mathrm{tr}}=\Omega(\log u)$ | proved using the registered Laurent import | `AOP-R31.7` |
| The two finite optimizer rows are completely excluded | verified synthesis of exact matching thresholds and recurrence bounds | supporting evidence in the work ledger; below theorem-certificate promotion threshold |
| Pair matching has universal first-order optimizer threshold | proved only for the independent matching relaxation at declared critical scale | `AOP-R32.1`--`AOP-R32.4` |
| Full coefficient-first-return scale lies below the pair threshold | proved along closest rows with $\varepsilon_{n,u}\to0$ | `AOP-R32.5`--`AOP-R32.6` |
| The $(17,8,3,1)$ profile is a second-order phase optimizer | interpretation consistent with the exact finite margin | ledger and Direction 04 only |
| The sufficient optimizer-restoration criterion from the raw profile gap | proved on $b_1^{\mathrm{tail}}=z$ with $u-z\ge2$ after scope correction | `AOP-R33`; no claim for $b_1^{\mathrm{tail}}<z$ |
| Replay, radius-two winner audit, and further targeted computations | proposed | not executed by this reconciliation |

No empirical result is promoted. The finite row closures and champion replay
calibration do not meet the durable empirical or exceptional theorem-level
certificate threshold.

## 2. Symbol Reconciliation

The live AOP layer retains the established typed notation:

- received $L^+(w)$ is exactly $\operatorname{Lift}_K(w)$;
- received $X_{\max}(w)$ becomes
  $x_{\max}^{\mathrm{FH}}(w)$;
- received $s_N$ is the established $\varepsilon_{N,K}$;
- received $\Delta_K(w)$ becomes
  $\Delta_K^{\mathrm{mech}}(w)$;
- a declared lower threshold is $x_\star$, while an actual cycle minimum is
  $x_{\min}$;
- received $t$ becomes the established transition-block count
  $\tau_{\mathrm{tr}}$;
- the block-growth quantities are theorem-local
  $\alpha_{\mathrm{blk}}$, $S_\tau^{\mathrm{blk}}$, and
  $U_{n,u}^{\mathrm{prod}}$; and
- the critical normalized scales are theorem-local
  $\vartheta$, $\vartheta_{\mathrm{pair}}$, and
  $\vartheta_{\mathrm{ret}}$.

The received transition labels are read in the established
`AOP-R25` order $(\operatorname{etype}_{i-1},\operatorname{etype}_i)$.
With that convention the cylinder table and the two narrow-progressions
containments agree exactly.

The correction's $b_1$ is the established $b_1^{\mathrm{tail}}$; its $X$ is
$x_\star$ when used as a declared matching threshold. The profile
$B^\star=(z,u-z,0,\ldots)$ is unchanged.

## 3. Algebraic Verification

The affine endpoint equation gives

```math
\rho(w)=D_Kx+2^Ne,
\qquad
e\equiv3^{-K}\rho(w)\pmod{D_K}.
```

Writing the positive displacement in its least-positive residue class gives
`AOP-R28.1`--`AOP-R28.5` without an inequality relaxation. Division by
$3^K$ gives the exact budget `AOP-R28.6`. Every delayed position contributes
strictly more than $1/12$ to the mechanical defect, so the support bound is
valid but does not bound delay magnitudes.

For optimizer matching,

```math
49+72\mathbb Z\subset1+24\mathbb Z,
\qquad
139+144\mathbb Z\subset43+48\mathbb Z,
```

and the broad progressions are disjoint. Equal weights within each broad
family reduce matching to the two quota exchanges in `AOP-R30`.

For an integral block,

```math
8^{b_i}\mid x_i^{\mathrm{blk}}+5,
\qquad
3^{a_i}\mid x_{i+1}^{\mathrm{blk}}-1.
```

The $\mathsf B$ growth followed by $\mathsf A$ contraction gives
$x_{i+1}^{\mathrm{blk}}+5\le
(x_i^{\mathrm{blk}}+5)^{\log_8 9}$. Cyclic reindexing of the
$\mathsf A$ endpoints is required to obtain the common geometric sum in
both inequalities of `AOP-R31.2`; with that step included, the received
transition floor is valid.

The critical-scale statement is normalized to the independent relaxation.
`AOP-R26` supplies the lower comparison and the collision-free raw envelope
supplies the upper comparison, so the transition-class dependence is only
$O(\varepsilon_{n,u})$ after division by $\varepsilon_{n,u}$. No actual
orbit survival is inferred.

For the repaired profile criterion, direct expansion with
$y_k=1+[1-(2/3)^k]/X$ gives

```math
y_k^2-y_{k-1}y_{k+1}
=\left(1+\frac1X\right)\frac1X
\left(\frac23\right)^{k-1}\left(\frac13\right)^2>0.
```

Thus $f_X(k)=\log y_k$ is strictly discretely concave. On
$b_1^{\mathrm{tail}}=z$, profiles are partitions of $u$ into $z$ positive
parts. With $u-z\ge2$, the first reverse-balancing move from the unique
balanced partition is $(2,2)\mapsto(1,3)$, so its loss $\delta_X$ is the
exact runner-up gap on that face. `AOP-R26` then proves the scoped matching
criterion. The cross-face comparison remains open.

## 4. Directed And Finite Verification

The focused verifier uses outward-rounded MPFR intervals. It certifies

```math
\frac{319}{1215\log2(2^{71}+1)}
\in
[1.60420273316459301266,1.60420273316459301267]\times10^{-22},
```

```math
\frac{10{,}439{,}860{,}591}{6{,}586{,}818{,}670}-\lambda_3
>2.21724377580880245586\times10^{-21},
```

and

```math
0<
\frac{114{,}208{,}327{,}604}{72{,}057{,}431{,}991}-\lambda_3
<1.10336069332083493020\times10^{-22}.
```

The flanking convergents have determinant one, so the denominator-sum
argument proves the floor rather than merely locating a favorable
semiconvergent.

The same verifier confirms

```math
(D_5,\operatorname{Lift}_5,x_{\max}^{\mathrm{FH}})=(13,3,-37)
```

for the reported shell champion and independently checks

```math
\mathsf{ABA}:x\equiv43\pmod{192},
\qquad
\mathsf{ABB}:x\equiv379\pmod{384}.
```

Focused command:

`uv run pytest tests/test_verify_aop_dir04.py -v`

Terminal result after the scoped criterion repair: `6 passed`.

## 5. Direction Decision

Direction 04 is warranted rather than an append to Direction 03. The return
closes the fixed-transition debt for every fixed count, replaces the proposed
$\Omega(u/\log u)$ adversarial target by the proved lower floor
$\Omega(\log u)$, and establishes that pair matching is first-order
noncoercive throughout the full-first-return scale. The live edge is now the
high-transition, near-mechanical language with a growing relational radius,
together with exact first-hit lattice arithmetic.

This is a local AOP reconciliation. IA Direction 10, the stable IA directions
pointer, the current state packet, root priorities, and root TODO are
intentionally not revised in this round.

## 6. Validation Record

- snapshot comparison: byte-identical (`22,082` bytes);
- focused verifier tests: passed (`6/6`);
- Ruff check on the verifier and test: passed;
- no full repository test suite run.
