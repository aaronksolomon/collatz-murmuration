# Lemma 5 Interval-Residue Proof Attempt

Purpose: keep the L5-main route proof-facing.  The centered-corridor probes
are useful only if they serve a formal algebraic exclusion.  This note records
the exact interval-residue reduction, candidate lemmas, and the current
failure point.

## Status

The active formal target is:

```math
\left(Q_b+2^L\mathbb Z\right)
\cap
\bigcup_p I_p
=\emptyset,
```

where $I_p$ is the centered AB active cell for minimizer $p$, $Q_b$ is the
low-prefix entrance progression, and $L$ is the pinned suffix length.  In the
long-suffix singleton branch this reduces to

```math
Q_b=r_2(s)\notin\bigcup_p I_p.
```

This is a proof target, not an empirical observation.  The current data only
calibrates which reductions are plausible and which blind searches are too
rare.

## Exact Coordinates

Fix a positive denominator row $(n,u)$ and write

```math
D=2^n-3^u.
```

Let $A^0$ be the AB word in the row.  Its normalized cyclic fixed coordinates
are

```math
A_t={\rho^A_t\over D}=m_A+h_A(t),
\qquad
a_t={h_A(t)\over m_A},
```

where $m_A=\min_t A_t$.

Fix an entrance index $b$ and transport a coordinate $t$ forward to $b$ along
the candidate word.  If the segment from $t$ to $b$ has length $\ell_{t b}$,
odd count $o_{t b}$, and affine offset $c_{t b}$, then

```math
q_b={3^{o_{t b}}q_t+c_{t b}\over 2^{\ell_{t b}}}.
```

For an entrance variable $x=q_b$, the transported coordinate is

```math
q_t(x)={2^{\ell_{t b}}x-c_{t b}\over 3^{o_{t b}}},
\qquad
z_t(x)={q_t(x)\over m_A}.
```

Every centered active-cell inequality is therefore affine in the single
integer variable $x$.

## Active-Cell Intervals

For each candidate minimizer $p$, define $I_p$ by

```math
f\le z_p(x)\le1,
```

```math
z_p(x)\le z_t(x)
\quad(0\le t<n),
```

and

```math
z_t(x)-z_p(x)\ge a_t-\varepsilon
\quad(0\le t<n),
```

where $\varepsilon=C_{\mathrm{AB}}/n$ in the theorem branch.  Since all terms
are affine in $x$, this is an interval or the empty set:

```math
I_p=[\alpha_p,\beta_p]\cap\mathbb Z.
```

The endpoint construction is completely mechanical:

1. For each inequality $A x+B\ge0$, add a lower bound if $A>0$, an upper bound
   if $A<0$, and discard the cell if $A=0$ and $B<0$.
2. Include $f\le z_p(x)\le1$ as two more affine inequalities.
3. Set $\alpha_p$ to the ceiling of all rational lower bounds and $\beta_p$
   to the floor of all rational upper bounds.
4. The cell is empty if $\alpha_p>\beta_p$.

Thus L5-main has a finite exact algebraic shape:

```math
\forall p,\qquad
\left(Q_b+2^L\mathbb Z\right)\cap[\alpha_p,\beta_p]=\emptyset.
```

This progression statement is the lifted suffix-cylinder version.  The exact
low root $R_b\in[1,2^b)$ maps to the exact entrance $Q_b=C_b(R_b)$.  Other
integers $Q_b+2^L k$ have the same $L$-adic entrance phase but need not be the
image of the bounded low root itself.  Thus the progression exclusion is a
stronger, suffix-lifted target; it is appropriate for short-suffix or
progression tests, but exact low-prefix legality in the singleton branch
requires tracking the representative size.

The singleton corollary is valid only when the long-suffix size bound and
chosen representative convention leave at most one representative:

```math
Q_b\equiv r_2(s)\pmod {2^L},
\qquad
0\le Q_b,r_2(s)<2^L.
```

Under that convention the congruence becomes equality.  Short-suffix tests
must keep the progression version.

## Low-Prefix Normal Form

Let the low prefix of length $b$ have odd count $s_b$ and affine offset $A_b$.
The entrance reached from a low root $R$ is

```math
C_b(R)={3^{s_b}R+A_b\over 2^b}.
```

For compatibility with a suffix entrance $x$ modulo $2^L$, the root must
satisfy

```math
3^{s_b}R+A_b\equiv2^b x\pmod {2^{b+L}}.
```

Let

```math
R_b\equiv-3^{-s_b}A_b\pmod {2^b},
\qquad
0\le R_b<2^b,
```

and

```math
Q_b=C_b(R_b).
```

Then

```math
R_x
\equiv
R_b+2^b3^{-s_b}(x-Q_b)
\pmod {2^{b+L}}.
```

Therefore

```math
\text{the congruence class for }R_x\text{ has bounded representative }R_b
\quad\Longleftrightarrow\quad
R_b\ne0
\ \text{and}\
x\equiv Q_b\pmod {2^L}.
```

This is a congruence-compatibility statement for the lifted suffix entrance.
For the exact bounded low-prefix image itself, the entrance is $Q_b$.  This is
the algebraic reason the proof has become interval-residue avoidance, but the
proof must distinguish exact singleton exclusion from stronger progression
exclusion.

## Proof Attempt A: Direct Interval-Residue Avoidance

The most direct lemma would be:

```text
For every large theorem-branch word, every centered active interval
[alpha_p,beta_p] misses Q_b+2^L Z.
```

A sufficient check for each $p$ is

```math
\beta_p<Q_b
\quad\text{or}\quad
Q_b<\alpha_p
```

in the singleton regime, and otherwise

```math
\left\lceil{\alpha_p-Q_b\over2^L}\right\rceil
>
\left\lfloor{\beta_p-Q_b\over2^L}\right\rfloor.
```

This attempt is formally clean but currently lacks the proof ingredient that
orders $Q_b$ against the AB active endpoints.  The endpoints are mechanical /
Christoffel objects transported through the candidate word, while $Q_b$ is a
dyadic prefix/suffix residue.  A direct proof needs a phase-order theorem
comparing these two systems.

### Mechanized Check

The active-cell endpoint construction is now implemented as an opt-in mode in
`tools/probe_l5_centered_corridor.py`:

```bash
uv run python tools/probe_l5_centered_corridor.py \
  --row 89,56 --cap-bits 22 --deficit-cap 8 \
  --active-intervals \
  --records-csv working_data/l5_centered_corridor_row89_h2_active_intervals_B22_C8_20260619.csv
```

For the H2 front in row `(89,56)`, cap `22`, deficit cap `8`, the probe scored
`1,849` AB-local words.  It found `1,452` records with at least one nonempty
active interval, but zero progression hits:

| quantity | value |
|---|---:|
| scored words | `1,849` |
| formal hard-band words | `145` |
| records with nonempty active intervals | `1,452` |
| progression hits into active intervals | `0` |
| nearest progression-to-interval miss | `16.560` bits |
| nearest low-window miss | `69.168` bits |

This is a useful refinement.  Low-prefix legality is astronomically rare in
the long-suffix regime, but active-cell interval avoidance is much sharper:
the nearest active-cell miss in this front is only about `16.6` bits.  Thus a
direct proof cannot rely only on the blunt low-window rarity; it needs an
actual phase-order or interval-residue argument at the active-cell scale.

### Endpoint Witness And Return-Gate Update

The active-interval mode now also records which inequality supplies the
nearest endpoint and classifies the return gate at the nearest active-cell
endpoint.  For the same row `(89,56)` H2 front:

| quantity | value |
|---|---:|
| records with nonempty active intervals | `1,452` |
| progression hits into active intervals | `0` |
| nearest miss side | `above` for all `1,452` |
| dominant endpoint source | AB cap $q_p\le m_A$ |
| return-gate classes | `second_contact=1,435`, `damage=16`, `no_mismatch=1` |
| formal hard active cells | `second_contact=144`, `no_mismatch=1` |
| generated second contacts with $\Xi=0$ | `1,053 / 1,435` |
| all generated second contacts, $\Xi/\mathcal B$ | min/median/q90/max `0 / 0 / 0.114 / 0.396` |
| formal hard generated second contacts, $\Xi/\mathcal B$ | min/median/q90/max `0 / 0.0246 / 0.0482 / 0.0632` |

The exact return-gate algebra is as follows.  Write

```math
G_k=q_k-A_k,
\qquad
\mathcal B=m_A(1+\varepsilon)-q_p.
```

A hard contact is $-\mathcal B\le G_k<0$.  If a first positive mismatch
survives, then the next negative mismatch at $k$ has the exact trichotomy

```math
G_k<2A_k+1-2\mathcal B
\quad\Longrightarrow\quad
G_{k+1}<-\mathcal B,
```

```math
2A_k+1-2\mathcal B\le G_k\le2A_k+1
\quad\Longrightarrow\quad
-\mathcal B\le G_{k+1}\le0,
```

and

```math
G_k>2A_k+1
\quad\Longrightarrow\quad
G_k>2m_A.
```

Thus one hard contact plus a positive child forces either centered damage, a
second hard contact, or upper-scale escape.  The probe suggests that, at the
nearest active endpoints in the row-89 H2 front, the second-contact branch is
the typical branch.

The eliminated-pair diagnostic is the important caveat.  Raw generated second
contacts are often dependent: many have $\Xi=0$, and even the formal-hard
endpoint pairs have $\Xi/\mathcal B$ far below `1` in this front.  Therefore
the two-contact route needs a stronger independence/contact-selection lemma,
not just existence of a second contact.  This is not a theorem-branch
counterexample because the legal progression still misses the interval, but it
does rule out a naive proof that any generated second contact gives enough
phase separation.

The same pattern appears in the row `(145,91)` H2 front.  There were `3,448`
records with nonempty active intervals, zero progression hits, and every
nearest miss was above a cap endpoint.  The return-gate classes were
`second_contact=3,447`, `no_mismatch=1`; among formal-hard active cells they
were `second_contact=178`, `no_mismatch=1`.  But `3,332 / 3,447` generated
second contacts had $\Xi=0$, and formal-hard generated pairs had
$\Xi/\mathcal B$ profile `0 / 0 / 0.0972 / 0.153` at min/median/q90/max.

Combined across rows `(89,56)` and `(145,91)`, the endpoint probes have
`4,900` active records, zero active progression hits, all nearest misses above
the active interval, and return-gate classes
`second_contact=4,882`, `damage=16`, `no_mismatch=2`.  The formal generated
second-contact $\Xi/\mathcal B$ profile is `0 / 0.0212 / 0.0738 / 0.153`.
This reinforces the narrower formal target: prove a cap-endpoint residue
exclusion directly, or prove an independence selector that upgrades the
generated contact to a nondegenerate two-contact obstruction.

### Cap-Endpoint Formal Package

For a coordinate $i$, define the cap endpoint transported to the entrance:

```math
U_i={3^{o_i}\rho_i^A+D c_i\over D2^{\ell_i}}.
```

The coordinate cap inequality $q_i(x)\le A_i=\rho_i^A/D$ is exactly
$x\le U_i$.  The active-cell cap used in the theorem branch is usually the
global AB floor cap $q_p(x)\le m_A=\rho_{\min}^A/D$, not the coordinate cap
$q_p(x)\le A_p$.  For a cap-dominated active cell with minimizer $p$, use

```math
\widehat U_p=
{3^{o_p}\rho_{\min}^A+D c_p\over D2^{\ell_p}},
\qquad
\beta_p^{\mathrm{cap}}=\lfloor \widehat U_p\rfloor.
```

The older $U_p$ notation is valid for this endpoint only when $p$ is an exact
AB minimum, i.e. $\rho_p^A=\rho_{\min}^A$.

A clean cap-reduction lemma would be:

```text
In the theorem branch, every relevant nonempty centered active cell has
beta_p=floor(\widehat U_p), possibly with ties against order constraints.
```

The proof obligation is a phase-order statement.  At $x=\widehat U_p$, every other
upper-bound-producing active inequality must still hold, equivalently

```math
q_t(\widehat U_p)\ge m_A
```

and

```math
q_t(\widehat U_p)-m_A\ge A_t-m_A-\varepsilon m_A
```

for the relevant active constraints.  The row-89 and row-145 endpoint data
supports this as a target but does not prove it.

This cap notation also explains the two-contact obstruction.  For any contact
$i$,

```math
\Gamma_i
=
3^{o_i}\rho_i^A-D(2^{\ell_i}x-c_i)
=
D2^{\ell_i}(U_i-x).
```

Thus a hard contact means

```math
0\le U_i-x\le {3^{o_i}\over2^{\ell_i}}\mathcal B.
```

For two contacts,

```math
\Xi_{i,j}
=
2^{\ell_j}\Gamma_i-2^{\ell_i}\Gamma_j
=
D2^{\ell_i+\ell_j}(U_i-U_j).
```

Therefore $\Xi_{i,j}=0$ means the two contacts share the same cap endpoint
$U_i=U_j$.  Nonzero $\Xi_{i,j}$ is still insufficient unless the cap endpoints
are separated at theorem scale:

```math
|U_i-U_j|
>
\mathcal B
\left(
{3^{o_i}\over2^{\ell_i}}
+
{3^{o_j}\over2^{\ell_j}}
\right),
```

equivalently

```math
|\Xi_{i,j}|
>
D\mathcal B
\left(2^{\ell_j}3^{o_i}+2^{\ell_i}3^{o_j}\right).
```

If the generated second contact lies in the same cap fiber, the proof must
fall back to dyadic cap-residue exclusion.  With $M=2^L$ and active width

```math
W_p=\beta_p-\alpha_p+1<M,
```

define the circular gap

```math
\delta_p=(Q_b-\beta_p)\bmod M,
\qquad
0\le\delta_p<M.
```

Then

```math
(Q_b+M\mathbb Z)\cap[\alpha_p,\beta_p]=\emptyset
```

with the nearest representative above the interval exactly when

```math
1\le\delta_p\le M-W_p.
```

In the singleton/range case $0\le\alpha_p\le\beta_p<Q_b<M$, this reduces to
$Q_b>\beta_p$.  The missing theorem is therefore an explicit phase comparison
between the low-prefix entrance

```math
Q_b={3^{s_b}R_b+A_b\over2^b}
```

and the cap endpoint

```math
\beta_p=
\left\lfloor
{3^{o_p}\rho_{\min}^A+D c_p\over D2^{\ell_p}}
\right\rfloor.
```

## Proof Attempt B: One-Cone Overspend

Assume a singleton representative hit: $Q_b\equiv r_2(s)\pmod {2^L}$, and in
the chosen long-suffix representative convention $Q_b=r_2(s)\in I_p$.  Let
$r$ be a low-credit contact or outside downcrossing and let $t$ be the first
positive child/mismatch after that contact.  Transporting from $t$ to $b$
gives

```math
q_b={3^o q_t+c\over2^\ell}.
```

A hard-band survivor would force a small positive cone numerator

```math
0<\Gamma_t
=
3^o\rho^A_t
-
D(2^\ell r_2(s)-c)
\le
D3^o\mathcal B,
```

where $\mathcal B=O(m_A/n)$ is the hard-band credit width.

Thus L5 would follow from the lower-bound lemma

```math
\Gamma_t>D3^o\mathcal B
```

for the forced child $t$.  Equivalently, if

```math
\Delta_t
=
\min\{\rho^A_t-Dy>0:\ y\equiv R_t\pmod {2\cdot3^o}\},
```

then a theorem-scale sufficient statement is

```math
{\Delta_t\over Dm_A}\ge {c_0\over n}
```

with $c_0$ larger than the hard-band constant.

Current failure point: no general lower bound for $\Delta_t$ is known.  A
single congruence cone may be too local; synthetic or broad-control examples
can make one cone small without satisfying the whole centered cell.

## Proof Attempt C: Two-Contact Elimination

If one cone is too weak, prove that a hard survivor has two independent
low-credit contacts $i,j$.  For each contact define

```math
\Gamma_i
=
3^{o_i}\rho^A_i
-
D(2^{\ell_i}r_2(s)-c_i).
```

Eliminate the hidden singleton residue:

```math
\Xi_{i,j}
=
2^{\ell_j}\Gamma_i-2^{\ell_i}\Gamma_j.
```

Equivalently,

```math
\Xi_{i,j}
=
2^{\ell_j}3^{o_i}\rho^A_i
-
2^{\ell_i}3^{o_j}\rho^A_j
+
D(2^{\ell_j}c_i-2^{\ell_i}c_j).
```

Hard-band survival would imply

```math
|\Xi_{i,j}|
\le
D\mathcal B
\left(2^{\ell_j}3^{o_i}+2^{\ell_i}3^{o_j}\right).
```

The desired proof then splits into two lemmas:

1. **Contact generation:** one low-credit trough plus corridor survival forces
   a second independent low-credit contact, centered damage, or scale escape.
2. **Phase separation:** independent contacts have $|\Xi_{i,j}|$ bounded below
   by a fixed multiple of the right-hand scale.

Current failure point: contact generation alone is not enough.  The generated
second contact can be phase-dependent, with $\Xi=0$ or $\Xi/\mathcal B$ too
small.  The missing lemma must either select an independent second contact or
prove that the dependent-contact branch is already incompatible with the legal
interval-residue phase.

## Proof Attempt D: Farkas Certificate For Cells

Each active cell $I_p$ is a finite affine inequality system.  If the dyadic
progression intersects the cell, then the one-dimensional interval is
nonempty.  A possible proof route is to construct explicit nonnegative
Farkas multipliers from AB/Christoffel order so that the combined inequality
reduces to an impossible dyadic residue condition.

After substituting the dyadic progression $x=Q_b+2^L k$, each active-cell
constraint becomes a one-dimensional integer inequality

```math
D A_i2^L k\ge H_i(Q_b).
```

So the exact certificate is a Chvatal/rounding certificate:

```math
\max_{A_i>0}
\left\lceil {H_i(Q_b)\over D A_i2^L}\right\rceil
>
\min_{A_i<0}
\left\lfloor {H_i(Q_b)\over D A_i2^L}\right\rfloor.
```

In the singleton branch this collapses further: one active inequality with
$H_i(Q_b)>0$ is enough to exclude the cell.

The desired certificate shape remains:

```text
nonnegative combination of active-cell inequalities
+ prefix/suffix congruence
=> 0 >= positive integer.
```

This would be stronger than one-cone analysis because it uses all active
constraints simultaneously.  Current failure point: no candidate multiplier
family has been identified.  The active inequalities are tropical/mechanical,
while the congruence is dyadic.

## What The Next Data Must Support

The next empirical probe should be judged by whether it informs one of the
formal attempts above.  Counts alone are insufficient.

Highest-value fields:

- exact $[\alpha_p,\beta_p]$ for the nearest active cell;
- side and distance of $Q_b+2^L\mathbb Z$ from that interval;
- cap endpoint $U_p$, cap-fiber id, and circular cap-residue gap $\delta_p$;
- $R_b$, $Q_b$, $r_2(s)$, and the failure type: $R_b=0$, no low representative,
  progression miss, or singleton equality miss;
- first low-credit contact, first positive child, $\Gamma_t$, $\Delta_t$, and
  $\mathcal B/m_A$;
- if two contacts exist, normalized $\Xi_{i,j}$, whether the contacts share
  cap endpoint $U_i=U_j$, and whether their cap separation beats the hard
  width.

The data should not be used as a replacement for a proof.  Its role is to
decide which formal attempt has a plausible missing lemma.

## Current Read

The cleanest formal route remains:

```text
centered active cell
+ legal low-prefix/suffix pin
=> cap-endpoint residue exclusion
   or independent cap-fiber separation
   or one-cone/Farkas certificate.
```

The empirical route has narrowed the search, but the proof debt is now a
specific algebraic theorem: dyadic prefix/suffix progressions avoid AB cap
endpoints, or else any generated contacts share a cap fiber that can be
handled directly.
