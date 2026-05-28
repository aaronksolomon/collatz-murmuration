# Rho Dyadic Affine Cascade

This note records a thread extracted from the older rational / rho notebooks:
the shifted rho coordinate

```math
F(b)=\frac{2^{n+3}-\rho(b)}{3^u}
```

has an exact dyadic affine recursion over leading-one binary words.  The
coordinate is not the cycle coordinate $\rho/D$, but on a fixed row $(n,u)$ it
is an affine reparameterization of the cyclic numerator $\rho$.  The thread is
therefore best viewed as a numerator-side model: it exposes structure in
$\rho$ before the denominator $D(n,u)=2^n-3^u$ and divisibility constraints are
reintroduced.

The current companion artifact is
`notebooks/nb rho functions/rho_dyadic_word_recursion.ipynb`.  The notebook is
provenance and visualization; this note is the durable summary.

## Definitions And Orientation

Let $b=(b_0,\ldots,b_{n-1})$ be a leading-one parity word, $b_0=1$, and let
$u=\sum_i b_i$.  The rooted cyclic numerator convention used by
`collatz.cycles.cyclic_numerator` is

```math
\rho(b)=\sum_{i:b_i=1} 2^i 3^{r_i},
```

where $r_i$ is the number of one bits strictly to the right of position $i$.

The dyadic recursion is clearest if a construction address
$a=(a_1,\ldots,a_k)$ represents the word

```math
b(a)=1\,a_k\,a_{k-1}\cdots a_1 .
```

That is, the newest branch bit is inserted immediately after the leading `1`.
With $F(\emptyset)=5$, the branch maps are

```math
T_0(x)=2x+\frac13,\qquad T_1(x)=\frac{2x-1}{3},
```

and

```math
F(a_1,\ldots,a_k)=T_{a_k}\cdots T_{a_1}(5).
```

This orientation matters.  The recursion is not the ordinary even/odd
recursion $F(2m)$, $F(2m+1)$ on positive integers; it is the recursion that
splits each fixed-length dyadic layer into two halves.

## Mean Normalization And Cascade Form

Define the mean-normalized layer variable

```math
G_k=\frac{F_k}{(4/3)^k}.
```

The two children of a value $G_k$ are

```math
G_{k+1,0}=\frac32G_k+c_k,
```

```math
G_{k+1,1}=\frac12G_k-c_k,
```

where

```math
c_k=\frac{1}{3(4/3)^{k+1}}.
```

For fair random branching, the random multiplier is

```math
A\in\left\{\frac32,\frac12\right\},
\qquad
\Pr(A=3/2)=\Pr(A=1/2)=\frac12.
```

The basic expectations are

```math
E[A]=1,\qquad
E[\log A]=\frac12\log\frac34<0,
```

and

```math
E[A^r]=\lambda_r
=\frac12\left((3/2)^r+(1/2)^r\right).
```

Consequences:

- The layer mean is exactly fixed:

```math
E[G_k]=5.
```

- Typical branches contract multiplicatively, because $E[\log A]<0$.
- The mean is carried by rare zero-heavy branch histories, so the sequence is
  not uniformly integrable in the naive finite-moment sense.
- Higher moments grow at rates controlled by $\lambda_r$.

This is the first place where the standard multiplicative-cascade literature is
relevant: mean preservation and typical contraction can coexist, with rare
large branches carrying mass.

## Moment Recurrences

Let $Y_k=G_k-5$ and let

```math
m_r(k)=E[Y_k^r].
```

The centered branch equations are

```math
Y_{k+1,0}=\frac32Y_k+d_k,
```

```math
Y_{k+1,1}=\frac12Y_k-d_k,
```

where

```math
d_k=\frac52+\frac{1}{3(4/3)^{k+1}}.
```

Therefore every centered moment is exactly recursive:

```math
m_r(k+1)
=\frac12\sum_{j=0}^r {r\choose j}
\left(\frac32\right)^j d_k^{r-j}m_j(k)
+\frac12\sum_{j=0}^r {r\choose j}
\left(\frac12\right)^j (-d_k)^{r-j}m_j(k).
```

In particular, the variance satisfies

```math
V_{k+1}=\frac54V_k+d_k^2.
```

Late-depth moment ratios numerically approach the multiplier rates
$\lambda_r$.  The standardized growth factor is

```math
\frac{\lambda_r}{\lambda_2^{r/2}}.
```

For every checked $r>2$, this factor is greater than `1`.  Thus variance
normalization does not produce a Gaussian-like limit; standardized skewness,
kurtosis, and higher moments grow rapidly.  The finite-layer laws are
tail-dominated.

## Tail And Large-Deviation Heuristic

For a branch path of length $k$ with zero-branch density $q=z/k$, the
multiplicative part is

```math
A_k(q)=\left(\frac32\right)^z\left(\frac12\right)^{k-z}
=\exp\left(k(q\log 3-\log 2)\right).
```

After variance normalization, the growth exponent subtracts
$\frac12\log\lambda_2=\frac12\log(5/4)$, so positive standardized growth
requires

```math
q>q_*=
\frac{\log 2+\frac12\log(5/4)}{\log 3}
\approx 0.7324867604.
```

The probability cost for such a zero density under fair branching is the
Bernoulli large-deviation rate

```math
I(q)=q\log(2q)+(1-q)\log(2(1-q)).
```

This gives the first concrete tail picture: the right tail comes from branch
histories with more than about `73.25%` zero branches.  A sharper tail theorem
should optimize the tradeoff between multiplier growth and binomial cost.

## Haar And Walsh Structure

For an unnormalized layer vector $F_k$, the next layer is

```math
L=2F_k+\frac13,\qquad R=\frac{2F_k-1}{3}.
```

Let $W_k$ be the unnormalized Walsh-Hadamard transform.  Then the two transform
blocks satisfy

```math
W_{k+1}^{\text{low}}=\frac83 W_k,
```

```math
W_{k+1}^{\text{high}}=\frac43 W_k+\frac23\,2^k e_0.
```

For $G_k=F_k/(4/3)^k$, pair averages are exactly the parent values:

```math
\frac{G_{k+1,0}+G_{k+1,1}}{2}=G_k.
```

The pair detail is

```math
\frac{G_{k+1,0}-G_{k+1,1}}{2}
=\frac12G_k+\frac{1}{3(4/3)^{k+1}}.
```

Thus Haar / Walsh analysis is native to this object.  Ordinary Fourier plots
are useful diagnostics, but the exact structure is dyadic.

## Fixed-Row Pullback To Rho

The strongest Collatz-side bridge is fixed-row conditioning.  When $(n,u)$ is
fixed, $3^u$ is constant and

```math
\rho(b)=2^{n+3}-3^uF(b).
```

Therefore, within one fixed row, ordering by $F$ is exactly reverse ordering by
$\rho$.  Moment and extremal information for $F$ becomes numerator information
for $\rho$.

### Adjacent Swap Principle

Suppose a rooted word contains an adjacent block `01` at positions $i,i+1$.
Let $r$ be the number of one bits strictly to the right of that block.  Swapping
`01` to `10` changes the rooted numerator by

```math
\rho(\cdots 10\cdots)-\rho(\cdots 01\cdots)
=-2^i3^r.
```

So moving a one bit left across a zero bit strictly decreases $\rho$.
Equivalently, moving a one bit right strictly increases $\rho$.

For leading-one words in a fixed row $(n,u)$, the rooted numerator extrema are:

```math
\rho_{\min}(n,u)=3^u-2^u,
```

attained by

```text
1^u0^{n-u},
```

and

```math
\rho_{\max}(n,u)
=3^{u-1}+2^{n-u+1}(3^{u-1}-2^{u-1}),
```

attained by

```text
1\,0^{n-u}1^{u-1}.
```

This is a direct numerator-side Collatz result.  The cascade made the
rearrangement visible, but the statement is about $\rho$ itself.

Because $D(n,u)$ is constant on the row, these also give fixed-root extrema for
$\rho/D$.  They do not by themselves solve the cyclic minimum over rotations,
integer admissibility, or divisibility by $D$.

### Cyclic Root-Switch Formula

For cycle coordinates, the object is not one rooted numerator but the full
rotation vector

```math
\rho_\bullet(b)
=
\bigl(\rho_0(b),\ldots,\rho_{n-1}(b)\bigr),
```

and the cycle-height statistic is

```math
\rho_{\min}(b)=\min_s \rho_s(b).
```

Rooted adjacent-swap monotonicity mostly survives in a stronger vector form.
Let an absolute adjacent swap exchange positions $i$ and $i+1$ modulo $n$.
For every rotation root except $s=i+1$, the swapped pair remains adjacent inside
the rooted word.  If the absolute pair is `01` and appears at rooted positions
$a,a+1$, with $r$ one bits strictly to the right, then

```math
\Delta_s
=
\rho_s(\cdots 10\cdots)-\rho_s(\cdots 01\cdots)
=
(2^a-2^{a+1})3^r
=
-2^a3^r.
```

For an absolute `10 -> 01` swap, the sign is reversed:

```math
\Delta_s=2^a3^r.
```

There is exactly one exceptional rotation root, $s=i+1$, where the swapped
adjacent pair straddles the root boundary.  This is the root-switch source.  In
the `01 -> 10` case, the old crossing-root word starts with `1` and ends with
`0`.  If $S$ denotes the contribution from all old one bits except the leading
one,

```math
S
=
\sum_{\substack{p>0\\ b_p=1}} 2^p3^{r_p},
```

then the crossing-root change is

```math
\Delta_{i+1}
=
2^{n-1}-3^{u-1}+2S.
```

For the reverse crossing case, where the old crossing-root word starts with
`0` and ends with `1`, let $S$ be the old contribution from all one bits except
the trailing one.  Then

```math
\Delta_{i+1}
=
3^{u-1}-2^{n-1}-\frac23S.
```

These formulas were checked exhaustively for all binary words through length
`10`.  They explain why rooted monotonicity is visible but not sufficient: all
non-crossing roots move with the local rooted rule, while the boundary-crossing
root can move strongly in the opposite direction and become the new minimum.

The exact local criterion is compact.  Let

```math
m=\min_s \rho_s(b),\qquad
g_s=\rho_s(b)-m.
```

After a local swap with rootwise changes $\Delta_s$,

```math
\rho_{\min}(b')-\rho_{\min}(b)
=
\min_s \bigl(g_s+\Delta_s\bigr).
```

Thus an adjacent swap improves the cyclic minimum exactly when
$\min_s(g_s+\Delta_s)>0$.  A root switch occurs when the minimizing index of
$g_s+\Delta_s$ is not one of the old minimizing roots.  This reduces the cyclic
bridge to a finite "gap plus local shock" calculation.

Small fixed-row enumeration supports the expected known extremal picture:
through checked rows up to `(20,12)`, adjacent-swap local maxima of
$\rho_{\min}$ are unique and coincide, up to rotation, with the balanced
Christoffel / high-cycle necklace; adjacent-swap local minima are unique and
coincide with the one-block / circuit necklace.  This is not claimed as new
cyclic extremal theory, because the high-cycle side is already known in the
Collatz cycle literature.  The new useful object is the root-switch formula,
which may let the existing Christoffel endpoint be studied through local
numerator shocks.

### Rotation Recurrence And Local Balancing

The full $\rho$ vector also has a cheap rotation recurrence.  Let
$R=\rho(b_0,\ldots,b_{n-1})$ and $u=\sum_i b_i$.  If the first bit is zero,
then

```math
\rho(b_1,\ldots,b_{n-1},b_0)=\frac{R}{2}.
```

If the first bit is one, then

```math
\rho(b_1,\ldots,b_{n-1},b_0)
=
\frac32\bigl(R-3^{u-1}\bigr)+2^{n-1}.
```

This makes the vector-level proof search fast enough to test local balancing.
The current experimental conjecture is:

> In each fixed row $(n,u)$, every non-Christoffel necklace has an adjacent
> swap that strictly increases $\rho_{\min}$, while the Christoffel / high-cycle
> necklace has no improving adjacent swap.

Equivalently, repeated best-improving adjacent swaps should flow to the
Christoffel necklace.  Exhaustive small-row checks found one local maximum,
and random greedy paths through rows up to length `36` reached the Christoffel
necklace without counterexamples.

In gap language, write a cyclic word by the zero gaps between consecutive one
bits.  An adjacent bit swap transfers one zero between adjacent gap entries.
The first balancing layer only forces the gaps to differ by at most one; that
is not enough.  The gap sequence itself must be recursively balanced, which is
exactly the Christoffel/Sturmian pattern.  This suggests the proof should be a
discrete balancing argument on cyclic gap sequences, with the root-switch
formula supplying the quantitative improvement criterion.

### Proof Attempt: Gap-Transfer Form

The active proof work has been extracted to
`rho-local-ladder-proof-work.md`.  This section remains as provenance for how
the local ladder conjecture emerged from the dyadic-affine $\rho$ thread.

Let a necklace with $u$ one bits be encoded by the cyclic zero-gap vector

```math
g=(g_0,\ldots,g_{u-1}),\qquad \sum_i g_i=n-u,
```

where $g_i$ is the number of zero bits after the $i$-th one.  For a rooted
rotation beginning at a one, define

```math
\Phi(g)
=
\sum_{t=0}^{u-1}2^{t+\sum_{h=0}^{t-1}g_h}3^{u-1-t}.
```

Then

```math
\rho_{\min}(g)=\min_j \Phi(g_j,g_{j+1},\ldots,g_{j-1}).
```

Rotations beginning at a zero cannot minimize, because rotating past a leading
zero divides $\rho$ by `2`.  Thus the cyclic problem is exactly the minimum of
this weighted prefix functional over cyclic shifts of the gap vector.

An adjacent bit swap is a local zero transfer in gap coordinates:

```math
(\ldots,g_i,g_{i+1},\ldots)
\mapsto
(\ldots,g_i-1,g_{i+1}+1,\ldots),
```

or the reverse transfer, whenever the donor gap is positive.  Therefore the
local-to-global conjecture can be stated without bit words:

> Among cyclic compositions of $n-u$ into $u$ gaps, the only local maximum of
> $\min_j\Phi(\operatorname{rot}_j g)$ under adjacent unit transfers is the
> balanced Christoffel gap necklace.

The current route to a proof is:

1. If the gap necklace is not cyclically balanced, there is an interval of
   length $\ell$ whose zero count differs from another interval of length
   $\ell$ by at least `2`.
2. Such an interval imbalance gives a boundary zero transfer that increases the
   lexicographically minimal cyclic prefix-sum vector

```math
\left(\sum_{h=0}^{t-1}g_{j+h}\right)_{t=1}^{u-1}
```

   among all rotations.
3. Since $\Phi$ is strictly increasing in every prefix-sum coordinate, the same
   transfer should increase the active $\rho_{\min}$ root.
4. The remaining technical point is to control inactive roots: after the
   transfer, no formerly inactive rotation may drop below the improved active
   minimum.  In the original bit language, this is exactly the exceptional
   root-switch shock accounted for by the $\Delta_s$ formula.

Checked evidence supports the skeleton:

- exhaustive gap-transfer search in sampled exact rows found local maxima
  exactly at cyclically balanced gap necklaces;
- every nonbalanced tested gap necklace had an improving adjacent transfer;
- tested improving transfers include one whose canonical gap necklace is
  lexicographically larger, giving a finite ascent potential;
- random greedy ascent through rows up to length `36` terminated at the
  Christoffel gap necklace.

This leaves a focused proof obligation: prove that the lexicographic prefix
improvement from a nonbalanced gap interval dominates the possible boundary
shock for all inactive rotations.  If that inequality is established, the
local-to-global theorem follows.

### Step-5 Spike: Inactive Root Control

The inactive-root issue was tested directly.  For each nonbalanced exact gap
row checked, choose the adjacent transfer with the largest positive change in
$\rho_{\min}$.  In every tested case:

- the old active root improves;
- no inactive root falls below the new minimum;
- therefore the transfer genuinely increases $\rho_{\min}$.

The de-risking also shows what not to try.  A naive margin bound such as
"inactive margin is at least active improvement" is false.  In some rows the
ratio

```math
\frac{\min_{\text{inactive }s}(g_s+\Delta_s)}
     {\min_{\text{active }s}\Delta_s}
```

is very small but still positive.  The inactive winner often has a large
negative $\Delta_s$, but it also starts with a large old gap
$\rho_s-\rho_{\min}$.  The right inequality should therefore be of the form

```math
\rho_s-\rho_{\min} > -\Delta_s
```

for the possible shock-winning inactive roots, not a comparison against the
active-root improvement.

This makes the proof path more precise: classify the rotations whose
$\Delta_s<0$ under a chosen balancing transfer, express their old gap
$\rho_s-\rho_{\min}$ in the gap-prefix coordinates, and prove that the old gap
dominates the negative shock.  The experiments suggest this domination is the
actual content of step 5.

The reproducible probe for this local program is
`tools/probe_rho_gap_local_ascent.py`.  It checks exact gap-necklace rows and
random larger rows for:

- local maxima under adjacent unit transfers;
- nonbalanced necklaces without an improving adjacent transfer;
- nonbalanced necklaces without an improving sorted rotation-value vector;
- agreement with the floor-envelope mechanical endpoint.

Current probe evidence:

- exact rows `(u,z)=(7,5),(8,6),(10,8),(13,8)` have a single local maximum,
  the mechanical / Christoffel gap necklace;
- every nonbalanced necklace in those exact rows has an improving adjacent
  transfer;
- every nonbalanced necklace in those exact rows also has a transfer that
  lexicographically raises the sorted rotation-value vector
  `sort(rho_values(g))`;
- random rows `(17,11),(25,16),(40,27),(60,39)` with 500 nonbalanced samples
  each had no ascent or sorted-ascent failures.

This suggests a stronger ladder theorem may be available:

```math
\operatorname{sort}(\rho_\bullet(\tau g))
>
\operatorname{sort}(\rho_\bullet(g))
```

for some adjacent transfer $\tau$ whenever $g$ is non-Christoffel.  If true,
root switching becomes harmless because the whole ordered rotation-value
profile ascends, not only its first coordinate.

A still stronger weak-supermajorization version is false: even clumped rows can
raise the sorted vector lexicographically without raising every partial sum of
the sorted rotation values.  The viable potential is therefore sorted
lexicographic ascent, not full majorization of all lower tails.

### Exact Gap-Transfer Delta

The crux lemma can be stated with no hidden cyclic notation.  Consider the
unit transfer

```math
g_i\mapsto g_i-1,\qquad g_{i+1}\mapsto g_{i+1}+1.
```

For a rotation beginning at gap $j$, let

```math
p\equiv i-j \pmod u
```

be the donor gap's position in that rotated gap vector.  Let

```math
T_t(g^{(j)})=2^{t+\sum_{h=0}^{t-1}g_{j+h}}3^{u-1-t}
```

be the $t$-th nonconstant term of $\Phi(g^{(j)})$.

If $p<u-1$, only one prefix contains the donor gap but not the receiver gap,
so the rotation loses exactly one half-term:

```math
\Delta_j=-\frac12 T_{p+1}(g^{(j)}).
```

If $p=u-1$, the receiver gap is first in the rotation and every nonconstant
prefix contains the receiver but not the donor.  Hence the rotation gains all
nonconstant terms once:

```math
\Delta_j=\Phi(g^{(j)})-3^{u-1}.
```

This identity was checked against direct $\Phi$ recomputation on random gap
vectors.  It reduces the inactive-root condition for a proposed transfer to

```math
\Phi(g^{(j)})-\rho_{\min}
>
\frac12T_{p+1}(g^{(j)})
\qquad (p<u-1).
```

The positive branch $p=u-1$ cannot block an improvement.  Therefore the whole
local-to-global theorem reduces to finding, for every nonbalanced gap necklace,
an adjacent unit transfer for which the one-term loss inequalities above hold
for every nonpositive branch and at least one branch lands above the old
minimum.

### Oriented Transfer Reduction

The inactive-root problem simplifies if the adjacent transfer is oriented
relative to a chosen root.  Let

```math
F_i(g)=\Phi(g_i,g_{i+1},\ldots,g_{i-1}),
\qquad
R(g)=\min_i F_i(g),
\qquad
B=3^{u-1}.
```

Assume $g_q>0$ and move one unit from $g_q$ to the previous gap:

```math
g_q\mapsto g_q-1,
\qquad
g_{q-1}\mapsto g_{q-1}+1.
```

For the root beginning at $q$, every nonconstant prefix contains $g_q$ and not
$g_{q-1}$, so every nonconstant term is halved:

```math
F_q(g')=B+\frac{F_q(g)-B}{2}.
```

For every other root, exactly one proper prefix contains the receiver
$g_{q-1}$ but not the donor $g_q$, so that root strictly increases.  Hence the
oriented move strictly increases $\rho_{\min}$ if and only if

```math
B+\frac{F_q(g)-B}{2}>R(g),
```

or equivalently

```math
F_q(g)>2R(g)-B.
```

The local ladder theorem is therefore reduced to the following slack-existence
lemma:

```math
g \text{ nonbalanced}
\quad\Longrightarrow\quad
\exists q\text{ with }g_q>0
\text{ and }
F_q(g)>2R(g)-3^{u-1}.
```

This is stronger and cleaner than the earlier arbitrary-transfer inactive-root
condition.  A proof of the slack lemma gives an explicit improving move: shift
one zero from $g_q$ to $g_{q-1}$.

The adjacent rooted values also satisfy the exact recurrence

```math
3F_i(g)-2^{g_i+1}F_{i+1}(g)=3^u-2^{u+z}.
```

Equivalently, with $D=2^{u+z}-3^u$,

```math
2^{g_i+1}F_{i+1}(g)=3F_i(g)+D.
```

This suggests the contrapositive proof target:

```math
\left(
F_q(g)\le 2R(g)-3^{u-1}
\text{ for every }q\text{ with }g_q>0
\right)
\quad\Longrightarrow\quad
g\text{ is cyclically balanced}.
```

The recurrence should propagate the low-slack inequalities around the cycle
and force all equal-length cyclic interval sums to differ by at most one.  This
is now the preferred local-ladder proof target.

### Centered-Walk Slack Target

The slack lemma appears to have an even sharper centered-walk form.  Define

```math
A_i(g)=F_i(g)-3^{u-1}
```

and the centered partial sums

```math
S_0=0,\qquad
S_{k+1}=S_k+g_k-\frac{z}{u}.
```

Let $q$ be a cyclic index where $S_q$ is minimal and $r$ a cyclic index where
$S_r$ is maximal.  Then for every proper length $t$,

```math
\sum_{h=0}^{t-1}g_{q+h}
=\frac{tz}{u}+S_{q+t}-S_q
\ge \frac{tz}{u},
```

while

```math
\sum_{h=0}^{t-1}g_{r+h}
=\frac{tz}{u}+S_{r+t}-S_r
\le \frac{tz}{u}.
```

After integrality,

```math
P_q(t)\ge \left\lceil\frac{tz}{u}\right\rceil,
\qquad
P_r(t)\le \left\lfloor\frac{tz}{u}\right\rfloor.
```

Thus the minimum-centered root is termwise at least the upper envelope, and
the maximum-centered root is termwise at most the lower envelope.  In primitive
rows, this already gives $A_q\ge 2A_r$, with equality exactly in the balanced
endpoint case.  Experiments suggest the following nonprimitive-compatible
strengthening is the right crux:

```math
g\text{ nonbalanced}
\quad\Longrightarrow\quad
\exists q\in\arg\min S,\ \exists r\in\arg\max S
\text{ such that }
A_q(g)>2A_r(g).
```

Since $R(g)-3^{u-1}=\min_i A_i(g)\le A_r(g)$, this implies

```math
A_q(g)>2(R(g)-3^{u-1}),
```

which is exactly the oriented-transfer slack condition
$F_q(g)>2R(g)-3^{u-1}$.

The remaining proof problem has therefore become a weighted centered-walk
separation lemma.  For primitive rows it follows from the ceiling/floor
envelope plus strict nonbalanced surplus.  For nonprimitive rows, the terms
with $tz/u\in\mathbb Z$ are not automatically doubled, so the proof must show
that nonbalanced surplus on the other terms more than compensates.  Exact rows
tested so far support this stronger $A_{\min S}>2A_{\max S}$ inequality.

The primitive-row proof shape is now essentially isolated.  If
$\gcd(u,z)=1$, then $tz/u$ is nonintegral for $1\le t<u$, so

```math
\left\lceil\frac{tz}{u}\right\rceil
=
\left\lfloor\frac{tz}{u}\right\rfloor+1.
```

For $q\in\arg\min S$ and $r\in\arg\max S$, every nonconstant term of $A_q$ is
therefore at least twice the corresponding nonconstant term of $A_r$:

```math
A_q\ge 2A_r.
```

Equality requires all $q$-root prefix sums to be the upper mechanical envelope
and all $r$-root prefix sums to be the lower mechanical envelope.  By the
standard finite balanced-word characterization, this is exactly the balanced
mechanical necklace.  Thus in primitive rows every nonbalanced necklace gives

```math
A_q>2A_r\ge 2\min_i A_i,
```

and hence the oriented transfer from $g_q$ to $g_{q-1}$ strictly increases
$\rho_{\min}$.  The local ladder theorem is therefore reduced to extending this
weighted separation across the nonprimitive rows, where the integer-envelope
terms split the word into repeated quotient structure.

### Global Floor-Envelope Theorem

The endpoint theorem has a shorter route than the local-transfer conjecture.
Here is the lemma sequence in gap coordinates.

**Lemma 1: one-root reduction.**  It is enough to minimize over rotations that
begin at a one bit.  If a rooted word begins with a zero, rotating past that
zero divides the numerator by `2`, so the zero-root value is not minimal.
Thus

```math
\rho_{\min}(g)=\min_j \Phi(g_j,g_{j+1},\ldots,g_{j-1}).
```

**Lemma 2: floor-root bound.**  Let $z=n-u$ be the number of zero gaps and
define centered partial sums

```math
S_0=0,\qquad
S_k=\sum_{h=0}^{k-1}\left(g_h-\frac{z}{u}\right),
```

extended periodically by $S_{k+u}=S_k$.  Choose a cyclic root $j$ where $S_j$
is maximal.  For every $1\le t<u$,

```math
\sum_{h=0}^{t-1}g_{j+h}
=
\frac{tz}{u}+S_{j+t}-S_j
\le
\frac{tz}{u}.
```

Since the left side is an integer,

```math
\sum_{h=0}^{t-1}g_{j+h}\le\left\lfloor\frac{tz}{u}\right\rfloor.
```

Because $\Phi$ is strictly increasing in each prefix-sum coordinate,

```math
\rho_{\min}(g)
\le
H(u,z)
=
\sum_{t=0}^{u-1}
2^{t+\left\lfloor tz/u\right\rfloor}3^{u-1-t}.
```

**Lemma 3: mechanical sharpness.**  The lower mechanical / Christoffel gap
vector

```math
g_t
=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor
```

has one root with all prefix sums exactly $\lfloor tz/u\rfloor$, so
$\Phi=H(u,z)$ at that root.  For every other root of the same mechanical
necklace, every length-$t$ interval has zero count at least
$\lfloor tz/u\rfloor$ by the finite balanced-word property.  Hence every root
has $\Phi\ge H(u,z)$, and the displayed root has $\Phi=H(u,z)$.  Therefore

```math
\rho_{\min}(g_{\text{mech}})=H(u,z).
```

**Theorem: fixed-row high endpoint.**  Combining Lemma 2 and Lemma 3, the lower
mechanical / Christoffel gap necklace globally maximizes $\rho_{\min}$ in the
fixed row.  The maximizer is unique up to rotation in the primitive case
$\gcd(u,z)=1$; otherwise the periodic mechanical repetition gives the same
necklace-level endpoint.

This proves the global endpoint independently of the local root-switch
program.  The local-transfer conjecture remains stronger: it asks whether every
non-Christoffel necklace has an improving adjacent transfer, i.e. whether the
Christoffel endpoint is the unique local attractor under adjacent gap dynamics.
The global theorem should be treated as the main fixed-row extremal result; the
root-switch and inactive-root formulas explain the local ascent mechanism.

## What Transfers To $\rho/D$

What transfers cleanly:

- fixed-row rooted order, because $D(n,u)$ and $3^u$ are constant;
- fixed-row rooted extrema;
- fixed-row rooted moments of $\rho$, via the affine relation to $F$;
- monotonicity under adjacent swaps;
- diagnostic comparisons of increasing-$F$ order and increasing-$\rho/D$ order.

What does not transfer directly:

- divisibility statements $D\mid\rho$;
- cyclic-root minima $\min_k \rho_k(b)$ without separately analyzing rotations;
- integer admissibility of a cycle coordinate;
- Hercher / Simons local-minimum constraints;
- denominator-sensitive cancellation in $\gcd(D,\rho)$.

The right use is therefore numerator geometry first, denominator arithmetic
second.  The transformed cascade gives a tractable model for the wild side of
the quotient $\rho/D$, but the denominator interaction remains a separate
problem.

## Literature Buckets

The structure appears to be Collatz-derived but not Collatz-specific.  Known
theory should be used as a toolkit and a warning label.

### Collatz-Specific Cycle Literature

The cyclic-rotation bridge overlaps known cycle terminology.  In particular,
the bottom one-block / circuit side and the top balanced / high-cycle side are
not new phenomena.  Recent "high cycle" literature characterizes the
high-cycle parity vector by evenly spreading the one bits; the resulting word is
an upper Christoffel word.  ScienceDirect's section snippets for "Collatz high
cycles do not exist" describe the parity-vector setup, the circuit as the
one-block low member, and the high-cycle vector as the balanced Christoffel
word with one positions $\lfloor ki/x\rfloor$.

The contribution of the present thread is narrower:

- the shifted coordinate $F$ gives an exact affine cascade explanation for
  rooted numerator structure;
- the adjacent-swap theorem gives a simple rooted $\rho$ monotonicity proof;
- fixed-row pullback explains which parts are directly numerator facts;
- the cyclic bridge should be compared against the existing circuit/high-cycle
  and AB/Christoffel literature before claiming new cyclic extremal results.

Useful pointers:

- "Collatz high cycles do not exist", Discrete Mathematics, volume 349,
  issue 3, March 2026, article 114812,
  <https://www.sciencedirect.com/science/article/pii/S0012365X25004200>.
  An open preprint is available at
  <https://hal.science/hal-04261183/file/main.pdf>.
- John L. Simons, "On the (non-)existence of m-cycles for generalized Syracuse
  sequences", Acta Arithmetica 131 (2008), 217--254,
  <https://doi.org/10.4064/aa131-3-2>.
- `coreli` documentation for parity vectors and rational cycles,
  <https://dna.hamilton.ie/tsterin/coreli/docs/>.

### Random Affine Recursions And Perpetuities

The recursion has the form $X_{k+1}=A_kX_k+B_k$.  Kesten-Goldie theory studies
stationary solutions and power-law tails for equations of the form
$X\stackrel{d}{=}AX+B$.  A useful accessible reference point is Kevei's note on
the Kesten-Grincevicius-Goldie theorem:

- Peter Kevei, "A note on the Kesten-Grincevicius-Goldie theorem",
  <https://arxiv.org/abs/1512.07262>.

Caution: our mean-normalized raw recursion has a decaying additive term and a
limiting common fixed point at `0`.  Standard stationary Kesten-Goldie theorems
should not be imported without checking hypotheses.  The tail mechanism is
similar, but the finite-depth Collatz-derived object is special.

### Multiplicative Cascades

The most relevant bucket is multiplicative cascades: $E[A]=1$ but
$E[\log A]<0$, so typical branches shrink while rare branches carry mass.
Moment criteria and martingale convergence questions are standard here.

- Kenneth J. Falconer, "Higher moments for random multiplicative measures",
  <https://ems.press/journals/jfg/articles/13327>.

The immediate translation is the moment-growth formula
$\lambda_r=E[A^r]$ and the failure of higher standardized moments to stabilize.

### de Rham And Self-Affine Functional Equations

The dyadic two-map construction belongs to the de Rham / self-affine
functional-equation lineage.  The classical setting usually assumes
contractive maps; our natural mean normalization is not uniformly contractive,
while stronger normalizations $\alpha>2$ are.

- T. D. Howroyd, "On Certain Simultaneous Functional Equations", which points
  back to de Rham's functional-equation work,
  <https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/on-certain-simultaneous-functional-equations/F6B38F08D6AEFD605DC9FF6C96032BAB>.

This bucket is useful for real / symbolic extensions, especially after
choosing a normalization that makes both branch maps contractive.

### Haar, Walsh, And Dyadic Martingales

Because the recursion is dyadic, Haar and Walsh tools are structurally better
than ordinary Fourier tools.  A nearby stochastic-process reference point is:

- Wei Zhang and Marjorie G. Hahn, "Haar-Based Multiresolution Stochastic
  Processes",
  <https://ideas.repec.org/a/spr/jotpro/v25y2012i3d10.1007_s10959-010-0333-4.html>.

The current object is not a generic Haar series, but the transform recurrence is
exact and should support scale-energy formulas.

## Immediate Research Program

1. Prove and document the adjacent-swap theorem for rooted $\rho$ cleanly,
   then add focused tests around `cyclic_numerator`.
2. Build the cyclic rotation bridge: rooted monotonicity is useful, but cycle
   coordinates use $\min_k \rho_k(b)$.  Study how rooted extrema and adjacent
   swaps behave under all cyclic roots.
3. Try to prove the local balancing conjecture: every non-Christoffel necklace
   has an adjacent zero-transfer move with
   $\min_s((\rho_s-\rho_{\min})+\Delta_s)>0$.
4. Derive fixed-row dynamic programs for $\rho$ moments from the $F$ branch
   system, without enumerating all $\binom{n-1}{u-1}$ words.
5. Compare fixed-row $F$ moment / tail predictions to fixed-row $\rho/D$ order
   statistics and to cyclic-root statistics $\min_k \rho_k$.
6. Derive exact Walsh scale-energy recurrences rather than only plotting them.
7. Turn the zero-density large-deviation heuristic into explicit upper/lower
   tail bounds for $F$ and then ask which parts survive fixed-row conditioning.
8. Use the fixed-row monotonicity envelope to localize possible high
   $\gcd(D,\rho)$ or $D\mid\rho$ witnesses, but do not expect divisibility to
   follow from the cascade alone.

The open channels can be grouped as follows.

- **Fixed-row moment theory.**  Turn the row-conditioned branch dynamic program
  into formulas or efficient routines for rooted $\rho$ moments.
- **Cyclic rotation bridge.**  Relate rooted monotonicity and rooted extrema to
  $\rho_{\min}(b)=\min_k \rho_k(b)$, the quantity used by cycle-coordinate and
  AB-minimax work.
- **Residue / divisibility overlay.**  Test whether fixed-row monotonicity or
  near-extreme rooted $\rho$ values correlate with $\gcd(D,\rho)$ or
  $D\mid\rho$ after the denominator is restored.
- **Haar/Walsh scale energy.**  Convert the observed transform recurrences into
  closed scale-energy formulas for the numerator landscape.
- **Large deviations.**  Make the zero-density tail heuristic into explicit
  bounds and then condition on fixed $u$.
- **Known-theory alignment.**  Identify which multiplicative-cascade,
  smoothing-transform, de Rham, and Walsh-martingale theorems apply directly,
  and where the nonstationary additive term blocks direct import.
- **Package extraction.**  Promote the adjacent-swap theorem and fixed-row
  rooted extrema to tested helpers or at least focused tests around
  `cyclic_numerator`.

## Current Status

This thread has already produced one concrete Collatz-side result: fixed-row
rooted $\rho$ is monotone under adjacent `01 -> 10` swaps, with explicit rooted
minimum and maximum words.

The broader cascade, moment, Walsh, and tail theory explains the global shape
of the transformed coordinate $F$.  Its most promising role is as a tractable
numerator-side model whose fixed-row restrictions can be pulled back to
$\rho$, then compared against the denominator-sensitive cycle coordinate
$\rho/D$.

## Boundedness Lens In $Q_{\text{odd}}$

For finite prefixes, the same numerator controls rational trajectory growth.
If a parity block $b$ has length $n$, odd count $u$, and numerator $\rho(b)$,
then the composed accelerated map is

```math
T_b(x)=\frac{3^u x+\rho(b)}{2^n}.
```

Thus finite-time size has two channels:

```math
\text{multiplicative drift}=\frac{3^u}{2^n},
```

and

```math
\text{additive injection}=\frac{\rho(b)}{2^n}.
```

This gives a useful way to phrase boundedness questions in $Q_{\text{odd}}$.
Subcritical prefixes, where $u/n$ stays below $\log_3 2$ with margin, contract
the inherited starting value.  Sustained growth would have to come either from
repeated near-critical or supercritical odd-density prefixes, or from unusually
large additive injection arranged often enough to overcome contraction.

The rho-cascade results locate the additive channel.  Typical normalized
branches contract, while rare zero-heavy histories carry large mass; fixed-row
extrema are attained by recursively balanced / Christoffel placement.  So the
boundedness-relevant heuristic is not that $\rho$ is bounded.  It is that
unbounded behavior must repeatedly realize rare, favorable combinations of
odd-density drift and high-injection numerator geometry.

This remains probabilistic and symbolic unless coupled to actual parity
dynamics in $Q_{\text{odd}}$.  But it provides a concrete diagnostic program:

- track prefix pairs $(u_n,\rho_n)$ along rational orbits;
- compare $\rho_n/2^n$ to the fixed-row Christoffel envelope $H(u_n,n-u_n)$;
- measure how often actual orbits visit high-tail numerator regions;
- separate subcritical drift, near-critical drift, and supercritical
  excursions before asking for global boundedness.

In this sense the rho work gives an opening toward rational boundedness: it
isolates where sustained growth would have to be hiding, without by itself
proving that those rare symbolic patterns cannot occur along true orbits.
