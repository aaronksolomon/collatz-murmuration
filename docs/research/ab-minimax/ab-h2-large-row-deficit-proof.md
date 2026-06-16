# AB H2 Large-Row Deficit Proof

Date: 2026-06-12

Status: concise proof-facing statement.  The analytic large-row template
envelope is closed.  The remaining theorem-hygiene item is the
template-cover normal form: every near-edge exact Hamming-`2` active
certificate must fall into the listed templates, or into a finite small-block
audit below the explicit large-row threshold.

The long exploratory record is
`archive/ab-h2-deficit-proof-sequence.md`.

## Statement

Fix a positive-denominator row $(n,u)$ in a closed density strip and set

```math
D=2^n-3^u>0,
\qquad
\Lambda=n-u\log_2 3\le\Lambda_0.
```

Let $A$ be the upper mechanical AB word, written in block form using
`A=10`, `B=110`.  Let $(a,b)$ be the block counts, so

```math
n=2a+3b,
\qquad
u=a+2b.
```

Assume the strip has $a/b\le1/2$ and $b\ge4$.  For a fixed-row word $w$ define

```math
M(w)=\min_j\log_2\frac{\rho_j(w)}{D}.
```

There is a constant $c=c(\Lambda_0,\text{strip})>0$ such that every exact
Hamming-`2` residual word covered by the template-cover normal form satisfies

```math
M(A)-M(B)\ge\frac{c}{n},
```

with the selected `100` edge template giving the calibrated worst case.  All
other covered templates are separated from that edge.  The `1011`
positive-slack branch is covered once

```math
R_0(5b+39)>75,
\qquad
R_0=2^{-\Lambda_0}.
```

Rows below the resulting finite $b$ cutoff are finite audit cases, or may be
replaced later by explicit small-block lemmas.

## Coordinates

The cyclic numerator recurrence is

```math
\rho_{j+1}(w)
=
\frac{(1+2w_j)\rho_j(w)+w_jD}{2}.
```

For AB comparisons use the shifted coordinate

```math
P_j=\rho_j(A)+\frac D2.
```

Then both bit maps have common forcing:

```math
P_{j+1}
=
\frac{1+2A_j}{2}P_j+\frac D4.
```

An exact Hamming-`2` perturbation removes the `1`-bit of $A$ at $p$ and inserts
a `1` at $q$.  Let $s$ be the active comparison coordinate and let $m$ be an AB trough.
The useful active order is

```text
insert+1 -> remove+1 -> min.
```

With bridge coefficient $g_{p,q}$ and tail transfer $K_{\text{tail}}$, the
combined active numerator margin is

```math
\mathcal{M}(p,q,s)
=
K_{\text{tail}}2^n g_{p,q}
-
\left(\rho_s(A)-\rho_{\min}(A)\right).
```

The edge template is the zero-slack `100` certificate:

```math
E=K_{\text{edge}}2^n\frac9{16}.
```

Showing $\mathcal{M}>E$ excludes a template from the edge.  The edge itself
then gives the $1/n$-scale loss because $K_{\text{edge}}$ has a positive
bounded-$\Lambda$ lower bound, while $\rho_{\min}(A)=O(n2^n)$ in the fixed
density strip.

## Active Factorization

The active order follows from a direct open-bridge exclusion.  If $s$ lies on
the open bridge from $q+1$ to $p+1$, before the removed-site successor is
reached, then

```math
\rho_s(B)-\rho_s(A)
=
\frac{K_B(q+1,s)}{1-\mu}
\left[
P_q-K_B(p+1,q+1)P_p
\right].
```

Let $C=K_A(p+1,q)=K_B(p+1,q)$ on the unchanged interior arc.  Since
$A_p=1$, $A_q=0$, and $B_q=1$,

```math
P_q>C\frac32P_p=K_B(p+1,q+1)P_p.
```

The strict inequality is the accumulated $D/4$ forcing in the shifted
recurrence.  Hence $\rho_s(B)>\rho_s(A)\ge\rho_{\min}(A)$ on the open bridge,
so such an $s$ cannot be a below-AB active minimum.  Therefore every below-AB
active minimizer is on the factorized tail side.

## Zero-Slack Templates

For zero slack, $\rho_s(A)=\rho_{\min}(A)$, so only the product
$K_{\text{tail}}g_{p,q}$ matters.

If one bit with transfer $k\in\{1/2,3/2\}$ is moved from the front of the tail
into the end of the bridge, then

```math
g'=kg+\frac14,
\qquad
K'_{\text{tail}}=\frac{K_{\text{tail}}}{k},
```

and therefore

```math
K'_{\text{tail}}g'-K_{\text{tail}}g
=
\frac{K_{\text{tail}}}{4k}
>0.
```

Thus longer zero-slack bridge extensions are larger than their primitive
corridor.

The primitive edge is `100`, with

```math
g_{100}=\frac9{16}.
```

The first primitive competitor is `1100`, with

```math
g_{1100}=\frac{27}{32}.
```

The two active `1100` phases have exact tail ratios:

| phase | $K_{\text{tail}}/K_{\text{edge}}$ | margin/edge |
| --- | ---: | ---: |
| `first-of-B/A->B/o2/z1` | `8/9` | `4/3` |
| `first-of-B/B->B/o3/z1` | `27/32` | `81/64` |

Both exceed `1`, and all longer zero-slack corridors are larger by product
monotonicity.

## Edge-Tail Bound

The `100` edge tail starts with the remaining `10` of a `B=110` block, hence

```math
K_{\text{edge}}=\frac34K_{\text{pred}},
```

where $K_{\text{pred}}$ is a whole predecessor block product into the AB
trough, possibly empty.

At the upper mechanical AB trough, predecessor block sums satisfy

```math
A_\ell=\left\lceil\frac{\ell a}{b}\right\rceil.
```

The corresponding predecessor product is

```math
K_\ell
=
\left(\frac98\right)^\ell
\left(\frac34\right)^{A_\ell}.
```

Because

```math
R=
\left(\frac98\right)^b
\left(\frac34\right)^a
=
\frac{3^u}{2^n}
<1,
```

and $A_\ell\ge \ell a/b$, every proper predecessor product is $<1$, while the
empty product is `1`.  Therefore

```math
K_{\text{edge}}\le\frac34.
```

The same ceiling estimate also gives a lower bound under
$\Lambda\le\Lambda_0$:

```math
K_{\text{edge}}\ge \frac9{16}2^{-\Lambda_0}
```

up to the harmless empty-arc case, which is larger.

## Positive-Slack Templates

For tail-empty right-adjacent active sites, $q=s=p+1$ and

```math
2^n g_{p,q}
-
\left(\rho_q(A)-\rho_{\min}(A)\right)
=
\rho_{\min}(A)-\frac{\rho_p(A)+3^{u-1}}2.
```

Let $W$ be the AB arc from the trough to the removed one.  The relevant
tail-empty branch formulas are:

| arc $W$ | margin |
| --- | --- |
| `1` | $\frac16\,2^nS(a,b)$ |
| `101` | $\frac7{24}\,2^nS(a,b)+\frac18\,3^u$ |
| `1011` | $2^n\left(\frac5{48}S(a,b)-\frac34+\frac{11}{16}R\right)$ |

where

```math
S(a,b)=
\sum_{\ell=1}^{b-1}
\left(\frac98\right)^\ell
\left(\frac34\right)^{\lceil \ell a/b\rceil}.
```

For $a/b\le1/2$ and $b\ge4$, the first three summands give

```math
S(a,b)
\ge
\frac{27}{32}
+
\frac{243}{256}
+
\frac{6561}{8192}
=
\frac{21249}{8192}
>
\frac{81}{32}.
```

Since $E\le(27/64)2^n$, this closes the `1` and `101` branches.

For `1011`, use $R\ge R_0=2^{-\Lambda_0}$ and

```math
S(a,b)\ge\frac34(b-1)R_0.
```

Then `1011` is above the edge whenever

```math
R_0(5b+39)>75.
```

The primitive non-tail `101100` branch has active coefficient

```math
g_{101100}=\frac{153}{128}.
```

In its first-of-`B`, `B->A` phase, the tail is the edge tail and the AB-well
slack is exactly half the edge margin.  Hence

```math
\frac{
K_{\text{edge}}2^n g_{101100}-E/2
}{E}
=
\frac{153/128}{9/16}-\frac12
=
\frac{13}{8}.
```

This excludes the first non-tail primitive branch.

## Template-Cover Normal Form

The analytic inequalities above prove separation for the listed templates.
The remaining combinatorial statement is the template-cover normal form:
after selecting the best active Green certificate for each exact Hamming-`2`
residual word, every near-edge certificate must be one of:

1. `zero-edge-100`;
2. `zero-100-tail-lift`;
3. `zero-primitive-1100`;
4. `zero-extension`;
5. `positive-tail-empty-*`;
6. `positive-primitive-101100`;
7. `finite-small-b-positive`, below the finite large-row threshold.

The audit `tools/probe_scale_cap_ab_h2_template_cover_audit.py` makes this
falsifiable.  The report
`working_data/scale_cap_ab_h2_template_cover_audit_20260612.md` finds no
near-edge uncovered certificates in the checked rows:

| row | records | min nonedge ratio | min nonedge template | near-edge uncovered |
| --- | ---: | ---: | --- | ---: |
| $(12,7)$ | `120` | `317/243` | `positive-tail-empty-101` | `0` |
| $(16,10)$ | `256` | `787/648` | `positive-tail-empty-1` | `0` |
| $(20,12)$ | `360` | `43/24` | `zero-extension` | `0` |
| $(23,14)$ | `1564` | `32/27` | `zero-100-tail-lift` | `0` |
| $(24,14)$ | `1296` | `32/27` | `zero-100-tail-lift` | `0` |
| $(27,17)$ | `2268` | `256/243` | `zero-100-tail-lift` | `0` |
| $(32,20)$ | `1344` | `4/3` | `zero-primitive-1100` | `0` |
| $(40,24)$ | `1680` | `43/24` | `zero-extension` | `0` |
| $(40,25)$ | `2200` | `4/3` | `zero-primitive-1100` | `0` |

Thus the large-row proof is reduced to a clean finite-template theorem plus a
finite audit boundary.  The exact small-block exceptions are real, but they
are separated from the edge and do not create a large-row analytic obstruction.

## Meaning

H2 is small in scope but important structurally.  It gives the first explicit
bridge from symbolic floor loss near AB to:

- the shifted $\rho$ recurrence;
- the cyclic Green kernel;
- bridge/tail transfer products;
- AB-well slack;
- finite local phase templates.

These are the natural coordinates for a larger AB-local finite-shell program.
The next theorem-scale goal is to formalize the word space and its operators so
H4 and higher shells can be attacked as template systems rather than raw
casework.
