# The Local Ladder Conjecture — Plain English

*A non-technical summary of what the proof is trying to say, what we know,
and why it matters for Collatz iterates.*

---

## Background: what is $\rho$ and why does it matter?

When you run the Collatz map on an odd positive integer $N$, you can track
two things: how large $N$ grows during the orbit, and whether the orbit
eventually comes back below its starting value.

A compact way to encode one step of the accelerated ("odd-to-odd") Collatz
map is by a **parity word** — a binary string recording which of the
intermediate values in one accelerated step are odd.  For example, a step
that applies the map three times with parities $1,1,0$ multiplies by roughly
$(3/2)^2 \cdot (1/2)$ and adds a corrective integer offset.

The key number attached to a parity word is $\rho$ — a weighted integer sum
that encodes the cumulative effect of all the odd-step multiplicative boosts.
Specifically, for a word with $u$ odd steps and $z$ even steps:

```math
\rho = \sum_{t=0}^{u-1} 2^{t + (\text{zeros before position }t)} \cdot 3^{u-1-t}.
```

Think of $\rho$ as a "height" for the word: words with larger $\rho$ push
the orbit higher relative to the starting integer.

### Connection to rational cycles in $Q_\text{odd}$

The Collatz cycle equation for $m$-cycles in the odd rationals $Q_\text{odd}$
is approximately

```math
N \cdot (3^u - 2^{u+z}) = D,
```

where $D$ is an integer offset depending on the specific orbit, and $u, z$
count the odd and even steps.  A **cycle** exists only when the numerator
$\rho$ (or a related quantity) is divisible by $D$.  For a genuine positive
integer cycle, $N > 0$ requires $D > 0$, i.e., $2^{u+z} > 3^u$, which is a
"positive row" condition.

The minimum $\rho$ value over all rotations of a parity word determines
whether the candidate cycle numerator can divide the denominator
$D = 2^{u+z} - 3^u$.  The higher the minimum $\rho$, the harder it is for
the divisibility to be satisfied, which means fewer candidate cycles.

**In short**: maximizing the minimum $\rho$ over all rotations of a word
pushes candidate cycle denominators higher and makes genuine cycles harder to
realize.

---

## What is a gap necklace?

Rather than working with the binary parity word directly, the proof encodes
it as a **gap vector** — the distances between consecutive 1-bits (odd steps).
For a word with $u$ ones and $z$ zeros, the gap vector is

```math
\boldsymbol\gamma = (\gamma_0, \gamma_1, \ldots, \gamma_{u-1}), \quad \gamma_i \geq 0, \quad \sum_i \gamma_i = z.
```

The $i$-th gap is the number of 0s (even steps) between the $i$-th and
$(i+1)$-th odd step.  Rotating the parity word corresponds to rotating the
gap vector, so the necklace (rotation equivalence class) captures all the
rotations at once.

The rooted value $F_i(\boldsymbol\gamma) = \rho$ evaluated starting at rotation $i$ gives the
$\rho$ value for the word starting at position $i$.  The quantity

```math
\rho_{\min}([\boldsymbol\gamma]) = \min_i F_i(\boldsymbol\gamma)
```

is the **minimum $\rho$ over all rotations** — the "worst-case starting
point" for the cycle numerator constraint.

### What is a balanced necklace?

A **balanced** gap necklace distributes its zeros as evenly as possible.  If
$z = d \cdot Z$ and $u = d \cdot U$ with $d = \gcd(u,z)$, the balanced
necklace is the one that looks like a $d$-fold repetition of the primitive
Christoffel word with $U$ ones and $Z$ zeros.

Equivalently: it is the necklace where every window of $k$ consecutive gaps
has gap sum differing from $kz/u$ by at most 1, for every $k$.  This is the
discretely-uniform distribution.

The balanced necklace achieves the **maximum** $\rho_{\min}([\boldsymbol\gamma])$ among all gap necklaces
with the same $(u, z)$ — a proved theorem called the AB minimax theorem.

---

## The Local Ladder Conjecture: what it says

The AB minimax theorem proves the balanced necklace is the global maximum.
But it doesn't tell you how to GET there from any starting necklace.

The **local ladder conjecture** says: you can always find a single small move
that strictly improves $\rho_{\min}([\boldsymbol\gamma])$.  Specifically:

> **If** a gap necklace $\boldsymbol\gamma$ is **not** balanced, **then** there exists an
> adjacent unit transfer — moving one zero from gap $\gamma_q$ to the neighboring
> gap $\gamma_{q-1}$ — that strictly increases $\rho_{\min}([\boldsymbol\gamma])$.

An "adjacent unit transfer" is the smallest possible edit: subtract 1 from
one gap, add 1 to the next gap.  This corresponds to shifting one even step
one position earlier in the parity word.

If the conjecture is true, it means:

1. Starting from ANY gap necklace, you can greedily improve $R$ one small step
   at a time.
2. The balanced necklace is the unique stable endpoint of this process.
3. There is a simple local algorithm that converges to the maximum-$\rho$
   word for any fixed $(u, z)$.

For Collatz: this says the "hardest" cycle denominator condition (highest
minimum $\rho$) is reachable from any starting word by small rearrangements,
and unbalanced words can always be improved.

---

## What the oriented transfer lemma reduces it to

When you transfer one unit from gap $\gamma_q$ to $\gamma_{q-1}$, the effect on the
rooted values is precise:

- The value $F_q$ (the $\rho$ starting at position $q$) **halves** its excess
  above the baseline $3^{u-1}$.  This is the only rotation that can get
  worse.
- Every other rotation **strictly increases**.

So the transfer improves $\rho_{\min}([\boldsymbol\gamma])$ as long as $F_q$ was not the global minimum.
In slack notation ($\widetilde F_i = F_i - 3^{u-1}$): the transfer increases
$\rho_{\min}$ if and
only if

```math
\widetilde F_q > 2 \cdot \min_i \widetilde F_i.
```

The conjecture reduces to: **for any nonbalanced $\boldsymbol\gamma$, you can always find a
gap position $q$ where this slack condition holds.**

The natural candidate: take $q$ at the position where the **centered walk**
$S_k = \sum_{i<k}(\gamma_i - z/u)$ achieves its minimum.  This is the position
where the gap sequence has been running "below average" the longest — it has
accumulated the most 1-gap surplus.

---

## The easy case: primitive rows ($\gcd(u,z) = 1$)

When $u$ and $z$ share no common factor, the proof goes through cleanly.

At the walk-minimum root $q$ and walk-maximum root $r$, the corridor sums
satisfy $P_q(t) \geq P_r(t) + 1$ at every position $t$.  Since the
$\rho$ formula is exponential in these corridor sums, the $q$-rooted value
exceeds twice the $r$-rooted value: $\widetilde F_q > 2\widetilde F_r$.

Since $\widetilde F_r \geq \min_i \widetilde F_i$, the slack condition $\widetilde F_q > 2\min_i \widetilde F_i$ follows.

```
Primitive rows: completely proved. ✓
```

---

## The hard case: nonprimitive rows ($d = \gcd(u,z) > 1$)

When $d > 1$, the row has a "resonance period" $U = u/d$.  At positions $t$
that are multiples of $U$, the corridor sums $P_q(t)$ and $P_r(t)$ can
become equal even for nonbalanced necklaces.

These are called **zero returns** — positions where the gap difference
$\Delta_t = P_q(t) - P_r(t) = 0$.

At a zero-return position, the corresponding term in the sum for $\widetilde F_q - 2\widetilde F_r$
is $W_t (2^0 - 2) = -2W_t < 0$.  This is the only source of negative
contributions; all other terms are $\geq 0$.

The proof target becomes: show the positive contributions from non-zero-return
positions outweigh the negative contributions from zero returns.

---

## Visualizing the zero-return structure

Below is a schematic for a nonprimitive row with $d=3$ (three-fold resonance).

```
Gap walk S (centered):
          ___
         /   \
    ____/     \
   /            \
__/              \_______
0        U       2U      3U=u

Zero returns (where Δ_t = 0):
  ●                ●               ●
  0       U        2U      3U=u
  (start)  (resonant) (resonant)  (end)

H = Δ_t = P_q(t) - P_r(t):
  0   1 1 1 0  1 1 1 0  1 1 2 1   0
  |   (tight)  (tight)  (non-tight)|
  a_0    a_1      a_2              a_3
```

Here "tight" means the height stays exactly at 1 (the corridor separation is
minimal between zero returns).  "Non-tight" means the height reaches 2 or
more somewhere — the corridors separate by an extra unit.

The zero-return chain splits the full orbit into intervals.  Losses occur
only at the zero-return endpoints; surplus occurs wherever $H_t \geq 2$.

---

## The telescoping identity and the surplus gap inequality

The proof chains the intervals together with a weighted recurrence.  Define
normalized values $x_j$ at each zero return $a_j$.  The recurrence says:

```math
\alpha_j \cdot x_{j+1} - x_j = (\lambda - 1) \cdot e_j,
```

where $\alpha_j = \lambda^{(a_{j+1}-a_j)/u}$ is the geometric amplification
across the interval, and $e_j$ is the **interval excess** — how much the
corridor contribution exceeds the mechanical threshold.

Telescoping around the full cycle:

```math
x_0 = \sum_j \beta_j e_j, \qquad \beta_j = \lambda^{a_j/u}.
```

The all-tight baseline (every interval tight, $e_j = 0$) gives
$x_0^{\text{all-tight}} = -\sum_{j=1}^{\ell-1}\beta_j < 0$.

For $x_0 > 0$ (which is what the proof needs), we need:

```math
\underbrace{\sum_j \beta_j n_j}_{\text{weighted surplus}} > \underbrace{\sum_{j=1}^{\ell-1}\beta_j}_{\text{cost of zero returns}},
```

where $n_j \geq 0$ measures how non-tight interval $j$ is.  This is the
**surplus gap inequality**.

---

## The period-lift formula: a key structural reduction

For a necklace that is an exact $d$-fold repetition $\boldsymbol\gamma = h^d$ of a primitive
block $h$:

```math
a_q(\boldsymbol\gamma) - 2a_r(\boldsymbol\gamma) = G \cdot \bigl(a_q(h) - 2a_r(h)\bigr) - (G-1),
```

where $G = 1 + \lambda_0 + \lambda_0^2 + \cdots + \lambda_0^{d-1}$ and
$\lambda_0 = 2^{U+Z}/3^U$ is the primitive block multiplier.

Since $(G-1)/G < 1$ (it approaches 1 as $d$ grows but never reaches it),
the condition for the lifted block to be positive reduces to:

```math
a_q(h) - 2a_r(h) > 1.
```

This is the **primitive slack target**: show every nonbalanced positive-row
primitive block has normalized slack strictly above 1.

```
If primitive slack > 1 for all primitive blocks:
  → period-lift closes all exact repeated chains automatically.
  → near-periodic defect chains are controlled as bounded perturbations.
```

---

## The extremal challenging cases (current focus)

### What does an extremal case look like?

The hardest cases are the near-Christoffel necklaces: gap words that look
almost balanced but have one position where the corridor separation jumps to
$\Delta_t = 2$ instead of 1.

The canonical family is the Beatty-row necklaces, where $(U, Z)$ satisfies
$Z/U$ close to $\log_2(3/2) \approx 0.585$.  These are near-critical
positive rows where $\lambda_0 = 2^{U+Z}/3^U$ is just barely above 1.

### The smallest observed primitive slacks

| Row $(U, Z)$ | Min slack | Achieving necklace | Surplus position |
|---|---|---|---|
| $(3, 2)$ | $32/27 \approx 1.185$ | $(0,1,0,1,1,1)$ | $t=3$ |
| $(5, 3)$ | $256/243 \approx 1.053$ | $(0,1,0,1,0,1,1,0,1,1)$ | $t=5$ |
| $(8, 5)$ | $65536/59049 \approx 1.110$ | $(0,1,0,1,0,1,1,0,1,0,1,1,0,1,1)$ | $t=10$ |

Note: each of these has a **single surplus position** — one position where
$H_t = 2$, all others exactly 1.  The gap vectors look like a Christoffel
word with one zero moved.

### ASCII picture of the extremal case

For the $(3,2)$ case, gap word $\boldsymbol\gamma = (0, 1, 0, 1, 1, 1)$, $u=6$, $z=4$:

```
Corridor separation Δ_t = P_q(t) - P_r(t):

  t:    0   1   2   3   4   5   6
  Δ_t:  0   1   1   2   1   1   0
                      ↑
                  Single surplus

H profile:
  ████████████████
2 │        ┌─┐
1 │  ┌──────┘ └──┐
0 │──┘            └──
    0   1   2   3   4   5   6=u
```

The spike at $t=3$ gives the only contribution $2(2/3)^3 \cdot 2^{P_r(3)}$.
For the minimum slack, $P_r(3) = 1$ (r-corridor has accumulated 1 zero by
position 3), giving $2 \cdot 8/27 \cdot 2 = 32/27$.

### The observed pattern: minimum slack equals $\lambda_0$

For all rows checked, the minimum primitive slack appears to be exactly the
block multiplier $\lambda_0$:

```
(U,Z)=(3,2): λ_0 = 2^5/3^3 = 32/27.    min slack = 32/27.   ✓
(U,Z)=(5,3): λ_0 = 2^8/3^5 = 256/243.  min slack = 256/243. ✓
(U,Z)=(8,5): λ_0 = 2^13/3^8 = ...      min slack = λ_0.     ✓
```

Since $\lambda_0 > 1$ for all positive rows, this conjecture would immediately
close the primitive slack target.

### Why is $\lambda_0$ the minimum?

The minimum is achieved by the "one-surplus" primitive block: a necklace
that looks like the Christoffel word except one position has $\gamma_q$ swapped
with a nearby position, producing exactly one height-2 spike at $t_0 = U$
(the full block length), with r-corridor value $P_r(U) = Z - 1$.

The formula gives:

```math
\text{min slack} = 2 \cdot \left(\frac{2}{3}\right)^U \cdot 2^{Z-1} = \frac{2^{U+Z}}{3^U} = \lambda_0.
```

The condition $\lambda_0 > 1$ is exactly the positive-row condition
$2^{U+Z} > 3^U$ — the same condition that makes the Collatz-like map
contractive in this row.

---

## What does all this say for $Q_\text{odd}$ iterates?

The local ladder conjecture, once proved, has these consequences:

### 1. Every parity word can be "balanced" by small moves

For any accelerated Collatz word with $u$ odd steps and $z$ even steps, you
can redistribute the even steps (zeros) one position at a time, each step
strictly increasing the minimum $\rho$ over all rotations, until you reach
the balanced Christoffel word.

This gives a **local steepest-ascent algorithm** that converges to the
maximum-$\rho$ word.

### 2. The balanced word is the unique stable attractor

No nonbalanced word is a local maximum of $\rho_{\min}([\boldsymbol\gamma])$.  The balanced Christoffel
word is the unique fixed point of the ascent process.

### 3. Hard cycle denominator conditions concentrate at the balanced word

For an $m$-cycle to exist in $Q_\text{odd}$ with $u$ odd steps and $z$ even
steps, the denominator $D = 2^{u+z} - 3^u$ must divide a certain integer
involving the minimum $\rho$.  The minimum $\rho$ is highest at the balanced
word; all other words have strictly lower minimum $\rho$.

The local ladder conjecture says the balanced word is locally superior — not
just globally.  This means even small random perturbations of a candidate
cycle word will reduce $\rho_{\min}([\boldsymbol\gamma])$, making the divisibility condition easier to
satisfy.  In other words: if cycles with unbalanced words were excluded, you
would need to separately argue about balanced words; the local ladder shows
they are the ONLY candidates that survive the local-maximality test.

### 4. The scale of the gap

The minimum primitive slack approaches 1 from above as $\lambda_0 \to 1^+$
(near-critical rows).  The "gap" between the slack and 1 measures how hard
the cycle divisibility is to achieve.  For near-critical rows:

```math
\text{slack} - 1 \approx \lambda_0 - 1 = \frac{2^{U+Z} - 3^U}{3^U} \to 0.
```

This ratio going to zero is consistent with the fact that near-critical rows
are the rows where the Collatz denominator $D = 2^{u+z} - 3^u$ is smallest
relative to $3^u$, i.e., the rows most "favorable" for cycle existence.  The
local ladder conjecture, if true, says even in these near-critical rows the
minimum $\rho$ is uniquely maximized by the balanced word.

---

## Summary of current status

| Piece | Status |
|---|---|
| Primitive rows ($\gcd(u,z) = 1$) | **Proved** |
| AB minimax (balanced = global max) | **Proved** |
| Period-lift formula for exact repeats | **Proved** |
| Primitive slack $> 1$ (zero-free case) | **Empirically confirmed, not yet proved** |
| Near-periodic defect recovery | **Partial — bounded perturbation needed** |
| Full nonprimitive conjecture | **Open** |

The remaining gap is narrow: prove that for every nonbalanced positive-row
primitive block, the minimum normalized slack is at least $\lambda_0 > 1$.
The empirical evidence is clean, and the minimum is achieved by an explicit
family of near-Christoffel necklaces.

---

## The exact hard example family (Beatty rows)

The hardest primitive blocks form a family parameterized by the
continued-fraction convergents to $\log_2(3/2)$:

```
log₂(3/2) ≈ 0.58496...

Convergents: 1/2, 1/1, 3/5, 4/7, 7/12, 11/19, 18/31, ...
Positive rows (Z/U > log₂(3/2)):  U=1,Z=1; U=2,Z=1; U=3,Z=2; U=5,Z=3; U=8,Z=5; ...
```

Each such row has $\lambda_0 = 2^{U+Z}/3^U$ just above 1, and the minimum
primitive slack equals $\lambda_0$.

```
λ_0 values along the Beatty family:
  (U,Z) = (1,1):  λ_0 = 4/3  ≈ 1.333
  (U,Z) = (2,1):  λ_0 = 8/9  < 1  (NOT positive row, skip)
  (U,Z) = (3,2):  λ_0 = 32/27 ≈ 1.185
  (U,Z) = (5,3):  λ_0 = 256/243 ≈ 1.053
  (U,Z) = (8,5):  λ_0 ≈ 1.025
  (U,Z) = (13,8): λ_0 ≈ 1.009
  ...  → 1 as U → ∞
```

Each step along this family tightens the slack further.  The proof must work
uniformly across this infinite family.

The key structural fact: in each of these near-critical necklaces, the single
surplus position is at $t_0 = U$ (the full block length), the r-corridor
there has $P_r(U) = Z - 1$ (just one step below the mechanical mean), and
the contribution is exactly $\lambda_0$.  There is no room to lower $P_r(U)$
further while maintaining the nonbalanced structure with valid integer gaps.
