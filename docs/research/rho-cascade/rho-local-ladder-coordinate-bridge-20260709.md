# Rho Local Ladder Coordinate Bridge

Date: 2026-07-09

Status: algebraic refinement and proof-debt ledger.  This note condenses the
current GPT-5.5 local-ladder formulation.  It should be read after
`rho-local-ladder-proof-work.md` and
`rho-local-ladder-proof-targets-20260624.md`.

## Purpose

The local-ladder proof has two distinct parts:

1. identify the fixed-row endpoint as the balanced mechanical gap necklace;
2. prove every nonbalanced necklace admits an adjacent unit transfer that
   strictly raises the cyclic minimum.

The endpoint is already supplied by the centered-walk envelope argument.  The
remaining proof debt is the second part.  The refinement here adds the missing
formal-cycle coordinate bridge:

```math
F_i(g)=\rho_i(b(g)),
\qquad
X_i(g)=\frac{F_i(g)}{D},
\qquad
2^{g_i+1}X_{i+1}=3X_i+1.
```

Thus the ladder is not only a combinatorial $\rho$-optimization statement.  It
is a formal orbit-height ascent theorem inside a fixed positive-multiplier row.

## Row And One-Bit Rooting

Fix a row

```math
u\ge1,\qquad z\ge0,\qquad n=u+z,
\qquad
D=D(u,z)=2^{u+z}-3^u>0.
```

A cyclic parity word $b$ in the row has $u$ one-bits and $z$ zero-bits.  For a
rooted period, the accelerated affine product has the form

```math
x_n=\frac{3^u x_0+\rho(b)}{2^n}.
```

If this rooted word came from a cycle, then $D x_0=\rho(b)$.  In the ladder
argument integrality is not assumed; the fixed row instead supplies formal
cycle coordinates.

Encode the one-bit roots by a cyclic gap necklace

```math
g=(g_0,\ldots,g_{u-1}),
\qquad
g_i\ge0,
\qquad
\sum_i g_i=z.
```

For root $i$, define prefix sums

```math
P_i(t)=\sum_{h=0}^{t-1}g_{i+h},
\qquad
P_i(0)=0,
```

and the one-bit rooted numerator

```math
F_i(g)=
\sum_{t=0}^{u-1}
2^{t+P_i(t)}3^{u-1-t}.
```

If $b(g)$ is rooted at the one-bit preceding $g_i$, its one-bit positions are
$t+P_i(t)$, and the number of later one-bits is $u-1-t$.  Hence

```math
F_i(g)=\rho_i(b(g))
```

for the one-bit rooted cyclic $\rho$ values.  The row objective is therefore

```math
R(g)=\min_i F_i(g),
\qquad
\min_i X_i(g)=\frac{R(g)}{D},
\qquad
X_i(g)=\frac{F_i(g)}{D}.
```

Because $D>0$ is fixed on the row, maximizing $R(g)$ is equivalent to
maximizing the minimum formal coordinate.

## Formal Orbit Recurrence

The adjacent one-bit roots satisfy the exact numerator recurrence

```math
2^{g_i+1}F_{i+1}(g)=3F_i(g)+D.
```

After division by $D$, this becomes

```math
2^{g_i+1}X_{i+1}(g)=3X_i(g)+1,
```

or

```math
X_{i+1}(g)=\frac{3X_i(g)+1}{2^{g_i+1}}.
```

So the gap necklace encodes the whole formal odd-coordinate orbit: each gap
$g_i$ is one odd step followed by $g_i$ even steps.

## Endpoint Already Known

Let

```math
S_0=0,
\qquad
S_{k+1}=S_k+g_k-\frac{z}{u}.
```

For a root $r$ with $S_r=\max_k S_k$,

```math
P_r(t)\le\left\lfloor\frac{tz}{u}\right\rfloor
\qquad
(1\le t<u).
```

Since $F_r$ is increasing in every prefix sum, every necklace satisfies

```math
R(g)\le
H(u,z)=
\sum_{t=0}^{u-1}
2^{t+\lfloor tz/u\rfloor}3^{u-1-t}.
```

The lower mechanical, equivalently balanced Christoffel, gap necklace attains
equality.  The endpoint is therefore not the remaining issue.

## Oriented Transfer Reduction

Set

```math
B=3^{u-1},
\qquad
A_i(g)=F_i(g)-B.
```

Suppose $g_q>0$, and transfer one zero from $g_q$ to the previous gap
$g_{q-1}$:

```math
g_q'=g_q-1,
\qquad
g_{q-1}'=g_{q-1}+1.
```

Then

```math
F_q(g')=B+\frac{F_q(g)-B}{2},
\qquad
A_q(g')=\frac12 A_q(g),
```

while every $F_i(g')$ with $i\ne q$ strictly increases.  Thus this transfer
strictly raises $R(g)$ exactly when

```math
A_q(g)>2\min_i A_i(g),
```

equivalently

```math
F_q(g)>2R(g)-B.
```

So the local-ladder theorem reduces to the slack-existence statement:

```math
g\text{ nonbalanced}
\quad\Longrightarrow\quad
\exists q\text{ with }g_q>0
\text{ and }A_q(g)>2\min_i A_i(g).
```

A canonical choice is $q\in\arg\min S$.  If $z>0$, then $g_q>0$ automatically:
$S_{q+1}-S_q=g_q-z/u\ge0$, and integrality gives $g_q\ge1$.

## Extremal-Pair Comparison

Choose plateau-optimized extremal roots

```math
q\in\arg\max_{S_i=\min S} A_i,
\qquad
r\in\arg\min_{S_i=\max S} A_i.
```

It is enough to prove

```math
A_q(g)>2A_r(g),
```

because $\min_i A_i(g)\le A_r(g)$.

Define

```math
\Delta_t=P_q(t)-P_r(t),
\qquad
1\le t<u.
```

Using

```math
P_i(t)=\frac{tz}{u}+S_{i+t}-S_i,
```

one gets

```math
\Delta_t=(S_{q+t}-S_q)+(S_r-S_{r+t})\ge0.
```

With weights

```math
W_t=2^t3^{u-1-t}2^{P_r(t)},
```

the target difference is exactly

```math
A_q-2A_r
=
\sum_{t=1}^{u-1}
W_t\left(2^{\Delta_t}-2\right).
```

The sign pattern is rigid:

- $\Delta_t=0$ gives a negative term;
- $\Delta_t=1$ gives a zero term;
- $\Delta_t\ge2$ gives a positive term.

Thus all remaining difficulty is a weighted repayment problem: positive
surplus terms must dominate zero-return losses.

## Zero Returns

A zero return is a time $t$, $1\le t<u$, with $\Delta_t=0$.  Since both
summands in

```math
\Delta_t=(S_{q+t}-S_q)+(S_r-S_{r+t})
```

are nonnegative, this is equivalent to the simultaneous extremal return

```math
S_{q+t}=S_q=\min S,
\qquad
S_{r+t}=S_r=\max S.
```

Let

```math
0=a_0<a_1<\cdots<a_{\ell-1}<u,
\qquad
a_\ell=u
```

be the zero-return chain, including endpoints.

If there are no zero returns, then every term in the target sum is
nonnegative.  If a nonbalanced necklace had $\Delta_t\le1$ for every
$1\le t<u$, the tight-corridor / balanced-word characterization forces the
necklace to be cyclically balanced.  Therefore every zero-free nonbalanced
necklace has at least one $\Delta_t\ge2$, and hence $A_q-2A_r>0$.

The only unresolved case is mixed:

```math
\exists t:\Delta_t=0,
\qquad
\exists s:\Delta_s\ge2.
```

## Refined Main Open Lemma

The remaining proof debt can be stated as a single positivity lemma.

**Zero-Return Chain Positivity Lemma.**  Let $g$ be a nonbalanced
positive-multiplier gap necklace.  Let $(q,r)$ be a plateau-optimized
centered-walk extremal pair.  Let

```math
0=a_0<a_1<\cdots<a_{\ell-1}<u,
\qquad
a_\ell=u
```

be the zero-return chain.  Then

```math
A_q-2A_r>0,
```

equivalently

```math
\sum_{t=1}^{u-1}
W_t\left(2^{\Delta_t}-2\right)>0.
```

The better theorem-facing compression uses only exact blocks cut by the
zero-return chain.  Define

```math
I_j=\{a_j+1,\ldots,a_{j+1}-1\}
```

and

```math
C_j
=
\sum_{t\in I_j}
W_t(2^{\Delta_t}-2)
-
\mathbf{1}_{j\ge1}W_{a_j}.
```

Then

```math
A_q-2A_r=\sum_{j=0}^{\ell-1}C_j.
```

Equivalently, for $t=a_j+s$, set

```math
\widehat W_{j,s}
=
\frac{W_{a_j+s}}{W_{a_j}}
=
\left(\frac23\right)^s
2^{P_r(a_j+s)-P_r(a_j)}
```

and

```math
E_j
=
\sum_{s=1}^{a_{j+1}-a_j-1}
\widehat W_{j,s}
(2^{\Delta_{a_j+s}}-2).
```

Then

```math
C_j=W_{a_j}(E_j-\mathbf{1}_{j\ge1}),
```

and the open inequality becomes

```math
W_{a_0}E_0
+
\sum_{j=1}^{\ell-1}
W_{a_j}(E_j-1)
>0.
```

This is algebraically equivalent to the invariant sum, but it removes the
undefined chain-tail normalization.  Since $\Delta_t>0$ on every open interval
$I_j$, all internal contributions to $E_j$ are nonnegative, with positive
contribution exactly when $\Delta_t\ge2$.  The proof target is therefore:
weighted internal surplus exceeds weighted zero-return debt.  Pointwise
$C_j>0$ is likely too strong; existing chain-charging evidence already shows
that local repayment can fail even when global positivity holds.

## Shifted Zero-Return Pairs

For each zero return $a_j$, define shifted extremal roots

```math
q_j=q+a_j,
\qquad
r_j=r+a_j
\pmod u.
```

Because $a_j$ is a zero return,

```math
S_{q_j}=S_q=\min S,
\qquad
S_{r_j}=S_r=\max S.
```

Thus each $(q_j,r_j)$ is another simultaneous centered-walk extremal pair.
Plateau optimization of the original pair gives

```math
A_{q_j}\le A_q,
\qquad
A_{r_j}\ge A_r.
```

Define

```math
D_j=A_{q_j}-2A_{r_j}.
```

The next algebraic task is to express either the increments

```math
D_{j+1}-D_j
```

or the cumulative differences

```math
D_j-D_0
```

in terms of the block contributions $C_j$, together with any boundary
correction terms.  This is the natural place for plateau optimization to enter
the proof: if a zero-return block or chain is underfunded, the shifted
zero-return pair should expose a contradiction to the maximality of $A_q$ on
the minimum plateau or the minimality of $A_r$ on the maximum plateau.

A small computational probe indicates that the more direct identities around
\(D_j\) and the block contributions \(C_j\) are not the right primary route.
The useful next object is instead the exact shifted-root difference

```math
A_i-A_{i+a}
```

when \(i\) and \(i+a\) lie on the same centered-walk plateau.

## Shifted \(A\)-Difference Formula

Let \(i\) be any root and let \(1\le a<u\).  Write

```math
p=P_i(a),
\qquad
L=a+p.
```

Then

```math
P_{i+a}(s)=P_i(a+s)-p
\qquad
(0\le s\le u-a),
```

and, after wraparound,

```math
P_{i+a}(u-a+s)=z-p+P_i(s)
\qquad
(0\le s\le a).
```

Consequently

```math
A_{i+a}
=
\sum_{s=1}^{u-a}
2^{s+P_i(a+s)-p}3^{u-1-s}
+ 
\sum_{s=1}^{a-1}
2^{u-a+s+z-p+P_i(s)}3^{a-1-s}.
```

Equivalently, multiplying by \(2^p\),

```math
2^p A_{i+a}
=
\sum_{s=1}^{u-a}
2^{s+P_i(a+s)}3^{u-1-s}
+ 
2^{u-a+z}
\sum_{s=1}^{a-1}2^{s+P_i(s)}3^{a-1-s}.
```

Reindexing the first sum by \(t=a+s\) gives

```math
2^p A_{i+a}
=
\sum_{t=a+1}^{u}
2^{t-a+P_i(t)}3^{u-1-t+a}
+ 
2^{u-a+z}
\sum_{t=1}^{a-1}2^{t+P_i(t)}3^{a-1-t}.
```

Using \(P_i(u)=z\), the endpoint term \(t=u\) is

```math
2^{u-a+z}3^{a-1}.
```

Thus the difference \(A_i-2^pA_{i+a}\) is completely explicit in the
original root coordinates:

```math
A_i-2^pA_{i+a}
=
\sum_{t=1}^{a}
2^{t+P_i(t)}3^{u-1-t}
+ 
\sum_{t=a+1}^{u-1}
2^{t+P_i(t)}3^{u-1-t}
\left(1-\left(\frac32\right)^a\right)
-
2^{u-a+z}3^{a-1}
-
2^{u-a+z}
\sum_{t=1}^{a-1}2^{t+P_i(t)}3^{a-1-t}.
```

This is not yet sign-transparent.  Its value is that it is an exact formula,
not a heuristic block charge.  A mechanical verification pass caught an
earlier off-by-a-factor version of this line with coefficient
$1-3^a/4^a$; the reindexed first sum contributes the factor $(3/2)^a$.

For a zero-return shift \(a=a_j\), the plateau condition gives

```math
S_{i+a}=S_i,
\qquad
P_i(a)=\frac{az}{u}.
```

Therefore

```math
p=\frac{az}{u},
\qquad
L=a+p=\frac{an}{u}.
```

In particular, for the minimum-plateau roots \(q_j=q+a_j\), plateau
optimization gives

```math
A_q\ge A_{q_j}.
```

The exact shifted-root inequality to exploit is therefore

```math
A_q-A_{q_j}\ge0,
```

or equivalently

```math
2^{p_j}A_q-2^{p_j}A_{q_j}\ge (2^{p_j}-1)A_q,
\qquad
p_j=P_q(a_j)=\frac{a_jz}{u}.
```

The analogous maximum-plateau inequality is

```math
A_{r_j}-A_r\ge0,
\qquad
p_j=P_r(a_j)=\frac{a_jz}{u}.
```

The next proof attempt should therefore compare the two exact shifted
inequalities

```math
A_q-A_{q_j}\ge0,
\qquad
A_{r_j}-A_r\ge0
```

against the negative zero-return losses.  The computationally useful probe is
not whether \(D_j-D_0\) directly equals a partial block sum, but whether the
pair of plateau inequalities above forces enough weighted surplus inside the
open intervals \(I_j\) to repay the losses at the zero returns.

## Revised Next Algebraic Target

For each nontrivial zero return \(a_j\), derive and simplify the two exact
quantities

```math
A_q-A_{q+a_j},
\qquad
A_{r+a_j}-A_r.
```

Then test whether a positive linear combination

```math
\alpha_j(A_q-A_{q+a_j})+\eta_j(A_{r+a_j}-A_r)
```

has leading terms matching the zero-return debt

```math
W_{a_j}
```

and remaining terms matching internal surplus terms

```math
W_t(2^{\Delta_t}-2),
\qquad t\in I_j.
```

This is now the sharper route: use plateau optimization as two one-sided
shift inequalities, not as a direct monotonicity statement for
\(D_j=A_{q_j}-2A_{r_j}\).

## Shifted \(A\)-Formula Verification

The shifted formula is index-sensitive around the wrapped endpoint, so it was
checked mechanically in `tools/probe_shifted_a_identity.py`.

Smoke results:

| run | cases checked | displayed old-coefficient failures | corrected-coefficient failures |
|---|---:|---:|---:|
| `--max-uz 8` | 456 | 279 | 0 |
| `--max-uz 12` | 12192 | 9305 | 0 |
| `--max-uz 14` | 62924 | 50877 | 0 |

The first old-coefficient failure is row $(u,z)=(3,2)$, gap necklace
`(0,0,2)`, root `0`, shift `1`:

```math
\text{direct }(A_i-2^pA_{i+a})=-12,
\qquad
\text{old displayed value}=-9,
\qquad
\text{corrected value}=-12.
```

This confirms that the formula above is the verified version to simplify
further.

## Barrier-Coordinate Normalization

The next coordinate change separates the two distances from the extremal
centered-walk barriers.  Recall

```math
\Delta_t
=
(S_{q+t}-S_q)+(S_r-S_{r+t}).
```

Define

```math
h_t=S_{q+t}-S_q\ge0,
\qquad
k_t=S_r-S_{r+t}\ge0.
```

Then

```math
\Delta_t=h_t+k_t,
\qquad
P_r(t)=\frac{tz}{u}-k_t.
```

With

```math
B=3^{u-1},
\qquad
\lambda=\frac{2^{u+z}}{3^u}>1,
```

the weights become

```math
W_t
=
B\lambda^{t/u}2^{-k_t},
\qquad
W_t2^{\Delta_t}
=
B\lambda^{t/u}2^{h_t}.
```

Therefore

```math
A_q-2A_r
=
B\sum_{t=1}^{u-1}
\lambda^{t/u}
\left(2^{h_t}-2^{1-k_t}\right).
```

The mixed zero-return positivity target becomes

```math
\sum_{\Delta_t\ge2}
\lambda^{t/u}
\left(2^{h_t}-2^{1-k_t}\right)
>
\sum_{\Delta_t=0,\ t\ne0}
\lambda^{t/u}.
```

This form makes the debt exactly geometric: at a zero return
$h_t=k_t=0$, so the negative contribution is $-B\lambda^{t/u}$.

For a zero-return block $[a_j,a_{j+1}]$, define the intrinsic normalized block

```math
\mathcal C_j
=
\sum_{s=1}^{a_{j+1}-a_j-1}
\lambda^{s/u}
\left(
2^{h_{a_j+s}}-2^{1-k_{a_j+s}}
\right)
-
\mathbf{1}_{j\ge1}.
```

Then

```math
C_j=B\lambda^{a_j/u}\mathcal C_j.
```

This removes the trivial geometric scale and isolates the shape of the
excursion between zero returns.

## Barycentric Transport Lemma

The shifted-plateau inequalities give a second nonnegative profile

```math
Z_t
=
W_t(2^{\Delta_t}-1)
=
B\lambda^{t/u}
\left(2^{h_t}-2^{-k_t}\right).
```

**Barycentric Transport Lemma.**  Let $a$, $0<a<u$, be a nontrivial zero return
for a plateau-optimized extremal pair $(q,r)$.  Then

```math
\left(1-\lambda^{-a/u}\right)
\sum_{t>a}Z_t
\ge
\left(\lambda^{1-a/u}-1\right)
\sum_{t<a}Z_t,
```

equivalently

```math
\sum_{t>a}Z_t
\ge
\frac{\lambda-\lambda^{a/u}}{\lambda^{a/u}-1}
\sum_{t<a}Z_t.
```

Proof.  Since $a$ is a zero return,

```math
S_{q+a}=S_q=\min S,
\qquad
S_{r+a}=S_r=\max S.
```

Thus $q+a$ and $r+a$ are legal plateau roots.  Plateau optimization gives

```math
A_q\ge A_{q+a},
\qquad
A_r\le A_{r+a}.
```

Let $\eta=\lambda^{-a/u}$.  For the zero-return shift,

```math
P_q(a)=P_r(a)=\frac{az}{u}.
```

Using the verified shifted-$A$ identity, decompose

```math
A_i=L_i(a)+H_i(a)+U_i(a),
```

where

```math
L_i(a)=\sum_{t=1}^{a-1}T_i(t),
\qquad
H_i(a)=T_i(a),
\qquad
U_i(a)=\sum_{t=a+1}^{u-1}T_i(t).
```

The shifted identity gives

```math
A_{i+a}
=
\eta\bigl(U_i(a)+\lambda(B+L_i(a))\bigr).
```

Applying $A_q\ge A_{q+a}$ and $A_{r+a}\ge A_r$ gives

```math
(1-\eta)U_q-(\eta\lambda-1)L_q
\ge
\eta\lambda B-H_q,
```

and

```math
(1-\eta)U_r-(\eta\lambda-1)L_r
\le
\eta\lambda B-H_r.
```

At a zero return, $H_q=H_r$.  Subtracting yields

```math
(1-\eta)(U_q-U_r)
\ge
(\eta\lambda-1)(L_q-L_r).
```

Since $Z_t=T_q(t)-T_r(t)$,

```math
U_q-U_r=\sum_{t>a}Z_t,
\qquad
L_q-L_r=\sum_{t<a}Z_t.
```

This proves the transport inequality.

Equivalently, set

```math
\theta_t=\lambda^{t/u},
\qquad
c_t=\frac{\theta_t-1}{\lambda-1}.
```

For a zero return $a$, let

```math
T_Z=\sum_{t=1}^{u-1}Z_t,
\qquad
F_Z(a)=\sum_{t<a}Z_t.
```

Since $Z_a=0$ at a zero return, the transport inequality is exactly

```math
F_Z(a)\le c_aT_Z.
```

Define the barycentric slack

```math
\sigma_a=c_aT_Z-F_Z(a).
```

Then plateau optimization gives

```math
\sigma_a\ge0
```

for every nontrivial zero return.  The constants are therefore not fitted
parameters: $c_a$ is the affine coordinate of $\theta_a$ in the interval
$[1,\lambda]$, and $1-c_a=(\lambda-\theta_a)/(\lambda-1)$ is the complementary
endpoint distance.

This suggests a dual-certificate search: try to express the target margin as
active surplus plus a nonnegative combination of the slacks $\sigma_a$.  The
natural multiplier families to inspect are

```math
\gamma_a=\theta_a,\qquad
\gamma_a=\frac{1}{\theta_a-1},\qquad
\gamma_a=\frac{1}{\lambda-\theta_a},\qquad
\gamma_a=\frac{1}{(\theta_a-1)(\lambda-\theta_a)}.
```

## Barrier Probe Results

The barrier identities and transport constraints were checked numerically in
`tools/probe_local_ladder_barrier_coords.py`, with every margin cross-checked
against the exact integer value $(A_q-2A_r)/B$.

Smoke result for `--max-uz 18`:

| statistic | value |
|---|---:|
| rows | 35 |
| necklaces | 12670 |
| barrier identity errors above tolerance | 0 |
| nonpositive normalized margins | 0 |
| necklaces with negative $\mathcal C_j$ | 66 |
| transport inequality failures | 0 |
| barycentric $\sigma_a$ failures | 0 |

Interpretation: the barrier identity is validated on the small panel, the
global barrier margin remains positive, local normalized block positivity is
still false, and the proposed plateau transport / barycentric sigma inequality
survives the tested range.

## Active Repayment Reduction

The transport lemma controls the distribution of the $Z$-mass, but it is
homogeneous in $Z$ and therefore cannot by itself prove the scale inequality
$A_q-2A_r>0$.  Since

```math
Z_t=W_t(2^{\Delta_t}-1),
```

we have

```math
W_t(2^{\Delta_t}-2)=Z_t-W_t.
```

Thus

```math
A_q-2A_r
=
\sum_t Z_t-\sum_t W_t
=
A_q-A_r-A_r.
```

and the repayment condition is equivalently

```math
\sum_t Z_t>A_r,
\qquad
\text{or}\qquad
\frac{A_q}{A_r}>2.
```

However, neutral sites with $\Delta_t=1$ have $Z_t=W_t$ and contribute zero to
the target.  Define

```math
Z_+=\sum_{\Delta_t\ge2}Z_t,
\qquad
D_0=\sum_{\Delta_t=0,\ 0<t<u}W_t.
```

On active sites,

```math
W_t(2^{\Delta_t}-2)
=
\kappa_t Z_t,
\qquad
\kappa_t=\frac{2^{\Delta_t}-2}{2^{\Delta_t}-1}
\ge\frac23.
```

Therefore the crude sufficient repayment criterion is

```math
Z_+>\frac32D_0.
```

If this holds, then

```math
\sum_{\Delta_t\ge2}W_t(2^{\Delta_t}-2)
\ge
\frac23Z_+
>
D_0,
```

which proves the mixed zero-return repayment inequality.

The exact active repayment identity is

```math
\sum_{\Delta_t\ge2}
\frac{2^{\Delta_t}-2}{2^{\Delta_t}-1}Z_t
>
\sum_{\Delta_t=0,\ 0<t<u}W_t.
```

The barrier probe now records $Z_+$, neutral mass, $D_0$, effective
$\kappa_{\mathrm{eff}}$, and the crude margin $Z_+-3D_0/2$.  On the
`--max-uz 18` panel, the crude criterion has zero failures.

The same panel falsifies the stronger location-only geometric shortcut

```math
\sum_{\Delta_t\ge2}\lambda^{t/u}
>
2\sum_{\Delta_t=0,\ 0<t<u}\lambda^{t/u}.
```

The probe records

```math
M_{\mathrm{geo}}
=
\sum_{\Delta_t\ge2}\lambda^{t/u}
-
2\sum_{\Delta_t=0,\ 0<t<u}\lambda^{t/u},
```

and finds three failures on the unfiltered `--max-uz 18` panel.  The worst is
row $(8,8)$, `g=(0,2,0,2,0,2,0,2)`, where

```text
active_theta = 15.409236396890718
debt_W = 10.55692729766804
M_geo = -5.704618198445361
```

but the barrier-weighted crude repayment still holds:

```text
active_Z = 23.113854595336075
crude_active_margin = 7.278463648834016
A_q - 2A_r over B = 4.852309099222678
```

However, this witness is the repeated word $(0,2)^4$, hence it is not an
aperiodic necklace and belongs to the lower row $(2,2)$.  Filtering the same
`--max-uz 18` panel to aperiodic nonbalanced necklaces gives:

```text
aperiodic nonbalanced necklaces = 12582
geometric dominance failures = 0
crude active repayment failures = 0
```

So the current aperiodic-target signal is stronger than the unfiltered signal:
pure zero-return location geometry is false for repeated representatives in
higher rows, but it remains unfalsified on the tested aperiodic sample points.

This promotes the aperiodic geometric statement to the cleanest current
repayment target:

```math
\sum_{\Delta_t\ge2}\lambda^{t/u}
>
2\sum_{\Delta_t=0,\ 0<t<u}\lambda^{t/u}.
```

Indeed, on active sites $\Delta_t=h_t+k_t\ge2$ with $h_t,k_t\ge0$, so

```math
2^{h_t}-2^{-k_t}\ge\frac34.
```

Therefore

```math
Z_+
=
B\sum_{\Delta_t\ge2}
\lambda^{t/u}\left(2^{h_t}-2^{-k_t}\right)
\ge
\frac34B
\sum_{\Delta_t\ge2}\lambda^{t/u}.
```

If the aperiodic geometric dominance statement holds, then

```math
Z_+
>
\frac34B\cdot
2\sum_{\Delta_t=0,\ 0<t<u}\lambda^{t/u}
=
\frac32D_0.
```

Thus the aperiodic proof route can be sharpened to

```math
\text{aperiodic geometric dominance}
\Longrightarrow
Z_+>\frac32D_0
\Longrightarrow
A_q-2A_r>0.
```

The barrier-weighted repayment route remains the robust fallback for
unfiltered row representatives and for quotient/lift bookkeeping.

Equivalently, set

```math
\theta=\lambda^{1/u}.
```

Then the aperiodic geometric dominance target is the polynomial evaluation

```math
G(\theta)>0,
\qquad
G(x)=
\sum_{\Delta_t\ge2}x^t
-
2\sum_{\Delta_t=0,\ 0<t<u}x^t.
```

The path data are purely integral:

```math
\Delta_t=P_q(t)-P_r(t),
\qquad
\Delta_{t+1}-\Delta_t=g_{q+t}-g_{r+t},
\qquad
\Delta_0=\Delta_u=0,
\qquad
\Delta_t\ge0.
```

The next clean contrapositive target is:

```math
G(\theta)\le0
\Longrightarrow
g\text{ is an imprimitive cyclic word}.
```

The first derivative diagnostics are

```math
G(1)=
\#\{t:\Delta_t\ge2\}
-
2\#\{0<t<u:\Delta_t=0\},
```

and

```math
G'(1)=
\sum_{\Delta_t\ge2}t
-
2\sum_{\Delta_t=0,\ 0<t<u}t.
```

A quick `--max-uz 18` aperiodic check shows the unweighted multiplicity
shortcut is false, even though $G(\theta)>0$ survives:

```text
aperiodic cases with G(1) <= 0 = 116
aperiodic cases with G(1) < 0 = 56
aperiodic cases with G(1) = 0 and G'(1) <= 0 = 0
worst aperiodic G(theta) witness:
  row = (8,8)
  g = (0,1,2,0,2,1,0,2)
  G(theta) = 0.8797439414723378
  G(1) = -2
  G'(1) = -2
```

So the proof cannot rely only on active-count multiplicity, nor only on the
near-$x=1$ derivative test.  The actual value $\theta=\lambda^{1/u}$ and the
placement of active/zero terms are essential.

## Conditional Final Theorem

Assume the Zero-Return Chain Positivity Lemma.  Then every nonbalanced
positive-multiplier gap necklace admits an oriented adjacent unit transfer
$\tau$ such that

```math
R(\tau g)>R(g).
```

Equivalently,

```math
\min_i F_i(\tau g)>\min_i F_i(g),
\qquad
\min_i X_i(\tau g)>\min_i X_i(g).
```

Repeated local ascent terminates at the balanced mechanical necklace, the
unique fixed-row maximizer of the minimum formal cycle coordinate.

## Remaining Debts

- Prove aperiodic geometric dominance in the mixed zero-return case:
  $\sum_{\Delta_t\ge2}\lambda^{t/u}>
  2\sum_{\Delta_t=0,\ 0<t<u}\lambda^{t/u}$.  This now gives the cleanest
  route to crude active repayment for primitive necklaces in the aperiodic
  sense.
- Keep the proved family of $\sigma_a$ inequalities available as the likely
  input for geometric dominance, or as a fallback dual certificate for the
  barrier-weighted repayment margin.
- Separate aperiodic necklaces from repeated representatives.  The pure
  geometric dominance condition
  $\sum_{\Delta_t\ge2}\lambda^{t/u}>2\sum_{\Delta_t=0}\lambda^{t/u}$ has
  counterexamples in the unfiltered `--max-uz 18` panel, but the observed
  failures are periodic repeats belonging to lower row spaces; no failures
  appear after filtering to aperiodic nonbalanced necklaces in that panel.
- Treat local block positivity as falsified by the probe evidence:
  $\mathcal C_j<0$ occurs in the small-row panel.  The repayment mechanism is
  global, not pointwise blockwise.
- Search for explicit multiplier families in the barycentric coordinate
  $\theta=\lambda^{t/u}$, starting with
  $\theta_a$, $(\theta_a-1)^{-1}$, $(\lambda-\theta_a)^{-1}$, and
  $((\theta_a-1)(\lambda-\theta_a))^{-1}$.
- Separate aperiodic necklaces from imprimitive repeats.  Repeated necklaces
  should be projected to their primitive quotient row or handled by a lift
  lemma, not treated as new sample points for the aperiodic theorem.
- Keep plateau optimization explicit in every statement.  Arbitrary extremal
  root choices can create spurious failures.
- After the positivity lemma is proved, fold the coordinate bridge and the
  local-ascent conclusion into a concise theorem-facing proof.
