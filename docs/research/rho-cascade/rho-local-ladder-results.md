# Rho Local Ladder Results

This file condenses the useful proof-chain results from:

- `rho-local-ladder-proof-work.md`
- `rho-local-ladder-coordinate-bridge-work.md`
- `rho-local-ladder-plateau-cut-work.md`

It is not an exploratory ledger.  It records established results, exact
reductions, mechanically verified identities, falsified routes, and live
theorem targets that remain plausible parts of the full local-ladder proof.

## Standalone Context

The parity-word convention used in this repository is the accelerated
one-division Collatz branch system

```math
T_0(x)=\frac{x}{2},
\qquad
T_1(x)=\frac{3x+1}{2}.
```

Here the branch bit records the parity before the step: $0$ for the even
branch and $1$ for the odd branch.  Composing these branches along a binary
word $b=(b_0,\ldots,b_{n-1})$ gives an affine map

```math
T_b(x)=\frac{3^u x+\rho(b)}{2^n},
```

where $u=\sum_i b_i$.  This is the convention behind the fixed-row
$\rho$-geometry below.  The fully compressed odd-to-odd map
$(3x+1)/2^{v_2(3x+1)}$, where $v_2(m)$ is the largest $v$ with $2^v\mid m$,
is equivalent for odd trajectories, but it is not the primary notation used
for these parity-word rows.

A fixed row is normally indexed in this repository by $(n,u)$:

- $n$ is the parity-word length;
- $u$ is the number of one-bits / odd steps;
- $z=n-u$ is the number of zero-bits.

The notation $(u,z)$ is used below only as an equivalent gap-coordinate
reparameterization when it is useful to keep the number of gaps and total gap
mass visible.

The row multiplier is

```math
\lambda=\frac{2^n}{3^u}
=
\frac{2^{u+z}}{3^u}.
```

The positive-denominator / positive-multiplier regime is

```math
D(n,u)=2^n-3^u>0
\qquad
\Longleftrightarrow
\qquad
\lambda>1.
```

A row element is a cyclic binary word of length $n$ with $u$ ones.  In gap
coordinates it is encoded by

```math
g=(g_0,\ldots,g_{u-1}),
\qquad
g_i\ge0,
\qquad
\sum_i g_i=z,
```

where $g_i$ is the number of zeros after the $i$-th one.  A cyclic word is
**primitive** or **aperiodic** if it is not an exact repetition of a shorter
cyclic word.

For a rooted binary word with one positions $p_0<\cdots<p_{u-1}$, define
the cyclic numerator

```math
\rho
=
\sum_{t=0}^{u-1}2^{p_t}3^{u-1-t}.
```

For a gap vector rooted at $i$, this becomes

```math
F_i(g)
=
\sum_{t=0}^{u-1}
2^{t+P_i(t)}3^{u-1-t},
\qquad
P_i(t)=\sum_{h=0}^{t-1}g_{i+h}.
```

The row objective is the cyclic minimum

```math
R(g)=\min_i F_i(g).
```

The global row endpoint is the balanced mechanical necklace.  The local ladder
theorem seeks a local ascent step toward that endpoint.

**Primitive local-ladder target.**  For every primitive nonbalanced gap
necklace coming from a positive-denominator row $(n,u)$, there exists an
oriented unit transfer

```math
g_q\mapsto g_q-1,
\qquad
g_{q-1}\mapsto g_{q-1}+1
```

that strictly increases $R(g)$.  By the oriented-transfer reduction below,
it is enough to prove the slack inequality

```math
A_q>2\min_i A_i,
\qquad
A_i=F_i-3^{u-1},
```

for a suitable root $q$ with $g_q>0$.  The hard remaining case is the
primitive / aperiodic mixed zero-return case for a plateau-optimized extremal
pair.

Status labels:

- **Proved**: algebraic proof recorded in the work ledgers.
- **Verified identity**: algebraic identity with mechanical verification.
- **Computational evidence**: probe-supported, not a theorem.
- **Open target**: current proof obligation.
- **Falsified**: route rejected by proof or counterexample.

## Setting

Fix a standard row $(n,u)$ with positive denominator

```math
D(n,u)=2^n-3^u>0.
```

Set $z=n-u$.  In gap coordinates, a row element is

```math
g=(g_0,\ldots,g_{u-1}),
\qquad
g_i\ge0,
\qquad
\sum_i g_i=z.
```

For a root $i$, let

```math
P_i(t)=\sum_{h=0}^{t-1}g_{i+h},
\qquad
0\le t\le u,
```

with indices taken cyclically.  The rooted numerator is

```math
F_i(g)
=
\sum_{t=0}^{u-1}
2^{t+P_i(t)}3^{u-1-t}.
```

Set

```math
B=3^{u-1},
\qquad
A_i=F_i-B,
\qquad
D=D(n,u)=2^n-3^u=2^{u+z}-3^u.
```

The centered walk is

```math
S_0=0,
\qquad
S_{k+1}=S_k+g_k-\frac zu.
```

In the hard comparison, choose a plateau-optimized extremal pair

```math
q\in\arg\max_{S_i=\min S} A_i,
\qquad
r\in\arg\min_{S_i=\max S} A_i.
```

Define

```math
\Delta_t=P_q(t)-P_r(t),
\qquad
W_t=2^t3^{u-1-t}2^{P_r(t)}.
```

For this pair, $\Delta_t\ge0$ for $1\le t<u$.

---

## RLL-1: Rooted Numerator Is The $\rho$ Coordinate

For the one-bit word represented by the gap vector $g$, the rooted numerator
agrees with the shifted $\rho$ coordinate:

```math
F_i(g)=\rho_i(b(g)).
```

**Derivation.**  Expand the one-bit positions from the chosen root.  The gap
prefix $P_i(t)$ accounts for the zero blocks before the $t$-th one, giving the
same positional sum as the rooted $\rho$ formula.

**Status:** Proved.

---

## RLL-2: Adjacent-Root Recurrence

The rooted values satisfy

```math
2^{g_i+1}F_{i+1}=3F_i+D.
```

Equivalently, with $X_i=F_i/D$,

```math
2^{g_i+1}X_{i+1}=3X_i+1.
```

**Derivation.**  Shift the root from $i$ to $i+1$.  The first one-bit and the
$g_i$ zeros following it are removed from the front and reattached at the
cyclic end.  Collecting powers of $2$ and $3$ gives the displayed recurrence.

**Use in proof chain.**  This is the formal coordinate bridge between rooted
$\rho$ values and the affine orbit recurrence.

**Status:** Proved.

---

## RLL-3: Global Endpoint Is The Balanced Mechanical Necklace

If $r$ is a maximum of the centered walk, then

```math
P_r(t)
\le
\left\lfloor\frac{tz}{u}\right\rfloor
\qquad
1\le t<u.
```

Therefore

```math
R(g)=\min_i F_i(g)
\le
\sum_{t=0}^{u-1}
2^{t+\lfloor tz/u\rfloor}3^{u-1-t}.
```

The lower-mechanical balanced necklace attains equality.

**Derivation.**  Since

```math
P_r(t)
=
\frac{tz}{u}+S_{r+t}-S_r,
```

and $S_r=\max S$, the prefix bound follows.  The formula for $F_r$ is
monotone in all prefix sums.

**Use in proof chain.**  Identifies the global row maximizer; local ladder is
the finite ascent mechanism toward this endpoint.

**Status:** Proved.

---

## RLL-4: Oriented Transfer Lemma

If $g_q>0$ and one transfers one unit from $g_q$ to $g_{q-1}$, then

```math
F_q(g')=B+\frac{F_q(g)-B}{2},
```

and every other rooted value strictly increases.  Hence the transfer
strictly increases $R(g)=\min_iF_i(g)$ iff

```math
A_q(g)>2\min_i A_i(g).
```

**Derivation.**  At root $q$, the transfer moves the first one-bit one place
left, halving the excess over $B$.  At every other root, the same move shifts a
one-bit to a more valuable position in that rooted expansion, so the rooted
value increases.

**Use in proof chain.**  Reduces local ladder ascent to finding a root with
enough slack.

**Status:** Proved.

---

## RLL-5: Slack-Existence Reduction

The local-ladder theorem follows from:

```math
g\text{ nonbalanced}
\quad\Longrightarrow\quad
\exists q\text{ with }g_q>0
\text{ and }
A_q>2\min_iA_i.
```

For any $q\in\arg\min S$, $g_q>0$ in a nontrivial row.

**Derivation.**  The first statement is exactly RLL-4.  If $q$ is a centered
walk minimum, then $S_{q+1}-S_q=g_q-z/u\ge0$, so integrality gives $g_q\ge1$
when $z>0$.

**Status:** Proved.

---

## RLL-6: Extremal-Pair Weighted Difference

For an extremal pair $q\in\arg\min S$, $r\in\arg\max S$,

```math
A_q-2A_r
=
\sum_{t=1}^{u-1}
W_t(2^{\Delta_t}-2).
```

Terms with $\Delta_t=0$ are negative; terms with $\Delta_t=1$ vanish; terms
with $\Delta_t\ge2$ are positive.

**Derivation.**  Expand $A_q$ and $A_r$ in rooted-prefix form.  Since
$P_q(t)=P_r(t)+\Delta_t$, factor out $W_t$ in each term.

**Use in proof chain.**  If $A_q-2A_r>0$ for the plateau-optimized extremal
pair, then RLL-4 and RLL-5 give local-ladder ascent.

**Status:** Proved.

---

## RLL-7: Zero-Free Profile Closure

If

```math
\Delta_t\ge1
\qquad
1\le t<u,
```

and $g$ is nonbalanced, then

```math
A_q-2A_r>0.
```

**Derivation.**  In RLL-6 every term is nonnegative.  If all terms vanish,
then $\Delta_t=1$ for all $t$, which forces a balanced cyclic word by the
tight-corridor / zero-return structural argument.  A nonbalanced word must
therefore have some $\Delta_t\ge2$.

**Use in proof chain.**  The only hard case is the mixed zero-return case,
where some $\Delta_t=0$ and some $\Delta_t\ge2$.

**Status:** Proved.

---

## RLL-8: Coprime Row Closure

If $\gcd(u,z)=1$, then for an extremal pair

```math
\Delta_t\ge1
\qquad
1\le t<u.
```

Thus every nonbalanced necklace in a coprime row satisfies the local-ladder
slack inequality.

**Derivation.**  For $1\le t<u$, $tz/u$ is not integral, so

```math
P_q(t)\ge\left\lceil\frac{tz}{u}\right\rceil,
\qquad
P_r(t)\le\left\lfloor\frac{tz}{u}\right\rfloor,
```

and the ceiling/floor gap is exactly $1$.  Then RLL-7 applies.

**Status:** Proved.

---

## RLL-9: Repeated Necklaces Reduce To Primitive Quotients

If $g=h^m$ is a repeated necklace, then its centered walk, rooted profiles,
and zero-return structure are lifts of the lower-row primitive quotient $h$.
Such repeated representatives are not new primitive sample points; they belong
structurally to the lower row.

**Derivation.**  Prefix sums decompose into quotient-block sums plus a
geometric lift factor.  All cyclic profile data repeats with the quotient
period.

**Use in proof chain.**  The theorem-facing primitive / aperiodic target should
exclude exact repeats or handle them by projection to the primitive quotient.

**Status:** Proved as a structural reduction; the exact lifted slack formula
is also recorded in the proof-work ledger.

---

## RLL-10: Zero-Return Block Compression

Let

```math
0=a_0<a_1<\cdots<a_{\ell-1}<u,
\qquad
a_\ell=u
```

be the zero-return chain, so $\Delta_{a_j}=0$ for $0\le j<\ell$.  Define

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
\mathbf 1_{j\ge1}W_{a_j}.
```

Then

```math
A_q-2A_r=\sum_{j=0}^{\ell-1}C_j.
```

With

```math
\widehat W_{j,s}
=
\frac{W_{a_j+s}}{W_{a_j}},
\qquad
E_j
=
\sum_{s=1}^{a_{j+1}-a_j-1}
\widehat W_{j,s}(2^{\Delta_{a_j+s}}-2),
```

one has

```math
C_j=W_{a_j}(E_j-\mathbf 1_{j\ge1}).
```

**Derivation.**  Partition the exact sum RLL-6 into open zero-return
intervals and isolate the negative zero-return debt at noninitial returns.

**Use in proof chain.**  Gives a precise global debt/surplus ledger.

**Status:** Proved.  Pointwise positivity of the individual $C_j$ is
falsified; see RLL-F1.

---

## RLL-11: Shifted Zero-Return Pairs

For each zero return $a_j$,

```math
q_j=q+a_j,
\qquad
r_j=r+a_j
```

is again a simultaneous extremal pair:

```math
S_{q_j}=S_q=\min S,
\qquad
S_{r_j}=S_r=\max S.
```

Plateau optimization gives

```math
A_{q_j}\le A_q,
\qquad
A_{r_j}\ge A_r.
```

**Derivation.**  A zero return means $P_q(a_j)=P_r(a_j)$, equivalently the
centered walk returns simultaneously to the two extremal plateau levels.
The one-sided $A$ inequalities are exactly the plateau-optimization choice.

**Use in proof chain.**  This is the source of the transport inequalities.

**Status:** Proved.

---

## RLL-12: Shifted-$A$ Formula

For a zero-return shift $a$, set

```math
\eta=\lambda^{-a/u}.
```

For $i=q$ or $i=r$, the shifted rooted value satisfies

```math
A_{i+a}
=
\eta\bigl(U_i(a)+\lambda(B+L_i(a))\bigr),
```

where

```math
L_i(a)=\sum_{t=1}^{a-1}T_i(t),
\qquad
H_i(a)=T_i(a),
\qquad
U_i(a)=\sum_{t=a+1}^{u-1}T_i(t),
```

and $A_i=L_i(a)+H_i(a)+U_i(a)$.

**Derivation.**  Rotate the rooted $A_i$ sum by $a$.  Terms after $a$ become
the low tail; terms before $a$ wrap once and acquire the multiplier
$\lambda$; the zero-return condition supplies the matching endpoint exponent.

**Use in proof chain.**  Comparing this formula for $q$ and $r$ under
plateau optimization proves barycentric transport.

**Status:** Verified identity.  The displayed identity was also checked
mechanically against direct $A_i$ computation.

---

## RLL-13: Barycentric Transport Lemma

For each nontrivial zero return $a$, define

```math
Z_t=W_t(2^{\Delta_t}-1),
\qquad
T_Z=\sum_{t=1}^{u-1}Z_t,
\qquad
F_Z(a)=\sum_{t<a}Z_t.
```

Then plateau optimization implies

```math
F_Z(a)
\le
\frac{\lambda^{a/u}-1}{\lambda-1}T_Z.
```

Equivalently,

```math
\sigma_a
=
\frac{\lambda^{a/u}-1}{\lambda-1}
\sum_{t=1}^{u-1}Z_t
-
\sum_{t<a}Z_t
\ge0.
```

**Derivation.**  Apply RLL-12 to $q$ and $r$.  From
$A_q\ge A_{q+a}$ and $A_{r+a}\ge A_r$, subtract the two shifted inequalities.
At a zero return $T_q(a)=T_r(a)$, so boundary terms cancel and yield

```math
(1-\lambda^{-a/u})\sum_{t>a}Z_t
\ge
(\lambda^{1-a/u}-1)\sum_{t<a}Z_t.
```

Rewriting with $\theta_a=\lambda^{a/u}$ gives the barycentric form.

**Use in proof chain.**  This is the first place plateau optimization imposes
a distributional law on the surplus profile.

**Status:** Proved.

---

## RLL-14: Barrier-Coordinate Normalization

Let

```math
h_t=S_{q+t}-S_q,
\qquad
k_t=S_r-S_{r+t},
\qquad
\Delta_t=h_t+k_t.
```

Then

```math
\frac{A_q-2A_r}{B}
=
\sum_{t=1}^{u-1}
\lambda^{t/u}
\left(2^{h_t}-2^{1-k_t}\right).
```

The active $Z$-mass can be written as

```math
Z_t
=
B\lambda^{t/u}\left(2^{h_t}-2^{-k_t}\right).
```

**Derivation.**  Substitute
$P_r(t)=tz/u-k_t$ and $P_q(t)=tz/u+h_t$ into RLL-6, then factor
$B\lambda^{t/u}$.

**Use in proof chain.**  Converts the exact slack into geometric weights and
height terms.

**Status:** Proved / mechanically checked by barrier-coordinate probes.

---

## RLL-15: Active Repayment Reduction

The target $A_q-2A_r>0$ is equivalent to positive repayment of zero-return
debt by active surplus.  A sufficient support-level condition is:

```math
\sum_{\Delta_t\ge2}\theta^t
>
2\sum_{\Delta_t=0,\ 0<t<u}\theta^t,
\qquad
\theta=\lambda^{1/u}.
```

Indeed, on active sites $\Delta_t\ge2$,

```math
Z_t
\ge
\frac34 B\theta^t,
```

so the geometric dominance inequality implies

```math
Z_+>\frac32D_0,
```

which implies $A_q-2A_r>0$.

**Derivation.**  The active-site bound uses the minimum active height
$\Delta_t=2$.  Rewrite the exact target as surplus $Z_t$ minus zero-return
debt and compare the weighted active support to the zero-return support.

**Use in proof chain.**  Reduces the mixed hard case to a support geometry
statement for primitive / aperiodic necklaces.

**Status:** Proved as a sufficient reduction.  The geometric dominance lemma
itself remains open.

---

## RLL-16: Aperiodic Geometric Dominance Target

Define

```math
G(x)
=
\sum_{\Delta_t\ge2}x^t
-
2\sum_{\Delta_t=0,\ 0<t<u}x^t.
```

The current central aperiodic target is:

```math
g\text{ primitive/aperiodic nonbalanced mixed}
\quad\Longrightarrow\quad
G(\theta)>0.
```

Equivalently, the contrapositive target is:

```math
G(\theta)\le0
\quad\Longrightarrow\quad
g\text{ imprimitive or nonlegal}.
```

**Important caveat.**  $G(1)>0$ and $G'(1)>0$ are false as general
requirements.  Primitive samples can have $G(1)<0$ and $G'(1)<0$ while
$G(\theta)>0$.  The actual row value $\theta=2^{1+z/u}/3$ is essential.

**Use in proof chain.**  Together with RLL-15, this would close the primitive
/ aperiodic mixed zero-return case.

**Status:** Open target with strong computational evidence.

---

## RLL-17: Corridor-Defect Coordinates

Define

```math
C_t=\mathbf 1_{\Delta_t>0},
\qquad
E_t=\Delta_t-C_t.
```

Then

```math
E_t\ge0,
\qquad
\Delta_t\ge2
\Longleftrightarrow
E_t\ge1.
```

With

```math
d_t=\Delta_{t+1}-\Delta_t,
\qquad
c_t=C_{t+1}-C_t,
\qquad
e_t=E_{t+1}-E_t,
```

one has

```math
d_t=c_t+e_t.
```

Since $d_t=g_{q+t}-g_{r+t}$, setting $\tau=r-q\pmod u$ gives the
word-geometry equation

```math
g_i-g_{i+\tau}=c_{i-q}+e_{i-q}.
```

**Derivation.**  The first identities are definitions.  Taking cyclic
differences of $\Delta=C+E$ gives $d=c+e$, and the prefix-difference relation
gives $d_t=g_{q+t}-g_{r+t}$.

**Use in proof chain.**  This is the current primary structural coordinate
system for proving RLL-16.

**Status:** Proved.

---

## RLL-18: Binary-$E$ Endpoint Formula

In the binary defect family $E_t\in\{0,1\}$, write active intervals as

```math
[b_\alpha,c_\alpha).
```

Then

```math
\sum_{E_t\ge1}\theta^t
=
\frac{1}{\theta-1}
\sum_\alpha(\theta^{c_\alpha}-\theta^{b_\alpha}).
```

The geometric dominance target becomes

```math
\sum_\alpha(\theta^{c_\alpha}-\theta^{b_\alpha})
>
2(\theta-1)
\sum_{j=1}^{\ell-1}\theta^{a_j}.
```

**Derivation.**  Sum each geometric interval:

```math
\sum_{t=b}^{c-1}\theta^t
=
\frac{\theta^c-\theta^b}{\theta-1}.
```

**Use in proof chain.**  Converts active support repayment into an endpoint
inequality.  Binary $E$ is the first serious structural family.

**Status:** Proved reduction.  The endpoint inequality remains open.

---

## RLL-19: Terminal-Full All-Active Cohomology

In the terminal-full all-active binary-$E$ subfamily, every nonempty
zero-return corridor is fully active.  Then

```math
\Delta_t=0
\text{ at zero returns},
\qquad
\Delta_t=2
\text{ in open corridors},
```

so

```math
d_t=2c_t
```

and hence

```math
g_i-g_{i+\tau}=2c_{i-q}.
```

Solutions have orbit-constant freedom:

```math
g_i=g_i^{(0)}+K_{\rho(i)}.
```

**Derivation.**  In this family, $E=C$, hence $e=c$ and RLL-17 gives
$d=c+e=2c$.  Solving the cyclic difference equation along $\tau$-orbits gives
one additive constant per orbit.

**Use in proof chain.**  Provides the first model family for the
plateau-realizable $K$ analysis.

**Status:** Proved.

---

## RLL-20: Plateau-Realizable $K$ Filter

Primitive $K$-lift alone is too weak.  The correct filter is
plateau-realizability: fixed $c,e,\tau$ solutions

```math
g_i=g_i^{(0)}+K_{\rho(i)}
```

must preserve zero-return equalities and plateau barriers:

```math
S_{q+a_j}=S_q,
\qquad
S_{r+a_j}=S_r,
\qquad
S_i\ge S_q,
\qquad
S_i\le S_r.
```

These are linear constraints in $K$.

**Derivation.**  For any interval $[a,b)$,

```math
S_b-S_a
=
\sum_{i=a}^{b-1}g_i-\frac{b-a}{u}z,
```

and both $g_i$ and $z$ are affine-linear in $K$.

**Computational result.**  In terminal-full all-active data:

- Exhaustive `--max-uz 18`: 140 $K$ candidates, 0 plateau-realizable
  primitive mixed candidates with $G(\theta)\le0$.
- Sample `--samples 10000`: 139 enumerated $K$ candidates, 0 such
  counterexamples, 2 large-simplex skips.

The false smaller primitive lift of the $(8,8)$ witness is rejected by the
plateau filter.

**Status:** Proved as a linear formulation; probe-supported as a filter.

---

## RLL-21: Return-Equality Subsystem

For terminal-full all-active cases, the first failed condition in every
enumerated false $K$-lift was the zero-return equality subsystem, not the
barriers or re-audit geometry.  Define

```math
\mathcal K_{\mathrm{return}}
=
\{K:S_{q+a_j}=S_q,\ S_{r+a_j}=S_r
\text{ for all zero returns }a_j\}.
```

For fixed orbit decomposition, write

```math
g_i=g_i^{(0)}+K_{\rho(i)},
\qquad
z=z_0+N\sum_\rho K_\rho,
\qquad
N=\frac{u}{m}.
```

For a zero return $a$ and root $x\in\{q,r\}$, the equality becomes

```math
\sum_\rho
\left(
N_\rho(x,x+a)-\frac{a}{m}
\right)K_\rho
=
-
\left(S^{(0)}_{x+a}-S^{(0)}_x\right).
```

Here $N_\rho(x,x+a)$ counts how many indices of $[x,x+a)$ lie in the
$\tau$-orbit $\rho$.

After translating so $q=0$, the $\tau$-orbits are residue classes modulo $m$.
Writing

```math
a=hm+s,
\qquad
0\le s<m,
```

the coefficient row is the centered cyclic interval indicator

```math
N_j(x,x+a)-\frac{a}{m}
=
\mathbf 1_{\{j\in I_m(x,s)\}}-\frac{s}{m}.
```

The $q$- and $r$-equations for the same zero return have the same coefficient
row, because $r=q+\tau$ preserves $\tau$-orbits.  Their right-hand sides agree
because

```math
\Delta_a
=
\bigl(S_{q+a}-S_q\bigr)
-
\bigl(S_{r+a}-S_r\bigr),
```

and $\Delta_a=0$.

**Derivation.**  Substitute the affine form of $g(K)$ and
$z(K)=z_0+N\sum_\rho K_\rho$ into

```math
S_{x+a}-S_x
=
\sum_{i=x}^{x+a-1}g_i-\frac au z.
```

**Computational result.**  Equality matrices in the terminal-full all-active
probe all have rational rank $m-1$:

- Exhaustive `--max-uz 18`: 7 matrices, ranks $1,1,2,1,3,3,2$ matching
  $m-1$, no observed equality failures.
- Sample `--samples 10000`: 5 matrices, ranks $11,1,47,1,4$ matching
  $m-1$, no observed equality failures.

The sharper residue-coverage probe found:

- Exhaustive `--max-uz 18`: 7 terminal-full all-active cases, 0 residue
  coverage failures, 0 rank prediction mismatches, 0 RHS consistency failures.
- Sample `--samples 10000`: 5 terminal-full all-active cases, 0 residue
  coverage failures, 0 rank prediction mismatches, 0 RHS consistency failures.

Since the all-ones vector is always in the kernel, rank $m-1$ means the
normalized $K$ pattern is fixed over the rationals by zero-return equalities
alone.

**Status:** Linear row reduction proved; residue coverage / full-rank
uniqueness is computational evidence and the current terminal-full theorem
target.

---

## Falsified Or Superseded Routes

### RLL-F1: Pointwise Local Block Positivity

The claim $C_j\ge0$ for every zero-return block is false, including after
primitive / aperiodic filtering.

**Consequence.**  Repayment is global, not pointwise block-local.

**Status:** Falsified.

### RLL-F2: Blanket Rooted Suffix Positivity

The claim that all rooted suffix cuts are positive is false.

**Consequence.**  The Layer 2 cut-point analogy transfers only as admissible
tight-cut compression, not as positivity for arbitrary suffixes.

**Status:** Falsified.

### RLL-F3: Equal Orbit Constants

The claim that plateau optimization forces all orbit constants $K_\rho$ equal
is false.

**Consequence.**  Orbit-constant freedom is real; the correct restriction is
plateau-realizability / return-equality, not equality of constants.

**Status:** Falsified.

### RLL-F4: Primitive $K$-Lift Alone

Primitive and positive-multiplier conditions alone do not filter out false
smaller $K$ choices.

**Consequence.**  Candidate $K$ values must preserve the audited
zero-return/plateau geometry.

**Status:** Falsified as a proof route.

---

## Current Proof Chain

The theorem-facing chain now looks like:

```text
RLL-4/RLL-5:
  local ladder follows from slack existence

RLL-6:
  slack reduces to A_q - 2A_r > 0

RLL-7/RLL-8:
  zero-free and coprime-row cases close

RLL-10/RLL-13/RLL-14:
  mixed zero-return case gets exact block, transport, and barrier coordinates

RLL-15/RLL-16:
  primitive/aperiodic mixed case reduces to G(theta)>0

RLL-17/RLL-18:
  corridor-defect and binary-E endpoint forms describe active support

RLL-19/RLL-21:
  terminal-full all-active model reduces to cohomology plus return-equality rank
```

The main open theorem is still RLL-16:

```math
G(\theta)>0
```

for primitive / aperiodic nonbalanced mixed necklaces.  The terminal-full
all-active branch has sharpened to a linear-algebra target: prove that the
return-equality matrix has rank $m-1$ in that family, and then exploit the
unique normalized $K$ pattern to prove $G(\theta)>0$.
