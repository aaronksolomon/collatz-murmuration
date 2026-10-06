# AB Minimax Development Notes

This note collects the exploratory route, supporting lemmas, and discarded
approaches around the AB minimax problem. The formal theorem is now written
separately in `ab-minimax-proof.md`. The foundational rational-cycle
framework (Q[[2]] domain, uniqueness of rational cycles, $\rho$ formula, integer
criterion) is established in Lagarias (1990); see `../cycle-bounds/cycles.md` § References.

## Goal

For a fixed cycle length $n$ and odd-step count $u$, each parity vector

```math
b \in \{0,1\}^n, \qquad \sum_i b_i = u,
```

determines a rational cycle solution

```math
x(b) = (x_1(b), \ldots, x_n(b)).
```

The computational claim is that a structured AB parity pattern gives the
largest possible minimum coordinate:

```math
\min_i x_i(b_{AB}) = \max_b \min_i x_i(b).
```

For the cycle lower-bound argument, equality is stronger than necessary. It is
enough to prove an upper bound:

```math
\min_i x_i(b) \leq M(n,u)
```

for every parity vector $b$, where $M(n,u)$ is achieved by, or bounded by, the
AB construction. Then every integer cycle of length $n$ must have a coordinate
at most $M(n,u)$.

## Theorem Status

| Statement | Status | Current role |
|-----------|--------|--------------|
| Rational cycle and cyclic $\rho$ formulas | Established | Converts parity words into exact cycle coordinates |
| Lemma M: $M(n,u)$ increases with $u$ | Proved | Reduces the exclusion problem to $u = max_one_count_positive_denom(n)$ |
| AB is the exhaustive minimax winner for tested small $n$ | Computed | Historical check on the proved row theorem |
| Every swap away from AB creates $00$ | False | Replaced by a multi-case swap analysis |
| Zero-defect ascent | Proved for AB rows | Any word with a $00$ defect admits a strict count-preserving ascent move |
| Long-run ascent after zero cleanup | Proved for AB rows | Any zero-free word with a one-run of length at least $3$ admits a strict ascent move |
| H1 on AB rows | Proved from O1, O2, and C1-C3 | Main result in the rows admitting an $A/B$ model |

## Current Proof Route

The live proof strategy now separates into an **outer reduction** and an
**inner $A/B$ theorem**.

Outer reduction for the AB-relevant rows $z=n-u$ with $z\le u<2z$:

For the cycle-length application, Lemma M places us on the top feasible row
$u=max\_one\_count\_positive\_denom(n)$; for the nontrivial rows of interest
this lies in the strip above.  The endpoint $u=z$ is the all-$A$ case, and
$u=2z$ is outside the positive-denominator regime.

1. In a positive cyclic profile, every minimum is at a $01$ boundary and every
   maximum is at a $10$ boundary.
2. Eliminate every $00$ defect by a strict ascent move.
3. Once zeros are isolated, eliminate every one-run of length at least $3$ by
   another strict ascent move.
4. The surviving words are cyclic compositions of $A=10$ and $B=110$.

The inner theorem now has a direct gap proof:

1. Replace $A$ and $B$ by their boundary maps

   ```math
   A(x)=\frac{3x+1}{4},
   \qquad
   B(x)=\frac{9x+5}{8}.
   ```

2. Encode each cyclic block word by the cyclic gap vector of $A$-run lengths
   between successive $B$ blocks.
3. Write each rooted boundary value as a positive weighted sum over predecessor
   gap arcs.
4. Apply the ceiling-envelope lemmas below.

| Lemma | Needed statement | Current status |
|-------|------------------|----------------|
| **A1** balanced sawtooth | The balanced rooted word is the upper mechanical word, hence has discrepancy numerators $0, m-q, 2(m-q), \ldots \pmod m$, with the expected shorter repeated period when $\gcd(m,q)>1$. | Essentially reduced to standard ceiling-word arithmetic |
| **A2** trough-root compatibility | In the positive-denominator regime, the upper mechanical root is an affine trough root. For the canonical AB word this is the $k^*=0$ fact needed by the fast bound computation. | Balanced-word root proved. A full competitor-root characterization is now optional for H1 because the ceiling-envelope proof compares against every necklace without re-rooting them first |
| **A3** transformed suffix dominance | For every affine-trough-rooted competitor, the balanced path dominates every transformed suffix sum. | Too strong globally; useful sufficient criterion only |
| **C1-C3** ceiling envelope | Every $A/B$ necklace has some boundary below the count-only ceiling envelope, and the upper mechanical necklace attains that envelope at its trough. | Proved in gap coordinates; this closes the sharp inner theorem without the old competitor-root converse |

The dependency is important:

```text
A1 identifies the candidate path.
C1 gives every necklace a ceiling-controlled boundary.
C2 shows the upper mechanical necklace attains that envelope at a trough.
C3 closes the sharp inner minimax theorem.
```

The earlier Abel-summation route remains informative, but its global suffix
dominance hypothesis is stronger than H1 needs and is false in larger rows. The
active proof is now the direct ceiling-envelope argument formalized in
`ab-minimax-proof.md`:

```text
ceiling rotation + mechanical equality case => sharp inner theorem.
```

The outer reduction is now essentially separate from the remaining sharp work.
After the ascent lemmas below, every global minimax candidate in an AB row is
already $A/B$-admissible. The cycle-lemma ceiling envelope below gives a much
shorter proof of the inner theorem: every $A/B$ necklace has some
boundary below a count-only ceiling envelope, and the upper mechanical necklace
attains that envelope at its trough.

## Current Evidence and Notebook Targets

### Sparse Cycle Notebook

Notebook:

```text
notebooks/nb cycles/sparse_cycle.ipynb
```

Important cells:

- cell 6: `calc_ab_count(n, u)`
- cell 8: `uniform_cyclic_distribution(n, u)`
- cell 29: `build_table(...)`
- cell 35: brute-force max-min check

This is the main working notebook. It constructs the AB candidate, solves the
cyclic sparse system, records the smallest coordinate, and checks small cases by
enumerating canonical parity vectors.

The most important observation is in the brute-force check: for the tested
small case, the sequence with the largest minimum coordinate agrees with the
uniform AB sequence.

### Unique Binary Sequences Notebook

Notebook:

```text
notebooks/unique binary sequences.ipynb
```

Important cells:

- cell 4: enumerates unique sequences and records the smallest canonical
  sequence for a sample $(n,u)$;
- cell 7: early `generate_min_sequence(n, u)` attempt;
- cell 8: AB count spreadsheet;
- cell 9: explicit length-10000 AB word construction.

Cell 9 is especially useful because it gives a constructive large example:

```text
BBBA*76 + ((BBBA*4) + A)*199 + BABA
```

After replacing

```text
A = 10, \qquad B = 110,
```

this produces a parity vector of length $10000$ with $6309$ ones, matching
`max_one_count_positive_denom(10000)`.

This notebook may contain the seed of the general constructive AB recipe.

### Matrix Cycle Exploration Notebook

Notebook:

```text
notebooks/nb cycles/matrix_cycle_explore.ipynb
```

Important cells:

- cells 18-22: enumeration and ordering of canonical sequence solutions;
- cell 32: symbolic denominator terms;
- cells 38-40: Stirling/binomial bounds and transition-point search.

This notebook is useful for bounding the denominator and understanding how the
cyclic solution changes across parity vectors. It is not yet the max-min proof,
but it may provide inequalities needed to control the denominator/numerator
scale.

### Rho Function Notebooks

Notebooks:

```text
notebooks/nb rho functions/r_func2.ipynb
notebooks/nb rho functions/r_func_old.ipynb
```

Important cells:

- `r_sum(...)`;
- $r_min_f(u) = 3^u - 2^u$;
- $r_max_f(n, u) = r_min_f(u) * 2^(n-u)$.

These notebooks may be useful if the proof is expressed in terms of numerator
or residual sums rather than matrix coordinates.

## Computational Evidence

The current evidence is strong computational evidence, not a proof.

- `ab_minimax_explore.ipynb` exhaustively checks the positive-denominator rows
  through $n=14$. In every checked row from $n=4$ to $n=14$, the AB candidate is
  the unique minimax winner.
- For $n=15$, $u=9$, every distinct necklace reachable from the AB candidate by
  one fixed-$u$ bit swap has smaller $\rho_{\min}$.
- Across the tested non-alternating AB rows, the minimizing rotation has local
  context `0101101`, while the maximizing rotation has local context `0110101`.
- Inside sampled $A/B$ block families with at most eight $A$ blocks and eight
  $B$ blocks, the same balanced word maximizes the floor, minimizes the ceiling,
  and minimizes total boundary spread.

## Why AB Is Extremal

The conjecture is easiest to motivate geometrically. At fixed $(n,u)$, every
word uses the same total numbers of upward and downward steps, and every valid
coordinate profile must close back on itself after one circuit. A steep local
rise must therefore be paid for by a compensating fall somewhere else in the
same profile.

The minima are not free to occur anywhere: in a positive cycle they occur at
$01$ boundaries, while maxima occur at $10$ boundaries. The minimax problem is
therefore about keeping all candidate troughs high around a closed loop. Long
one-runs and long zero-runs visibly widen the oscillation. The AB construction
does the opposite: it avoids the coarse local defects and distributes the
stronger $B$ excursions as evenly as the density allows.

The working intuition is that any departure from that balance leaves at least
one $01$ boundary under-supported, so one trough drops below the AB floor. AB is
expected to win not because one local motif is magic by itself, but because
fixed counts plus cyclic closure turn uneven ordering into a wider oscillation:
some crest is pushed higher and some trough is forced lower.

The opposite endpoint of a row is also explicit. The clumped necklace
$1^u0^{n-u}$ realizes the absolute floor

```math
\rho_{\mathrm{abs\,min}}(u)=3^u-2^u.
```

The AB conjecture concerns the other endpoint: the balanced arrangement appears
to realize the largest possible row minimum.

## Analytic Core of the Current Route

The alternating word

```text
AAAA... = 1010...
```

is a repeated traversal of the known $\{1,2\}$ cycle. Replacing one $A=10$ by
one $B=110$ adds one odd step while keeping the zero count fixed, so the AB
construction can be read as the minimal-disturbance way to distribute the
required extra odd steps around the alternating baseline.

For rooted block words, the two boundary maps are

```math
A(x)=\frac{3x+1}{4},
\qquad
B(x)=\frac{9x+5}{8}.
```

Both satisfy $b_i=a_i-\tfrac12$. If

```math
P_i=\prod_{j\ge i}a_j,
```

then the affine numerator obeys

```math
\sum_i b_iP_{i+1}
  =
P_0+\frac12\sum_{i=1}^{m-1}P_i-\frac12P_m.
```

At fixed block counts, $P_0$ and $P_m$ are constant, so maximizing the rooted
trough is equivalent to maximizing the interior suffix-product sum. Writing

```math
P_i
  =
\left(\frac34\right)^{m-i}
\left(\frac32\right)^{B_{\mathrm{suffix}}(i)}
```

connects the objective directly to the rooted cumulative $B$-count path.

A hoped-for pointwise prefix comparison fails. The stronger evidence is instead
weighted: after writing

```math
B_{\mathrm{suffix}}(i)
  =
\frac{q(m-i)}{m}-d_i,
```

the suffix products become

```math
P_i
  =
\left(\frac34\right)^{m-i}
\left(\frac32\right)^{q(m-i)/m}
\left(\frac32\right)^{-d_i}.
```

The balanced path has the rigid arithmetic sawtooth

```text
0, m-q, 2(m-q), ... mod m,
```

with a shorter repeated period when $\gcd(m,q)>1$. Distinct rooted words can
have the same discrepancy multiset but different trough values, so plain
Schur-convexity is not enough; the order of the excursions matters.

This now gives a precise form of $A1$. If

```math
U_i=\left\lceil\frac{iq}{m}\right\rceil,
```

and the $i$th block is $B$ exactly when $U_i-U_{i-1}=1$, then the resulting
word is the upper mechanical word. Its discrepancy numerator is

```math
N_i=mU_i-qi=(-qi)\bmod m,
```

so the path is exactly

```text
0, m-q, 2(m-q), ... mod m.
```

When $\gcd(m,q)>1$, the residue path repeats on the shorter period
$m/\gcd(m,q)$. Thus $A1$ is no longer a speculative lemma; the remaining work is
to connect this combinatorial root to the affine trough root.

Write

```math
P_i=w_ig_i,
\qquad
w_i=\alpha^{m-i},
\qquad
\alpha=\left(\frac34\right)\left(\frac32\right)^{q/m},
\qquad
g_i=\left(\frac32\right)^{-d_i}.
```

In the positive-denominator $A/B$ regime, $\alpha<1$, so $w_i$ increases with
$i$. For

```math
h_i=g_i^{\mathrm{bal}}-g_i^{\mathrm{comp}},
```

Abel summation gives

```math
\sum_i w_i h_i
  =
w_1\sum_i h_i
  +
\sum_{k=2}^{m-1}(w_k-w_{k-1})\sum_{i=k}^{m-1}h_i.
```

Thus it is enough to prove transformed suffix dominance:

```math
\sum_{i=k}^{m-1}
\left(\frac32\right)^{-d_i^{\mathrm{bal}}}
\ge
\sum_{i=k}^{m-1}
\left(\frac32\right)^{-d_i^{\mathrm{comp}}}
\qquad\text{for every }k.
```

No sampled counterexample appeared in the first checked $\alpha<1$ families, so
this was an attractive early route.  It is now superseded by the direct rooted
optimality route below: larger positive families do contain counterexamples to
global transformed-suffix dominance.

### Integer-walk reading of A3

Although the cycle coordinates are rational, the rooted discrepancy path is an
integer walk after clearing denominators. If $C_i$ is the prefix count of $B$
blocks, define

```math
N_i=mC_i-qi.
```

Then $N_0=N_m=0$, with steps

```text
B: +(m-q),
A: -q.
```

The rational discrepancy is $d_i=N_i/m$. Hence $A3$ is a statement about a
two-step integer walk followed by the transform
$N\mapsto(3/2)^{-N/m}$.

The rooting condition is essential. Compared at arbitrary roots, the suffix
dominance statement is false. It is only observed after each word is rooted at
its affine trough. Most sampled trough-rooted walks satisfy $N_i\ge0$, but a
small dense residual class has negative excursions. This is why $A2$ is a real
prerequisite for a clean proof of $A3$, not merely a normalization detail.

### Current A2 refinement

The affine root has an exact algebraic description. For a rooted block word
$w$, let

```math
S(w)=\sum_{i=1}^{m-1}P_i
```

be the interior suffix-product sum. At fixed block counts, the closed-cycle
boundary value is affine-linear in $S(w)$, so the affine trough roots are
exactly the rotations minimizing $S(w)$.

That does not yet give a purely combinatorial characterization for arbitrary
competitors, but it sharpens the balanced case considerably:

- the upper mechanical word is the balanced candidate root;
- in every sampled positive-denominator family with at most eight $A$ blocks
  and eight $B$ blocks, that upper mechanical word is itself an $S$-minimizing
  affine trough root;
- in the same sampled range, the affine trough roots of the balanced word are
  exactly the rotations whose discrepancy walk satisfies $N_i\ge0$.

This identifies the balanced-word target for $A2$: prove that in the positive
regime the upper mechanical root minimizes $S$ among its rotations.  The dense
negative-denominator examples show that the positive-regime hypothesis is
essential, not cosmetic.

There is a useful one-step identity for this attack. If $a_0$ is the first
block multiplier of $w$, $R=\prod_j a_j$ is the rotation-invariant full product,
and $\sigma w$ is the left rotation by one block, then

```math
S(\sigma w)-S(w)=(a_0-1)S(w)+a_0-R.
```

For $A$, $a_0<1$; for $B$, $a_0>1$. Thus the rotation sequence of the balanced
word evolves under two affine updates with thresholds determined by the same
constant $R$. This may be the most direct route to proving that the upper
mechanical root is the minimum-$S$ rotation in the positive regime.

A still simpler reduction now looks more promising. If two rooted words differ
only by a local adjacent swap

```text
x B A y  ->  x A B y,
```

then every interior suffix product is unchanged except the suffix beginning at
the second swapped position. Therefore

```math
S(xABy)-S(xBAy)
  =
\left(\frac98-\frac34\right)\prod_{c\in y}a_c
  =
\frac38\prod_{c\in y}a_c
  >
0.
```

So a `BA -> AB` swap strictly raises $S$. In sampled positive balanced families
through twelve $A$ blocks and twelve $B$ blocks, the distinct rotations of the
upper mechanical word, sorted from largest to smallest lexicographically, have
strictly increasing $S$; adjacent distinct rotations differ by one `BA -> AB`
swap in the primitive case, and by repeated copies of that swap in the
non-primitive case.

This suggests a cleaner proof of $A2$:

1. use standard Christoffel / upper-mechanical-word combinatorics to show that
   the upper mechanical word is the lexicographically largest conjugate and
   that successive conjugates in lexicographic order differ by the indicated
   `BA -> AB` swap pattern; Perrin and Restivo prove the needed consecutive-word
   form in their 2012 note on Sturmian words, where consecutive conjugates of a
   Christoffel word are described as `rabs` and `rbas`;
2. apply the positive swap formula above to conclude that $S$ increases along
   the conjugate order.

With that conjugate-order lemma supplied, the upper mechanical root is
immediately the unique $S$-minimum among primitive balanced rotations, with the
expected repeated-period tie in the non-primitive case. This closes the
balanced-word part of $A2$ without needing a separate barrier argument.

#### Lemma A2-bal: balanced trough root

Let $w_{\mathrm{bal}}$ be the upper mechanical word with $m$ total blocks and
$q$ $B$ blocks, and let

```math
S(w)=\sum_{i=1}^{m-1}P_i
```

be the interior suffix-product sum for a rooted block word.  Among the distinct
conjugates of $w_{\mathrm{bal}}$, the upper mechanical representative uniquely
minimizes $S$.

**Proof.** Use the alphabet order $A<B$.  The upper mechanical representative
is the lexicographically largest conjugate of the corresponding Christoffel
word.  Perrin--Restivo's consecutive-word theorem states that consecutive words
in lexicographic order have the form

```text
r A B s,
r B A s.
```

Thus, when the distinct conjugates are read from largest to smallest, each step
has the form

```text
r B A s  ->  r A B s.
```

In the non-primitive case, the same statement applies to the primitive period
and then repeats across the repeated copies of that period.

For any common prefix $r$ and suffix $s$, the only changed interior suffix term
is the one beginning at the second swapped block, so

```math
S(rABs)-S(rBAs)
  =
\left(\frac98-\frac34\right)\prod_{c\in s}a_c
  =
\frac38\prod_{c\in s}a_c
  >
0.
```

Therefore $S$ strictly increases as one moves downward through the distinct
conjugates in lexicographic order.  Since $w_{\mathrm{bal}}$ is the largest
conjugate, it is the unique $S$-minimizer among distinct conjugates. $\square$

Because the affine trough value is affine-linear in $S$ at fixed block counts,
and $1-R>0$ in the positive-denominator regime, this proves the balanced-word
part of $A2$: the upper mechanical root is an affine trough root.  For canonical
AB words this is exactly the $k^*=0$ fact used in the cycle-bound computations.

### Why the old A3 route is not final

The transformed-suffix condition was a useful sufficient theorem candidate. In
the sampled positive-denominator range with at most eight $A$ blocks and eight
$B$ blocks:

- $53$ block families were admissible;
- $3{,}431$ canonical competitor necklaces were checked;
- $128$ affine-trough-rooted competitors had some $N_i<0$;
- transformed suffix dominance had **zero** sampled failures.

However, that pattern does not persist globally. The positive family with
$(a,b)=(11,3)$ already gives a counterexample:

```text
balanced root:   BAAABAAAABAAAA
competitor root: BAAAABAABAAAAA
```

The competitor violates transformed suffix dominance, although the balanced
rooted trough remains larger by

```math
\frac{66935808}{2018343485}.
```

Thus old $A3$ is too strong. Abel summation remains a useful sufficient device
in special subfamilies, but the exact theorem must compare the weighted
objective directly.

### Lemma A3-nn: a surviving sufficient subcase

The nonnegative subclass of $A3$ is now immediate from the upper-mechanical
description.  Let $C_i$ be the rooted prefix count of $B$ blocks for a
competitor and let

```math
U_i=\left\lceil\frac{iq}{m}\right\rceil
```

be the corresponding upper-mechanical prefix count.  If the rooted competitor
has

```math
N_i^{\mathrm{comp}} = mC_i-qi \ge 0
\qquad\text{for every }i,
```

then $C_i\ge iq/m$, hence the integrality of $C_i$ gives
$C_i\ge U_i$.  Therefore

```math
N_i^{\mathrm{comp}}
  =
mC_i-qi
  \ge
mU_i-qi
  =
N_i^{\mathrm{bal}}
```

pointwise.  Since $x\mapsto (3/2)^{-x/m}$ is decreasing, every transformed term
of the balanced path is at least the corresponding competitor term, so every
transformed suffix sum is also larger.  Thus the desired trough comparison is
proved for every affine-trough-rooted competitor whose discrepancy path is
nonnegative.

This leaves only the residual affine-rooted competitors with a negative
excursion.  In the sampled positive-denominator families with at most eight
$A$ blocks and eight $B$ blocks:

- all $128$ residual roots have prefix-count deficit
  $C_i-U_i=-1$ at each negative site;
- the negative sites are isolated and occur early in the rooted word;
- after the final negative site, $C_i-U_i\ge0$ for every remaining prefix, so
  the pointwise comparison with the balanced path resumes immediately;
- for every sampled affine trough root, not only the residual ones, every suffix
  of the excess sequence satisfies

  ```math
  \sum_{i=k}^{m-1}(C_i-U_i)\ge0.
  ```

Those small-grid residual observations are still useful diagnostics, but wider
sampling shows that they are not global restrictions: larger affine roots can
have excess dips below $-1$.  The residual theorem should therefore not be built
around the small-grid unit-defect picture.

The count conditions are not sufficient by themselves.  Among non-rooted words
there are sampled examples with the same unit-defect and future-compensation
shape that still fail transformed suffix dominance.  The remaining proof must
therefore use the actual affine-root inequalities, not only the excess path.

### Exact rotation-minimality inequalities

There is a cleaner form of those inequalities than comparing closed coordinates
directly.  Shift the affine coordinate by

```math
y=x+1.
```

Then both block maps become

```math
y\longmapsto a_i y+\frac12,
\qquad
a_i\in\left\{\frac34,\frac98\right\}.
```

For a rooted block word, define

```math
Q_r=\prod_{j=0}^{r-1}a_j,
\qquad
H_r=\sum_{j=1}^{r}\frac1{Q_j},
\qquad
R=Q_m.
```

The suffix functional can be written as

```math
S(w)=R\sum_{j=1}^{m-1}\frac1{Q_j},
```

and a direct rotation calculation gives

```math
\Delta_r
  :=
S(\sigma^r w)-S(w)
  =
(Q_r-1)R H_m
  +
(1-R)Q_r H_r.
```

Hence a rooted word is an affine trough root exactly when

```math
\Delta_r\ge0
\qquad
\text{for every }0\le r<m.
```

This is the competitor-root characterization needed by the direct $A3'$ route.
It also links directly to the excess path, because relative to the upper
mechanical word

```math
\frac{Q_r^{\mathrm{comp}}}{Q_r^{\mathrm{bal}}}
  =
\left(\frac32\right)^{C_r-U_r}.
```

So each residual deficit $C_r-U_r=-1$ lowers the prefix product by a factor
$2/3$, while later surpluses raise it by powers of $3/2$.

A one-rotation shortcut is not enough.  If one fixes only a deepest defect
$C_r-U_r\le-2$ and maximizes the single margin $\Delta_r$ by arranging the
prefix as $A\cdots AB\cdots B$ and the tail as $B\cdots BA\cdots A$, that margin
can still be positive in larger positive-denominator families.  Those words are
not affine trough roots because some *other* rotation wins.  The remaining
argument therefore has to use the full system $\Delta_r\ge0$, not merely the
margin at the deepest defect.

### Direct objective and local exchange

The exact objective is simpler than the discarded suffix theorem. Since

```math
y_0
  =
\frac{R H_m}{2(1-R)},
\qquad
H_m=\sum_{j=1}^m\frac1{Q_j},
```

and $R$ is fixed by the block counts, maximizing the rooted trough is exactly
the same as maximizing $H_m$ among affine-trough-rooted necklaces.

This objective has a very simple local exchange law. For a rooted word $xBAy$,
with prefix product $Q_x$,

```math
H_m(xABy)-H_m(xBAy)=\frac{4}{9Q_x}>0.
```

So, before the root constraint is enforced, the objective always wants to move
an $A$ leftward across a neighboring $B$. The obstruction is purely cyclic:
after the swap, another rotation may become the new trough and erase some or
all of the gain.

This suggests a more constructive replacement for old $A3$:

```text
every non-balanced affine-rooted necklace admits a cyclic BA -> AB transfer
whose re-rooted trough is larger.
```

If true, repeated local improvement terminates at the unique necklace with no
improving transfer, namely the upper mechanical necklace.

The current computation supports this strongly:

- across all positive families with $1\le a,b\le9$, covering $67$ families and
  $11{,}569$ necklaces, every non-balanced necklace had an adjacent
  `BA -> AB` neighbor with strictly larger cycle minimum;
- the balanced necklace was the unique winner in the checked moderate families
  $(9,6)$, $(10,6)$, $(11,7)$, $(11,9)$, and $(12,5)$ as well;
- same-root feasible swaps are not sufficient: some residual roots require the
  improving move followed by re-rooting. Thus the proof should be formulated on
  cyclic gap transfers, not only on a fixed rooted word.

This local-ascent formulation now looks like the best sharp route for the
$A/B$ theorem.

### Gap-transfer reformulation

There is a more concrete way to phrase the same move.  Write a cyclic $A/B$
necklace by the lengths of the $A$-runs after successive $B$ blocks,

```math
g=(g_0,\dots,g_{b-1}),
\qquad
w(g)=BA^{g_0}BA^{g_1}\cdots BA^{g_{b-1}}.
```

Then one rooted exchange

```text
... B A ...  ->  ... A B ...
```

is exactly the directed predecessor transfer

```math
T_i(g)_i=g_i-1,
\qquad
T_i(g)_{i-1}=g_{i-1}+1.
```

So the sharp local-ascent problem is not an unordered smoothing problem on gap
multisets.  It is a directed cyclic transport problem on the ordered vector
$g$.

The first useful algebra is already clean.  Let $G_g$ denote the composite gap
map $BA^g$.  Then

```math
G_g(x)
  =
\frac98\left(\frac34\right)^g x
  +
1-\frac38\left(\frac34\right)^g.
```

Adjacent whole-gap order also has a closed sign law:

```math
G_g\!\circ G_h-G_h\!\circ G_g
  =
\frac34\left[
\left(\frac34\right)^g-\left(\frac34\right)^h
\right].
```

Thus, at a fixed root, a shorter gap before a longer gap beats the opposite
ordering.  This is the gap-level analogue of the basic `BA -> AB` exchange.

In fact the shift

```math
z=x-\frac13
```

puts **every** gap map into common-intercept form:

```math
G_g(z)=\alpha_g z+\frac23,
\qquad
\alpha_g=\frac98\left(\frac34\right)^g.
```

This is important.  The whole gap system is a shorter common-intercept affine
cycle with multiplier product fixed by the total $A$ count.  Once raw gap sizes
have been reduced to two adjacent heights, the remaining order problem becomes a
two-map common-intercept minimax problem on that shorter necklace, with
$\alpha_{q+1}=(3/4)\alpha_q$.  The upper mechanical word reappears there as the
upper mechanical arrangement of the long gaps.

The current computation sharpens the picture:

- among all positive families with $1\le a,b\le9$, every nonwinner has at least
  one directed predecessor transfer with strictly larger cycle minimum;
- whenever a sampled source gap exceeded its predecessor by at least two, that
  predecessor transfer improved the minimum in every tested case;
- that coarse condition is not complete.  Residual vectors such as
  $(1,1,2,2,2)$ still need an improving transfer even though all gaps already
  differ by at most one.  Their defect is order, not size.

The promising proof architecture is therefore recursive:

1. prove a coarse transfer lemma that excludes genuinely uneven gap heights;
2. reduce the two-height residue to the shorter common-intercept system above;
3. iterate until the only sink is the upper mechanical necklace.

The remaining hard point is still global re-rooting.  A rooted transfer always
raises the explicit root, but the new necklace may acquire a lower root
elsewhere.  The exact theorem has to show that some directed transfer survives
that re-rooting penalty unless the word is already upper mechanical.

### Cycle-lemma ceiling envelope

There is now a simpler direct route that bypasses the re-rooting converse
altogether.

**Lemma C1: ceiling rotation.** Keep the cyclic gap vector

```math
g=(g_0,\ldots,g_{b-1}),
\qquad
\sum_j g_j=a,
```

and let $A_{i,\ell}$ denote the sum of the $\ell$ gaps immediately preceding
boundary $i$:

```math
A_{i,\ell}
  =
\sum_{r=1}^{\ell} g_{i-r}.
```

Define the centered partial sums

```math
S_0=0,
\qquad
S_j=\sum_{r=0}^{j-1}\left(g_r-\frac{a}{b}\right)
\quad(1\le j\le b).
```

Since $S_b=S_0$, choose $i_*$ at a global maximum of the cyclic list
$S_0,\ldots,S_{b-1}$.  Extending $S$ periodically with period $b$, every proper
preceding arc then satisfies

```math
A_{i_*,\ell}-\frac{\ell a}{b}
  =
S_{i_*}-S_{i_*-\ell}
  \ge 0,
\qquad
1\le \ell<b.
```

Because $A_{i_*,\ell}$ is integral, this gives

```math
A_{i_*,\ell}
  \ge
\left\lceil \frac{\ell a}{b}\right\rceil,
\qquad
1\le \ell<b.
```

Because the shifted gap formula is

```math
z_i
  =
B\left[
1+
\sum_{\ell=1}^{b-1}
\left(\frac98\right)^\ell
\left(\frac34\right)^{A_{i,\ell}}
\right],
\qquad
B=\frac{2/3}{1-R},
```

with $0<3/4<1$, that one boundary gives the count-only envelope

```math
\min_i z_i
  \le
E(a,b)
  :=
B\left[
1+
\sum_{\ell=1}^{b-1}
\left(\frac98\right)^\ell
\left(\frac34\right)^{\lceil \ell a/b\rceil}
\right].
```

This is the zero-sum cycle lemma in the present orientation: every gap necklace
has at least one boundary whose whole predecessor profile dominates the average
profile.

**Lemma C2: mechanical equality case.** Define the rooted upper mechanical gap
word by

```math
g_j^{\uparrow}
  =
\left\lceil\frac{(b-j)a}{b}\right\rceil
  -
\left\lceil\frac{(b-j-1)a}{b}\right\rceil,
\qquad
0\le j<b.
```

This is the gap vector of the upper mechanical $A/B$ necklace in the root
convention used here. At root $i_*=0$, the preceding arc sums telescope:

```math
A_{0,\ell}
  =
\left\lceil \frac{\ell a}{b}\right\rceil
```

for every $\ell$. More generally, any length-$\ell$ arc sum in
$g^{\uparrow}$ is a difference of two ceiling values of the form
$\lceil x+\ell a/b\rceil-\lceil x\rceil$, hence is either

```math
\left\lfloor\frac{\ell a}{b}\right\rfloor
\quad\text{or}\quad
\left\lceil\frac{\ell a}{b}\right\rceil.
```

Thus root $0$ has the largest possible length-$\ell$ predecessor sum for every
$\ell$. Since $0<3/4<1$ and $B>0$ in the positive-denominator regime, root $0$
is termwise minimal in the boundary formula, hence is a trough. Therefore

```math
\min_i z_i(g)
  \le
E(a,b)
  =
\min_i z_i(g_{\mathrm{upper\ mechanical}}).
```

**Proposition C3: sharp inner $A/B$ minimax.** After adding back the harmless
shift $x=z+1/3$, the preceding two lemmas give exactly the sharp inner $A/B$
minimax statement:

```math
\max_g \min_i x_i(g)
  =
\min_i x_i(g_{\mathrm{upper\ mechanical}}).
```

Computationally, every positive family with $1\le a,b\le9$ had at least one
ceiling rotation, and the envelope matched the upper mechanical trough in all
$67$ such families.

The short ceiling-envelope argument above closes the sharp inner theorem in gap
coordinates. The difficult converse machinery below is now secondary: useful for
understanding local ascent and the geometry of hard competitors, but no longer
necessary for the minimax proof itself.

This also explains which older observations remain load-bearing.  The exact
identity

```math
R=\left(\frac34\right)^a\left(\frac98\right)^b=\frac{3^u}{2^n}
```

still matters because it connects the block envelope to the denominator
$D=2^n-3^u$ used in the cycle-length bounds.  By contrast, the near-constant
weight heuristic and the residual $BA\to AB$ ballot transfer remain useful
fallback intuition for the older converse route, not prerequisites for the
direct minimax proof.

### Rooted-transfer reduction

The re-rooting issue is more local than it first appears.  In a positive
$A/B$ cycle containing at least one $B$ block, every boundary value lies above
$1$: $A(1)=1$, $B(1)>1$, and the closed affine fixed point therefore lies
strictly above the common fixed point of the all-$A$ system.  On $x>1$,

```math
A(x)<x,
\qquad
B(x)>x.
```

Hence no minimum can occur immediately before an $A$ block; the trough is always
at a $B$ boundary.  Re-rooting may therefore be tested on the shorter gap cycle
alone.

This gives a sharp sign decomposition for one predecessor transfer
$T_i:g_i\mapsto g_i-1$, $g_{i-1}\mapsto g_{i-1}+1$:

- at every $B$ boundary other than the source boundary $i$, the changed pair is
  interior and the rooted value rises;
- at the source boundary $i$, the changed pair straddles the cyclic cut and the
  rooted value falls.

So every transfer has exactly one dangerous root.  If $x_0$ is the present
trough and $x_i$ is the source-boundary value, then $T_i$ improves the global
minimum exactly when

```math
x_i-x_0
  >
-\delta_i,
```

where $\delta_i<0$ is the transfer change at the source boundary.  In words:
the source boundary's existing height slack must exceed its one local transfer
debt.  The global re-rooting problem has become a one-index inequality.

This suggests a much sharper constructive lemma:

```text
among the strict ascents g_i > g_{i-1}, choose one whose source boundary x_i is
highest; unless the gap word is already upper mechanical, that transfer survives
its one dangerous-root loss.
```

The computation reveals an even cleaner geometric form.  In every checked
nonconstant gap cycle, the highest $B$ boundary is itself a strict-ascent
source.  Write

```math
z_{\min}=z_0,
\qquad
z_{\max}=\max_i z_i,
\qquad
B=\frac{2/3}{1-R},
\qquad
t=\frac34.
```

The dangerous source value after transferring from the crest is exactly

```math
z_{\max}'=t z_{\max}+(1-t)B.
```

Therefore the transfer improves the trough iff

```math
t z_{\max}+(1-t)B>z_{\min}.
```

This is the current best formal expression of the geometric intuition: a
non-balanced word loses because its crest-to-trough range is too wide.  Shaving
the crest still leaves that source above the old trough, while every other
candidate root rises.

The computation now supports exactly that version:

- for every nonwinner in all positive families with $1\le a,b\le9$, at least one
  strict ascent improved the minimum;
- in the same range, a highest-source strict ascent improved the minimum in every
  case;
- over that same exhaustive range, the scalar crest test
  $t z_{\max}+(1-t)B>z_{\min}$ held for every nonwinner and for no winner;
- local optima under strict-ascent transfers coincided exactly with the family
  winners in that range;
- the rule also held in the exhaustive moderate families $(9,6)$, $(10,6)$,
  $(11,7)$, $(11,9)$, and $(12,5)$;
- it survived a further random sample of $7{,}940$ nonwinning rooted states from
  the larger families $(10,6)$, $(11,7)$, $(11,9)$, $(12,5)$, $(14,6)$,
  $(18,7)$, $(20,8)$, and $(25,9)$.

The next analytic target is therefore concrete: prove the crest test

```math
t z_{\max}+(1-t)B\le z_{\min}
\quad\Longleftrightarrow\quad
\text{upper mechanical gap word}.
```

For primitive winners the checked cases sit at equality; repeated-period winners
sit strictly below it or have constant gaps.  Proving this characterization
would complete the local-ascent step without having to compare every rotated
candidate separately.

The recursive structure still appears relevant.  Among the checked two-height
gap vectors, replacing the short/long gaps by a binary indicator produced an
upper mechanical binary word exactly for the winners and never for a nonwinner.
So one plausible proof is Euclidean in flavor: eliminate genuinely wider gap
spread, then identify the two-height residue with a shorter mechanical-word
problem for the long-gap indicator.

There is now a clean proof of the winner-side implication.  Let
$A_{i,\ell}$ be the total gap count on the $\ell$ gaps immediately preceding
boundary $i$.  Then

```math
z_i-B
  =
B\sum_{\ell=1}^{b-1}
\left(\frac98\right)^\ell
\left(\frac34\right)^{A_{i,\ell}}.
```

If the cyclic gap word is balanced, then every pair of equal-length arcs differs
in total by at most one:

```math
\left|A_{i,\ell}-A_{j,\ell}\right|\le1.
```

Therefore every proper-suffix term at the trough is at least $t=3/4$ times the
corresponding term at the crest.  Summing termwise gives

```math
z_{\min}-B
  \ge
t\,(z_{\max}-B),
```

which is exactly the non-improving crest condition.  Thus upper mechanical gap
words are certified local optima by ordinary balancedness alone.

The remaining converse is now the precise analytic gap:

```text
cyclic factor discrepancy at least 2
    =>
t z_max + (1-t) B > z_min.
```

In the exhaustive positive grid with $1\le a,b\le9$, winners were exactly the
gap vectors with cyclic factor discrepancy $0$ or $1$; every nonwinner had
discrepancy at least $2$.  Establishing the displayed implication would turn the
standard balanced-word characterization into the desired sharp minimax theorem.

For the actual trough/crest pair, define the extremal arc-difference profile

```math
d_\ell
  =
A_{\min,\ell}-A_{\max,\ell},
\qquad
1\le \ell<b.
```

Then the converse becomes the weighted-sign statement

```math
z_{\min}-B-t(z_{\max}-B)
  =
B\sum_{\ell=1}^{b-1}
\left(\frac98\right)^\ell
\left(\frac34\right)^{A_{\max,\ell}}
\left[
\left(\frac34\right)^{d_\ell}-\frac34
\right]
  <
0.
```

This is now the exact remaining inequality.  In every checked nonwinner, the
trough/crest pair itself witnessed the combinatorial imbalance: some
$d_\ell\ge2$.  Most checked profiles had $d_\ell\ge0$ for every $\ell$; the few
late negative entries observed so far were still dominated by earlier positive
imbalance.  The remaining proof work is to make that weighted domination
rigorous from extremality of the chosen trough and crest.

There is now one honest proved subcone inside that remaining inequality.  If

```math
d_\ell \ge 1
\quad\text{for every } \ell,
```

and at least one $d_\ell$ is at least $2$, then every summand above is
non-positive and at least one is strictly negative.  Hence the crest test is
strict immediately.  In the exhaustive positive grid with $1\le a,b\le9$, this
already accounts for $10{,}505$ of the $11{,}502$ nonwinners.

The checked residue has much more structure than an arbitrary failure of that
termwise cone:

- $995$ profiles had zeros but no negative entry;
- only two positive-regime profiles had a negative entry, and in both cases it
  was a late $-1$ after a long positive lead;
- every residual profile satisfied the ballot-style prefix condition
  $\sum_{\ell\le m}(d_\ell-1)\ge0$ for every $m$;
- every residual profile also satisfied the weighted analogue
  $\sum_{\ell\le m} w_\ell(d_\ell-1)\ge0$, where
  $w_\ell=(9/8)^\ell(3/4)^{A_{\max,\ell}}$;
- the first non-positive entry was always preceded by a strictly positive prefix
  containing some $d_\ell\ge2$.

These are still experimental facts, not yet lemmas.  But they sharpen the
remaining task considerably: after the termwise cone, the obstruction is no
longer general weighted-sign control; it is a ballot-like transport problem in
which later zero terms must be charged against earlier excess.

There is an even sharper experimental statement.  Define the partial converse
sum

```math
P_m
  =
\sum_{\ell=1}^m
w_\ell
\left[
\left(\frac34\right)^{d_\ell}-\frac34
\right].
```

Every checked nonwinner satisfied

```math
P_m \le 0
\quad\text{for every }m<b,
```

with strict negativity at the final value $P_{b-1}$.  The final inequality is
exactly the desired crest test; the prefix strengthening is therefore the most
promising current formulation of the converse.  It asks for a rooted
prefix-dominance theorem, not merely an end-of-cycle cancellation argument.  In
addition to the exhaustive positive grid above, this prefix statement survived
a fresh random sample of $15{,}986$ nonwinning gap words from the larger families
$(10,6)$, $(11,7)$, $(11,9)$, $(12,5)$, $(14,6)$, $(18,7)$, $(20,8)$, and
$(25,9)$.

There is also a cleaner recursive form hiding inside the prefix sums.  Let

```math
U_i(m)
  =
\sum_{\ell=1}^{m}
\left(\frac98\right)^\ell
\left(\frac34\right)^{A_{i,\ell}}.
```

Then

```math
U_i(m)
  =
\alpha_{i-1}\left(1+U_{i-1}(m-1)\right),
\qquad
\alpha_j=\frac98\left(\frac34\right)^{g_j}.
```

The prefix quantity is simply

```math
P_m = U_{\min}(m)-t\,U_{\max}(m).
```

Every checked nonwinner had $d_1\ge1$.  If $d_1=1$, then
$\alpha_{\min-1}=t\,\alpha_{\max-1}$ and the first step cancels exactly:

```math
P_m
  =
t\,\alpha_{\max-1}
\left[
U_{\min-1}(m-1)-U_{\max-1}(m-1)
\right].
```

If $d_1\ge2$, the first step already contributes strict negative slack.  This
suggests that the difficult residue may be attacked by recursively peeling
zero-slack $d_1=1$ steps until a strict surplus appears, rather than by bounding
the whole weighted sum in one move.

The next computation supports exactly that refinement.  Let

```math
e_1=d_1,
\qquad
e_\ell=d_\ell-d_{\ell-1}\quad(\ell\ge2),
```

so $e_\ell$ is the termwise reverse-gap difference between the trough and crest
roots.  Comparing the reverse trough gap word against the reverse crest gap word
with one unit added to its first gap gives

```math
(e_1-1,e_2,e_3,\ldots).
```

For every checked nonwinner in the exhaustive positive grid, the first non-zero
entry of this modified lexicographic profile was positive.  The split was:

- $10{,}660$ cases had strict excess immediately, $e_1\ge2$;
- $731$ cases had profile $(0,+,\ldots)$;
- $99$ cases had profile $(0,0,+,\ldots)$;
- $12$ cases had profile $(0,0,0,+,\ldots)$.

Among the $842$ cases with $d_1=1$, the predecessor pair always preserved the
unscaled order $z_{\min-1}\le z_{\max-1}$.  Moreover, after peeling that first
zero-slack step, $839$ cases landed immediately in the ordinary nonnegative cone
$d_{\ell+1}-1\ge0$; only three small-grid cases still had a later negative entry.
So the recurrence really does compress the residue.

There is also a useful warning here.  The ballot-style surplus conditions by
themselves do **not** imply the desired weighted inequality.  For example, the
synthetic predecessor arcs

```math
h_{\max}=(0,1,0,1),
\qquad
h_{\min}=(2,0,0,0)
```

give $d=(2,1,1,0)$ and satisfy
$\sum_{\ell\le m}(d_\ell-1)\ge0$, but their final weighted prefix is positive at
the Collatz values.  Such a pair is not realized as the simultaneous trough and
crest of the same cyclic gap necklace.  The remaining lemma must therefore use
the **joint cyclic extremality** of the two roots, not only an abstract ballot
condition on the $d_\ell$ walk.

The recurrence gives an even cleaner reduction if we keep only the first gap
difference.  Write $s=d_1=g_{\min-1}-g_{\max-1}$ and
$H_i(m)=1+U_i(m)$.  Then

```math
P_m
  =
\alpha_{\max-1}
\left[
t^s H_{\min-1}(m-1)
-t H_{\max-1}(m-1)
\right].
```

So the whole converse follows from a one-step horizon-ratio statement:

```math
\frac{H_{\min-1}(r)}{H_{\max-1}(r)}
\le
t^{1-s}
\qquad
\text{for every } r.
```

The checked data split cleanly, suggesting that the residual converse should be
broken into two smaller lemmas rather than treated as one weighted-sign problem:

- if $s=1$, every case satisfied the stronger ordinary order
  $H_{\min-1}(r)\le H_{\max-1}(r)$;
- if $s\ge2$, every case satisfied the sharper bound

```math
\frac{H_{\min-1}(r)}{H_{\max-1}(r)}
\le
\frac{1+k}{1+k t^s},
\qquad
k=\frac98,
```

  and the right-hand side is already at most $t^{1-s}$ for every $s\ge2$;
- in the exhaustive positive grid, the largest observed ratio for each fixed
  $s\ge2$ was attained by the two-gap necklace $(0,s)$ itself.

Thus the next sharp inner target can be split as:

- **R1:** if the predecessor-gap excess is $s=1$, prove the ordinary predecessor
  order $H_{\min-1}(r)\le H_{\max-1}(r)$ for every horizon;
- **R2:** if $s\ge2$, prove that the ratio is maximized by the two-gap model
  $(0,s)$, hence is bounded by

  ```math
  \frac{1+k}{1+k t^s}.
  ```

In the checked positive grid, the residual counts by first-gap excess were

```text
s=1: 3, s=2: 353, s=3: 352, s=4: 190, s=5: 74, s=6: 21, s=7: 4.
```

So the live difficulty is overwhelmingly the $s\ge2$ extremal-ratio branch,
while the $s=1$ branch appears to be a small but qualitatively distinct
predecessor-order phenomenon.

This reformulation is materially better than the original $P_m$ sum.  The
remaining proof target is now the **one-step extremal horizon-ratio lemma** for
the predecessor pair, with a sharp candidate bound supplied by the two-gap
model.  There is a plausible reason that the two-gap model should be extremal:
cut the cyclic orbit at the predecessor roots.  Each longer arc is a composition
of common-intercept affine maps, and composing more than one such map increases
the effective arc intercept.  Larger positive intercepts contract ratios toward
$1$, so collapsing each side to the shortest possible two-arc model should be
the worst case.  Turning that contraction intuition into a clean comparison
lemma is the current analytic wall.

There is a second promising split visible before entering that residue.  A
predecessor transfer at any strict ascent with

```math
g_i-g_{i-1}\ge2
```

improved the minimum in every checked positive example with $1\le a,b\le9$.
That branch may admit a short local proof because the transfer removes one unit
from a genuinely oversized gap before any recursive two-height structure is
needed.  What remains after excluding such large ascents is a much smaller
nearest-neighbour class, naturally suggestive of the earlier Euclidean
reduction to a shorter binary indicator word.

This phenomenon does not appear to depend on the specific Collatz constants.
The same balanced/non-balanced crest-margin dichotomy held in exhaustive small
tests for several other common-intercept families
$G_g(z)=k\,t^g z+c$ with $0<t<1$ and product $R<1$.  That points to a standalone
common-intercept balanced-necklace theorem, with the Collatz $A/B$ result as one
instance.

## Programmatic Experiments Still on the Critical Path

### Swap flips preserving $u$

The more important experiment preserves the odd-step count. Replace a $1$ by
$0$ and a $0$ by $1$:

```text
b_i = 1, b_j = 0  ->  b_i = 0, b_j = 1.
```

This keeps $(n,u)$ fixed, so the denominator remains unchanged. Any change in
the cycle coordinates is therefore a numerator/rho effect.

Programmatically:

- start from $b_{\text{AB}}$;
- enumerate all $1 -> 0$ and $0 -> 1$ swaps for small $n$;
- compute

```math
\Delta \rho_k = \rho_k(b') - \rho_k(b_{AB})
```

for every cyclic coordinate $k$;
- identify whether every nontrivial swap creates at least one coordinate with
  $\rho_k(b') < \rho_{\min,\text{AB}}$;
- group swaps by distance moved and by local AB block context.

Candidate lemma:

```text
Every swap away from the balanced AB word creates some cyclic starting position
whose rho numerator is below the AB minimum rho numerator.
```

If true, this is nearly the desired max-min proof.

### Local block moves

Instead of arbitrary bit swaps, compare AB block words. Move one $B$ block
through nearby $A$ blocks:

```text
... B A A ...  ->  ... A B A ...
... A B A ...  ->  ... A A B ...
```

This preserves both length and odd count because $A=10$ and $B=110$ are fixed
blocks.

Programmatically:

- represent the candidate as a cyclic word over ${A,B}$;
- compute the expanded bit vector;
- move a $B$ block one position left or right;
- compare the rho vector before and after the move;
- search for monotonicity as $B$ blocks become more evenly distributed.

This is likely cleaner than raw bit flips because it respects the AB model.

The older unordered gap-smoothing formulation was too coarse: moving mass
between arbitrary long and short gaps can miss the cyclic order that controls
the trough.  The useful move is the directed predecessor transfer above, because
it is exactly the rooted `BA -> AB` exchange seen by the affine objective.

## Outer Ascent Lemmas

The outer reduction is cleaner in boundary-run coordinates than in raw bit
swaps. Write a cyclic word as blocks

```math
(r_i,s_i)=1^{r_i}0^{s_i}
```

from one $01$ boundary to the next. In the shifted coordinate $y=x+1$, one
block acts by

```math
F_{r,s}(y)
  =
\frac{3^r}{2^{r+s}}y + 1 - 2^{-s}.
```

The rows relevant to the AB argument satisfy $z=n-u$ and $z\le u\le2z$, so
both $A=(1,1)$ and $B=(2,1)$ are legitimate target blocks.

### O1: zero defects ascend

**Claim.** In a positive-denominator AB row, any word containing a zero-run of
length at least $2$ admits a count-preserving local move that strictly raises
its minimum coordinate.

There are two cases.

1. If some block has $r,s\ge2$, split it as

   ```math
   (r,s)
   \longrightarrow
   (r-1,1),(1,s-1).
   ```

2. Otherwise every long zero-run has the form $C_s=(1,s)$ with $s\ge2$.
   Because $u\ge z$, not every one-run can have length $1$. Choose a long
   zero-run and walk backward to the nearest earlier block with one-run length
   at least $2$. The intervening blocks are all $A=(1,1)$, so the local pattern
   is

   ```math
   L_r A^k C_s
   \longrightarrow
   L_{r-1} A^{k+1} C_{s-1},
   \qquad
   L_r=(r,1).
   ```

Both moves preserve total length and one-count while reducing
$\sum_i(s_i-1)$ by one. In shifted coordinates the old and new local arcs have
the same linear coefficient, but the new arc has a strictly larger additive
term. Let $R$ be the unchanged complementary arc. Since the full-cycle product
is $<1$ in the positive-denominator regime, replacing one local arc by another
with the same slope and larger intercept strictly raises the entrance fixed
point; applying the increasing complementary arc then raises every old boundary
outside the modified segment.

The only remaining issue is whether a newly inserted intermediate boundary can
fall below the old floor. It cannot. Using

```math
A^j(y)=2+\left(\frac34\right)^j(y-2),
```

one checks directly that every new intermediate boundary is at least
$\min(y_{\mathrm{in}},y_{\mathrm{out}})$ for the old local arc:

- in the split case, the sole new boundary
  $F_{r-1,1}(y_{\mathrm{in}})$ is at least
  $\min(y_{\mathrm{in}},F_{r,s}(y_{\mathrm{in}}))$;
- when $y_{\mathrm{in}}\le2$, the inserted $A$-iterates move upward toward $2$;
- when $y_{\mathrm{in}}\ge2$, the last inserted boundary is already at least the
  old exit value, and the earlier inserted boundaries are no smaller.

Thus the modified arc stays above the old minimum, while the complementary arc
rises pointwise from a higher entrance value. Repeating the move removes every
$00$ defect and strictly increases the floor at each step.

### O2: long one-runs ascend once zeros are isolated

After O1, every zero-run has length $1$. Write the remaining run maps as

```math
G_r(y)=\frac{3^r}{2^{r+1}}y+\frac12.
```

**Claim.** If some one-run has length at least $3$, then the word is not
minimax.

Because the denominator is positive, the average one-run length is less than
$2$, so some one-run has length $1$. Choose a run $r\ge3$ and the next cyclic
run of length $1$ after it. Every intervening run then has length at least $2$.
Transfer one odd step forward:

```math
(r,\ q_1,\ldots,q_k,\ 1)
\longrightarrow
(r-1,\ q_1,\ldots,q_k,\ 2),
\qquad
q_j\ge2.
```

The affected arc again keeps the same linear coefficient. Because all proper
suffix products gain one factor of $3/2$, its additive term strictly increases.
The new arc now consists only of maps with run length at least $2$, hence every
step on that arc strictly increases $y$. The entrance value rises, every point
inside the modified arc stays above that entrance, and the unchanged
complementary arc rises pointwise from a larger starting value. Therefore the
global minimum strictly increases.

Repeatedly applying O2 removes every run of length at least $3$. Combined with
O1, any global minimax candidate in an AB row must therefore have isolated zeros
and one-run lengths only $1$ or $2$, hence is a cyclic $A/B$ word.

### Assembly of H1 on AB rows

The outer funnel no longer needs to compare arbitrary defective words directly
against the AB floor. It is enough that every outer defect admits a strict ascent
move, because repeated ascent lands inside the $A/B$ class. The inner theorem is
now supplied by the ceiling-envelope proof in `ab-minimax-proof.md`: among
cyclic $A/B$ words with the fixed block counts, the upper mechanical necklace
has the largest floor. Together, O1, O2, and C1-C3 prove the AB minimax result
throughout the positive-denominator rows with $z\le u<2z$.

## Relation to the Bounding Problem

The monotonicity lemma, convergent-milestone computations, and candidate
cycle-length threshold now live in `../cycle-bounds/cycle-length-bound-proof.md`, with the older
reference material preserved in `../cycle-bounds/cycle-length-bounds-reference.md`. They matter for the
eventual application of the AB-row theorem, but they are logically downstream
from the minimax theorem itself.

## References

**[Perrin--Restivo 2012]** D. Perrin and A. Restivo, "A note on Sturmian
words," *Theoretical Computer Science* 429 (2012), 265--272.  Theorem 2
describes consecutive words in lexicographic order as `rabs` and `rbas`; the
paper notes that the corresponding consecutive-conjugate statement for
Christoffel words was previously known. This is the completed combinatorial
ingredient currently targeted for the $A2$ proof.
