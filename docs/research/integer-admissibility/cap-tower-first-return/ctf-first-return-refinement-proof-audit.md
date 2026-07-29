# CTF First-Return Common-Refinement Proof Audit

Date: 2026-07-28

Status: complete formal audit; mathematical package accepted and promoted as
CTF-R10 after the independent M4d implementation audit passed

## Purpose and boundary

This audit verifies the exact identities used by CTF-M4d to compare two
different top-entrance partitions. It covers interval contraction, weighted
common refinement, dense and peeled exchange holonomy, top-indicator
correction, rational divided closure, and the boundary of integral
annotations.

This is a fixed indexed-row result. It does not identify a motif grammar,
prove that a legal edit exists, turn a rooted multigraph image into an
induced root adjacency graph, or establish a proper CRT window. Height-zero
profiles have no top-entrance return partition and remain outside the
positive-height identities.

## Imported hypotheses and results

Fix a binary indexed row $a\in\{0,1\}^u$ of weight $z$, put $n=u+z$, and
assume

```math
D:=2^n-3^u>0.
```

Let $A$ be the corresponding bridge matrix. This audit imports:

1. the exact bridge relation and positive rational response on legal profiles;
2. CTF-R7a, especially
   $\Theta_I(Ac)=A_Ic_t-B_Ic_s$ on every nonempty cyclic interval
   $I=[s,t)$;
3. CTF-R7c's top-peel sign localization, positive rational first-return
   arcs, $1/9$ lower bound, and divided closure; and
4. the equivalence between zero obstruction residue and integral response on
   this fixed row.

For one legal normalized profile $L$, write

```math
v:=v^{\mathrm{temp}}(L),
\qquad
y:=A^{-1}v,
\qquad
M:=Dy.
```

Thus

```math
AM=Dv.
```

Let $e$ be the top indicator and put

```math
p:=\frac{v-Ae}{2},
\qquad
M^{\mathrm p}:=\frac{M-De}{2}.
```

Then $AM^{\mathrm p}=Dp$. For a second profile, use tildes and write
$\Delta$ for target minus source.

## Audit Claim 1: Interval contraction

For a nonempty cyclic interval $I=[s,t)$, define

```math
A_I
:=
\prod_{r=0}^{\ell-1}2^{a_{s+r}+1},
\qquad
B_I:=3^\ell,
```

and

```math
\Theta_I(w)
:=
\sum_{r=0}^{\ell-1}
3^{\ell-1-r}
\left(
\prod_{j=0}^{r-1}2^{a_{s+j}+1}
\right)
w_{s+r}.
```

Applying CTF-R7a to $AM=Dv$ gives

```math
\boxed{
A_IM_t-B_IM_s
=
D\Theta_I(v).}
\tag{M4d.1}
```

Subtracting the two endpoint equations gives the dense exchange identity

```math
\boxed{
A_I\Delta M_t-B_I\Delta M_s
=
D\Delta\Theta_I(v).}
\tag{M4d.2}
```

No integrality or class-neutrality hypothesis is used here. The variables
$M$ and $\Delta M$ are response numerators; an integer exchange-state
interpretation requires additional divisibility by $D$.

## Audit Claim 2: Weighted common-refinement reconstruction

Suppose a native interval $I$ is subdivided in cyclic order into
$J_1,\ldots,J_r$. Put

```math
W_k
:=
\left(\prod_{j<k}A_{J_j}\right)
\left(\prod_{j>k}B_{J_j}\right).
```

Repeated substitution in (M4d.1) gives

```math
\boxed{
A_I=\prod_kA_{J_k},
\qquad
B_I=\prod_kB_{J_k},
\qquad
\Theta_I(w)=\sum_kW_k\Theta_{J_k}(w).}
\tag{M4d.3}
```

The two-segment step is

```math
\Theta_{J_1J_2}(w)
=
B_{J_2}\Theta_{J_1}(w)
+
A_{J_1}\Theta_{J_2}(w),
```

and induction proves the general formula.

For two positive-height profiles, the sorted union of their top-entrance
boundaries subdivides every native return arc of both profiles. Therefore
(M4d.3) reconstructs both native arc systems from one common-refinement
table. A plain unweighted sum would be wrong.

## Audit Claim 3: Full-lap dense holonomy

Let $I_0,\ldots,I_{m-1}$ be the common-refinement intervals in cyclic order
and put

```math
W_i
:=
\left(\prod_{j<i}A_{I_j}\right)
\left(\prod_{j>i}B_{I_j}\right).
```

Composing (M4d.2) around the full lap gives

```math
\left(2^n-3^u\right)\Delta M_{t_0}
=
D\sum_iW_i\Delta\Theta_{I_i}(v).
```

Since $D=2^n-3^u>0$,

```math
\boxed{
\Delta M_{t_0}
=
\sum_iW_i\Delta\Theta_{I_i}(v).}
\tag{M4d.4}
```

Equivalently, when $\Delta y$ is used instead of numerator difference,

```math
D\Delta y_{t_0}
=
\sum_iW_i\Delta\Theta_{I_i}(v),
```

which is the proposal's dense-source interval holonomy. Formula (M4d.4) is
rational/numerator holonomy. The class-neutral divisibility corollaries
require the separate hypothesis $\Delta v\in A\mathbb Z^u$ and are not
automatic for a charged edit.

## Audit Claim 4: Top-indicator correction and peeled holonomy

The endpoint peel identities imply

```math
\boxed{
2\Delta M^{\mathrm p}
=
\Delta M-D\Delta e.}
\tag{M4d.5}
```

For $I=[s,t)$, define the boundary correction

```math
T_I(\Delta e)
:=
A_I\Delta e_t-B_I\Delta e_s.
```

By CTF-R7a,

```math
\Theta_I(A\Delta e)=T_I(\Delta e).
```

Since $2\Delta p=\Delta v-A\Delta e$,

```math
\boxed{
2\Delta\Theta_I(p)
=
\Delta\Theta_I(v)-T_I(\Delta e).}
\tag{M4d.6}
```

Combining (M4d.2), (M4d.5), and (M4d.6) gives the peeled interval equation

```math
\boxed{
A_I\Delta M_t^{\mathrm p}
-
B_I\Delta M_s^{\mathrm p}
=
D\Delta\Theta_I(p).}
\tag{M4d.7}
```

The same weighted composition as in Claim 3 yields

```math
\boxed{
\Delta M_{t_0}^{\mathrm p}
=
\sum_iW_i\Delta\Theta_{I_i}(p).}
\tag{M4d.8}
```

The explicit $T_I(\Delta e)$ term is essential when the two top sets differ.
Without it, subtracting the two peeled return systems would silently conflate
dense and peeled exchange data.

## Audit Claim 5: Rational closure and integral annotations

CTF-R7c applies separately to every positive-height endpoint, whether or not
its response is integral. On its native top-to-top arcs,

```math
A_iM_{i+1}^{\mathrm p}
-
B_iM_i^{\mathrm p}
=
Dq_i^{\mathrm{FR}},
```

with positive rational entrance states and $q_i^{\mathrm{FR}}>0$. Dividing
and multiplying around the lap proves

```math
\boxed{
\prod_i
\frac{
B_iM_i^{\mathrm p}+Dq_i^{\mathrm{FR}}
}{
B_iM_i^{\mathrm p}
}
=
\frac{2^n}{3^u}.}
\tag{M4d.9}
```

This divided closure is rational. The older proposal wording that placed it
only on the synchronized integral branch is superseded by CTF-R7c and the
mechanics-extension audit.

Only when $M\in D\mathbb Z^u$ may one put

```math
x_i:=\frac{M_i^{\mathrm p}}D\in\mathbb Z_{\ge0}
```

and reduce the arc equation to

```math
B_ix_i\equiv-q_i^{\mathrm{FR}}\pmod{A_i},
\qquad
A_ix_{i+1}\equiv q_i^{\mathrm{FR}}\pmod{B_i}.
\tag{M4d.10}
```

These are adjacent congruences. They are not, by themselves, the stronger
CTF-R2 pin residue classes, and they do not certify a proper block CRT
window. M4d must label every such field by its integral scope, call
(M4d.10) adjacent congruences, and report proper-window CRT as unevaluated
unless an additional proper-window gate is implemented.

## Height-zero and rooted scopes

A height-zero profile has no top support, no top entrance, and no native
top-to-top return partition. M4d may retain the endpoint and an accepted
transition touching it, but every return, refinement, peel, closure, and
integral-congruence field must be NULL with an explicit height-zero N/A
scope. A successful N/A validation means only that the typing is correct.

The formulas apply to a rooted endpoint only after M4a reconstructs it as a
legal indexed-row presentation with its own exact source and response.
Rooted self-loops and parallel occurrences may then be annotated
occurrence-wise. The identities do not imply that the rooted multigraph is an
induced cell-edit graph.

## Disposition

The mathematical package passes. Claims (M4d.1)--(M4d.10) are proof-grade
consequences of CTF-R7a, CTF-R7c, and the fixed positive-$D$ bridge
hypotheses. After the independent M4d implementation audit passed, the
common-refinement, weighted reconstruction, dense/peeled holonomy,
top-indicator correction, rational closure, and integral-scope boundary were
promoted as CTF-R10.

The implementation audit is a separate gate. Exact finite checks can verify
that stored M4b/M4c transitions satisfy these identities, but they do not
replace the derivation above and cannot broaden its hypotheses.
