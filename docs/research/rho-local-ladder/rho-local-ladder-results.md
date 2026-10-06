# Rho Local Ladder Results

Notation repair (2026-07-17): the odd-step zero-gap word is written
$\boldsymbol\gamma=(\gamma_i)_i$, and its minimum rooted numerator is
$\rho_{\min}([\boldsymbol\gamma])$. Earlier RLL work notes and archived result
citations use $g=(g_i)_i$ and $R(g)$ for the same objects. The symbols $g_j$
and $R_j$ are reserved for the closure gap and cylinder residue.
The local-ladder shifted numerator is now
$\widetilde F_i=F_i-3^{u-1}$; earlier RLL sources use $A_i$ for this quantity,
but $A_i$ is reserved in current IA notation for the mechanical rooted
numerator.

This file condenses the useful proof-chain results from:

- `rho-local-ladder-proof-work.md`
- `rho-local-ladder-coordinate-bridge-work.md`
- `rho-local-ladder-plateau-cut-work.md`

It is not an exploratory ledger.  It records established results, exact
reductions, identities, falsified routes, and live theorem targets that remain
plausible parts of the full local-ladder proof.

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
\Lambda_{n,u}=\frac{2^n}{3^u}
=
\frac{2^{u+z}}{3^u}.
```

The positive-denominator / positive-multiplier regime is

```math
D(n,u)=2^n-3^u>0
\qquad
\Longleftrightarrow
\qquad
\Lambda_{n,u}>1.
```

A row element is a cyclic binary word of length $n$ with $u$ ones.  In gap
coordinates it is encoded by

```math
\boldsymbol\gamma=(\gamma_0,\ldots,\gamma_{u-1}),
\qquad
\gamma_i\ge0,
\qquad
\sum_i \gamma_i=z,
```

where $\gamma_i$ is the number of zeros after the $i$-th one.  A cyclic word is
**primitive** or **aperiodic** if it is not an exact repetition of a shorter
cyclic word.

For a cyclic gap word $\boldsymbol\gamma$, define its repetition index

```math
\operatorname{rep}(\boldsymbol\gamma)
=
\max\{k\ge1:\boldsymbol\gamma=v^k\text{ for some cyclic word }v\}.
```

If $\operatorname{rep}(\boldsymbol\gamma)=k>1$, then $\boldsymbol\gamma$ is imprimitive and its primitive root
$v$ lies in the lower row

```math
\left(\frac uk,\frac zk\right).
```

The theorem-facing row class is therefore

```math
\mathcal W^{\mathrm{prim}}_{u,z}
=
\left\{
\boldsymbol\gamma:
|\boldsymbol\gamma|=u,\
\sum_i \gamma_i=z,\
\boldsymbol\gamma\text{ primitive, mixed, and nonbalanced}
\right\}.
```

Imprimitive realizations are discharged by primitive-root descent.

For a rooted binary word with one positions $p_0<\cdots<p_{u-1}$, define
the cyclic numerator

```math
\rho
=
\sum_{t=0}^{u-1}2^{p_t}3^{u-1-t}.
```

For a gap vector rooted at $i$, this becomes

```math
F_i(\boldsymbol\gamma)
=
\sum_{t=0}^{u-1}
2^{t+P_i(t)}3^{u-1-t},
\qquad
P_i(t)=\sum_{h=0}^{t-1}\gamma_{i+h}.
```

The row objective is the cyclic minimum

```math
\rho_{\min}([\boldsymbol\gamma])=\min_i F_i(\boldsymbol\gamma).
```

The global row endpoint is the balanced mechanical necklace.  The local ladder
theorem seeks a local ascent step toward that endpoint.

**Primitive local-ladder target.**  For every primitive nonbalanced gap
necklace coming from a positive-denominator row $(n,u)$, there exists an
oriented unit transfer

```math
\gamma_q\mapsto \gamma_q-1,
\qquad
\gamma_{q-1}\mapsto \gamma_{q-1}+1
```

that strictly increases $\rho_{\min}([\boldsymbol\gamma])$.  By the oriented-transfer reduction below,
it is enough to prove the slack inequality

```math
\widetilde F_q>2\min_i \widetilde F_i,
\qquad
\widetilde F_i=F_i-3^{u-1},
```

for a suitable root $q$ with $\gamma_q>0$.  The hard remaining case is the
primitive / aperiodic mixed zero-return case for a plateau-optimized extremal
pair.

Status labels:

- **Proved**: algebraic proof recorded in the work ledgers.
- **Open target**: current proof obligation.
- **Falsified**: route rejected by proof or counterexample.

## Setting

Fix a standard row $(n,u)$ with positive denominator

```math
D(n,u)=2^n-3^u>0.
```

Set $z=n-u$.  In gap coordinates, a row element is

```math
\boldsymbol\gamma=(\gamma_0,\ldots,\gamma_{u-1}),
\qquad
\gamma_i\ge0,
\qquad
\sum_i \gamma_i=z.
```

For a root $i$, let

```math
P_i(t)=\sum_{h=0}^{t-1}\gamma_{i+h},
\qquad
0\le t\le u,
```

with indices taken cyclically.  The rooted numerator is

```math
F_i(\boldsymbol\gamma)
=
\sum_{t=0}^{u-1}
2^{t+P_i(t)}3^{u-1-t}.
```

Set

```math
B=3^{u-1},
\qquad
\widetilde F_i=F_i-B,
\qquad
D=D(n,u)=2^n-3^u=2^{u+z}-3^u.
```

The centered walk is

```math
S_0=0,
\qquad
S_{k+1}=S_k+\gamma_k-\frac zu.
```

In the hard comparison, choose a plateau-optimized extremal pair

```math
q\in\arg\max_{S_i=\min S} \widetilde F_i,
\qquad
r\in\arg\min_{S_i=\max S} \widetilde F_i.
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

For the one-bit word represented by the gap vector $\boldsymbol\gamma$, the rooted numerator
agrees with the shifted $\rho$ coordinate:

```math
F_i(\boldsymbol\gamma)=\rho_i(b(\boldsymbol\gamma)).
```

**Derivation.**  Expand the one-bit positions from the chosen root.  The gap
prefix $P_i(t)$ accounts for the zero blocks before the $t$-th one, giving the
same positional sum as the rooted $\rho$ formula.

**Status:** Proved.

---

## RLL-2: Adjacent-Root Recurrence

The rooted values satisfy

```math
2^{\gamma_i+1}F_{i+1}=3F_i+D.
```

Equivalently, with $X_i=F_i/D$,

```math
2^{\gamma_i+1}X_{i+1}=3X_i+1.
```

**Derivation.**  Shift the root from $i$ to $i+1$.  The first one-bit and the
$\gamma_i$ zeros following it are removed from the front and reattached at the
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
\rho_{\min}([\boldsymbol\gamma])=\min_i F_i(\boldsymbol\gamma)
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

If $\gamma_q>0$ and one transfers one unit from $\gamma_q$ to $\gamma_{q-1}$, then

```math
F_q(\boldsymbol\gamma')=B+\frac{F_q(\boldsymbol\gamma)-B}{2},
```

and every other rooted value strictly increases.  Hence the transfer
strictly increases $\rho_{\min}([\boldsymbol\gamma])=\min_iF_i(\boldsymbol\gamma)$ iff

```math
\widetilde F_q(\boldsymbol\gamma)>2\min_i \widetilde F_i(\boldsymbol\gamma).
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
\boldsymbol\gamma\text{ nonbalanced}
\quad\Longrightarrow\quad
\exists q\text{ with }\gamma_q>0
\text{ and }
\widetilde F_q>2\min_i\widetilde F_i.
```

For any $q\in\arg\min S$, $\gamma_q>0$ in a nontrivial row.

**Derivation.**  The first statement is exactly RLL-4.  If $q$ is a centered
walk minimum, then $S_{q+1}-S_q=\gamma_q-z/u\ge0$, so integrality gives $\gamma_q\ge1$
when $z>0$.

**Status:** Proved.

---

## RLL-6: Extremal-Pair Weighted Difference

For an extremal pair $q\in\arg\min S$, $r\in\arg\max S$,

```math
\widetilde F_q-2\widetilde F_r
=
\sum_{t=1}^{u-1}
W_t(2^{\Delta_t}-2).
```

Terms with $\Delta_t=0$ are negative; terms with $\Delta_t=1$ vanish; terms
with $\Delta_t\ge2$ are positive.

**Derivation.**  Expand $\widetilde F_q$ and $\widetilde F_r$ in rooted-prefix form.  Since
$P_q(t)=P_r(t)+\Delta_t$, factor out $W_t$ in each term.

**Use in proof chain.**  If $\widetilde F_q-2\widetilde F_r>0$ for the plateau-optimized extremal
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

and $\boldsymbol\gamma$ is nonbalanced, then

```math
\widetilde F_q-2\widetilde F_r>0.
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

If $\boldsymbol\gamma=h^m$ is a repeated necklace, or more generally
$m=\operatorname{rep}(\boldsymbol\gamma)>1$, then its primitive root $h$ has row data

```math
u(h)=\frac{u(\boldsymbol\gamma)}m,
\qquad
z(h)=\frac{z(\boldsymbol\gamma)}m.
```

The centered walk, rooted profiles, and zero-return structure of $\boldsymbol\gamma$ are lifts
of this lower-row primitive quotient.  Such repeated representatives are not
new primitive cases at row $(u,z)$.

**Derivation.**  Prefix sums decompose into quotient-block sums plus a
geometric lift factor.  All cyclic profiles repeat with the quotient period,
and the row data scales by the repetition index.

**Use in proof chain.**  The theorem-facing primitive / aperiodic target should
exclude exact repeats.  Any imprimitive branch in the plateau-cut proof is
completed by projection to the primitive quotient row.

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
\widetilde F_q-2\widetilde F_r=\sum_{j=0}^{\ell-1}C_j.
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
\widetilde F_{q_j}\le \widetilde F_q,
\qquad
\widetilde F_{r_j}\ge \widetilde F_r.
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
\eta=\Lambda_{n,u}^{-a/u}.
```

For $i=q$ or $i=r$, the shifted rooted value satisfies

```math
A_{i+a}
=
\eta\bigl(U_i(a)+\Lambda_{n,u}(B+L_i(a))\bigr),
```

where

```math
L_i(a)=\sum_{t=1}^{a-1}T_i(t),
\qquad
H_i(a)=T_i(a),
\qquad
U_i(a)=\sum_{t=a+1}^{u-1}T_i(t),
```

and $\widetilde F_i=L_i(a)+H_i(a)+U_i(a)$.

**Derivation.**  Rotate the rooted $\widetilde F_i$ sum by $a$.  Terms after $a$ become
the low tail; terms before $a$ wrap once and acquire the multiplier
$\Lambda_{n,u}$; the zero-return condition supplies the matching endpoint exponent.

**Use in proof chain.**  Comparing this formula for $q$ and $r$ under
plateau optimization proves barycentric transport.

**Status:** Identity.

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
\frac{\Lambda_{n,u}^{a/u}-1}{\Lambda_{n,u}-1}T_Z.
```

Equivalently,

```math
\sigma_a
=
\frac{\Lambda_{n,u}^{a/u}-1}{\Lambda_{n,u}-1}
\sum_{t=1}^{u-1}Z_t
-
\sum_{t<a}Z_t
\ge0.
```

**Derivation.**  Apply RLL-12 to $q$ and $r$.  From
$\widetilde F_q\ge \widetilde F_{q+a}$ and $\widetilde F_{r+a}\ge \widetilde F_r$, subtract the two shifted inequalities.
At a zero return $T_q(a)=T_r(a)$, so boundary terms cancel and yield

```math
(1-\Lambda_{n,u}^{-a/u})\sum_{t>a}Z_t
\ge
(\Lambda_{n,u}^{1-a/u}-1)\sum_{t<a}Z_t.
```

Rewriting with $\theta_a=\Lambda_{n,u}^{a/u}$ gives the barycentric form.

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
\frac{\widetilde F_q-2\widetilde F_r}{B}
=
\sum_{t=1}^{u-1}
\Lambda_{n,u}^{t/u}
\left(2^{h_t}-2^{1-k_t}\right).
```

The active $Z$-mass can be written as

```math
Z_t
=
B\Lambda_{n,u}^{t/u}\left(2^{h_t}-2^{-k_t}\right).
```

**Derivation.**  Substitute
$P_r(t)=tz/u-k_t$ and $P_q(t)=tz/u+h_t$ into RLL-6, then factor
$B\Lambda_{n,u}^{t/u}$.

**Use in proof chain.**  Converts the exact slack into geometric weights and
height terms.

**Status:** Proved.

---

## RLL-15: Active Repayment Reduction

The target $\widetilde F_q-2\widetilde F_r>0$ is equivalent to positive repayment of zero-return
debt by active surplus.  A sufficient support-level condition is:

```math
\sum_{\Delta_t\ge2}\theta^t
>
2\sum_{\Delta_t=0,\ 0<t<u}\theta^t,
\qquad
\theta=\Lambda_{n,u}^{1/u}.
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

which implies $\widetilde F_q-2\widetilde F_r>0$.

**Derivation.**  The active-site bound uses the minimum active height
$\Delta_t=2$.  Rewrite the exact target as surplus $Z_t$ minus zero-return
debt and compare the weighted active support to the zero-return support.

**Use in proof chain.**  Reduces the mixed hard case to a support geometry
statement for primitive / aperiodic necklaces.

**Status:** Proved as a sufficient reduction.  The universal geometric
dominance lemma is false; see RLL-16/RLL-33.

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

The earlier proposed central aperiodic target was:

```math
\boldsymbol\gamma\text{ primitive/aperiodic nonbalanced mixed}
\quad\Longrightarrow\quad
G(\theta)>0.
```

Equivalently, the contrapositive target is:

```math
G(\theta)\le0
\quad\Longrightarrow\quad
\boldsymbol\gamma\text{ imprimitive or nonlegal}.
```

**Important caveat.**  The intended theorem must use the actual row value
$\theta=2^{1+z/u}/3$; it should not be weakened to conditions at $x=1$ such
as $G(1)>0$ or $G'(1)>0$.

**Correction.**  The universal statement is false.  RLL-33 gives a primitive
terminal-full $N=2$ witness with $G(4/3)<0$ but $\widetilde F_q-2\widetilde F_r>0$.  Thus
geometric dominance remains a useful sufficient criterion through RLL-15, but
it cannot be the full primitive mixed theorem.

**Use in proof chain.**  Use only as a sufficient support-level repayment
route.  Branches where support dominance fails must be closed by exact
weighted coordinates, as in RLL-33.

**Status:** Universal target falsified; sufficient reduction retained.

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

Since $d_t=\gamma_{q+t}-\gamma_{r+t}$, setting $\tau=r-q\pmod u$ gives the
word-geometry equation

```math
\gamma_i-\gamma_{i+\tau}=c_{i-q}+e_{i-q}.
```

**Derivation.**  The first identities are definitions.  Taking cyclic
differences of $\Delta=C+E$ gives $d=c+e$, and the prefix-difference relation
gives $d_t=\gamma_{q+t}-\gamma_{r+t}$.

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
\gamma_i-\gamma_{i+\tau}=2c_{i-q}.
```

Solutions have orbit-constant freedom:

```math
\gamma_i=\gamma_i^{(0)}+K_{\rho(i)}.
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
\gamma_i=\gamma_i^{(0)}+K_{\rho(i)}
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
\sum_{i=a}^{b-1}\gamma_i-\frac{b-a}{u}z,
```

and both $\gamma_i$ and $z$ are affine-linear in $K$.

**Status:** Proved as a linear formulation; use as a theorem-facing filter.

---

## RLL-21: Return-Equality Subsystem

For terminal-full all-active cases, isolate the zero-return equality subsystem
as the first theorem-facing filter on orbit constants.  Define

```math
\mathcal K_{\mathrm{return}}
=
\{K:S_{q+a_j}=S_q,\ S_{r+a_j}=S_r
\text{ for all zero returns }a_j\}.
```

For fixed orbit decomposition, write

```math
\gamma_i=\gamma_i^{(0)}+K_{\rho(i)},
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

**Derivation.**  Substitute the affine form of $\boldsymbol\gamma(K)$ and
$z(K)=z_0+N\sum_\rho K_\rho$ into

```math
S_{x+a}-S_x
=
\sum_{i=x}^{x+a-1}\gamma_i-\frac au z.
```

Since the all-ones vector is always in the kernel, rank $m-1$ means the
normalized $K$ pattern is fixed over the rationals by zero-return equalities
alone.

**Status:** Linear row reduction proved.  Residue coverage is supplied by
RLL-22 below.

## RLL-22: Terminal-Full Orbitwise Defect Conservation

In the terminal-full all-active subfamily, the residue-coverage statement in
RLL-21 follows from orbitwise conservation of total $\Delta$-defect.

Translate indices so that $q=0$, write $r=\tau$, and set

```math
H=S_r-S_q=S_\tau-S_0.
```

Using

```math
P_x(a)=S_{x+a}-S_x,
\qquad
\Delta_a=P_q(a)-P_r(a),
```

we have

```math
\Delta_a
=
(S_a-S_0)-(S_{a+\tau}-S_\tau)
=
H+S_a-S_{a+\tau}.
```

Let $m=\gcd(u,\tau)$, $N=u/m$, and

```math
\Gamma_s=\{s+k\tau:0\le k<N\}.
```

Then the $S$-terms telescope around each $\tau$-orbit:

```math
\sum_{a\in\Gamma_s}\Delta_a=NH.
```

In a terminal-full all-active case, $\Delta_a\in\{0,2\}$.  Therefore the
number

```math
p_s=\#\{a\in\Gamma_s:\Delta_a=2\}
```

satisfies $2p_s=NH$, so $p_s$ is independent of $s$.  Since $\Delta_0=0$,
the orbit $\Gamma_0$ is not fully positive.  Hence no $\tau$-orbit is fully
positive, and every residue class modulo $m$ contains a zero return:

```math
\{\Delta_a=0\}\bmod m=\mathbb Z/m\mathbb Z.
```

Combining this with RLL-21 gives $\operatorname{rank}M=m-1$ and normalized
uniqueness of the orbit-constant vector $K$ up to common translation in the
terminal-full all-active subfamily.

The optional strengthening $H=1$ is not needed for residue coverage.  If
$H=1$, then $p_s=N/2$, so each $\tau$-orbit has exactly half zero returns and
half positive phases.  A plausible route to proving this strengthening is to
show $H\in\mathbb Z$ from

```math
H
=
\sum_{i=q}^{r-1}\gamma_i-\frac{\tau z}{u},
```

because the orbit argument already gives $0<H<2$.

Writing $\tau=md$, $u=mN$, and $\gcd(d,N)=1$, this integrality is equivalent
to $N\mid z$.  A sufficient orbit-local strengthening is

```math
\sum_{k=0}^{N-1}\gamma_{s+k\tau}\equiv0\pmod N
```

for every $\tau$-orbit $\Gamma_s$.  An even sharper sufficient statement is
the half-period endpoint-separation criterion

```math
\text{terminal-full all-active}
\Longrightarrow
\tau=\frac u2.
```

Under this criterion $N=2$, and the conservation law immediately gives
$H=1$, half-zero / half-positive orbit balance, antipodal complementarity of
$C$, antisymmetry of $c$, and orbit-local gap-sum divisibility.

For hypothetical $N>2$, the adjacent-ladder complement identity is the relevant
theorem-facing obstruction.  With

```math
q'=q+2\tau,
\qquad
r'=q+\tau,
```

one has

```math
S_{r'}-S_{q'}=2-H,
\qquad
\Delta^{(q',r')}_a=2-\Delta^{(q,r)}_{a+\tau}.
```

Thus long-orbit terminal-full geometry creates proper interior rungs with
terminal-binary defect type.  Interior rungs are not contradictory by
themselves.  The remaining target is a global synchronization obstruction.

In the one-zero-per-orbit normal form, define the zero-transversal phase

```math
\zeta_s\in\mathbb Z/N\mathbb Z,
\qquad
\Delta_{s+\zeta_s\tau}=0.
```

The theorem-facing dichotomy is:

```math
N>2
\Longrightarrow
\left[
\operatorname{range}(B)\ge h
\right]
\quad\text{or}\quad
\left[
B\text{ constant and }\boldsymbol\gamma\text{ is imprimitive}
\right].
```

In the first branch,

```math
\operatorname{range}(S)
=H+\operatorname{range}(B)
\ge H+h=2>H,
```

so $q,r$ cannot be global plateau endpoints.  In the second branch,
primitive-root descent removes the imprimitive realization from the current
row.  Thus a primitive globally plateau-optimized terminal-full all-active
pair cannot have long $\tau$-orbits; the target conclusion is

```math
N=2,
\qquad
\tau=\frac u2,
\qquad
H=1.
```

**Status:** Orbitwise conservation and residue coverage are proved for the
terminal-full all-active subfamily.  The half-period endpoint-separation
criterion remains a theorem target, now reduced to the long-orbit primitive
dichotomy: global overshoot or imprimitive descent.

---

## RLL-23: Long-Orbit Baseline Coordinates

In the hypothetical terminal-full long-orbit normal form, assume

```math
N=\frac{u}{m}>2,
\qquad
m=\gcd(u,\tau),
\qquad
H=2-\frac2N,
\qquad
h=\frac2N.
```

Each $\tau$-orbit has exactly one zero return.  Writing its zero-transversal
phase as $\zeta_s$, the orbit-column profile is modeled by

```math
S_{s+k\tau}=B_s+hL(k-\zeta_s),
```

where $B_s$ is the canonical column floor and $L$ is the common sawtooth
ladder profile.

The baseline transitions define a canonical integer sequence

```math
n_s
:=
\frac{B_{s+1}-B_s+z/u}{h}.
```

Equivalently,

```math
B_{s+1}-B_s
=
h\left(n_s-\frac{z}{2m}\right),
\qquad
\sum_{s=0}^{m-1}n_s=\frac z2.
```

Thus

```math
\frac{B_s-B_0}{h}
=
\sum_{j<s}
\left(n_j-\frac{z}{2m}\right).
```

The long-orbit obstruction can be phrased in these coordinates:

```math
B\text{ nonconstant}
\Longrightarrow
\operatorname{range}(S)=H+\operatorname{range}(B)\ge H+h=2,
```

under the relevant primitive / plateau arithmetic that forces
$\operatorname{range}(B)\ge h$.

**Derivation.**  The identity for $n_s$ is the unit-step equation between
neighboring residue columns, divided by $h=2/N$.  Cyclic summation of
$B_{s+1}-B_s$ gives $\sum_s n_s=z/2$.

**Use in proof chain.**  Replaces noncanonical lifted-$\zeta$ walks with a
canonical baseline walk.  The nonconstant-baseline branch of terminal-full
long-orbit exclusion is now a centered integer-walk range problem.

**Status:** Conditional exact reduction in the long-orbit normal form;
supported by the abstract long-orbit panels.  The remaining theorem debt is
to prove the range lower bound under the actual primitive plateau hypotheses.

---

## RLL-24: Ordinary Periods Act By Skew/Carry In Orbit Coordinates

Let

```math
u=mN,
\qquad
\tau=md,
\qquad
\gcd(d,N)=1,
```

and write each phase uniquely as

```math
i=s+k\tau,
\qquad
0\le s<m,\quad 0\le k<N.
```

For any ordinary translation period $p$, write

```math
p=a+mq,
\qquad
0\le a<m.
```

Then adding $p$ acts on orbit coordinates by

```math
(s,k)
\longmapsto
\left(
s+a\bmod m,\,
k+b_s\bmod N
\right),
```

where

```math
b_s
=
\left(q+\left\lfloor\frac{s+a}{m}\right\rfloor\right)d^{-1}
\pmod N.
```

The floor term is the residue-wrap carry.  Therefore ordinary periodicity is
not generally visible as a product-coordinate translation with constant
$b$.

For the constant-baseline branch, the empirically identified target identity is

```math
\zeta_{s+a}
\equiv
\zeta_s+b_s
\pmod N.
```

If such a nonzero $p<u$ exists, then the gap-column array is preserved by the
ordinary translation $p$, so $\boldsymbol\gamma$ is imprimitive.

**Derivation.**  Write
$s+a=(s+a\bmod m)+m\lfloor(s+a)/m\rfloor$ and compare
$s+k\tau+p$ with $(s+a\bmod m)+k'\tau$ modulo $u=mN$.

**Use in proof chain.**  Corrects the failed constant-baseline mechanisms:
raw affine symmetry of $\zeta$ and constant-$b$ column shifts are too strict.
The constant-baseline branch should prove existence of a nonzero skew/carry
period instead.

**Status:** The coordinate action formula is proved.  The carry-corrected
phase identity is a theorem target for the constant-baseline branch, supported
by the 28 abstract constant-$B$ nonconstant-$\zeta$ imprimitive rows.

---

## RLL-25: Zero-Transversal Stabilizer Formulation

In the long-orbit normal form, define the ordinary zero-return transversal by
the genuine simultaneous return condition

```math
Z
=
\{a\in\mathbb Z/u\mathbb Z:S_a=S_0,\ S_{a+\tau}=S_\tau\}.
```

In the one-zero-per-orbit phase notation this is equivalently

```math
Z
=
\{s+\zeta_s\tau\bmod u:s\in\mathbb Z/m\mathbb Z\}
\subseteq
\mathbb Z/u\mathbb Z.
```

It contains exactly one point from each coset of the subgroup generated by
$\tau$.  The carry-corrected phase identity from RLL-24 is equivalent to the
ordinary stabilizer statement

```math
Z+p=Z,
\qquad
0<p<u.
```

This is the cleaner form of the stabilizer descent mechanism.  The coordinate
carry is an artifact of expressing an ordinary translation in $(s,k)$
coordinates.

In terminal-full all-active form, this simultaneous-return set also satisfies

```math
\Delta_a=2(1-\mathbf 1_Z(a)).
```

Thus $Z+p=Z$ implies

```math
\Delta_{a+p}=\Delta_a.
```

Together with

```math
\Delta_{a+1}-\Delta_a
=
\gamma_a-\gamma_{a+\tau},
```

this implies that the difference $\gamma_{a+p}-\gamma_a$ is constant on every
$\tau$-orbit.  Using the full simultaneous-return meaning of $Z$, the
translated gap word satisfies the same zero-return equalities as $\boldsymbol\gamma$.  Hence
the resulting orbit-constant vector lies in the rank-$m-1$ return-equality
kernel, forcing all orbit constants to be equal.  Total gap mass then forces
the common constant to be zero.

**Use in proof chain.**  If a nontrivial stabilizer exists, RLL-27 converts it
to imprimitive descent:

```math
\operatorname{Stab}(Z)\ne\{0\}
\Longrightarrow
\boldsymbol\gamma\text{ imprimitive}.
```

**Status:** Reformulation / proved descent mechanism.  The equivalence between
carry-corrected phase identity and $Z+p=Z$ is exact, and RLL-27 closes the
full implication $Z+p=Z\Rightarrow \boldsymbol\gamma(\cdot+p)=\boldsymbol\gamma$.  The stronger attempted
forcing statement
$B$ constant plus optimized terminal-full geometry
$\Rightarrow\operatorname{Stab}(Z)\ne\{0\}$ is falsified; see RLL-F5.

---

## RLL-26: Baseline Divisibility and Narrow-Strip Reduction

From RLL-23,

```math
B_{s+1}-B_s
=
h\left(n_s-\frac{z}{2m}\right),
\qquad
n_s\in\mathbb Z.
```

If the baseline is constant, then

```math
n_s=\frac{z}{2m}
\qquad
\text{for every }s.
```

Therefore

```math
2m\mid z,
\qquad
z=2mt,
\qquad
n_s=t.
```

In this branch the row parameters reduce to

```math
u=mN,
\qquad
z=2mt,
\qquad
n=m(N+2t),
```

and the positive-denominator condition becomes

```math
2^{N+2t}>3^N.
```

For the nonconstant-baseline branch, set $v=z/2$.  The normalized baseline walk
satisfies

```math
\frac{B_s-B_0}{h}
=
N_s-\frac{sv}{m},
\qquad
N_s\in\mathbb Z.
```

Thus the normalized baseline values lie in

```math
\frac1{m'}\mathbb Z,
\qquad
m'=\frac{m}{\gcd(m,v)}.
```

Consequently,

```math
B\text{ nonconstant}
\Longrightarrow
\operatorname{range}(B)\ge\frac{h}{m'}.
```

The desired stronger bound $\operatorname{range}(B)\ge h$ is immediate in the
integral-center case

```math
m\mid\frac z2.
```

In the fractional-center case $m'>1$, the remaining nonconstant-baseline debt
is reduced to ruling out realizable primitive plateau baseline walks confined
to normalized width $<1$.

**Use in proof chain.**  Splits the long-orbit exclusion into:

```text
constant B -> z=2mt and stabilizer/imprimitive descent
nonconstant B, integral center -> overshoot
nonconstant B, fractional center -> narrow-strip rigidity
```

**Status:** Proved algebraic reduction from RLL-23 for constant-baseline
divisibility and integral-center overshoot.  The fractional narrow-strip
rigidity remains open.

---

## RLL-27: Zero-Transversal Stabilizer Implies Gap Periodicity

In the terminal-full all-active branch, let $Z$ be the genuine simultaneous
zero-return set

```math
Z
=
\{a\in\mathbb Z/u\mathbb Z:S_a=S_0,\ S_{a+\tau}=S_\tau\}.
```

In this branch it is identified with the zero-defect set, so

```math
\Delta_a=2(1-\mathbf 1_Z(a)).
```

Using the defect identity

```math
\Delta_{a+1}-\Delta_a=\gamma_a-\gamma_{a+\tau},
```

one obtains the zero-transversal reconstruction

```math
\gamma_a-\gamma_{a+\tau}
=
2\left(\mathbf 1_Z(a)-\mathbf 1_Z(a+1)\right).
```

If $Z+p=Z$ for some $0<p<u$ and

```math
h_a=\gamma_{a+p}-\gamma_a,
```

then $h$ is constant on each $\tau$-orbit:

```math
h_{a+\tau}=h_a.
```

Equivalently, there are constants $c_s$ such that

```math
\gamma_{s+k\tau+p}-\gamma_{s+k\tau}=c_s
```

for every $k$.

Apply the reconstruction identity at $a+p$ and use
$\mathbf 1_Z(a+p)=\mathbf 1_Z(a)$:

```math
\gamma_{a+p}-\gamma_{a+p+\tau}
=
\gamma_a-\gamma_{a+\tau}.
```

Rearranging gives $h_a=h_{a+\tau}$.

Now define the translated gap word and walk

```math
\boldsymbol\gamma'_a=\gamma_{a+p},
\qquad
S'_a=S_{a+p}-S_p.
```

Since $0\in Z$ and $Z+p=Z$, we have $p\in Z$, hence

```math
S_p=S_0,
\qquad
S_{p+\tau}=S_\tau.
```

For any $a\in Z$, also $a+p\in Z$, so

```math
S'_a-S'_0=S_{a+p}-S_p=0,
\qquad
S'_{a+\tau}-S'_\tau=S_{a+p+\tau}-S_{p+\tau}=0.
```

Thus $\boldsymbol\gamma'$ satisfies the same zero-return equalities as $\boldsymbol\gamma$ at the same
zero-return phases.

Subtracting the corresponding return equalities for $\boldsymbol\gamma'$ and $\boldsymbol\gamma$ shows that
the orbit-constant vector

```math
c=(c_0,\ldots,c_{m-1})
```

lies in the return-equality matrix kernel.  By terminal-full residue coverage
and the rank result, this matrix has rank $m-1$, while the all-ones vector is
in its kernel.  Therefore

```math
c\in\operatorname{span}\{(1,\ldots,1)\}.
```

So $\gamma_{a+p}-\gamma_a=\lambda$ for every $a$.  Summing over $a$ gives

```math
0=\sum_a(\gamma_{a+p}-\gamma_a)=u\lambda,
```

hence $\lambda=0$ and

```math
\gamma_{a+p}=\gamma_a
```

for every $a$.  Since $0<p<u$, $p$ is a nontrivial ordinary period and $\boldsymbol\gamma$ is
imprimitive.

**Scope clarification.**  The proof uses more than $\Delta_a=0$.  The required
condition is the simultaneous return

```math
S_a=S_0,
\qquad
S_{a+\tau}=S_\tau.
```

The equality $\Delta_a=0$ alone gives only
$S_a-S_0=S_{a+\tau}-S_\tau$.

**Status:** Proved, assuming the terminal-full return-equality matrix rank
$m-1$ from RLL-21/RLL-22.

---

## RLL-28: Constant-Baseline Two-Level Column Reduction

In the terminal-full constant-baseline branch on the locus

```math
z=2mt,\qquad u=mN,\qquad \tau=md,\qquad \gcd(d,N)=1,
```

assume each $\tau$-orbit has one simultaneous zero return and the
reconstruction identity

```math
\gamma_a-\gamma_{a+\tau}
=
2\left(\mathbf 1_Z(a)-\mathbf 1_Z(a+1)\right).
```

Then every $\tau$-orbit column has exact two-level interval form:

```math
\gamma_{s+k\tau}=K_s+2\mathbf 1_{I_s}(k),
```

where $K_s\in\mathbb Z_{\ge0}$ and
$I_s\subseteq\mathbb Z/N\mathbb Z$ is a cyclic interval.  Write

```math
\ell_s=|I_s|.
```

The column mass is also exact.  For the canonical baseline coordinate $n_s$
from RLL-23,

```math
\sum_{k=0}^{N-1}\gamma_{s+k\tau}=2n_s.
```

In particular, if the baseline is constant, then $n_s=t$ for every $s$, so

```math
NK_s+2\ell_s=2t.
```

Equivalently,

```math
K_s=\frac{2(t-\ell_s)}{N},
\qquad
N\mid2(t-\ell_s).
```

**Derivation.**  In a fixed $\tau$-orbit, the right side of the reconstruction
identity has one $+2$ event and one $-2$ event, since $Z$ and $Z-1$ each meet
the orbit once.  Integrating around the cyclic orbit gives a single high
interval and one low level.  The mass identity follows by summing
$S_{a+1}-S_a=\gamma_a-z/u$ over the orbit: the shifted endpoints permute the
neighboring orbit, giving

```math
\sum_{k=0}^{N-1}\gamma_{s+k\tau}
=N(B_{s+1}-B_s)+N\frac zu
=2(n_s-t)+2t
=2n_s.
```

**Use in proof chain.**  Collapses constant-baseline terminal-full columns
from arbitrary integer words to two-level interval data.

**Status:** Proved in the terminal-full constant-baseline normal form.

---

## RLL-29: Column Classification On $t=N-1$

In the setting of RLL-28, assume

```math
t=N-1.
```

Then

```math
NK_s+2\ell_s=2(N-1).
```

If $N$ is odd, every column has type

```math
A_N:\quad (K_s,\ell_s)=(0,N-1).
```

If $N=2M$ is even, every column has one of exactly two types:

```math
A_N:\quad (K_s,\ell_s)=(0,N-1),
```

or

```math
B_N:\quad (K_s,\ell_s)=\left(1,\frac N2-1\right).
```

For $N=4$ this becomes

```math
A_4=(0,3),
\qquad
B_4=(1,1).
```

The known primitive terminal-full survivor has type word $A_4B_4A_4$.

**Derivation.**  The divisibility condition from RLL-28 is

```math
N\mid2(N-1-\ell_s).
```

For odd $N$, invert $2$ modulo $N$ to get $\ell_s=N-1$ and $K_s=0$.  For
$N=2M$, the congruence is $\ell_s\equiv M-1\pmod M$, so within
$0\le\ell_s\le N-1$ the only possibilities are
$\ell_s=M-1$ and $\ell_s=2M-1$.

**Use in proof chain.**  Reduces the $t=N-1$ constant-baseline branch to a
finite column-type problem.  It also explains why $N=4$ is structurally
special: the $B_4$ interval is singleton, while every $B_N$ interval for
even $N\ge6$ has length at least $2$.

**Status:** Proved.

---

## RLL-30: Signed Event Displacements

The unsigned interval length in RLL-29 does not determine the ordinary
zero-return spacing.  One must keep the event orientation.

Let

```math
z_s=s+\zeta_s\tau
```

be the unique simultaneous zero return in residue column $s$.  Define the
ordinary column carry

```math
c_s=
\begin{cases}
0,&0\le s<m-1,\\
1,&s=m-1.
\end{cases}
```

The unique point of $Z-1$ in $\Gamma_s$ has orbit coordinate

```math
\lambda_s\equiv\zeta_{s+1}-c_sd^{-1}\pmod N.
```

Define the signed forcing-event displacement

```math
r_s:=\lambda_s-\zeta_s\pmod N.
```

Then

```math
r_s\equiv\zeta_{s+1}-\zeta_s-c_sd^{-1}\pmod N,
```

and

```math
\sum_{s=0}^{m-1}r_s\equiv-d^{-1}\pmod N.
```

The ordinary displacement from the zero return in column $s$ to the zero
return in column $s+1$ is

```math
\delta_s:=z_{s+1}-z_s\pmod u,
```

and the carry cancels uniformly:

```math
\delta_s\equiv1+mdr_s\pmod u.
```

Because $z_s$ and $z_{s+1}$ are simultaneous zero returns,

```math
u\mid zp_s,
```

where $p_s$ is the positive representative of $\delta_s$.  On $t=N-1$, this
gives the local signed-displacement constraint

```math
N\mid2(1+mdr_s).
```

**Correction to a previous route.**  The positive representatives $p_s$ are
ordered by residue column, not necessarily by ordinary cyclic order.  Hence

```math
\sum_s p_s=u
```

is not automatic.  In general

```math
\sum_s p_s=Wu
```

for a winding number $W$.  The earlier mean-$2$ composition argument is valid
only after proving $W=1$.

**Status:** Proved correction and local congruence.

---

## RLL-31: Odd-Order Closure And Even Antipodal-Step Reduction

Continue in the $t=N-1$ constant-baseline branch.

For odd $N>2$, RLL-29 gives only the $A_N$ column type, so

```math
r_s\equiv1
\quad\text{or}\quad
r_s\equiv-1
\pmod N.
```

Since $2$ is invertible modulo $N$, the RLL-30 congruence becomes

```math
1+mdr_s\equiv0\pmod N.
```

Both signs cannot occur, because they would force

```math
md\equiv-1\pmod N
\qquad\text{and}\qquad
md\equiv1\pmod N.
```

Thus all columns have one global orientation.  The column-successor
displacement is constant, so translation by a nonzero $p$ maps $Z$ to itself.
By RLL-27, $\boldsymbol\gamma(\cdot+p)=\boldsymbol\gamma$ and the word is imprimitive.

Therefore

```math
\text{odd }N>2,\quad t=N-1,\quad B\text{ constant}
\Longrightarrow
\boldsymbol\gamma\text{ imprimitive}.
```

For even $N=2M\ge6$, the RLL-30 congruence reduces to

```math
M\mid1+mdr_s.
```

The signed displacements of the two column types are

```math
A_N:\quad r_s\equiv\pm1\pmod{2M},
```

and

```math
B_N:\quad r_s\equiv\pm(M-1)\pmod{2M}.
```

Modulo $M$, every possibility is $1$ or $-1$.  Both sign classes cannot occur
for $M\ge3$, since that would force $M\mid2$.  After reversing orientation if
needed,

```math
r_s\in\{1,M+1\}.
```

Thus every $A_N$ column advances the zero transversal by a fixed displacement
$p$, and every $B_N$ column advances it by the antipodal displacement

```math
p+\frac u2.
```

The remaining even-order structure is therefore a binary antipodal-step word:

```math
\delta_s\in\left\{p,\ p+\frac u2\right\}.
```

**Use in proof chain.**  Closes the odd-order $t=N-1$ constant-baseline branch
by imprimitive descent and reduces the even $N\ge6$ branch to a binary cyclic
word problem.  It also isolates $N=4$ algebraically as the only even order
where opposite orientation classes can coexist modulo $N/2$.

**Status:** Odd-order branch proved.  Even $N\ge6$ branch reduced to the
binary antipodal-step target: prove periodicity or optimized terminal-full
failure.

---

## RLL-32: Terminal-Full $N=2$ Uniform Pair-Mass Rigidity

In the diagonal terminal-full $N=2$ branch, write

```math
u=2m,\qquad \tau=m,\qquad H=1,
\qquad
\Delta_t\in\{0,2\}.
```

Define the binary return phase and pair mass by

```math
z_t=\mathbf 1_{\{\Delta_t=0\}},
\qquad
z_{t+m}=1-z_t,
```

and

```math
p_t=\frac{\gamma_t+\gamma_{t+m}}2.
```

Then

```math
\gamma_t=p_t+z_t-z_{t+1},
\qquad
\gamma_{t+m}=p_t-z_t+z_{t+1},
```

with diagonal mass condition

```math
\sum_{t=0}^{m-1}p_t=m.
```

For a fixed antiperiodic phase $z$, the uniform profile $p_t^{(0)}=1$ gives

```math
\gamma_i^{(0)}-1=z_i-z_{i+1}.
```

Since the diagonal mean gap is $1$, its centered walk satisfies

```math
S_b^{(0)}-S_a^{(0)}=z_a-z_b.
```

Thus the uniform realization is two-level: after choosing $z_0=1$,

```math
S_t^{(0)}-S_0^{(0)}=1-z_t.
```

It satisfies the simultaneous return equalities for the phase.  Any other
realization with the same phase differs by

```math
a_t=p_t-1,
\qquad
\gamma_i-\gamma_i^{(0)}=a_{\rho(i)},
```

so $a$ is exactly the orbit-constant freedom.  If the realization satisfies
the same simultaneous zero-return equalities, subtracting the reference
system gives

```math
M_Za=0.
```

By the terminal-full return-rank theorem from RLL-21/RLL-22,

```math
\ker M_Z=\operatorname{span}\{(1,\ldots,1)\}.
```

Therefore $a_t=c$ for every $t$.  Since $\sum_t a_t=0$, $c=0$, hence

```math
\boxed{p_t=1\quad\text{for every }t.}
```

**Consequence.**  In the plateau-realizable terminal-full $N=2$ branch,
pair-mass redistribution is not a genuine degree of freedom.  The phase
determines the gap word uniquely:

```math
\gamma_i=1+z_i-z_{i+1}.
```

The remaining $N=2$ problem is phase-only, but not support-polynomial
positivity: RLL-33 shows $P_z(4/3)>0$ is false in this branch and replaces it
with an exact affine weighted-phase closure.

**Scope.**  The result assumes the fixed terminal-full $N=2$ simultaneous
return-equality system.  Imprimitive inflated representatives may re-audit
with a different optimized orbit length, so they should be handled by
primitive-root descent.

**Status:** Proved under the stated terminal-full $N=2$ return-equality
hypotheses.

---

## RLL-33: Exact Weighted-Phase Closure For Terminal-Full $N=2$

In the terminal-full $N=2$ branch, RLL-32 gives the unique realization

```math
\gamma_i=1+z_i-z_{i+1},
\qquad
z_{i+m}=1-z_i.
```

The support-level target

```math
P_z(4/3)>0
```

is false even for primitive optimized terminal-full $N=2$ examples.  One
witness is

```math
u=z=16,
```

with

```math
z=(1,0,0,1,0,1,1,0,\ 0,1,1,0,1,0,0,1),
```

and

```math
\boldsymbol\gamma=(2,1,0,2,0,1,2,1,\ 0,1,2,0,2,1,0,1).
```

For the plateau-optimized pair $q=15$, $r=7$, $\tau=8$, this record is
primitive, binary-$E$, and terminal-full all-active, but

```math
G(4/3)<0,
```

while direct computation gives

```math
\widetilde F_q-2\widetilde F_r=1335329932>0.
```

Thus support-only repayment loses essential active-height information.

The exact closure uses the conjugated affine phase coordinate

```math
X_i=\frac{F_i}{D},
\qquad
Y_i=\frac{X_i}{2^{z_i}}.
```

The adjacent-root recurrence

```math
2^{\gamma_i+1}X_{i+1}=3X_i+1
```

becomes

```math
\boxed{4Y_{i+1}=3Y_i+2^{-z_i}.}
```

Equivalently,

```math
T_1(y)=\frac34y+\frac18,
\qquad
T_0(y)=\frac34y+\frac14.
```

Let

```math
c=\left(\frac34\right)^m.
```

Iterating across a half-turn and using $z_{i+m}=1-z_i$ gives

```math
\boxed{Y_{i+m}=\frac32-Y_i.}
```

So the half-turn is reflection around $3/4$.

At a lower plateau site $z_i=1$, $X_i=2Y_i$.  At its upper antipode
$z_{i+m}=0$,

```math
X_{i+m}=Y_{i+m}=\frac32-Y_i.
```

Let

```math
M=\max_{z_i=1}Y_i.
```

Choose $q$ with $z_q=1$ and $Y_q=M$, and set $r=q+m$.  Then $q,r$ are the
plateau-optimized antipodal endpoints.

Since both symbols occur, choose a cyclic boundary

```math
z_{j-1}=0,\qquad z_j=1.
```

Then

```math
Y_j=\frac34Y_{j-1}+\frac14,
```

and by half-turn reflection

```math
Y_{j-1+m}=\frac32-Y_{j-1}.
```

Both are phase-$1$ values bounded by $M$, so

```math
M\ge\frac34\left(\frac32-M\right)+\frac14,
```

hence

```math
\boxed{M\ge\frac{11}{14}.}
```

Finally, because $\widetilde F_i=DX_i-B$,

```math
\begin{aligned}
\widetilde F_q-2\widetilde F_r
&=D(X_q-2X_r)+B\\
&=D\left(2M-2\left(\frac32-M\right)\right)+B\\
&=D(4M-3)+B.
\end{aligned}
```

Therefore

```math
\boxed{\widetilde F_q-2\widetilde F_r\ge\frac D7+B>0.}
```

**Consequence.**  The terminal-full $N=2$ branch is closed by exact weighted
phase dynamics.  RLL-16 / geometric support dominance must be treated as a
sufficient criterion, not a universal primitive mixed theorem.

**Status:** Proved for terminal-full $N=2$ after RLL-32.

---

## RLL-34: General Affine Conjugation From Gap Coboundaries

Suppose a terminal-full normal form gives a cohomological gap decomposition

```math
\gamma_i=b_i+h_i-h_{i+1},
```

where $h_i$ is a finite phase / column-height coordinate and $b_i$ is the
baseline part.  Since the coboundary telescopes,

```math
\sum_i b_i=\sum_i \gamma_i=z.
```

Starting from

```math
2^{\gamma_i+1}X_{i+1}=3X_i+1,
\qquad
X_i=\frac{F_i}{D},
```

define

```math
Y_i=2^{-h_i}X_i.
```

Then the recurrence conjugates exactly to

```math
\boxed{
Y_{i+1}
=
\frac{3}{2^{b_i+1}}Y_i
+
\frac{2^{-h_i}}{2^{b_i+1}}.
}
```

Thus each local state $(b,h)$ generates the affine map

```math
T_{b,h}(y)
=
\frac{3}{2^{b+1}}y
+
\frac{2^{-h}}{2^{b+1}}.
```

For a segment of length $L$,

```math
Y_{i+L}=A[i,L]Y_i+C[i,L],
```

where

```math
A[i,L]
=
\frac{3^L}
{2^{L+\sum_{t=0}^{L-1}b_{i+t}}}.
```

Over the full cycle,

```math
A[i,u]=\frac{3^u}{2^{u+z}}=\Lambda_{n,u}^{-1},
```

so the cyclic fixed point is

```math
Y_i=\frac{C[i,u]}{1-\Lambda_{n,u}^{-1}}.
```

For a $\tau$-orbit monodromy

```math
\mathcal M_s
=
\begin{pmatrix}
a_s&c_s\\
0&1
\end{pmatrix},
```

the orbit fixed point is

```math
Y_s=\frac{c_s}{1-a_s}.
```

The exact local-ladder slack becomes

```math
\boxed{
\widetilde F_q-2\widetilde F_r
=
D\left(
2^{h_q}Y_q
-
2^{h_r+1}Y_r
\right)
+B.
}
```

**Consequence.**  Once a terminal-full branch is expressed in $(b,h)$
coordinates, it becomes a finite affine monodromy problem.  RLL-33 is the
$N=2$ special case where $b_i\equiv1$ and complementary two-state forcing
collapses the monodromy to a half-turn reflection.

**Next target.**  Extract the $(b,h)$ state word for the known terminal-full
$N=4$ exceptional family and compute its exact monodromy.  This should test
whether the RLL-33 reflection is the first case of a broader monodromy
closure or a special involutive accident.

**Status:** Exact conjugation proved conditional on a gap decomposition
$\gamma_i=b_i+h_i-h_{i+1}$.  Monodromy closure for $N>2$ is a theorem target.

---

## RLL-35: Conditional $N=4$ Half-Orbit Reflection Criterion

In a constant-baseline $N=4$ affine system,

```math
\gamma_i=b+h_i-h_{i+1},
\qquad
Y_{i+1}=aY_i+\beta_i,
```

where

```math
a=\frac3{2^{b+1}},
\qquad
\beta_i=\frac{2^{-h_i}}{2^{b+1}},
```

write one order-$4$ forcing orbit as

```math
\beta_0,\beta_1,\beta_2,\beta_3.
```

The two-step maps are

```math
Y_2=a^2Y_0+a\beta_0+\beta_1,
```

and

```math
Y_0=a^2Y_2+a\beta_2+\beta_3.
```

There is an exact half-orbit reflection if the opposite forcing pairs have a
common sum:

```math
\beta_0+\beta_2=K,
\qquad
\beta_1+\beta_3=K.
```

Equivalently,

```math
2^{-h_0}+2^{-h_2}
=
2^{-h_1}+2^{-h_3}.
```

Under this condition,

```math
\boxed{
Y_{j+2}=L-Y_j,
\qquad
L=\frac{K}{1-a}.
}
```

If $C=2^{b+1}K$, then

```math
L=\frac{C}{2^{b+1}-3}.
```

The slack reduces to a one-variable bound:

```math
\widetilde F_q-2\widetilde F_r
=
D\left[
\left(2^{h_q}+2^{h_r+1}\right)Y_q
-
2^{h_r+1}L
\right]
+B,
```

when $r=q+2\tau$ is the opposite phase point.

**Ordering correction.**  The affine recurrence advances in ordinary order
$i\mapsto i+1$, not in $\tau$-orbit order.  Therefore the local endpoint
test on

```math
i,\ i+\tau,\ i+2\tau,\ i+3\tau
```

is not the correct monodromy test.  The correct $\tau$-step block map is

```math
Y_{i+\tau}=AY_i+C_i,
\qquad
A=a^\tau,
```

where

```math
C_i=
\sum_{t=0}^{\tau-1}a^{\tau-1-t}\beta_{i+t}.
```

For an order-$4$ $\tau$-orbit with starts $i_j=i+j\tau$, a single reflection
center occurs when

```math
C_0+C_2=C_1+C_3.
```

If these sums are unequal, the system still has two parity-dependent centers:

```math
Y_0+Y_2=\frac{A(C_0+C_2)+(C_1+C_3)}{1-A^2},
```

and

```math
Y_1+Y_3=\frac{A(C_1+C_3)+(C_0+C_2)}{1-A^2}.
```

**Validation note.**  For the known $N=4$ exceptional word

```math
\boldsymbol\gamma=(0,2,1,2,2,1,2,2,1,2,0,3),
```

with $u=12$, $z=18$, $\tau=9$, the direct cyclic extraction

```math
b=\frac zu=\frac32,
\qquad
\gamma_i=b+h_i-h_{i+1}
```

gives

```math
h=(0,3/2,1,3/2,1,1/2,1,1/2,0,1/2,0,3/2).
```

With

```math
a=\frac{3\sqrt2}{8},
\qquad
A=a^9=\frac{19683\sqrt2}{8388608},
```

the correct nine-step block translations give two exact centers.  For
residues $s=0,2$,

```math
Y_0+Y_2=\frac{21}{46},
\qquad
Y_1+Y_3=\frac{33\sqrt2}{92},
```

and for residue $s=1$ these two centers are swapped.

**Consequence.**  The known $N=4$ exceptional family is structured by
unequal-pair affine monodromy, not by the single-center reflection subcase.
The next proof target is to use these two centers and a boundary-transition
lower bound to recover the known positive slack.

**Status:** Conditional single-center criterion proved; corrected block test
on the known $N=4$ word gives exact two-center monodromy.

---

## RLL-36: Exact Two-Center Slack Closure For The $N=4$ Exceptional Family

For the known $N=4$ exceptional word

```math
\boldsymbol\gamma=(0,2,1,2,2,1,2,2,1,2,0,3),
```

with $u=12$, $z=18$, and $\tau=9$, the lower and upper plateaus are

```math
\operatorname{argmin}S=\{1,3,11\},
\qquad
\operatorname{argmax}S=\{0,8,10\}.
```

The normalized adjacent-root values are

```math
(X_0,\ldots,X_{11})
=
\frac1{770431}
\left(
182029,
658259,
343151,
449971,
265043,
195695,
339379,
223571,
180143,
327715,
219197,
714011
\right).
```

Thus the plateau-optimized pair is

```math
q=11,\qquad r=8,
```

and $r-q\equiv9=\tau\pmod{12}$.

For the constant-baseline extraction

```math
b=\frac32,
\qquad
h=(0,3/2,1,3/2,1,1/2,1,1/2,0,1/2,0,3/2),
```

set

```math
Y_i=2^{-h_i}X_i.
```

The relevant values are

```math
Y_{11}=\frac{714011\sqrt2}{3081724},
\qquad
Y_8=\frac{180143}{770431},
```

and

```math
Y_5=\frac{195695\sqrt2}{1540862},
\qquad
Y_2=\frac{343151}{1540862}.
```

The two-center identities are exact:

```math
Y_{11}+Y_5=\frac{33\sqrt2}{92},
```

and

```math
Y_8+Y_2=\frac{21}{46}.
```

Since $h_{11}=3/2$ and $h_8=0$,

```math
X_q=2^{3/2}Y_q,
\qquad
X_r=Y_r.
```

Therefore

```math
\boxed{
X_q-2X_r
=
\frac{353725}{770431}
>0.
}
```

Using $\widetilde F_i=DX_i-B$,

```math
\boxed{
\widetilde F_q-2\widetilde F_r
=
D\frac{353725}{770431}+B
>0.
}
```

In the repo's integer normalization for this word,

```math
D=1073210383,
\qquad
B=177147,
```

so

```math
\widetilde F_q-2\widetilde F_r=492916072.
```

Equivalently, the center-class separation is

```math
\sqrt2\,Y_q-Y_r
=
\frac{353725}{1540862}
>0,
```

and

```math
X_q-2X_r=2(\sqrt2\,Y_q-Y_r).
```

**Consequence.**  The exceptional $N=4$ family is closed directly by
two-center affine monodromy.  Reflection centers reduce the orbit dimension;
the directed $\tau$-block transition gives the positive optimized separation.

**Status:** Proved for the known $N=4$ exceptional family.

---

## RLL-37: General Even-Order Affine Center System

Let an even $\tau$-orbit have order $N=2r$.  After the phase-height
conjugation and composition through ordinary order, write the $\tau$-block
dynamics as

```math
Y_{j+1}=A_jY_j+C_j,
\qquad
j\in\mathbb Z/(2r)\mathbb Z.
```

Define

```math
L_j=Y_j+Y_{j+r},
\qquad
Z_j=\frac{Y_j-Y_{j+r}}2 .
```

Then

```math
L_{j+r}=L_j,
\qquad
Z_{j+r}=-Z_j,
```

and the $2r$-state affine orbit reduces exactly to the $r$-state paired
system

```math
\begin{pmatrix}
L_{j+1}\\
Z_{j+1}
\end{pmatrix}
=
\begin{pmatrix}
\dfrac{A_j+A_{j+r}}2&A_j-A_{j+r}\\[2mm]
\dfrac{A_j-A_{j+r}}4&\dfrac{A_j+A_{j+r}}2
\end{pmatrix}
\begin{pmatrix}
L_j\\
Z_j
\end{pmatrix}
+
\begin{pmatrix}
C_j+C_{j+r}\\[1mm]
\dfrac{C_j-C_{j+r}}2
\end{pmatrix}.
```

If opposite slopes match, $A_{j+r}=A_j$, the even and odd sectors decouple:

```math
L_{j+1}=A_jL_j+C_j+C_{j+r},
\qquad
Z_{j+1}=A_jZ_j+\frac{C_j-C_{j+r}}2.
```

Equivalently, with $K_j=C_j+C_{j+r}$ and
$R_j=(C_j-C_{j+r})/2$,

```math
(I-T_A)L=K,
\qquad
(I+T_A)Z=-R.
```

For an optimized transition $j\to j+1$, with $w_j=2^{h_j}$, the normalized
slack is

```math
\Phi_j=X_q-2X_r
=
\frac{w_jL_j}{2}
-w_{j+1}L_{j+1}
+w_jZ_j
-2w_{j+1}Z_{j+1}.
```

In the decoupled case this becomes

```math
\Phi_j
=
\frac{w_jL_j}{2}
-w_{j+1}L_{j+1}
+
\left(w_j-2w_{j+1}A_j\right)Z_j
-2w_{j+1}R_j.
```

Thus

```math
\widetilde F_q-2\widetilde F_r=D\Phi_j+B.
```

**Consequence.**  Every even terminal-full affine monodromy has an exact
half-orbit center/displacement reduction.  Opposite-slope symmetry is not
needed for finite reduction; it is exactly the condition that diagonalizes the
paired system into the even center sector and the odd displacement sector.

**Status:** Proved as an affine-linear reduction; the directed slack
inequality remains the branch-specific proof target for even $N\ge6$.

---

## RLL-38: Scalar Monodromy Slack Invariant

For an optimized transfer

```math
q=i_j,
\qquad
r=i_{j+1}=q+\tau,
```

write the $\tau$-block recurrence as

```math
Y_{j+1}=A_jY_j+C_j.
```

Let $w_j=2^{h_{i_j}}$.  Then the normalized exact slack is already

```math
\Phi_j=X_q-2X_r
=
\left(w_j-2w_{j+1}A_j\right)Y_j
-2w_{j+1}C_j.
```

Define

```math
\Gamma_j=w_j-2w_{j+1}A_j.
```

Let $\Lambda$ be the full $\tau$-orbit multiplier and let $\mathcal C_j$ be
the full affine translation around the orbit from $j$.  Cyclic closure gives

```math
Y_j=\frac{\mathcal C_j}{1-\Lambda}.
```

Hence

```math
\Phi_j
=
\frac{\mathscr S_j}{1-\Lambda},
```

where

```math
\boxed{
\mathscr S_j
=
\Gamma_j\mathcal C_j
-2w_{j+1}C_j(1-\Lambda).
}
```

When $0<\Lambda<1$,

```math
\mathscr S_j>0
\Longrightarrow
\widetilde F_q-2\widetilde F_r>B>0.
```

In full,

```math
\widetilde F_q-2\widetilde F_r>0
\Longleftrightarrow
D\mathscr S_j+B(1-\Lambda)>0.
```

The same audit identifies the exact slope-mismatch variable.  If

```math
B_j=\sum_{t=0}^{\tau-1}b_{i_j+t},
```

then

```math
A_j=\frac{3^\tau}{2^{\tau+B_j}}.
```

For even $N=2r$, opposite $\tau$-orbit points differ by the ordinary half-turn,
so

```math
\frac{A_{j+r}}{A_j}=2^{B_j-B_{j+r}}.
```

Thus opposite-slope symmetry is exactly equality of opposite baseline block
masses, $B_j=B_{j+r}$.  With $\delta B_j=B_{j+r}-B_j$, the relative coupling
in the paired center/displacement recurrence is

```math
\frac{D_j}{S_j}
=
\frac{1-2^{-\delta B_j}}{1+2^{-\delta B_j}}.
```

**Consequence.**  The center/displacement system is useful for interpreting
global orbit structure, but the proof-facing positivity test can often be
reduced to the scalar monodromy invariant $\mathscr S_j$.  Baseline mismatch
enters quantitatively through $\delta B_j$.

**Status:** Proved as an exact affine-monodromy identity.  The repaired probe
`tools/probe_even_affine_monodromy.py` evaluates the invariant in the
terminal-full column-floor baseline mode by default; the canonical constant
baseline remains available only as a comparison mode.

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

### RLL-F5: Constant-Baseline Stabilizer Forcing

The proposed route

```math
B\text{ constant}
+\text{ algebraic reconstruction}
+\text{ optimized terminal-full geometry}
\Longrightarrow
\operatorname{Stab}(Z)\ne\{0\}
```

is false.  A sampled panel and exact micro-census found primitive aperiodic
terminal-full examples with constant baseline and trivial zero-transversal
stabilizer.  The model canonical gap word is

```math
\boldsymbol\gamma=(0,2,1,2,2,1,2,2,1,2,0,3),
```

with row data $u=12$, $z=18$, optimized $\tau=9$, $N=4$, terminal-full
all-active geometry, and $\operatorname{Stab}(Z)=\{0\}$.  An exact $N=4$
census up to $m=10$ found three full-survivor presentations, all of this same
exceptional family, and all matching the $A_4/B_4$ two-level classification.

This does not threaten local-ladder positivity: the model has large positive
geometric and exact slack.  It only rejects stabilizer forcing as the closure
mechanism for the constant-baseline branch.

**Status:** Falsified as a proof route.

---

## Current Proof Chain

The theorem-facing chain now looks like:

```text
RLL-4/RLL-5:
  local ladder follows from slack existence

RLL-6:
  slack reduces to \widetilde F_q - 2\widetilde F_r > 0

RLL-7/RLL-8:
  zero-free and coprime-row cases close

RLL-10/RLL-13/RLL-14:
  mixed zero-return case gets exact block, transport, and barrier coordinates

RLL-15/RLL-16:
  geometric support dominance G(theta)>0 is a sufficient repayment criterion,
  but not a universal primitive mixed theorem

RLL-17/RLL-18:
  corridor-defect and binary-E endpoint forms describe active support

RLL-19/RLL-22:
  terminal-full all-active model reduces to cohomology; orbitwise defect
  conservation proves residue coverage and return-equality rank m-1

RLL-23/RLL-27:
  terminal-full long-orbit debt reduces to the baseline walk, the
  narrow-strip arithmetic split, and proved stabilizer descent if a
  nontrivial stabilizer is present

RLL-28/RLL-31:
  constant-baseline terminal-full on t=N-1 reduces to two-level orbit
  columns; odd N>2 closes by signed-displacement stabilizer descent; even
  N>=6 reduces to a binary antipodal-step word; N=4 is the isolated
  exceptional family seen in exact census

RLL-32/RLL-33:
  terminal-full N=2 pair-mass rigidity and exact weighted-phase reflection
  close the N=2 branch directly, even when support dominance is false

RLL-34:
  any branch with a gap coboundary decomposition \boldsymbol\gamma=b+h-Th converts exactly
  to a finite affine monodromy problem; N=4 is the next test case

RLL-35:
  constant-baseline N=4 has an exact half-orbit reflection iff opposite
  block-translation pairs have equal sums; the known N=4 word realizes the
  unequal-pair two-center monodromy

RLL-36:
  the known N=4 exceptional family closes directly by two-center monodromy;
  X_q - 2X_r = 353725/770431 and \widetilde F_q - 2\widetilde F_r > 0

RLL-37:
  every even affine tau-orbit reduces exactly to an N/2-dimensional
  center/displacement system; opposite-slope symmetry diagonalizes the system
  into even and odd affine cocycles, and the remaining target is the directed
  center-transition slack inequality

RLL-38:
  the optimized transition has a scalar monodromy slack invariant
  S_j = Gamma_j Ccal_j - 2 w_{j+1} C_j (1-Lambda); positivity of this
  invariant gives \widetilde F_q - 2\widetilde F_r > 0 up to the exact B/D correction
```

The support-dominance route RLL-16 must now be treated as sufficient rather
than universal:

```math
G(\theta)>0
```

can fail in primitive terminal-full $N=2$ while $\widetilde F_q-2\widetilde F_r>0$ remains true by
RLL-33.  The terminal-full all-active branch now has its residue-coverage /
return-rank debt closed, and its $N=2$ subbranch is closed by exact
weighted-phase dynamics.  Its remaining role cannot be pure stabilizer
forcing.  Constant-baseline aperiodic terminal-full examples with trivial
stabilizer are now isolated to the $N=4$ exceptional geometry in the current
exact panels and are now closed directly by RLL-36.  The unresolved
constant-baseline long-orbit branch is the even $N\ge6$ binary
antipodal-step target from RLL-31, while the nonconstant fractional
narrow-strip cases remain separate.  RLL-34/RLL-35 supply the current
organizing coordinate system for attacking these remaining terminal-full
monodromy problems; RLL-36 shows the known $N=4$ family is an exact
two-center affine monodromy closure, RLL-37 upgrades this to the general
even-order center/displacement reduction, and RLL-38 isolates the scalar
monodromy slack invariant for a fixed optimized transfer.  The working
terminal-full program is now: cohomological gap decomposition, affine
conjugation, $\tau$-block monodromy, scalar or finite center/displacement
reduction, and directed linear extremal inequalities.
