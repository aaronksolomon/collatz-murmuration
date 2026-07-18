# $\rho$ Local Ladder Results v2

Notation repair (2026-07-17): the odd-step zero-gap word is written
$\boldsymbol\gamma=(\gamma_i)_i$, and its minimum rooted numerator is
$\rho_{\min}([\boldsymbol\gamma])$. Earlier RLL work notes and archived result
citations use $g=(g_i)_i$ and $R(g)$ for the same objects. The symbols $g_j$
and $R_j$ are reserved for the closure gap and cylinder residue.
The local-ladder shifted numerator is now
$\widetilde F_i=F_i-3^{u-1}$; earlier RLL sources use $A_i$ for this quantity,
but $A_i$ is reserved in current IA notation for the mechanical rooted
numerator.

This is the current theorem-facing condensation of the $\rho$ local-ladder
work.  It supersedes `rho-local-ladder-results.md` as the preferred result
map, but does not replace it as historical detail.

The organizing spine has changed.  The active proof route is no longer
support-only geometric dominance or variable-slope center systems.  In the
terminal-full column-floor coordinates, the $\tau$-block affine slope is
constant.  The remaining finite exceptional branches should be treated as a
constant-slope cyclic Green-kernel problem with one distinguished forcing
debt.

## Context

The repo uses the accelerated one-division Collatz branches

```math
T_0(x)=\frac{x}{2},
\qquad
T_1(x)=\frac{3x+1}{2}.
```

For a binary word $b$ of length $n$ with $u$ one-bits,

```math
T_b(x)=\frac{3^u x+\rho(b)}{2^n}.
```

Write $z=n-u$ and encode a cyclic word by gaps

```math
\boldsymbol\gamma=(\gamma_0,\ldots,\gamma_{u-1}),
\qquad
\gamma_i\ge0,
\qquad
\sum_i \gamma_i=z.
```

The row multiplier is

```math
\Lambda_{n,u}=\frac{2^n}{3^u}=\frac{2^{u+z}}{3^u}.
```

The positive-denominator regime is $\Lambda_{n,u}>1$, equivalently
$D=2^n-3^u>0$.

For a root $i$, define

```math
P_i(t)=\sum_{h=0}^{t-1}\gamma_{i+h},
\qquad
F_i(\boldsymbol\gamma)=
\sum_{t=0}^{u-1}
2^{t+P_i(t)}3^{u-1-t}.
```

Set

```math
B=3^{u-1},
\qquad
\widetilde F_i=F_i-B.
```

The primitive local-ladder target is: for every primitive nonbalanced cyclic
gap word in a positive-denominator row, some oriented unit transfer strictly
increases

```math
\rho_{\min}([\boldsymbol\gamma])=\min_i F_i(\boldsymbol\gamma).
```

The oriented-transfer reduction leaves the key inequality

```math
\widetilde F_q>2\min_i \widetilde F_i.
```

In the hard mixed zero-return case this becomes, for a plateau-optimized
extremal pair $(q,r)$,

```math
\widetilde F_q-2\widetilde F_r>0.
```

## Core Setup

The centered walk is

```math
S_0=0,
\qquad
S_{k+1}=S_k+\gamma_k-\frac zu.
```

The pair $(q,r)$ is plateau-optimized:

```math
S_q=\min S,
\qquad
S_r=\max S,
```

with $q$ chosen to maximize $\widetilde F_q$ on the lower plateau and $r$ chosen to
minimize $\widetilde F_r$ on the upper plateau.

Let

```math
\tau=r-q\pmod u,
\qquad
m=\gcd(u,\tau),
\qquad
u=mN,
\qquad
\tau=md,
\qquad
\gcd(d,N)=1.
```

The terminal-full branch has binary defect

```math
\Delta_a\in\{0,2\}.
```

## Result 1: Primitive-Root Descent

If $\boldsymbol\gamma=v^k$ is imprimitive, then $v$ lies in the lower row

```math
\left(\frac uk,\frac zk\right).
```

The theorem-facing local-ladder proof is therefore reduced to primitive /
aperiodic necklaces.  Repeated row representatives are not genuine primitive
sample points.

**Status:** Proved / structural reduction.

## Result 2: Exact Slack Reduction

For the plateau-optimized mixed zero-return pair, the hard target is exactly

```math
\widetilde F_q-2\widetilde F_r>0.
```

Equivalently, in normalized adjacent-root coordinates $X_i$ with
$\widetilde F_i=DX_i-B$,

```math
\widetilde F_q-2\widetilde F_r=D(X_q-2X_r)+B.
```

Thus it is enough to prove

```math
X_q-2X_r>-\frac BD.
```

The stronger condition $X_q-2X_r\ge0$ gives immediate repayment.

**Status:** Proved reduction.

## Result 3: Barycentric Transport

For every nontrivial simultaneous zero return $a$, plateau optimization gives

```math
F_Z(a)
\le
\frac{\Lambda_{n,u}^{a/u}-1}{\Lambda_{n,u}-1}T_Z,
```

where

```math
Z_t=W_t(2^{\Delta_t}-1),
\qquad
T_Z=\sum_{t=1}^{u-1}Z_t,
\qquad
F_Z(a)=\sum_{t<a}Z_t.
```

Equivalently, the barycentric slack

```math
\sigma_a
=
\frac{\Lambda_{n,u}^{a/u}-1}{\Lambda_{n,u}-1}
\sum_{t=1}^{u-1}Z_t
-
\sum_{t<a}Z_t
```

is nonnegative.

**Status:** Proved from shifted-root formulas plus plateau optimization.

## Result 4: Local Block Repayment Is False

Pointwise zero-return block positivity is false, including after primitive /
aperiodic filtering.  Repayment is global, not block-local.

Likewise, support-only geometric dominance

```math
G(\theta)>0
```

is a useful sufficient condition but not a universal theorem.  Terminal-full
$N=2$ examples can have support dominance fail while exact weighted slack is
positive.

**Status:** Falsified route; retained only as a sufficient diagnostic.

## Result 5: Terminal-Full Conservation And Return Rank

Translate so $q=0$ and $r=\tau$.  Let

```math
H=S_\tau-S_0.
```

Then

```math
\Delta_a=H+S_a-S_{a+\tau}.
```

Summing over a $\tau$-orbit

```math
\Gamma_s=\{s+k\tau:0\le k<N\}
```

gives

```math
\sum_{a\in\Gamma_s}\Delta_a=NH.
```

In terminal-full form $\Delta_a\in\{0,2\}$, every orbit has the same number
of positive phases.  Since $\Delta_0=0$, every residue column contains a zero
return.

This residue coverage implies the terminal-full return-equality matrix has
rank $m-1$; its kernel is the all-ones line.

**Status:** Proved.

## Result 6: Stabilizer Descent

Let $Z$ be the genuine simultaneous return set:

```math
Z=
\{a:S_a=S_q,\ S_{a+\tau}=S_r\}.
```

If

```math
Z+p=Z
```

for some $0<p<u$, then

```math
\gamma_{i+p}=\gamma_i
\qquad
\text{for all }i.
```

Thus $\boldsymbol\gamma$ is imprimitive.  The proof uses the return-rank theorem: translating
by $p$ preserves all return equalities, so the gap difference lies in the
rank-$m-1$ kernel and must be constant on all residues; the total sum then
forces that constant to be zero.

**Status:** Proved.  This is a descent branch, not the universal terminal-full
closure mechanism.

## Result 7: Affine Conjugation

Whenever

```math
\gamma_i=b_i+h_i-h_{i+1},
```

define

```math
Y_i=2^{-h_i}X_i.
```

Then the adjacent-root recurrence becomes

```math
Y_{i+1}
=
\frac{3}{2^{b_i+1}}Y_i
+
\frac{2^{-h_i}}{2^{b_i+1}}.
```

Thus a terminal-full branch with a baseline/height decomposition becomes a
finite positive affine monodromy problem.

**Status:** Proved identity.

## Result 8: Column-Floor Baseline

In terminal-full column coordinates, let

```math
\beta_s
=
\min_{0\le k<N}S_{s+k\tau}
```

be the floor of residue column $s$.  Set

```math
H_i=S_i-\beta_{i\bmod m},
\qquad
h_i=\max H-H_i,
```

and

```math
b_i=\frac zu+\beta_{i+1\bmod m}-\beta_{i\bmod m}.
```

Then

```math
\gamma_i=b_i+h_i-h_{i+1}.
```

The baseline $b_i$ is $m$-periodic.

**Status:** Proved directly from the centered-walk equation.

## Result 9: Constant $\tau$-Block Slope

In the column-floor baseline, every $\tau$-block has the same baseline mass.
Let

```math
M_j=\sum_{t=0}^{\tau-1} b_{i_j+t},
\qquad
i_j=i_0+j\tau.
```

Since $\tau=md$ and $b$ is $m$-periodic,

```math
M_j
=
d\sum_{s=0}^{m-1}b_s
=
\frac{\tau z}{u}.
```

Therefore the $\tau$-block slope is constant:

```math
A_j
=
\frac{3^\tau}{2^{\tau+M_j}}
=
\frac{3^\tau}{2^{\tau+\tau z/u}}
=:a.
```

For the $\tau$-step orbit ordering,

```math
a^N=\Lambda_{n,u}^{-d}.
```

If the orbit is reindexed by the generator corresponding to $d^{-1}\pmod N$,
the one-circuit multiplier is $\Lambda_{n,u}^{-1}$.  This convention affects only
the indexing of the orbit, not the constancy of the block slope.

**Status:** Proved.  This closes the previous slope-mismatch debt in
column-floor coordinates.

## Result 10: Constant-Slope Cyclic Green Formula

The terminal-full monodromy now has the form

```math
Y_{j+1}=aY_j+C_j,
\qquad
j\in\mathbb Z/N\mathbb Z,
\qquad
0<a<1.
```

Here $C_j>0$ is the complete $\tau$-block translation.  Cyclic closure gives

```math
Y_j
=
\frac{
a^{N-1}C_j+a^{N-2}C_{j+1}+\cdots+C_{j+N-1}
}{
1-a^N
}.
```

Thus the finite monodromy problem is a positive cyclic Green-kernel problem:
row arithmetic supplies $a$, while terminal-full combinatorics controls the
forcing word

```math
C=(C_0,\ldots,C_{N-1}).
```

**Status:** Proved from constant-slope affine closure.

## Result 11: Scalar Repayment Invariant

For the optimized edge

```math
q=i_j,
\qquad
r=i_{j+1}=q+\tau,
```

write

```math
w_j=2^{h_{i_j}},
\qquad
\Gamma_j=w_j-2aw_{j+1}.
```

The normalized slack is

```math
\Phi_j=X_q-2X_r
=
\Gamma_jY_j-2w_{j+1}C_j.
```

Substituting the cyclic Green formula,

```math
(1-a^N)\Phi_j=\mathscr S_j,
```

where

```math
\boxed{
\mathscr S_j
=
\left(w_ja^{N-1}-2w_{j+1}\right)C_j
+
\Gamma_j
\sum_{t=1}^{N-1}a^{N-1-t}C_{j+t}.
}
```

The exact local-ladder inequality is

```math
\widetilde F_q-2\widetilde F_r
=
D\frac{\mathscr S_j}{1-a^N}+B
>0.
```

Equivalently,

```math
D\mathscr S_j+B(1-a^N)>0.
```

The stronger target $\mathscr S_j>0$ gives immediate repayment, but the
$B$-correction should remain in probes and theorem statements.

**Status:** Proved identity; positivity remains the active branch target.

## Result 12: Height Coefficient Reduction

Because $q=i_j$ and $r=i_{j+1}$ lie in the same residue column, their column
floors agree.  Therefore

```math
h_q-h_r=S_r-S_q=:H.
```

Thus

```math
\frac{w_j}{w_{j+1}}=2^H,
```

and

```math
\Gamma_j
=
w_{j+1}(2^H-2a).
```

So

```math
\Gamma_j>0
\Longleftrightarrow
2^{H-1}>a.
```

In particular, $H\ge1$ is a clean sufficient condition because $a<1$.

The same height jump is exactly a centered $\tau$-block gap-mass deviation.
Let

```math
G_j=\sum_{t=0}^{\tau-1}\gamma_{i_j+t}.
```

Since every $\tau$-block baseline mass is $\tau z/u=dz/N$,

```math
H_j=h_{i_j}-h_{i_{j+1}}
=
G_j-\frac{\tau z}{u}
=
G_j-\frac{dz}{N}.
```

Thus the height lemma can be attacked as an integer block-mass theorem:

```math
H_j\ge1
\Longleftrightarrow
G_j\ge\frac{\tau z}{u}+1.
```

**Status:** Proved identity.  The terminal-full height lemma $H\ge1$ is an
open target / classification problem, now equivalently a block-mass lower
bound for the optimized $\tau$-block.

## Result 13: Forcing-Ratio Reformulation

Assume $\Gamma_j>0$.  Define

```math
E_j=
\sum_{t=1}^{N-1}a^{N-1-t}C_{j+t}.
```

Then $\mathscr S_j>0$ is equivalent to

```math
\frac{E_j}{C_j}
>
\frac{2-2^Ha^{N-1}}{2^H-2a}.
```

Set

```math
\mathcal R_j=\frac{E_j}{C_j},
\qquad
\Theta(a,H,N)
=
\frac{2-2^Ha^{N-1}}{2^H-2a}.
```

The branch becomes

```math
\mathcal R_j>\Theta(a,H,N).
```

For the exact $B$-corrected target, define

```math
\varepsilon_j
=
\frac{B(1-a^N)}
{D\,w_{j+1}C_j}.
```

Then the exact threshold is

```math
\Theta_{\mathrm{exact}}
=
\Theta(a,H,N)
-
\frac{\varepsilon_j}{2^H-2a}.
```

So the probe/theorem split should distinguish: predecessor repayment for the
strong target, distributed Green repayment for the strong target, and cases
where only the $B$-corrected threshold closes.

Since $a<1$, the largest-weighted term in $E_j$ is the immediate predecessor
translation $C_{j-1}$.  A first sufficient theorem target is therefore a
direct predecessor comparison

```math
\frac{C_{j-1}}{C_j}>\Theta(a,H,N).
```

**Status:** Exact reformulation; active probe/theorem target.

## Result 14: Block-Translation Comparison Identities

For affine segments

```math
U(y)=A_Uy+C_U,
\qquad
V(y)=A_Vy+C_V,
```

the two possible orders have translation difference

```math
C_{VU}-C_{UV}
=
(1-A_U)C_V-(1-A_V)C_U.
```

If

```math
P_U=\frac{C_U}{1-A_U},
\qquad
P_V=\frac{C_V}{1-A_V},
```

then

```math
C_{VU}-C_{UV}
=
(1-A_U)(1-A_V)(P_V-P_U).
```

For contracting segments this gives a precise exchange rule: applying the
larger affine center later increases total translation.

More generally, if

```math
W_-=LUR,
\qquad
W_+=LVR,
```

then

```math
C(W_-)-C(W_+)
=
A_R\left[(A_U-A_V)C_L+C_U-C_V\right].
```

In the equal-slope case $A_U=A_V$, the common context cancels:

```math
C(W_-)-C(W_+)=A_R(C_U-C_V).
```

This is the current algebraic tool for converting predecessor repayment into
a local block-comparison theorem.

**Status:** Proved algebraic identities; positivity applications remain open.

## Result 15: Terminal-Full $N=2$ Closure

In the terminal-full $N=2$ branch, pair-mass rigidity gives the unique
plateau-realizable realization.  The affine conjugation collapses to a
half-turn reflection:

```math
Y_{i+m}=\frac32-Y_i.
```

The exact weighted-phase estimate gives

```math
X_q-2X_r>0,
```

and hence

```math
\widetilde F_q-2\widetilde F_r>0.
```

This closes terminal-full $N=2$, even when support dominance fails.

**Status:** Proved.

## Result 16: Known $N=4$ Exceptional Closure

The known primitive terminal-full $N=4$ family is represented by

```math
\boldsymbol\gamma=(0,2,1,2,2,1,2,2,1,2,0,3),
```

with $u=12$, $z=18$, and $\tau=9$.  The plateau-optimized pair is

```math
q=11,
\qquad
r=8.
```

In normalized adjacent-root coordinates,

```math
X_q-2X_r
=
\frac{353725}{770431}
>0.
```

Therefore

```math
\widetilde F_q-2\widetilde F_r>0.
```

The repaired monodromy probe in column-floor baseline coordinates verifies
for the four known presentations:

```math
\delta B_j=0,
\qquad
\Gamma_j>0,
\qquad
\mathscr S_j>0.
```

The forcing-ratio report also verifies that the immediate predecessor already
repays:

```math
\frac{C_{j-1}}{C_j}=1.4047082652623817,
\qquad
\Theta=0.7087697995871225<1.
```

More exactly, the predecessor surplus is

```math
C_{j-1}-C_j
=
-\frac{3904625}{16777216}
+\frac{3878381}{16777216}\sqrt2
>0,
```

with sign certified by

```math
2\cdot 3878381^2-3904625^2
=
23\cdot90679\cdot7114241
>0.
```

A state-word comparison shows this is not a cyclic-cut or equal-multiset
exchange in column-floor coordinates; the relevant comparison is an
equal-slope full-block replacement.

**Status:** Proved for the known $N=4$ family.

## Superseded Or Demoted Material

The following remain useful facts or diagnostics but should not organize the
active proof:

- pointwise local block repayment;
- universal support dominance $G(\theta)>0$;
- equal orbit constants;
- primitive $K$-lift alone;
- blanket stabilizer forcing;
- the broad slogan $N>2\Rightarrow$ overshoot or imprimitive.

The better terminal-full dichotomy is:

```math
\text{terminal-full geometry}
\Longrightarrow
\begin{cases}
\text{structural descent, if a stabilizer is present},\\
\text{weighted affine repayment, otherwise}.
\end{cases}
```

The $N=4$ family is not a nuisance exception.  It is evidence that weighted
affine repayment is a principal branch.

## Current Proof Chain

The current compact proof chain is:

```text
1. Reduce imprimitive necklaces by primitive-root descent.
2. Reduce local ladder to \widetilde F_q - 2\widetilde F_r > 0 for a plateau-optimized mixed pair.
3. Use barycentric transport and terminal-full structure to reach the
   finite exceptional terminal-full branch.
4. If the simultaneous-return set has a nontrivial stabilizer, descend to an
   imprimitive word.
5. Otherwise use column-floor baseline coordinates:
     \gamma_i = b_i + h_i - h_{i+1}.
6. Column-floor periodicity forces constant tau-block slope:
     Y_{j+1}=aY_j+C_j.
7. Solve by the cyclic Green kernel.
8. Prove the scalar repayment inequality:
     D*mathscr_S_j + B(1-a^N)>0.
9. Attack this via the forcing ratio
     R_j > Theta(a,H,N),
   with special closures already known for N=2 and the known N=4 family.
```

## Active Open Targets

1. **Terminal-full height lemma.**  Prove $H\ge1$ for globally
   plateau-optimized terminal-full pairs, or classify $H<1$ cases.

2. **Boundary-block comparison.**  Seek a local theorem comparing
   $C_{j-1}$ and $C_j$ from the terminal-full state transition across the
   optimized boundary.

3. **Forcing exponent profiles.**  Study the profile

```math
C_j
=
\sum_{t=0}^{\tau-1}
3^{\tau-1-t}2^{-E_{j,t}},
\qquad
E_{j,t}
=
h_{j,t}+b_{j,t}+1
+
\sum_{\ell=t+1}^{\tau-1}(b_{j,\ell}+1).
```

   The known $N=4$ representative already rules out the simplest forms of
   coordinatewise domination, single-crossing term differences, and
   prefix-positive term differences.  The remaining plausible tools are richer
   cumulative tail-recovery inequalities, majorization / convex order, or
   Abel-style summation with signed defects.

4. **Promote exact general results back into this v2 file.**  Keep
   exploratory notes in `rho-monodromy-work.md`.
