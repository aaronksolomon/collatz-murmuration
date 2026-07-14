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

The near-failure collector `tools/probe_aperiodic_geo_near_failures.py`
records the full $\Delta$ path, zero set, active set, and nearest-period
signature.  The exhaustive `--max-uz 18` collection confirms the smallest
current aperiodic margin is the row $(8,8)$ witness above, while a 10k
adversarial sample did not find a smaller positive $G(\theta)$.

The next algebraic route is to stop treating $G(\theta)>0$ as a black-box
support inequality and instead use the level-set structure of the path
$\Delta$.  Decompose the zero-return intervals into excursions.  Height-one
corridors, where $\Delta_t=1$ throughout the open interval, force the
increment differences

```math
\Delta_{t+1}-\Delta_t=g_{q+t}-g_{r+t}
```

to have all partial sums trapped in $\{0,1\}$.  Many such corridors should
force the shifted gap windows $g_{q+\cdot}$ and $g_{r+\cdot}$ to agree, hence
imprimitive structure.

In transport language, a failure of geometric dominance would make active
support sparse relative to zero returns.  The proved barycentric inequalities
$\sigma_a\ge0$ should then force most $Z$-mass onto neutral sites
$\Delta_t=1$, where

```math
(h_t,k_t)\in\{(1,0),(0,1)\}.
```

The sharpened target is therefore

```math
\text{barycentric transport}
+\text{ primitive }\Delta\text{-path}
\Longrightarrow
Z_+>\frac32D_0,
```

or contrapositively, excessive neutral/level-one corridor concentration forces
periodicity.

A more precise obstruction variable is the corridor defect.  Let

```math
d_t=\Delta_{t+1}-\Delta_t=g_{q+t}-g_{r+t},
\qquad
\tau=r-q\pmod u.
```

Height-one corridors have the rigid increment pattern

```math
+1,\ 0,\ldots,\ 0,\ -1.
```

Define the corridor skeleton $c_t$ by placing $+1$ at every zero-return
entrance and $-1$ at the last step before the next zero return, and set

```math
e_t=d_t-c_t,
\qquad
E_t=\sum_{s<t}e_s.
```

Then active sites are exactly the positive support of the cumulative active
defect within the corridor skeleton:

```math
\Delta_t\ge2
\Longleftrightarrow
E_t\ge1.
```

The current crux can be stated as:

```math
\sum_{E_t\ge1}\theta^t
\le
2\sum_{\Delta_t=0,\ 0<t<u}\theta^t
\Longrightarrow
g\text{ is imprimitive}.
```

The immediate closed subcase to formalize is $e_t\equiv0$, the pure corridor
skeleton case.  For data support, the next useful diagnostic is not a new
broad probe but adding $c_t$, $e_t$, and $E_t$ columns to the near-failure
collector.

Those columns are now collected in
`working_data/aperiodic_geo_corridor_defect_feed_20260710.md`.  For the
current best row $(8,8)$ witness, `E_positive_set` matches the active set
exactly: $[1,4,6,7]$.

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
  $\mathcal C_j<0$ occurs even after filtering to aperiodic nonbalanced mixed
  necklaces.  The repayment mechanism is global, not pointwise blockwise.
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

## Current Condensed Context

This is the single-file handoff for the current GPT proof round.  The target is
the $\rho$ local ladder for primitive necklaces, where "primitive" means
aperiodic as a cyclic gap word, not merely $\gcd(u,z)=1$.

The mixed zero-return case is the only remaining hard case.  Let $(q,r)$ be
the plateau-optimized extremal pair, and set

```math
\Delta_t=P_q(t)-P_r(t),
\qquad
\Delta_0=\Delta_u=0,
\qquad
\Delta_t\ge0.
```

The zero-return-free case is already closed.  In the mixed case, the current
repayment target is

```math
A_q-2A_r>0.
```

The proved barycentric transport lemma says that for every nontrivial zero
return $a$,

```math
F_Z(a)
\le
\frac{\lambda^{a/u}-1}{\lambda-1}T_Z,
```

or equivalently $\sigma_a\ge0$, where

```math
Z_t=W_t(2^{\Delta_t}-1),
\qquad
T_Z=\sum_{t=1}^{u-1}Z_t,
\qquad
F_Z(a)=\sum_{t<a}Z_t.
```

This transport law is derived from the verified shifted-$A$ identity plus
plateau optimization.  It should be treated as a proved support lemma.

The pointwise local block route is rejected.  Negative exact and normalized
block contributions occur even after filtering to aperiodic nonbalanced mixed
necklaces:

```math
C_j<0,
\qquad
\mathcal C_j<0.
```

Therefore the repayment mechanism is global, not local block positivity.

The clean active-repayment route is:

```math
\text{aperiodic geometric dominance}
\Longrightarrow
Z_+>\frac32D_0
\Longrightarrow
A_q-2A_r>0,
```

where

```math
Z_+=\sum_{\Delta_t\ge2}Z_t,
\qquad
D_0=\sum_{\Delta_t=0,\ 0<t<u}W_t.
```

Set $\theta=\lambda^{1/u}$.  The aperiodic geometric dominance target is

```math
G(\theta)>0,
\qquad
G(x)=
\sum_{\Delta_t\ge2}x^t
-
2\sum_{\Delta_t=0,\ 0<t<u}x^t.
```

Do not try to prove this from $G(1)>0$ or $G'(1)>0$ alone.  Aperiodic cases
can have

```math
G(1)<0,
\qquad
G'(1)<0,
\qquad
G(\theta)>0.
```

The model near-failure is row $(8,8)$ with
`g=[0,1,2,0,2,1,0,2]`, where

```text
G(theta) = 0.87974394147233781
G(1) = -2
G'(1) = -2
```

The current crux is the contrapositive rigidity statement:

```math
G(\theta)\le0
\Longrightarrow
g\text{ is imprimitive}.
```

The newest reduction replaces the coarse support view by the corridor-defect
view.  Define

```math
d_t=\Delta_{t+1}-\Delta_t=g_{q+t}-g_{r+t}.
```

Let $c_t$ be the height-one corridor skeleton increment: $+1$ at each
zero-return entrance, $-1$ at the last step before the next zero return, and
$0$ otherwise.  Define

```math
e_t=d_t-c_t,
\qquad
E_t=\sum_{s<t}e_s.
```

Degenerate consecutive zero-return intervals must be handled by cancellation:
if $a_{j+1}=a_j+1$, the interval has no open height-one corridor, and the
would-be $+1$ and $-1$ skeleton contributions occur on the same step and
cancel.  Thus such an empty interval contributes zero net corridor skeleton.

Inside the corridor skeleton, active sites are the positive support of the
cumulative defect:

```math
\Delta_t\ge2
\Longleftrightarrow
E_t\ge1.
```

So the current rigidity target is:

```math
\sum_{E_t\ge1}\theta^t
\le
2\sum_{\Delta_t=0,\ 0<t<u}\theta^t
\Longrightarrow
g\text{ is imprimitive}.
```

The immediate subcase to close is $e_t\equiv0$, the pure height-one corridor
skeleton case.  The next subcase is sparse $e_t$, where the cyclic difference
equation

```math
g_i-g_{i+\tau}=c_{i-q}+e_{i-q},
\qquad
\tau=r-q\pmod u,
```

should force periodicity when $E_t$ has too little positive support.

## Latest Data Run: Corridor-Defect Diagnostics

This file is the current single-file handoff for the $\rho$ local ladder
closure route.  The longer historical ledger remains
`rho-local-ladder-proof-work.md`, but the latest data needed for the current
crux is copied here so this note is self-contained.

The near-failure collector now records the corridor-defect objects

```math
d_t=\Delta_{t+1}-\Delta_t,
\qquad
c_t=\text{corridor skeleton increment},
\qquad
e_t=d_t-c_t,
\qquad
E_t=\sum_{s<t}e_s.
```

These appear in the CSV outputs as `d_path`, `c_skeleton`, `e_defect`,
`E_cumulative`, and `E_positive_set`.

Regenerated exhaustive `--max-uz 18` panel:

```text
accepted records = 629
geometric failures = 0
crude active failures = 0
exact margin failures = 0
G(1) < 0 cases = 56
G'(1) < 0 cases = 1
```

Best near-failure with corridor-defect data:

```text
row = (8,8)
g = [0,1,2,0,2,1,0,2]
theta = 4/3
G(theta) = 0.87974394147233781
G(1) = -2
G'(1) = -2
nearest period = 4
nearest period distance = 3

Delta = [0,2,0,0,2,0,2,2]
d     = [2,-2,0,2,-2,2,0,-2]
c     = [1,-1,0,1,-1,1,0,-1]
e     = [1,-1,0,1,-1,1,0,-1]
E     = [0,1,0,0,1,0,1,1]

Z = [2,3,5]
A = [1,4,6,7]
E_positive = [1,4,6,7]
```

The first few near-failures satisfy

```text
E_positive_set = active_set.
```

This supports the corridor-defect formulation directly: the active sites are
the positive support of cumulative defect $E_t$ relative to the height-one
corridor skeleton.

Adversarial sampled run with corridor columns:

```text
accepted records = 4853
attempts = 10257
geometric failures = 0
crude active failures = 0
exact margin failures = 0
G(1) < 0 cases = 200
G'(1) < 0 cases = 71
smallest sampled G(theta) = 1.4814814814814814
```

The sampled run did not beat the exhaustive row $(8,8)$ near-failure.

Concise feed artifact:

```text
working_data/aperiodic_geo_corridor_defect_feed_20260710.md
```

Current crux:

```math
\sum_{E_t\ge1}\theta^t
\le
2\sum_{\Delta_t=0,\ 0<t<u}\theta^t
\Longrightarrow
g\text{ is imprimitive}.
```

The immediate subcase is $e_t\equiv0$, the pure corridor skeleton case.  Then
$E_t\equiv0$, so there are no active sites; this falls under the already
closed tight-corridor / $\Delta_t\le1$ case rather than a primitive
nonbalanced mixed obstruction.  The next step after that is the sparse-defect
perturbation:
prove that too little positive support of $E_t$ forces the cyclic difference
equation

```math
g_i-g_{i+\tau}=c_{i-q}+e_{i-q}
```

into a periodic solution.

## Latest Algebraic Refinement: Corridor Indicator

The cleaner formulation is to define the corridor skeleton first as a site
indicator, not directly as a pulse sequence.  Let

```math
C_t=\mathbf 1_{\Delta_t>0}.
```

Equivalently, on each zero-return interval
$[a_j,a_{j+1}]$,

```math
C_t=
\begin{cases}
0, & \Delta_t=0,\\
1, & a_j<t<a_{j+1}.
\end{cases}
```

This automatically handles consecutive zero returns: if
$a_{j+1}=a_j+1$, the open interval is empty and contributes no corridor
segment.

Define the cumulative active defect by

```math
E_t=\Delta_t-C_t.
```

Then

```math
E_t\ge0,
\qquad
E_t=0
\Longleftrightarrow
\Delta_t\in\{0,1\},
```

and, most importantly,

```math
\Delta_t\ge2
\Longleftrightarrow
E_t\ge1.
```

Thus the active set is exactly

```math
\mathcal A=\{t:E_t\ge1\},
```

and geometric dominance becomes

```math
\sum_{E_t\ge1}\theta^t
>
2\sum_{\Delta_t=0,\ 0<t<u}\theta^t.
```

Now define the step increments

```math
d_t=\Delta_{t+1}-\Delta_t,
\qquad
c_t=C_{t+1}-C_t,
\qquad
e_t=E_{t+1}-E_t.
```

Since $\Delta_t=C_t+E_t$,

```math
d_t=c_t+e_t.
```

Together with $d_t=g_{q+t}-g_{r+t}$ and $\tau=r-q\pmod u$, this gives the
core cyclic difference equation

```math
g_i-g_{i+\tau}=c_{i-q}+e_{i-q}.
```

The pure corridor case is closed:

```math
e_t\equiv0
\Longrightarrow
E_t\equiv0
\Longrightarrow
\Delta_t=C_t\in\{0,1\}
\Longrightarrow
\text{already-closed tight-corridor case.}
```

The remaining obstruction is sparse positive $E$:

```math
e\not\equiv0,
\qquad
E_t\ge0,
\qquad
E_0=E_u=0,
\qquad
\sum_{E_t\ge1}\theta^t
\le
2\sum_{\Delta_t=0,\ 0<t<u}\theta^t.
```

The orbit-balance constraint from the cyclic difference equation is: for each
orbit $O$ of $i\mapsto i+\tau$,

```math
\sum_{i\in O}(c_{i-q}+e_{i-q})=0.
```

If $\gcd(\tau,u)=1$, this global balance is automatic, and the useful object
is the $\tau$-ordered cumulative sum

```math
Q_m=\sum_{s=0}^{m-1}(c_{i+s\tau-q}+e_{i+s\tau-q}),
\qquad
g_{i+m\tau}=g_i-Q_m.
```

If $\gcd(\tau,u)>1$, orbitwise balance is stronger: each shift orbit must
contain enough defect to repair the corridor skeleton imbalance on that orbit.

The next proof ladder is:

1. $E\equiv0$: closed by tight-corridor logic.
2. $E_t\in\{0,1\}$ for all $t$: next target.  Then $e_t=E_{t+1}-E_t$ is a
   disjoint collection of $+1,-1$ pulses, and $c+e$ is a superposition of two
   corridor-boundary measures.
3. General $E$: attempt induction on $\max_t E_t$ using level-set
   decomposition.

Current crux, in the cleanest form:

```math
\sum_{E_t\ge1}\theta^t
\le
2\sum_{\Delta_t=0,\ 0<t<u}\theta^t
\Longrightarrow
g\text{ is imprimitive}.
```

## Binary-$E$ Layer and Interval Endpoint Formula

The first nontrivial layer of the proof ladder is

```math
E_t\in\{0,1\}.
```

Then $\Delta_t\in\{0,1,2\}$, and active sites are exactly the sites where
$E_t=1$:

```math
\mathcal A=\{t:E_t=1\}.
```

Define the generating polynomials

```math
Z(x)=\sum_{\Delta_t=0,\ 0<t<u}x^t,
\qquad
E(x)=\sum_{E_t=1}x^t.
```

In this binary layer,

```math
G(x)=E(x)-2Z(x).
```

The defect derivative

```math
e_t=E_{t+1}-E_t
```

is a signed boundary measure of the active intervals.  If
$[b_\alpha,c_\alpha)$ are the maximal intervals on which $E_t=1$, then

```math
e_t=
\sum_\alpha\mathbf 1_{t=b_\alpha}
-
\sum_\alpha\mathbf 1_{t=c_\alpha}.
```

Each active interval lies inside a positive corridor
$(a_j,a_{j+1})$.  Hence

```math
E(\theta)
=
\sum_\alpha\sum_{t=b_\alpha}^{c_\alpha-1}\theta^t
=
\frac{1}{\theta-1}
\sum_\alpha(\theta^{c_\alpha}-\theta^{b_\alpha}).
```

Therefore binary-$E$ geometric dominance is equivalent to the endpoint
inequality

```math
\sum_\alpha(\theta^{c_\alpha}-\theta^{b_\alpha})
>
2(\theta-1)
\sum_{j=1}^{\ell-1}\theta^{a_j}.
```

This is the clean expression for the first nontrivial family.  It explains why
$G(1)<0$ can still be rescued: late active interval endpoints can dominate at
the actual row value $\theta=\lambda^{1/u}$.

Useful binary-$E$ subfamilies:

- isolated active spikes: $c_\alpha=b_\alpha+1$;
- terminal active intervals: $c_\alpha=a_{j+1}$ inside a corridor;
- initial active intervals: $b_\alpha=a_j+1$;
- one active interval per zero-return corridor.

The next target is the **binary-$E$ sparse interval rigidity lemma**:

```math
E_t\in\{0,1\},
\qquad
G(\theta)\le0
\Longrightarrow
g\text{ is imprimitive}.
```

The first subcase to try is isolated active spikes.  More generally, the next
data diagnostic should classify near-failures by
`E_max`, active interval count, active interval lengths, offsets from previous
zero return, offsets to next zero return, isolated spike count, terminal
interval count, and initial interval count.

## Binary-$E$ Interval Classification Data

The interval diagnostic was added to
`tools/probe_aperiodic_geo_near_failures.py` and run on both the exhaustive
small panel and a larger sample panel.  The tool now streams each accepted
record to CSV during execution and writes best-so-far snapshots to JSONL, so an
interrupted run keeps the records already seen.

Exhaustive panel:

```text
command:
uv run python tools/probe_aperiodic_geo_near_failures.py \
  --mode exhaustive \
  --max-uz 18 \
  --keep-top 100 \
  --progress-interval 100 \
  --output-csv working_data/aperiodic_geo_near_failures_exhaustive18_intervals_20260710.csv \
  --best-jsonl working_data/aperiodic_geo_near_failures_exhaustive18_intervals_best_20260710.jsonl \
  --output-md working_data/aperiodic_geo_near_failures_exhaustive18_intervals_20260710.md

accepted records: 629
attempts: 12670
geo failures: 0
crude failures: 0
exact failures: 0
G(1)<0 cases: 56
G'(1)<0 cases: 1
binary E cases: 114
E_max histogram: {1:114, 2:70, 3:208, 4:69, 5:111, 6:28, 7:26, 8:2, 9:1}
```

Sample panel:

```text
command:
uv run python tools/probe_aperiodic_geo_near_failures.py \
  --mode sample \
  --samples 10000 \
  --seed 2026071005 \
  --min-u 4 \
  --max-u 160 \
  --keep-top 200 \
  --progress-interval 500 \
  --output-csv working_data/aperiodic_geo_near_failures_sample10000_intervals_20260710.csv \
  --best-jsonl working_data/aperiodic_geo_near_failures_sample10000_intervals_best_20260710.jsonl \
  --output-md working_data/aperiodic_geo_near_failures_sample10000_intervals_20260710.md

accepted records: 4914
attempts: 10262
geo failures: 0
crude failures: 0
exact failures: 0
G(1)<0 cases: 206
G'(1)<0 cases: 82
binary E cases: 231
E_max histogram:
{1:231, 2:367, 3:2247, 4:335, 5:340, 6:314, 7:225, 8:212, 9:213,
 10:120, 11:104, 12:70, 13:50, 14:30, 15:18, 16:13, 17:9, 18:5,
 19:7, 20:2, 22:1, 23:1}
```

The sample panel did not beat the exhaustive near-failure.  The smallest
sampled value was $G(\theta)=1.4814814814814814$, while the exhaustive best
remains

```text
(u,z)=(8,8)
g=[0,1,2,0,2,1,0,2]
theta=4/3
G(theta)=0.87974394147233781
G(1)=-2
G'(1)=-2
Delta=[0,2,0,0,2,0,2,2]
E=[0,1,0,0,1,0,1,1]
zero returns: [0,2,3,5]
active intervals: [[1,2], [4,5], [6,8]]
active interval lengths: [1,1,2]
active start offsets: [1,1,1]
active end offsets: [0,0,0]
isolated spikes: 2
terminal intervals: 3
initial intervals: 3
endpoint jump lhs: 5.8680079256210904
endpoint debt rhs: 5.5747599451303129
```

The notable pattern is that all top near-failures in the exhaustive panel are
binary-$E$ cases.  The model witness has one active interval in each positive
corridor, every interval begins immediately after its left zero return and
ends at the next zero return, with two isolated spikes and one length-two
terminal interval.  This supports making the binary-$E$ interval endpoint
formula the next proof target before attempting the general $\max E$ induction.

## Binary-$E$ Corridor Length Data

The next diagnostic records the binary block decomposition by zero-return
corridors.  For $L_j=a_{j+1}-a_j$ and
$\mathcal I_j\subseteq\{1,\ldots,L_j-1\}$ defined by

```math
s\in\mathcal I_j
\Longleftrightarrow
E_{a_j+s}=1,
```

the probe now records

```math
B_j(\theta)
=
\sum_{s\in\mathcal I_j}\theta^s
-2\mathbf 1_{j\ge1},
\qquad
\theta^{a_j}B_j(\theta).
```

This directly tests the length-compensation picture:

```math
\sum_j\theta^{a_j}B_j(\theta)=G(\theta)>0.
```

The updated corridor runs wrote:

- `working_data/aperiodic_geo_near_failures_exhaustive18_corridors_20260710.csv`
- `working_data/aperiodic_geo_near_failures_exhaustive18_corridors_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_exhaustive18_corridors_20260710.md`
- `working_data/aperiodic_geo_near_failures_sample10000_corridors_20260710.csv`
- `working_data/aperiodic_geo_near_failures_sample10000_corridors_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_sample10000_corridors_20260710.md`

Exhaustive `--max-uz 18`:

```text
accepted records: 629
attempts: 12670
geo failures: 0
crude failures: 0
exact failures: 0
binary E cases: 114
all-terminal-full binary E cases: 18
top-20 all-terminal-full binary E cases: 7
binary E cases with positive short-corridor deficit: 54
top-20 binary E cases with positive short-corridor deficit: 8
```

Sample `--samples 10000 --seed 2026071006`:

```text
accepted records: 4869
attempts: 10224
geo failures: 0
crude failures: 0
exact failures: 0
binary E cases: 255
all-terminal-full binary E cases: 6
top-20 all-terminal-full binary E cases: 3
binary E cases with positive short-corridor deficit: 226
top-20 binary E cases with positive short-corridor deficit: 10
```

The exhaustive best remains the main model:

```text
(u,z)=(8,8)
g=[0,1,2,0,2,1,0,2]
theta=4/3
G(theta)=0.87974394147233781
G(1)=-2
G'(1)=-2
zero returns=[0,2,3,5,8]
corridor lengths=[2,1,2,3]
corridor occupancies=[[1], [], [1], [1,2]]
B coefficients=[4/3, -2, -2/3, 10/9]
weighted B terms=[1.3333333333333333, -3.5555555555555554,
                  -1.5802469135802466, 4.6822130772748025]
short corridor deficit=5.1358024691358022
long corridor surplus=6.0155464106081356
all active corridors terminal-full=true
```

This confirms the local length-threshold story in the model witness: the
length-two active corridors are locally negative after zero-return debt, while
the late length-three full corridor supplies the global surplus.  It also adds
a caveat: terminal-full active corridors are a strong subfamily but not the
whole binary-$E$ population.  The next proof split should therefore isolate
terminal-full binary-$E$ first, then handle partial interval occupancy.

## Terminal-Full Binary-$E$ Split

For the terminal-full binary-$E$ subfamily, assume $E_t\in\{0,1\}$ and each
zero-return corridor $[a_j,a_{j+1}]$, $L_j=a_{j+1}-a_j$, is either inactive

```math
E_{a_j+s}=0
\qquad(1\le s<L_j),
```

or whole-open active

```math
E_{a_j+s}=1
\qquad(1\le s<L_j).
```

Let $\varepsilon_j=1$ for active corridors and $0$ for inactive corridors.
Then

```math
G(\theta)
=
\sum_j\theta^{a_j}
\left(
\varepsilon_j\sum_{s=1}^{L_j-1}\theta^s
-2\mathbf 1_{j\ge1}
\right)
=
\sum_j\theta^{a_j}B_j(\theta).
```

This gives a sharp local classification:

- $L_j=1$: empty open corridor; if $j\ge1$, $B_j=-2$.
- active $L_j=2$: $B_j=\theta-2<0$ for $1<\theta<2$.
- active $L_j=3$: $B_j=\theta+\theta^2-2=(\theta-1)(\theta+2)>0$.
- active $L_j\ge3$: positive, with
  $B_j\ge(\theta-1)(\theta+2)$.
- inactive $j\ge1$: $B_j=-2$.

Thus the dangerous terminal-full corridors are precisely inactive corridors,
empty later corridors, and active length-two corridors.  A sufficient crude
repayment condition is

```math
(\theta-1)(\theta+2)
\sum_{\substack{j:\varepsilon_j=1\\ L_j\ge3}}\theta^{a_j}
>
(2-\theta)
\sum_{\substack{j:\varepsilon_j=1\\ L_j=2}}\theta^{a_j}
+
2
\sum_{\substack{j\ge1\\ \varepsilon_j=0}}\theta^{a_j}.
```

The structural payoff is stronger than the inequality.  In terminal-full
binary-$E$, every nonempty corridor is flat:

```math
\Delta_t=
\begin{cases}
1, & \text{inactive corridor interior},\\
2, & \text{active corridor interior}.
\end{cases}
```

Therefore the increment sequence $d_t=\Delta_{t+1}-\Delta_t$ is supported
only on corridor boundaries.  Equivalently, with $\tau=r-q\pmod u$,

```math
g_i-g_{i+\tau}=d_{i-q},
```

and the two shifted gap windows agree at every non-boundary interior index.
This puts direct periodicity pressure on terminal-full profiles: if the
boundary pattern is sparse or repeated along $\tau$-orbits, $g$ is forced
toward imprimitive structure.

The useful one-for-one short/long active comparison is:

```math
\theta^{a_k-a_j}
>
\frac{2-\theta}{\theta+\theta^2-2}
=
\frac{2-\theta}{(\theta-1)(\theta+2)}.
```

For $\theta>\sqrt5-1$ this ratio is $<1$, so any later active corridor with
$L_k\ge3$ repays one earlier active $L_j=2$ deficit.  In row terms this is

```math
\frac zu>\log_2(3(\sqrt5-1))-1\approx0.88997.
```

The near-failure $(u,z)=(8,8)$ lies in this favorable range.  Inactive
corridors remain the larger obstruction: at $\theta=4/3$, a length-three
active corridor repays an earlier inactive corridor only after a separation
$a_k-a_j\ge3$.

The resulting proof split is:

1. **All-active terminal-full.** Every nonempty corridor is active.  Then
   $d_t=2c_t$, so
   ```math
   g_i-g_{i+\tau}=2c_{i-q}.
   ```
   The data is essentially the zero-return set; prove primitive profiles have
   $G(\theta)>0$ or else the zero-set boundary pulse is periodic.
2. **Terminal-full with inactive corridors.** Inactive corridors contribute
   the large deficits $B_j=-2$; prove they force later long active repayment
   or imprimitive repetition.
3. **Terminal-full short/long active compensation.** For
   $\theta>\sqrt5-1$, later active $L\ge3$ corridors repay earlier active
   $L=2$ deficits one-for-one.

Current best next target:

```math
\textbf{Terminal-Full All-Active Lemma.}
```

Assume terminal-full binary-$E$, every nonempty zero-return corridor is active,
and $g$ is primitive.  Then $G(\theta)>0$.  The proof should use
$d_t=2c_t$ and the shifted gap equation
$g_i-g_{i+\tau}=2c_{i-q}$.

## All-Active Terminal-Full Orbit Split

The terminal-full data should not be treated as representative of all
binary-$E$: it is a clean first subfamily only.  In the current panels,
terminal-full binary-$E$ appears rarely:

```text
exhaustive: 18 / 114 binary-E cases
sample:      6 / 255 binary-E cases
```

For the model witness, the positive terms are not only the late length-three
corridor.  The first corridor also contributes debt-free surplus:

```text
L=[2,1,2,3]
I=[{1}, {}, {1}, {1,2}]
B(theta=4/3)=[4/3, -2, -2/3, 10/9]
theta^{a_j}B_j=[1.3333, -3.5556, -1.5802, 4.6822]
```

So in the all-active terminal-full branch, keep the rooted $j=0$ term
separate.  Define

```math
\Phi_L(\theta)
=
\sum_{s=1}^{L-1}\theta^s
=
\frac{\theta^L-\theta}{\theta-1}.
```

Then all-active terminal-full gives the exact rooted identity

```math
G(\theta)
=
\Phi_{L_0}(\theta)
+
\sum_{j=1}^{\ell-1}
\theta^{a_j}
\bigl(\Phi_{L_j}(\theta)-2\bigr).
```

For $j\ge1$,

```math
\Phi_{L_j}<2
\Longleftrightarrow
L_j\le2,
\qquad
\Phi_{L_j}>2
\Longleftrightarrow
L_j\ge3,
```

since $\theta>1$.  Thus all-active terminal-full reduces to a rooted weighted
short-versus-long corridor inequality:

```math
\sum_{j:L_j\ge3}
\theta^{a_j}\bigl(\Phi_{L_j}-2\bigr)
+
\Phi_{L_0}
>
\sum_{j\ge1:L_j\le2}
\theta^{a_j}\bigl(2-\Phi_{L_j}\bigr).
```

This purely length-based inequality is unlikely to hold without the primitive
shift constraint: one can place many late short deficits after early surplus.
The proof must use the all-active shifted gap equation.

In all-active terminal-full,

```math
\Delta_t=
\begin{cases}
0, & t=a_j,\\
2, & a_j<t<a_{j+1},
\end{cases}
\qquad
d_t=2(C_{t+1}-C_t)=2c_t,
```

so

```math
g_i-g_{i+\tau}=2c_{i-q},
\qquad
\tau=r-q\pmod u.
```

Hence $g_i=g_{i+\tau}$ away from zero-return boundary indices.  The next
proof split is orbit-theoretic:

1. **$\gcd(\tau,u)>1$.**  The shift has multiple orbits.  On each orbit,
   ```math
   \sum_{i\in O}2c_{i-q}=0.
   ```
   Each orbit must contain balanced entrance and exit pulses.  Sparse boundary
   support plus orbitwise balance should force repeated boundary placement,
   hence imprimitive structure.
2. **$\gcd(\tau,u)=1$.**  There is one orbit, so total balance is automatic.
   Use the cumulative walk
   ```math
   Q_m=\sum_{s=0}^{m-1}2c_{i+s\tau-q},
   \qquad
   g_{i+m\tau}=g_i-Q_m.
   ```
   Here $Q_m$ is a boundary-pulse walk with jumps $\pm2$.  Nonnegativity of
   $g$ and the prescribed cyclic sum constrain the walk, but this is likely
   the harder all-active case.

Practical ladder for the all-active terminal-full proof:

1. prove the rooted $\Phi_L$ identity for $G(\theta)$;
2. prove $d_t=2c_t$ and $g_i-g_{i+\tau}=2c_{i-q}$;
3. close the $\gcd(\tau,u)>1$ orbitwise-balance subcase first;
4. then attack the coprime case through the cumulative walk $Q_m$.

## Terminal-Full Orbit-Constant Probe

The all-active terminal-full derivation exposed the cohomology equation

```math
g-T_\tau g=2c,
\qquad
T_\tau g_i=g_{i+\tau}.
```

Orbit balance is necessary:

```math
\sum_{t\in O}c_t=0
```

on every $\tau$-orbit, but it does not determine the orbit constants.  The
probe was extended to record, for terminal-full all-active cases:

```text
tau
gcd(tau,u)
zero returns
corridor lengths L_j
orbit base constants K_rho
orbit c-sums
orbit walk min/max
cohomology residual max for g_i-g_{i+tau}=2c_{i-q}
```

Outputs:

- `working_data/aperiodic_geo_near_failures_exhaustive18_orbit_constants_20260710.csv`
- `working_data/aperiodic_geo_near_failures_exhaustive18_orbit_constants_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_exhaustive18_orbit_constants_20260710.md`
- `working_data/aperiodic_geo_near_failures_sample10000_orbit_constants_20260710.csv`
- `working_data/aperiodic_geo_near_failures_sample10000_orbit_constants_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_sample10000_orbit_constants_20260710.md`

Corrected exhaustive `--max-uz 18` results:

```text
accepted records: 629
binary E cases: 114
terminal-full all-active cases: 7
terminal-full all-active unequal orbit constants: 7
terminal-full all-active gcd(tau,u) histogram: {2:3, 3:2, 4:2}
cohomology residual max histogram on terminal-full all-active: {0:7}
geo/crude/exact failures: 0/0/0
```

Corrected sample `--samples 10000 --seed 2026071007` results:

```text
accepted records: 4811
binary E cases: 218
terminal-full all-active cases: 6
terminal-full all-active unequal orbit constants: 6
terminal-full all-active gcd(tau,u) histogram: {2:2, 3:1, 4:1, 6:1, 57:1}
cohomology residual max histogram on terminal-full all-active: {0:6}
geo/crude/exact failures: 0/0/0
```

The model witness:

```text
(u,z)=(8,8)
g=[0,1,2,0,2,1,0,2]
tau=4
gcd(tau,u)=4
L=[2,1,2,3]
orbit base constants=[0,1,2,0]
orbit c-sums=[0,0,0,0]
orbit walk mins=[-2,0,0,-2]
orbit walk maxs=[0,0,2,0]
orbit constants all equal=false
cohomology residual max=0
G(theta)=0.87974394147233781
```

This is a useful negative signal: the proposed
**Orbit-Constant Plateau Lemma** in the form “plateau optimization forces all
$K_\rho$ equal” is false on the observed terminal-full all-active cases.  The
cohomology equation is exact, orbit balance holds, but primitive aperiodic
witnesses retain unequal orbit constants.  The all-active terminal-full proof
therefore cannot close by forcing equal constants.  It must use the rooted
length inequality, nonnegativity/row-sum constraints on the orbit constants,
or the exact $(h_t,k_t)$ barrier split.

## Terminal-Full $K$-Spread Check

The orbit-constant probe was extended to record the proposed confirmation
diagnostics:

```text
sum K
min K
max K
spread K
z/u
theta
G(theta)
nearest period of K
nearest period of c
nearest period of g
```

Outputs:

- `working_data/aperiodic_geo_near_failures_exhaustive18_kspread_20260710.csv`
- `working_data/aperiodic_geo_near_failures_exhaustive18_kspread_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_exhaustive18_kspread_20260710.md`
- `working_data/aperiodic_geo_near_failures_sample10000_kspread_20260710.csv`
- `working_data/aperiodic_geo_near_failures_sample10000_kspread_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_sample10000_kspread_20260710.md`

Exhaustive `--max-uz 18` terminal-full all-active rows:

```text
count: 7
average K-spread: 1.1428571428571428
average z/u: 1.5714285714285714
average theta: 2.2857142857142856
smallest G(theta): 0.8797439414723378
```

The smallest exhaustive rows are:

```text
(8,8):  z/u=1, theta=4/3, G=0.8797439414723378,
        L=[2,1,2,3], K=[0,1,2,0], K-spread=2,
        K nearest period=1 distance=2,
        c nearest period=4 distance=3,
        g nearest period=4 distance=3.

(4,4):  z/u=1, theta=4/3, G=1.4814814814814814,
        L=[1,3], K=[0,1], K-spread=1,
        K/c/g nearest-period distances all 1.

(6,6):  z/u=1, theta=4/3, G=3.522633744855968,
        L=[1,1,4], K=[0,1,1], K-spread=1.
```

Sample `--samples 10000 --seed 2026071008` terminal-full all-active rows:

```text
count: 5
average K-spread: 1
average z/u: 1.4
average theta: 1.8666666666666665
smallest G(theta): 1.4814814814814814
```

The sample rows have $K$-spread $1$ throughout.  Large $z/u$ rows have very
large $G(\theta)$, as expected, but the data does not support a simple
``$K$ nonperiodic implies large $z/u$'' principle.  The more precise read is:
near-failure terminal-full all-active cases occur at small row ratio
($z/u=1$, $\theta=4/3$), have small $K$-spread, and are near-periodic in
$K$, $c$, and $g$.  This supports a bounded/simplex or near-periodicity
rigidity route rather than a direct spread-implies-large-$\theta$ route.

## Orbit-Minimal Lift Probe

The next proposed lift was tested by normalizing the cohomology solution
orbitwise.  For each $\tau$-orbit, set the minimum of the particular solution
to zero, so

```math
g=g^{(0)}+K_{\rho(i)},
\qquad
K_\rho\ge0,
```

and

```math
z=z_0+N\sum_\rho K_\rho,
\qquad
\theta=\theta_0\,2^{(\sum K_\rho)/m}.
```

The probe now records:

```text
orbit-minimal K
sum K
z0
theta0
theta0 * 2^(sumK/m)
minimum primitive sumK among enumerated K choices
G at that minimum primitive sumK
counts/examples for smaller K choices
```

The simplex enumeration is exact for small cases and skipped when
$\binom{\sum K+m}{m}>200000$.

Outputs:

- `working_data/aperiodic_geo_near_failures_exhaustive18_klift_20260710.csv`
- `working_data/aperiodic_geo_near_failures_exhaustive18_klift_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_exhaustive18_klift_20260710.md`
- `working_data/aperiodic_geo_near_failures_sample10000_klift_20260710.csv`
- `working_data/aperiodic_geo_near_failures_sample10000_klift_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_sample10000_klift_20260710.md`

Exhaustive terminal-full all-active results:

```text
count: 7
simplex enumerations skipped: 0
observed sumK equals minimum primitive sumK: 0 / 7
```

For the model witness:

```text
(u,z)=(8,8)
L=[2,1,2,3]
observed theta=4/3
observed G(theta)=0.8797439414723378
base constants=[0,1,2,0]
orbit-minimal K=[0,1,0,0]
sumK=1
z0=6
theta0=1.121195220338286
theta0 * 2^(sumK/m)=4/3
minimum primitive sumK=0
G(theta at minimum primitive sumK)=-1.9613639799349816
smaller primitive positive-multiplier choices: 1
example smaller K=[0,0,0,0],
g=[0,0,2,0,2,0,0,2],
theta=1.121195220338286,
G(theta)=-1.9613639799349816.
```

Sample terminal-full all-active results:

```text
count: 3
simplex enumerations skipped: 1
observed sumK equals minimum primitive sumK: 0 / 2 enumerated
```

Interpretation: the orbit-minimal lift identity is correct, but the proposed
primitive-lift lemma is too weak as stated.  Primitive, and even primitive
positive-multiplier, smaller-$K$ choices can exist with $G(\theta)<0$.
The missing condition is stronger: smaller $K$ choices must preserve the
audited plateau/local-ladder structure, in particular the same simultaneous
extremal zero-return/terminal-full all-active profile.  The next target should
be a **plateau-realizable primitive lift lemma**, not merely a primitive lift
lemma.

## Layer-2 Cut-Point Analogy and Suffix Probe

The Layer 2 centered-walk proof suggests a useful method transfer: replace a
global positivity check by a rooted cut/maximin suffix check.  In Layer 2, the
endpoint-root set is where the centered walk is tight, and binary compression
reduces the fence check to those cut points.  The rho-local objects are
different, but the analogous terminal-full quantity is

```math
\Phi_{L_0}
+
\sum_{j=p}^{\ell-1}\theta^{a_j}
\bigl(\Phi_{L_j}-2\bigr),
```

or, in the recorded block terms, the rooted free term plus a suffix beginning
at cut $p$.

The probe was extended to record:

```text
rooted suffix values
rooted suffix minimum
argmin cut
number of nonpositive suffix cuts
whether all rooted suffix cuts are positive
```

Outputs:

- `working_data/aperiodic_geo_near_failures_exhaustive18_cutpoints_20260710.csv`
- `working_data/aperiodic_geo_near_failures_exhaustive18_cutpoints_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_exhaustive18_cutpoints_20260710.md`
- `working_data/aperiodic_geo_near_failures_sample10000_cutpoints_20260710.csv`
- `working_data/aperiodic_geo_near_failures_sample10000_cutpoints_best_20260710.jsonl`
- `working_data/aperiodic_geo_near_failures_sample10000_cutpoints_20260710.md`

Exhaustive `--max-uz 18`:

```text
terminal-full all-active cases: 7
terminal-full all-active with all rooted suffix cuts positive: 1
binary-E cases: 114
binary-E with all rooted suffix cuts positive: 7
```

The model witness is the unique terminal-full all-active case in the exhaustive
panel with all rooted suffix cuts positive:

```text
(u,z)=(8,8)
terms=[1.3333333333333333, -3.5555555555555554,
       -1.5802469135802466, 4.6822130772748025]
rooted suffix values=[0.8797439414723338, 4.435299497027889,
                      6.0155464106081356, 1.3333333333333333]
rooted suffix min=0.8797439414723338
argmin cut=1
nonpositive suffix cuts=0
```

Sample `--samples 10000 --seed 2026071010`:

```text
terminal-full all-active cases: 5
terminal-full all-active with all rooted suffix cuts positive: 0
binary-E cases: 241
binary-E with all rooted suffix cuts positive: 2
```

Interpretation: the Layer 2 cut-point technique does carry conceptually, but
not as the blanket lemma "all rooted suffix cuts are positive."  Most
terminal-full all-active cases have a zero rooted suffix at the final cut when
the rooted corridor has no free surplus.  The useful transfer is instead:
identify the tight cut(s), then prove repayment only at the relevant
plateau-realizable cuts.  This supports combining cut-point compression with
the plateau-realizable $K$-polytope rather than relying on a pure suffix
positivity invariant.

## Plateau-Realizable Rooted Cut System

The current simplification is to merge the corridor, defect, cohomology,
suffix-cut, and $K$-freedom data into one object: a plateau-realizable rooted
cut system.  The key correction is that not every rooted suffix cut is
structurally legal.  The relevant cuts are the zero-return shifts $a_j$ for
which $(q+a_j,r+a_j)$ remains a simultaneous extremal pair:

```math
S_{q+a_j}=S_q,
\qquad
S_{r+a_j}=S_r.
```

Thus the cut-point analogy from Layer 2 should be used as admissible
cut compression, not as a blanket suffix-positivity claim.

The preferred primary coordinates remain:

```math
C_t=\mathbf 1_{\Delta_t>0},
\qquad
E_t=\Delta_t-C_t,
```

so $E_t\ge0$ and $\Delta_t\ge2$ exactly when $E_t\ge1$.  With

```math
d_t=\Delta_{t+1}-\Delta_t,
\qquad
c_t=C_{t+1}-C_t,
\qquad
e_t=E_{t+1}-E_t,
```

the word-geometry equation is

```math
g_i-g_{i+\tau}=c_{i-q}+e_{i-q},
\qquad
\tau=r-q\pmod u.
```

For binary $E$, the endpoint form is still the clean theorem target:

```math
\sum_\alpha(\theta^{c_\alpha}-\theta^{b_\alpha})
>
2(\theta-1)\sum_{j=1}^{\ell-1}\theta^{a_j}.
```

Terminal-full all-active remains a model subfamily, where the equation reduces
to

```math
g-T_\tau g=2c.
```

The useful lesson from that subfamily is not equality of orbit constants.
Unequal $K_\rho$ are real, and primitive alone is too weak a filter.  The next
formal object should be the plateau-realizable $K$-polytope.  For fixed
$c,e,\tau$, write

```math
g_i=g_i^{(0)}+K_{\rho(i)}.
```

Then impose the zero-return equalities and plateau barrier inequalities:

```math
S_{q+a_j}=S_q,
\qquad
S_{r+a_j}=S_r,
\qquad
S_i\ge S_q,
\qquad
S_i\le S_r.
```

Since differences $S_b-S_a$ are linear in $g$ and $z$, these become linear
constraints in $K$.  The next proof/probe target is therefore:

```math
K\in\mathcal K_{\mathrm{plateau}}
\Longrightarrow
G(\theta)>0,
```

or contrapositively, $G(\theta)\le0$ should force the plateau-realizable
$K$-polytope to contain only imprimitive or otherwise nonlegal realizations.
