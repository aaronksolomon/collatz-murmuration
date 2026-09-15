# RWZ Truncated-Filter Repair Audit

Date: 2026-08-19

Status: verified and integrated; `RWZ-R6`--`RWZ-R9` promoted; the principal
full-$D$ neutral-filter branch is excluded on the displayed row; the general
generator cascade remains withdrawn

## Source, Novelty, And Scope

The audited source is the byte-exact follow-on theory return
[RWZ-filter-repair-20260819.txt](./snapshots/RWZ-filter-repair-20260819.txt),
SHA-256
`7039e10afcc7191cc5907aa8821c8d20fec4538dbe43ac11564b705851a642c4`.
Before import, its digest and distinctive opening were checked against the
repository; no prior copy or matching return was found. The snapshot has the
same 1,255 lines and digest as the supplied attachment.

The return accepts the failure recorded in
[RWZ-return-audit.md](./RWZ-return-audit.md): the old equation (39) evaluated
the ambient staircase rather than the actual filter truncated by $I(L)$. The
new argument instead resolves each occupied Frobenius row at the legal-ideal
left boundary. This is the essential repair.

## Claim Disposition

| Received claim | Audit disposition | Destination |
|---|---|---|
| Exact truncated-row mass formula | **Proved.** Every actual row is the interval from the legal-ideal left edge to the ambient-staircase right edge; summing its geometric series gives the formula. | `RWZ-R6.1` |
| Exact binary valuation from the actual top row | **Proved.** The legal-ideal left edge is nonincreasing with Frobenius height, making the top occupied row the unique least dyadic row term. | `RWZ-R6.2` |
| Ternary divisor from the actual bottom row | **Proved.** After removal of the exact common dyadic factor, every row retains the bottom-row power of $3$. | `RWZ-R6.3`--`RWZ-R6.4` |
| Binary--ternary edge budget | **Proved.** `SDP-R18f.14` supplies the valid ambient upper envelope; the generator triangle inequality bounds each ambient principal term. | `RWZ-R7.1`--`RWZ-R7.3` |
| Temporal cap and root-word collision identities | **Proved.** Frobenius coordinates give the exact cap profile, and `OAC-R1.3` converts its normalized mass into the rooted-numerator difference. | `RWZ-R7.4`--`RWZ-R7.7` |
| General displayed-row edge restrictions | **Proved conditional on the displayed-row context.** Directed intervals isolate all integer endpoints. | `RWZ-R7.8` |
| Principal-filter rank exclusion | **Proved conditional on the displayed-row cycle hypotheses.** The continuous ceiling gives $r_{\mathrm{def}}(L)\le25<41$; a finite exact refinement gives $24$ but is not needed for closure. | `RWZ-R8.1`--`RWZ-R8.5` |
| Independent principal low-height exclusion | **Proved under the same core edge theorem and displayed-row imports.** It uses `CCA-R11.7` rather than `SDP-R8.1`. | `RWZ-R8.6`--`RWZ-R8.7` |
| Two-generator narrowing | **Proved, not an exclusion.** A survivor must have one early small generator and one late macroscopic generator with the stated exact floors. | `RWZ-R9` |
| Old last-generator-depth cascade and $k\gtrsim\log u$ | **Still unsupported.** The actual bottom occupied row need not be the last generator row. | open boundary |
| Full ambient-staircase containment as a general repair | **Valid but degenerate on the cycle-scale row.** Because every nonempty ambient staircase contains $(1,1)$, containment forces the maximal legal ideal. | audit only |

## Core Algebra Check

Let the irredundant filter generators be $(a_i,b_i)$ with increasing $a_i$
and decreasing $b_i$. On Frobenius row $b$, the ambient staircase ends at

```math
r_F(b):=\max\{a_i:b_i\ge b\},
```

while the ordinary-coordinate up-set $I(L)$ begins at
$\ell_L(b)$. Hence the actual row is empty or
$\ell_L(b)\le a\le r_F(b)$. Its normalized mass is

```math
2^{u+\ell_L(b)-b-3}3^{b-1}
\left(2^{r_F(b)-\ell_L(b)+1}-1\right).
```

If $b<b_{\mathrm{top}}$, ordinary-coordinate upward closure gives
$\ell_L(b)\ge\ell_L(b_{\mathrm{top}})$. Therefore its dyadic exponent
exceeds the top-row exponent by at least
$b_{\mathrm{top}}-b>0$. The minimum is unique, so no cancellation can raise
the valuation. The ternary statement is only a common divisor, not an exact
$3$-adic valuation; the integrated result preserves that distinction.

For a neutral filter $S_+(F)=mD$, $D$ is coprime to $6$. Combining the exact
row divisors with the valid `SDP-R18f.14` ambient envelope gives

```math
\operatorname{edge}_2(F)
+\lambda_3\operatorname{edge}_3(F)
<\mathfrak B_k(n,u),
\qquad
\mathfrak B_k(n,u)
:=\log_2\frac{k\Lambda_{n,u}}{\Lambda_{n,u}-1}.
```

No ambient equality is used in this step.

## Principal And Two-Generator Checks

For a principal cap of height $a$ beginning at temporal phase $t_0$, the
canonical zero-prefix coordinate $\mathfrak p_t(L)=U_t-L_t$ is
nondecreasing because
$\mathfrak p_{t+1}(L)-\mathfrak p_t(L)=g_t\ge0$. The affected phases are
therefore one interval $[t_0,t_{\mathrm{last}}]$. Before its end there are at
most $a-1$ positive increments, and afterward there are only
$\operatorname{edge}_3(F)+1$ gap positions. This proves

```math
r_{\mathrm{def}}(L)\le a+\operatorname{edge}_3(F).
```

On the displayed row the repaired edge budget gives the continuous bound
$r_{\mathrm{def}}(L)<25.157$, hence
$r_{\mathrm{def}}(L)\le25$, contradicting `SDP-R8.1`. Independently, it
gives $a\le23$ and $\operatorname{edge}_3(F)\le23$, so

```math
\operatorname{low}_4(L)\le70,
\qquad
\operatorname{low}_3(L)\le68,
```

contrary to `CCA-R11.7`.

For two generators, the second cap is constant over its affected suffix.
The child therefore has a consecutive odd run. Combining the parent
low-height population, the child state window from `XRS-R12`, the exact rung
jump, and the odd-run congruence gives the verified floors

```math
a_2\ge1{,}971{,}810{,}682,
\qquad
t_2\ge88{,}014{,}609{,}702.
```

This leaves a sharply typed survivor; it does not close the two-generator
branch.

## Symbol Reconciliation

| Received notation | Integrated notation | Reason |
|---|---|---|
| $d_t=U_t-L_t$ | $\mathfrak p_t(L)$ | Existing canonical common-clock zero-prefix coordinate |
| $A_t$ | $\operatorname{cap}_F(t)$ | Avoids collision with the ideal-indexed anchored polynomial $A_I(Y)$ |
| $r_b$ | $r_F(b)$ | Types the ambient right edge by its filter |
| $\ell_b$ | $\ell_L(b)$ | Types the truncating left edge by its legal ideal |
| $b_+,b_-$ | $b_{\mathrm{top}}(F),b_{\mathrm{bot}}(F)$ | Makes Frobenius-row orientation explicit |
| $t_-,t_+$ | $t_{\mathrm{first}}(F),t_{\mathrm{last}}(F)$ | Avoids collision with unrelated signed-time notation |
| $\ell_{\mathrm{bin}}$ | $\operatorname{edge}_2(F)$ | Exact binary/common-prefix edge |
| $r_{\mathrm{ter}}$ | $\operatorname{edge}_3(F)$ | Ternary bottom-tail depth; not a rank |
| $\mathfrak L_k$ | $\mathfrak B_k(n,u)$ | Typed row-dependent binary--ternary budget |
| received $\delta(L)$ | $r_{\mathrm{def}}(L)$ | Existing canonical positive-gap defect rank |

The maintained IA glossary now records the new row-edge, cap-profile, edge,
and budget notation.

## Independent Numerical Certificate

[`tools/verify_rwz_bounds.py`](../../../../tools/verify_rwz_bounds.py) uses
384-bit MPFR arithmetic with outward rounding and exact integer arithmetic.
It certifies

```text
B_(z-1) < 76.245       edge_2 <= 76, edge_3 <= 46, a_1 <= 44
B_1      = 40.01729807963919...
B_2      = 41.01729807963919...
principal continuous rank bound < 25.157
principal exact finite ceiling   = 24
principal low_4 / low_3 ceilings = 70 / 68
k=2 edge_2 / edge_3 ceilings     = 41 / 24
k=2 a_1 ceiling                  = 23
k=2 a_2 floor                    = 1971810682
k=2 t_2 floor                    = 88014609702
```

Reproduction:

```bash
uv run python tools/verify_rwz_bounds.py
uv run pytest tests/test_verify_rwz_bounds.py -v
```

These computations certify exact analytic inequalities; they are not an
empirical probe or finite extrapolation.

## Direction And Promotion Boundary

The repair discharges the actual-truncation identity portion of
`RWZ-01/D5` and gives a direct exclusion alternative for $k=1$ on the
displayed row. It does not prove that an affine identity return contains a
neutral filter, does not prove MCC, and does not exclude $k=2$ or general
$k$. The proposed RWZ Direction 01 is updated only to reflect this theorem
status. IA Direction 12 and EIS Direction 01 remain unchanged, and no state
packet, root TODO, priorities file, or IA debt matrix is reconciled here.
