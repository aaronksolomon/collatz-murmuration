# Actual-Orbit Packing D1--D2 Synthesis Proof Audit

Date: 2026-08-12

Status: completed claim-level audit of the post-compute theory return

Verbatim source:
[`aop-d1-d2-synthesis-theory-return-2026-08-12.txt`](./snapshots/aop-d1-d2-synthesis-theory-return-2026-08-12.txt),
SHA-256
`4f2184813d84e4422f346f86739462fb47ab436eb347a77707475b2b1ba05dd6`.

## Claim Disposition

| Received claim | Status | Disposition |
|---|---|---|
| Exact weighted-order-ideal formulation of D1 | proved | `AOP-R15.1`--`AOP-R15.5` |
| Every legal one-box local maximum is global | proved | `AOP-R15.6` |
| Exact threshold/water-filling description | proved | `AOP-R15.7` |
| Exact front-loaded criterion and $x_{\min}\ge12(u-r_{\mathrm{def}})$ sufficient condition | proved | `AOP-R15.8`--`AOP-R15.10` |
| Global optimizer $(z,u-z)$ from $D>0$ and $x_{\min}\ge6u$ | proved only when $z<u$ | repaired and generalized in `AOP-R15.11`--`AOP-R15.12`; for $z\ge u$ the optimizer is $(u)$ |
| Numerical range $u\le2^{71}/6$ and first surviving-row slack | arithmetically correct | retained as consequences/discussion, not separate result codes |
| Standalone plateau count is noncoercive | finite empirical interpretation | ledger and Direction 02 only; no impossibility theorem |
| Gcd deficit should not be treated as a descent coordinate | finite multi-program synthesis | ledger and Direction 02 only; no impossibility theorem |
| Audit 02 row $(u,z)=(376,369)$ fails the D1 envelope at $x_{\min}=2^{71}$ | exact arithmetic on one registered row | audit/ledger support only |
| Cylinder conditions can be applied before observing exact closure | already implicit in `AOP-R14` | overlap correction recorded; no duplicate theorem |
| Finite counterfactual cylinder matching functional | proved, stronger than the aggregate `AOP-R14` capacity | `AOP-R16` |
| Proper first-hit endpoint is a local minimum below the stated $K$ threshold | proved | `AOP-R17.1`--`AOP-R17.2` |
| Combined first-hit/endpoint-cylinder CRT lift gate | proved | `AOP-R17.3`--`AOP-R17.7` |
| Shifted excursion forcing and unique homogeneous $(1,1)$ type | proved | `AOP-R18.1`--`AOP-R18.3` |
| Homogeneous-block divisibility and sparse exceptional-node bound | proved | `AOP-R18.4`--`AOP-R18.6` |
| Uniform matching-or-first-hit disjunction | open theorem target | Direction 02 only |
| Closest-row first-return exclusion | open | Direction 02 only |
| OAC descent from a produced neutral object | conditional receiver | retained as secondary interface |

## D1 Audit

For $x>0$, define

```math
\omega_{j,m}(x)
:=
3^{-(j+1)}
\log\frac{x+3\cdot2^{j-1}m}
{x+3\cdot2^{j-1}(m-1)}.
```

Telescoping is exact. Strict decrease in $m$ follows from concavity. For
strict decrease in $j$, put
$y=x/(3\cdot2^{j-1})+m-1>0$. Then

```math
3^{j+2}\omega_{j,m}=3\log(1+1/y),
```

while

```math
3^{j+2}\omega_{j+1,m}
=
\log\left(1+\frac2{y+m-1}\right)
\le\log(1+2/y)
<3\log(1+1/y).
```

The profile cells form a finite Ferrers ideal. Because the weights decrease
strictly along both covering directions, a threshold selection is again an
ideal. If a fixed-cardinality ideal differs from a threshold ideal, a minimal
missing threshold cell is addable and a maximal surplus cell is removable;
they are incomparable, and exchanging them weakly improves the objective,
strictly unless their weights tie. This proves both the optimizer
classification and the local-to-global statement.

The received global-rank theorem omitted the possible branch $z\ge u$.
The only consequence of $D>0$ used there is
$z>(\lambda_3-1)u>u/2$; it does not imply $z<u$. The promoted result therefore
uses

```math
b_1^\star:=\min\{u,z\},
\qquad
B^\star=(b_1^\star,u-b_1^\star),
```

with the zero second entry omitted. This equals $(z,u-z)$ when $z<u$ and
$(u)$ when $z\ge u$.

An independent exhaustive check enumerated $416$ fixed-rank instances for
$2\le u\le14$ and $x\in\{1,5,17,100\}$ and $88$ variable-rank instances at
$x=6u$ for $2\le u\le17$; all agreed with the symbolic classification. This
is regression support, not a premise of the proof.

High-precision arithmetic also confirms the received first surviving-row
values:

```math
\varepsilon_{217976794617,137528045312}
=1.2964849256630198\ldots\times10^{-12},
```

and the optimized right side divided by $\log2$ is
$2.4135030671324544\ldots\times10^{-11}$, a factor
$18.6157\ldots$ larger. Thus the optimizer closes D1 as an optimization
problem but does not improve the registered period floor by itself.

## Counterfactual Cylinder Audit

The congruences received as (5.2)--(5.4) are exactly `AOP-R13.7`--`AOP-R13.9`.
They depend only on the ordered exponent skeleton and are necessary for any
positive integral completion; they do not require first finding a closure hit.
That counterfactual use was already logically available in the proved
aggregate capacity test `AOP-R14`. Audit 01 imposed a narrower computational
admission gate because it intended to compare reconstructed actual states.

The new content is the injective maximum-weight matching functional. If a
maximizing assignment used the $(r_{\mathrm{def}}+1)$st or later member of
one cylinder, its $r_{\mathrm{def}}$ earlier members could contain at most
$r_{\mathrm{def}}-1$ other assigned states. Replacing it by a free earlier
member preserves its cylinder and distinctness and strictly raises its
positive decreasing weight. Hence only the first $r_{\mathrm{def}}$ members
of every progression are needed, proving finiteness and `AOP-R16`.

## First-Hit Audit

`AOP-R12.2` gives

```math
e_{\mathrm{FH}}
<x_{\min}
\left[
\left(1+\frac{3K}{x_{\min}-5/2}\right)^{1/9}-1
\right].
```

The received threshold
$K<511(x_{\min}-5/2)/3$ makes the bracket less than one, hence the proper
endpoint $x_N=x_{\min}+e_{\mathrm{FH}}$ is below $2x_{\min}$. The first
crossing step is even. If $x_N$ were even, its next shortcut image would be
$x_N/2<x_{\min}$, contradicting global minimality. Thus $x_N$ is odd,
preceded by an even state, and is a local minimum; the difference of the two
odd local minima is positive and even.

The endpoint cylinders imply

```math
e_{\mathrm{FH}}
\equiv R_j^{\mathrm{adj}}-R_0^{\mathrm{adj}}
\pmod{\gcd(M_0^{\mathrm{adj}},M_j^{\mathrm{adj}})}.
```

Together with `AOP-R12.4`, this is a compatible pair of congruences. Its
moduli are coprime because the adjacent-cylinder gcd is $2$--$3$-smooth and
$D_K=2^N-3^K$ is coprime to $6$. The least positive combined representative
therefore bounds the actual positive displacement from below. This proves
the promoted CRT gate. It does not handle the full-period
$e_{\mathrm{FH}}=0$ branch.

## Homogeneous Excursion Audit

Starting from `AOP-R13.6`, substitute
$y_i=x_i^{\mathrm{loc}}-1$ and multiply by $2^{K_i^{\mathrm{odd}}}$ to obtain
the received forced recurrence. Vanishing of its forcing gives

```math
3^k=2^{k-1}(1+2^\ell).
```

Parity forces $k=1$, then $\ell=1$. Iterating the resulting
$4y_{i+1}=3y_i$ relation proves both endpoint divisibilities of a homogeneous
block. Finally, every non-$(1,1)$ excursion contributes at least one to

```math
\sum_i[(K_i^{\mathrm{odd}}-1)+(K_i^{\mathrm{even}}-1)]
=u+z-2r_{\mathrm{def}},
```

which proves the exceptional-node count.

## Empirical And Strategy Boundary

The plateau and gcd conclusions synthesize finite probe outcomes across AOP,
central-bridge, fixed-row divisibility, factor-targeted shell, and cap-tower
populations. They justify deprioritization in Direction 02, but prove neither
universal noncoercivity nor a distribution theorem.

The matching/first-hit disjunction and the closest-row first-return exclusion
remain open. No promoted result proves a uniform D2 deficit, produces an OAC
neutral filter, excludes every completed skeleton, or proves the Collatz
conjecture.
