# CTF Mechanics-Extension Proof Audit

**Date:** 2026-07-28

**Status:** Complete proof and scope audit of Phase I items 11--14

**Source proposal:**
[`ctf-geometry-mechanics-proposal-2026-07-28.md`](./ctf-geometry-mechanics-proposal-2026-07-28.md)

**Established package:**
[`cap-tower-first-return-results.md`](./cap-tower-first-return-results.md)
and
[`ctf-scale-mechanics-proof-audit.md`](./ctf-scale-mechanics-proof-audit.md)

This audit covers the Phase I mechanics extensions not proved in the earlier
§§4--5 audit: same-class scale differences, interval contraction, rational cap
deletion, and rational first return. It is algebraic only; no computation or
finite evidence is used.

## 1. Standing scope and dependencies

Fix one indexed row and phase alignment. Put

```math
A:=\mathsf A_a^{\mathrm{br}},
\qquad
(Ax)_t=2^{a_t+1}x_{t+1}-3x_t,
\qquad
D=2^n-3^u>0.
```

The determinant is $\det A=(-1)^{u-1}D$. In particular, $A$ is invertible
over $\mathbb Q$ and modulo every power of $2$. For the legal-profile claims,
assume the binary increment strip $a_t\in\{0,1\}$ and let $L$ be a legal
profile with $\min_tL_t=0$, height $H$, source

```math
v_t=2^{H-L_t},
```

and positive rational response

```math
y=A^{-1}v\in\mathbb Q_{>0}^u.
```

The exact dependencies are:

- CRF-R6 for the legal height inequalities and CRF-R8 for their laminar
  interpretation;
- IA-R2's positive Green inverse for $A^{-1}q>0$ when $q\ge0$ is nonzero;
- CTF-R6--R6a for the modular and Archimedean scale recurrences;
- the source calculation in CTF-R2 for the top-peel sign word; and
- the interval elimination used in CTF-R3.

The symbols $A_I$, $B_I$, and $\Theta_I$ below are theorem-local interval
symbols already used in the proposal. They are not new project-wide meanings
for the reserved central symbols.

## 2. Claim dispositions

| Phase I item | Disposition | Exact scope |
|---|---|---|
| 11. Same-class exchange scale recurrence | **Pass** | Any two integral sources for the same odd-determinant operator; the response-side recurrence is integral exactly for a class-neutral pair. |
| Finite coalescence of a neutral pair | **Pass; new corollary** | Positive rational responses differing by an integer vector have identical modular debt tails from some finite depth onward. |
| 12. Interval contraction of the three scale states | **Pass** | Every fixed interval on one indexed row; changing return partitions must first be commonly refined. |
| 13. Rational cap-deletion identities | **Pass** | Every positive-height legal profile; neither source identity nor strict rational response contraction requires integral repayment. |
| CTF-R1 integral cap criterion | **Retain current scope** | The equivalence with an integral descended response assumes the input response is already integral. |
| 14. Rational first-return source contraction | **Pass after scope correction** | Every positive-height legal profile in the binary strip. |
| Top-entrance and first-repayment endpoint positivity | **Pass over $\mathbb Q$** | Positivity follows from positive Green geometry and the positive contracted source residual; integrality is not needed. |
| Full peeled-state coordinatewise nonnegativity | **Integral only** | CTF-R2 gets $(y-e^{\mathrm{top}})/2\in\mathbb Z_{\ge0}^u$ from integrality and the exact valuations of the unpeeled response. No rational analogue is proved. |
| Integer pin classes and adjacent/block CRT windows | **Integral only** | Their modular reductions require integral endpoint states. |
| Multiplicative divided closure | **Pass over $\mathbb Q$** | Positive rational entrance states suffice; the proposal's integral-only boundary is too restrictive. |

No proposed algebraic identity fails. The two substantive corrections are that
the named endpoint positivity and divided closure are rational consequences,
whereas only full-vector nonnegativity, valuation pins, and CRT conclusions
remain integral-sheet statements.

## 3. Same-class exchange scale recurrence

Let $v,\widetilde v\in\mathbb Z^u$ be sources for the same $A$, with responses
$y=A^{-1}v$ and $\widetilde y=A^{-1}\widetilde v$. Use tilde-minus-untilded
differences, for example

```math
\Delta v:=\widetilde v-v,
\qquad
\Delta y:=\widetilde y-y.
```

For their CTF-R6 states, subtraction gives, without a neutrality hypothesis,

```math
\boxed{
\Delta Q_{B+1}^{\mathrm{mod}}
=
\frac{
\Delta Q_B^{\mathrm{mod}}-A\Delta b_B
}{2}.}
\tag{E.1}
```

The pair is class-neutral exactly when

```math
\Delta v=A\Delta y
\quad\text{for some}\quad
\Delta y\in\mathbb Z^u.
```

On that branch define

```math
\Delta y_B^{\mathrm{mod}}
:=
A^{-1}\Delta Q_B^{\mathrm{mod}}.
```

Since

```math
A^{-1}\Delta Q_B^{\mathrm{mod}}
=
\frac{\Delta y-\Delta P_B}{2^B}
```

and $A\Delta P_B\equiv A\Delta y\pmod{2^B}$, invertibility of $A$ modulo
$2^B$ shows that $\Delta y_B^{\mathrm{mod}}\in\mathbb Z^u$. Applying
$A^{-1}$ to (E.1) yields the exact signed-digit recurrence

```math
\boxed{
\Delta y_{B+1}^{\mathrm{mod}}
=
\frac{
\Delta y_B^{\mathrm{mod}}-\Delta b_B
}{2},
\qquad
\Delta y_0^{\mathrm{mod}}=\Delta y,}
\tag{E.2}
```

where $\Delta b_B\in\{-1,0,1\}^u$.

There is a useful finite-tail consequence not stated in the proposal:

```math
\boxed{
\exists B_0\ \forall B\ge B_0:
\quad
\Delta P_B=\Delta y,\quad
\Delta Q_B^{\mathrm{mod}}=0,\quad
\Delta b_B=0.}
\tag{E.3}
```

To prove it coordinatewise, $P_B$ is the least residue modulo $2^B$ of the
positive rational coordinate $y_t$ in $\mathbb Z_2$. Write
$y_t=p/d$ in lowest terms with $p,d>0$ and $d$ odd. If $d>1$ and $2^B>p$,
its residue $r_B$ satisfies

```math
dr_B=p+k_B2^B,
\qquad
1\le k_B\le d-1.
```

Hence both $r_B$ and $2^B-r_B$ tend to infinity. Adding the fixed integer
$\Delta y_t$ therefore causes no wrap for all large $B$, so the residue of
$y_t+\Delta y_t$ is $r_B+\Delta y_t$. The integral case $d=1$ is immediate.
This proves (E.3) in every coordinate.

Thus a same-class exchange is not merely an integral signed-digit history:
its two modular debt orbits merge after finitely many scales. This does not
make the underlying legal profiles equal and does not supply a local legal
exchange path.

## 4. Interval contraction of all three scale states

Fix a cyclic interval $I=[s,t)$ of length $\ell\ge1$. Define

```math
A_I
:=
\prod_{r=0}^{\ell-1}2^{a_{s+r}+1},
\qquad
B_I:=3^\ell,
```

and, for any source $w$,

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

Successive substitution in $Az=w$ proves the universal interval identity

```math
\boxed{
A_Iz_t-B_Iz_s=\Theta_I(w),
\qquad z=A^{-1}w.}
\tag{E.4}
```

In particular, for every vector $c$,

```math
\boxed{
\Theta_I(Ac)=A_Ic_t-B_Ic_s.}
\tag{E.5}
```

Apply $\Theta_I$ to the CTF-R6--R6a recurrences. The modular interval debt
obeys

```math
\boxed{
\Theta_I(Q_{B+1}^{\mathrm{mod}})
=
\frac{
\Theta_I(Q_B^{\mathrm{mod}})
-A_Ib_{B,t}
+B_Ib_{B,s}
}{2}.}
\tag{E.6}
```

The Archimedean interval carry obeys

```math
\boxed{
\Theta_I(\operatorname{Carry}_{B+1}^{\mathrm{ar}})
=
\frac{
\Theta_I(\operatorname{Carry}_B^{\mathrm{ar}})
-A_I\beta_{B,t}
+B_I\beta_{B,s}
}{2}.}
\tag{E.7}
```

Finally,

```math
\boxed{
\Theta_I(\operatorname{Sync}_{B+1})
=
\frac{
\Theta_I(\operatorname{Sync}_B)
-A_I(b_B-\beta_B)_t
+B_I(b_B-\beta_B)_s
}{2}.}
\tag{E.8}
```

All interior bit terms cancel; an interval's contracted scale update depends
only on its two boundary bits. Equations (E.6)--(E.8) are integral identities.
They require neither legality nor positivity once the scale states exist.
For edits with different top-return partitions, they apply on the common
refinement, not by pairing unmatched original arcs.

## 5. Rational cap deletion

Assume $H>0$. For $1\le h\le H$, put

```math
e^{(h)}:=\mathbf1_{\{L\ge h\}},
\qquad
s^{(h)}:=ve^{(h)},
\qquad
\widetilde L:=L-e^{(h)}.
```

CRF-R6's step inequality shows directly that $\widetilde L$ is legal. Its
height is $H-1$, and a coordinate check gives

```math
\boxed{
v(\widetilde L)
=
\frac{v+s^{(h)}}2.}
\tag{E.9}
```

Let $\xi^{(h)}:=A^{-1}s^{(h)}$. Applying $A^{-1}$ gives the rational identity

```math
\boxed{
y(\widetilde L)
=
\frac{y+\xi^{(h)}}2.}
\tag{E.10}
```

Both $s^{(h)}$ and $v-s^{(h)}$ are nonzero and nonnegative. Positive Green
geometry therefore gives

```math
0<\xi^{(h)}<y,
\qquad
\boxed{0<y(\widetilde L)<y}
\tag{E.11}
```

coordinatewise. Thus every cap edge is a strict rational response contraction,
whether or not either endpoint is in the zero obstruction class.

In the odd-order cokernel, (E.9) also gives the exact target class

```math
\operatorname{cl}_A(v(\widetilde L))
=
\frac12
\left(
\operatorname{cl}_A(v)+\operatorname{cl}_A(s^{(h)})
\right).
\tag{E.12}
```

Subtracting the input class gives the oriented edge charge

```math
\boxed{
\kappa_h(L)
:=
\operatorname{cl}_A(v(\widetilde L)-v)
=
\frac12
\left(
\operatorname{cl}_A(s^{(h)})
-
\operatorname{cl}_A(v)
\right).}
\tag{E.12a}
```

CTF-R1's integral criterion remains separate. If the input response
$y=\eta$ is integral, then

```math
D\mid\operatorname{Char}_a(s^{(h)})
\iff
\xi^{(h)}\in\mathbb Z^u
\iff
y(\widetilde L)\in\mathbb Z_{>0}^u.
```

The last equivalence uses the common parity
$\eta\equiv\xi^{(h)}\equiv e^{\mathrm{top}}\pmod2$. No such criterion is
asserted for a nonsynchronized input profile.

## 6. Rational source-side first return

Assume again $H>0$, and put

```math
e:=e^{\mathrm{top}},
\qquad
q^{\mathrm{peel}}
:=
\frac{v-Ae}{2}
=Q_1^{\mathrm{mod}},
\qquad
x:=A^{-1}q^{\mathrm{peel}}
=\frac{y-e}{2}.
\tag{E.13}
```

This construction is rational on the response side but integral on the source
side. Direct substitution, using only legality and $a_t\in\{0,1\}$, gives

```math
q_t^{\mathrm{peel}}=-1
\iff
e_t=0,\ e_{t+1}=1,
```

and all other source entries are nonnegative. The CTF-R2 first-repayment
calculation is likewise source-only: the proper prefix residuals are
$-3^j$, while the first repayment residual is

```math
\Theta=\sigma4^\ell-3^\ell>0,
\qquad
\sigma\in\{1,2\}.
```

At a top entrance $t$, $e_t=0$, so

```math
x_t=\frac{y_t}{2}>0.
```

Contracting through the first repayment then gives a positive endpoint,
because it has the form

```math
A_{\mathrm{rep}}x_{\mathrm{out}}
-B_{\mathrm{rep}}x_t
=\Theta>0.
```

Thus both the top-entrance and first-repayment endpoint positivity extend over
$\mathbb Q$. What does not extend is the CTF-R2 assertion that the complete
peeled vector $x$ is coordinatewise nonnegative; on the integral sheet that
follows from exact dyadic valuations.

Let $t_1,\ldots,t_m$ be the cyclic top entrances and let
$I_i=[t_i,t_{i+1})$. Since $H>0$, the top set is nonempty and proper, so
$m\ge1$. Put

```math
x_i:=x_{t_i}>0,
\qquad
q_i^{\mathrm{FR}}
:=
\Theta_{I_i}(q^{\mathrm{peel}}).
```

The first-repayment residual is positive and every later source before the
next entrance is nonnegative. Therefore

```math
\boxed{
A_ix_{i+1}-B_ix_i=q_i^{\mathrm{FR}}>0,}
\tag{E.14}
```

and the source-only estimate from CTF-R3 still gives

```math
\frac{q_i^{\mathrm{FR}}}{B_i}\ge\frac19.
```

All $x_i$ may be rational. Dividing (E.14) by $B_ix_i$ and multiplying
around the lap makes the endpoint ratios telescope:

```math
\boxed{
\prod_{i=1}^m
\left(
1+\frac{q_i^{\mathrm{FR}}}{B_ix_i}
\right)
=
\frac{2^n}{3^u}.}
\tag{E.15}
```

Hence the logarithmic closure identity also holds on the rational branch.
This corrects §7.6 and Phase I item 14, which placed divided closure behind
the integral-synchronization boundary.

The following conclusions do remain integral-only:

1. full peeled-state integrality and coordinatewise nonnegativity
   $x\in\mathbb Z_{\ge0}^u$;
2. the integer $k$ and residue classes in the CTF-R2 pin factorizations;
3. the adjacent congruences obtained by reducing (E.14) modulo $A_i$ or
   $B_i$; and
4. the proper block CRT windows in CTF-R3a--R3b.

Over $\mathbb Q$, the affine equations and positive real inequalities survive,
but their integer congruence and CRT interpretations do not.

## 7. Promotion recommendation

All four Phase I extensions are proof-grade after the two scope corrections
above. They are suitable for compact results-file promotion as:

1. a same-class scale-difference theorem, including finite tail coalescence;
2. an interval boundary-contraction theorem for modular debt, Archimedean
   carry, and synchronization defect;
3. a rational cap-deletion corollary separated from CTF-R1's integral
   obstruction criterion; and
4. a rational first-return source theorem separated into rational endpoint
   positivity and divided closure versus integral full-state, pin, and CRT
   conclusions.

No statement here proves legal exchange connectivity, a finite motif grammar,
compression, zero-fiber attainment, or primitive first-return exclusion.
