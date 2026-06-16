# Cyclic Matrix Lattice Program

This note records a concrete formulation of the cycle problem as an integer
linear-algebra problem. It is closely related to the cyclic denominator and
$\rho$ formulations in `cycles.md`, but it emphasizes the sparse matrix family
itself.

## Core Formulation

Fix a cyclic parity word

```math
b = (b_1,\ldots,b_n), \qquad b_i \in \{0,1\}.
```

Set

```math
c_i = -2b_i - 1 =
\begin{cases}
-1, & b_i = 0,\\
-3, & b_i = 1.
\end{cases}
```

The proposed accelerated Collatz cycle is the cyclic linear system

```math
A_b x = b,
```

where

```math
A_b =
\begin{pmatrix}
c_1 & 2   & 0   & \cdots & 0 \\
0   & c_2 & 2   & \cdots & 0 \\
0   & 0   & c_3 & \ddots & 0 \\
\vdots & \vdots & \ddots & \ddots & 2 \\
2   & 0   & 0   & \cdots & c_n
\end{pmatrix}.
```

For $n=1$, the diagonal and wraparound terms occupy the same entry, so the
matrix is $[c_1 + 2]$. For $n \ge 2$, the displayed sparse cyclic form applies.

The determinant is

```math
\det A_b = \pm(2^n - 3^u), \qquad u = \sum_i b_i.
```

Thus every parity word has a unique rational solution. The integer cycle
problem is not existence over $\mathbb{Q}$; it is the stronger condition that
$A_b^{-1}b$ lies in $\mathbb{Z}^n$, has the specified parity pattern, and has
the desired sign.

## Integer Linear-Algebra View

For fixed $b$, this is an integer linear system:

```math
b \in A_b \mathbb{Z}^n.
```

If $b$ is allowed to vary, the problem becomes mixed-integer because the
diagonal entries of $A_b$ depend on the same binary parity word. The cleaner
research object is therefore the family of sparse cyclic integer matrices
$A_b$ indexed by necklaces or parity words.

Known primitive integer cycles should be treated as the baseline exceptions:

- positive length `2`: `1 -> 2 -> 1`;
- negative length `1`: `-1 -> -1`;
- negative length `3`: `-5 -> -7 -> -10 -> -5`;
- negative length `11`: `-17 -> -25 -> -37 -> -55 -> -82 -> -41 -> -61 -> -91 -> -136 -> -68 -> -34 -> -17`.

Longer repetitions of these cycles give longer words but not new primitive
cycles.

## Smith Normal Form Theorem

The sparse cyclic matrix has a simple Smith normal form:

```math
\operatorname{SNF}(A_b)
  =
  \operatorname{diag}(1,\ldots,1, |2^n - 3^u|)
```

for every nonempty parity word, with the $n=1$ matrix interpreted as $[c_1+2]$.

Consequently the cokernel is cyclic:

```math
\mathbb{Z}^n / A_b\mathbb{Z}^n
  \cong
  \mathbb{Z}/|2^n - 3^u|\mathbb{Z}.
```

This explains why the integer obstruction collapses to the familiar single
cyclic denominator obstruction. The $\rho$ divisibility criterion is then the
scalar presentation of the same lattice-membership condition.

### Role of the Result

This theorem should be treated as an infrastructure lemma, not as a new cycle
exclusion by itself. It does not add a stronger obstruction than the existing
condition

```math
D \mid \rho_k(b).
```

Instead, it shows that this condition is the complete integer-lattice
obstruction for the cyclic matrix system. The rational solution exists for every
word; integrality is a single cyclic residue condition; parity correctness,
sign, and primitivity remain separate constraints.

This is useful because it gives a compact algebraic container for later work:

- it makes the matrix formulation equivalent to one cyclic denominator
  obstruction, rather than an uncontrolled system of many equations;
- it separates integrality from parity correctness and sign constraints;
- it gives a natural way to compare rotations and necklace classes through a
  cyclic quotient;
- it should generalize cleanly to odd-multiplier `mx+k` systems with denominator
  $2^n-m^u$;
- it may provide a reusable lattice language for symbolic-coset, generalized-map,
  and rational-cycle searches.

### Proof

We use the determinant-divisor characterization of Smith normal form. Let
$\Delta_k(A_b)$ be the gcd of all $k\times k$ minors, with
$\Delta_0(A_b)=1$. If the Smith invariant factors are
$d_1,\ldots,d_n$, then

```math
\Delta_k(A_b) = d_1\cdots d_k.
```

First, the determinant has only two nonzero permutation terms. One term chooses
all diagonal entries and contributes $\prod_i c_i = (-1)^n3^u$. The other
chooses all cyclic superdiagonal/wraparound entries and contributes
$(-1)^{n-1}2^n$. Hence

```math
|\det A_b| = |2^n - 3^u|.
```

This gives $\Delta_n(A_b)=|2^n-3^u|$.

It remains to show $\Delta_{n-1}(A_b)=1$. Delete row $r$ and column $s$.
In the remaining graph of allowed nonzero entries, every row has at most one
superdiagonal edge and one diagonal edge. Since one row and one column have been
removed from the original directed cycle, any nonzero perfect matching is forced:
starting at column $s$, follow the cyclic superdiagonal chain until row $r$ is
reached, and use diagonal entries everywhere else. Therefore each
codimension-one minor has absolute value

```math
2^a3^b,
```

where $a=(r-s)\bmod n$ counts the forced `2` entries and $b$ counts the odd
diagonal entries left outside that forced chain.

Now choose two cofactors. A principal cofactor, say deleting row and column `0`,
has $a=0$, so it is odd. If the word has some odd row $r$ with $b_r=1$, delete
row $r$ and column $r+1$ modulo $n$. The forced chain has length $n-1$ and
passes through every remaining row, so $b=0$; that cofactor is a power of `2`
and is not divisible by `3`. Thus the gcd of all codimension-one minors is
divisible by neither `2` nor `3`. Since every codimension-one minor has no prime
factors other than `2` and `3`, the gcd is `1`.

If the word is all zeros, a principal cofactor already has value `1`, so again
$\Delta_{n-1}(A_b)=1$.

Therefore

```math
d_1\cdots d_{n-1} = \Delta_{n-1}(A_b)=1,
```

so $d_1=\cdots=d_{n-1}=1$. Since the product of all invariant factors is
$|\det A_b|$, the final invariant factor is $|2^n-3^u|$. This proves the Smith
normal form and the cyclic cokernel statement.

## Explicit Cokernel Character

The Smith theorem proves that the cokernel is cyclic, but it does not choose a
preferred quotient map. A concrete map is available from the adjugate.

Let

```math
D_b = \det A_b = \pm(2^n - 3^u).
```

For any row $w_i$ of $\operatorname{adj}(A_b)$,

```math
w_i A_b = D_b e_i^T,
```

so

```math
w_i A_b \equiv 0 \pmod {D_b}.
```

Thus $w_i$ defines a cokernel character

```math
\phi_i(y) = w_i y \pmod {D_b}.
```

Because the cokernel has order $|D_b|$, a row whose entries have gcd `1` gives
a generator of the cyclic quotient. The codimension-one minor argument above
explains why such primitive rows exist.

For the Collatz right-hand side $b$, Cramer's rule gives

```math
x_i = \frac{w_i b}{D_b}.
```

But the cyclic numerator formula gives the same coordinate as

```math
x_i = \frac{\rho_i(b)}{2^n - 3^u},
```

up to the sign convention used for $D_b$. Therefore the explicit cokernel
character is not a new obstruction: evaluating it on the right-hand side is the
cyclic numerator in matrix form. The condition

```math
\phi_i(b)=0
```

is the lattice version of

```math
2^n - 3^u \mid \rho_i(b).
```

Writing the exact row formula for $w_i$ is useful bookkeeping, but the content
is constructive rather than conceptually new: adjugate rows are the desired
quotient maps, and their values on $b$ are the already-known cyclic numerators.

## Computational Checks

The theorem was first found experimentally:

- exhaustive Smith normal form checks for all nonzero parity words through
  length `11`;
- random samples of `50` words each at lengths `12`, `16`, `20`, `24`, and `32`;
- deterministic random Smith normal form checks for `8` samples each at lengths
  `40`, `64`, `96`, `128`, and `160`, plus `5` samples at length `256` and
  `3` samples at length `512`;
- no counterexample to `diag(1,...,1, |D|)`.

The generic SymPy Smith normal form implementation hit recursion-depth or
runtime limits around length `1024` in this dense-matrix representation. The
cofactor certificate above is the better large-scale check because it avoids
dense Smith normal form and uses the sparse cyclic proof directly.

Deterministic random checks of the fast certificate passed:

- `100` samples at length `1_000`;
- `100` samples at length `10_000`;
- `20` samples at length `100_000`;
- `3` samples at length `1_000_000`.

The known negative `-17` cycle has parity word
`11110111000`, denominator $D = 2^{11} - 3^7 = -139$, and observed Smith form
`diag(1,1,1,1,1,1,1,1,1,1,139)`.

## Open Pathways

### 1. Primitive Cycle Classification

Rephrase the cycle problem as:

```text
classify parity necklaces b for which A_b^{-1}b is an integer vector
with the correct parity pattern and sign.
```

Then prove that the only primitive solutions are the known positive and
negative cycles listed above.

The reproducible classifier is `tools/classify_primitive_cycles.py`. A first
necklace sweep through length `26` found only the known primitive integral
parity-correct cycles:

- `0`, the zero fixed point;
- `1`, the negative fixed point `-1`;
- `01`, the positive cycle `(2, 1)`;
- `011`, the negative cycle `(-10, -5, -7)`;
- `00011110111`, a rotation of the known negative `-17` cycle.

No primitive integral parity-correct cycles appeared at lengths `4` through
`10` or `12` through `26`.

This is not easier by default, but it is a clean target. It separates:

- rational existence, automatic for every word;
- integrality, a cokernel/lattice condition;
- parity correctness, an additional congruence condition;
- positivity or negativity, an ordering/sign condition.

### 2. Search for Matrix Structure by Necklace Class

Because rotations conjugate the cyclic system, experiments should work on
necklaces rather than raw words. Useful summaries:

- Smith form;
- determinant $D$;
- residue class of $b$ in the cokernel;
- coordinate vector $A_b^{-1}b$;
- primitive/repeated status;
- sign pattern and parity correctness.

This may connect the matrix notebooks, symbolic cosets, AB minimax, and
negative-cycle exploration into one finite search framework.

### 3. Local Obstruction Profiles

The cokernel obstruction can be probed prime-by-prime. For a fixed row
$(n,u)$, set

```math
D = 2^n - 3^u.
```

Instead of recording only whether $D \mid \rho_k(b)$, record

```math
g(b)=\gcd(D,\rho_k(b)).
```

This is independent of the rotation index $k$. Indeed, the cyclic recurrence
has the form

```math
\rho_{k+1} = \frac{b_kD - c_k\rho_k}{2},
\qquad c_k\in\{-1,-3\}.
```

Modulo $D$, this is multiplication by either $1/2$ or $3/2$ up to sign. Since
$D$ is odd and not divisible by `3`, this multiplication is by a unit modulo
$D$, so $\gcd(D,\rho_k)$ is unchanged by rotation.

Thus the useful local profile is the missing denominator

```math
\frac{|D|}{g(b)}.
```

Words with large $g(b)$ are not cycles unless the missing denominator is `1`,
but they are natural near misses. In generalized `3x+d` systems, the same word
becomes integral when the offset $d$ absorbs the missing denominator, so these
profiles may connect the ordinary `3x+1` obstruction to primitive cycles in
`3x+d` maps.

The exploratory tool is `tools/probe_cycle_obstructions.py`. A first
primitive-necklace probe found:

- row `(15,9)`, $D=5\cdot2617$: `56` of `333` primitive necklaces absorb the
  factor `5`; none absorb `2617`;
- row `(18,11)`, $D=11\cdot7727$: `162` of `1768` primitive necklaces absorb
  the factor `11`; none absorb `7727`;
- row `(20,12)`, $D=5\cdot59\cdot1753$: `1418` of `6288` primitive necklaces
  have nontrivial obstruction gcd, and two primitive necklaces absorb `1753`,
  leaving missing denominator `295`;
- row `(22,13)`, $D=2599981$ prime: all `22610` primitive necklaces have gcd
  `1`.

The immediate research question is whether large absorbed factors are explained
by simple congruence classes of necklaces, or whether they correlate with the
balanced/mechanical structures already appearing in the AB minimax work.

A compact scan of near-critical positive-denominator rows through length `26`
supports the modular-noise interpretation: prime-denominator rows such as
`(19,11)`, `(21,13)`, and `(22,13)` showed no nontrivial gcd absorption, while
composite-denominator rows showed sporadic large absorbed factors. Examples:
`(20,12)` absorbed `1753` with missing denominator `295`, `(23,14)` absorbed
`45641` with missing denominator `79`, `(24,15)` absorbed `186793` with missing
denominator `13`, and `(26,16)` absorbed `103271` with missing denominator
`233`. These events look governed primarily by the arithmetic of
$2^n-3^u$, not by an obvious finite structural class of necklaces.

The same scan now records the random expected-hit scale

```math
E_{\text{row}}\approx \frac{N}{|D|},
```

where `N` is the number of primitive necklaces in the row. Through length `26`,
even the near-critical rows still have expected hit count well below `1`; for
example `(24,15)` has `N/|D| \approx 0.0224`, while `(26,16)` has
`N/|D| \approx 0.0085`.

The random cyclic-group baseline makes this sharper. If $\rho(b)$ behaved like
a random element of $\mathbb{Z}/D\mathbb{Z}$, then for every divisor $q\mid D$

```math
\Pr(q\mid \rho(b)) = \frac{1}{q}.
```

Thus a row with `N` primitive necklaces should have about `N/q` words absorbing
the divisor `q`. First checks fit this baseline closely:

- `(20,12)`: for `q=5`, observed `1332` versus expected `1257.6`; for `q=59`,
  observed `109` versus expected `106.6`; for `q=1753`, observed `2` versus
  expected `3.6`;
- `(23,14)`: for `q=79`, observed `453` versus expected `449.7`; for
  `q=45641`, observed `2` versus expected `0.8`;
- `(24,15)`: for `q=13`, observed `4185` versus expected `4190.5`; for
  `q=186793`, observed `1` versus expected `0.3`.

At this scale, the data looks much closer to random residue behavior in
$\mathbb{Z}/D\mathbb{Z}$ than to a hidden structural classifier.

The renderer `tools/render_obstruction_map.py` makes the visual version of this
experiment. It sorts primitive necklaces by obstruction strength, renders their
parity words as a black/white matrix, and appends a grayscale side band for

```math
\frac{\log_2\gcd(D,\rho)}{\log_2 D}.
```

Example generated maps were written locally to `tmp/obstruction_maps/` for rows
`(20,12)` and `(24,15)`. They show the expected mixture: visible block structure
from the necklace ordering and a sparse obstruction band governed by denominator
factorization.

### Prefix Realization Versus Generalized Cycles

Finite parity-prefix realization and cyclic closure are different constraints.
Every length-`n` parity word is realized by an integer residue class modulo
`2^n`, while cyclic closure asks whether the same word vanishes in the quotient
`$\mathbb{Z}/(2^n-3^u)\mathbb{Z}$`.

The offset parameter in `3x+d` connects these viewpoints. For a word `b`, write

```math
D=2^n-3^u,\qquad \rho=\rho(b),\qquad g=\gcd(|D|,\rho).
```

Then

```math
d_{\min}=\frac{|D|}{g}
```

is the least positive odd offset factor that makes the rooted cycle coordinate
integral for the same word in a `3x+d` system. The tool
`tools/compare_prefix_to_generalized_cycle.py` computes this comparison.

For the center sequence behind
`notebooks/data_images/parity_3x1_regular_neighborhood_6000x1000.png`, the
designed prefix is `11010` repeated nine times. In ordinary `3x+1`, this is a
finite prefix realized by the seed `89159193430934285044835947`, after which the
orbit eventually reaches the stable `{1,2}` cycle. As a cyclic word,
`(11010)^9` has missing denominator `5`; in the `3x+5` map it closes to the
positive cycle

```text
23 -> 37 -> 58 -> 29 -> 46 -> 23.
```

Thus a finite `3x+1` prefix can be viewed as a shadow of a true cycle in a nearby
`3x+d` system, with the missing denominator specifying the offset needed to close
the word.

### Generalized Cycle Classification Criterion

For fixed odd multiplier `m` and odd offset `d`, the same argument gives an
exact admissibility filter. Let

```math
D_m(b)=2^n-m^u,\qquad \rho_m(b)=\rho_m,
```

and define

```math
d_{\min}(b;m)=\frac{|D_m(b)|}{\gcd(|D_m(b)|,\rho_m(b))}.
```

Then `d_min(b;m) | d` is necessary and sufficient for the rooted rational cycle
coordinate

```math
x=\frac{d\,\rho_m(b)}{D_m(b)}
```

to be integral. After this exact divisor test, the remaining admissibility
checks are parity correctness, sign, and primitivity. Thus the precise
classification statement is:

> Primitive cycles of the accelerated `mx+d` map are exactly the primitive
> parity necklaces `b` such that `d_min(b;m) | d`, whose integral coordinates
> have the requested parity pattern and sign.

The tool `tools/classify_generalized_cycles.py` probes this statement by
comparing the divisor criterion with direct coordinate integrality. First small
checks found no failures of the criterion:

- `3x+1` through length `12`: the known zero, positive, and negative cycles;
- `3x+5` through length `15`: includes the positive `11010` / `01011` cycle
  `(23,37,58,29,46)` and other small admissible cycles whose `d_min` divides
  `5`;
- `3x+7`, `5x+1`, `5x+3`, and `5x+5` through length `12`: no divisor-criterion
  failures, with admissible cycles exactly where the filter and parity/sign
  checks predict.

This is a theorem-level filter, not yet a no-large-cycles theorem. A stronger
extended-Collatz claim would need to show that, for fixed `(m,d)`, no primitive
necklaces beyond a listed finite set pass the divisor, parity, and sign tests.
The random-residue heuristic predicts rarity on generic rows, with expected
scale roughly

```math
\frac{1}{n}\binom{n}{u}\frac{\gcd(D_m(b),d)}{|D_m(b)|},
```

but exceptional near-collisions $2^n\approx m^u$ remain the hard cases.

The same criterion can be inverted into a search for rare long cycles in nearby
`mx+d` systems. Instead of fixing `d`, scan primitive necklaces and keep words
whose minimal closing offset

```math
d_{\min}(b;m)=\frac{|2^n-m^u|}{\gcd(|2^n-m^u|,\rho_m(b))}
```

is small. The tool `tools/search_generalized_cycle_hits.py` does this and then
verifies integrality, parity correctness, sign, and primitivity directly.

First exhaustive low-offset scans found nontrivial long primitive positive
cycles:

- for `m=3`, through length `24` with `d_min <= 101`, the longest hits were at
  length `24`, including offset `13` for word
  `000011110011111101101101`;
- for `m=5`, through length `22` with `d_min <= 101`, the longest hits were at
  length `21`, including offset `9` for word
  `000101001000110010111`;
- for `m=7`, through length `20` with `d_min <= 101`, the longest hit was at
  length `18`, offset `19`, for word `000000001100011011`.

A blind random check of `50_000` primitive length-`64` words for `m=3` and
`d_min <= 101` found no positive hits. This is useful negative evidence: long
low-offset cycles appear to be structured rare events, not dense random
phenomena. The practical search direction is therefore exhaustive or guided
necklace scans near promising `(n,u)` rows, not uniform random words at large
length.

The row-guided version is `tools/probe_generalized_cycle_rows.py`. It first
ranks positive-denominator rows by the random exact-hit pressure

```math
\log_2\left(\frac{\binom{n}{u}/n}{|2^n-m^u|}\right),
```

subject to a configurable word-count cap, then exactly scans selected rows for
primitive low-offset hits. The first bounded probes show why this is a better
priority order than blind long-word sampling:

- for `m=3`, `14 <= n <= 30`, `max_words=2_000_000`, and `d_min <= 101`, the
  ranked rows include `(24,15)`, where the scan finds the length-`24`,
  offset-`13` positive cycle;
- for `m=5`, `14 <= n <= 28`, the ranked rows include `(21,9)`, where the scan
  finds offset-`9` positive cycles, and `(24,10)`, where it finds offset-`87`
  positive cycles.

The current ranking is intentionally simple. A next refinement is to combine
exact-hit pressure with denominator factorization, since low `d_min` events
depend on absorbing large factors of $D_m(n,u)$ rather than only on exact
closure.

The first reviewed cross-multiplier row survey and structured small-row hit
table are now summarized in `../generalized-cycles/generalized-cycle-row-guided-hits.md`. That note
records the exceptional `m=5`, `(n,u)=(7,3)` row and the next factor-rich
`(14,6)` comparison row without turning this lattice-program note into a scan
log.

### Denominator Gap as the Crux

The quotient theorem isolates why $2^n-3^u$ is central. For fixed `(n,u)`,
there are about

```math
\frac{1}{n}\binom{n}{u}
```

primitive necklaces. Under the random-residue model, the expected number of
integral hits in the row is approximately

```math
\frac{1}{n}\binom{n}{u}\frac{1}{|2^n-3^u|}.
```

Near the Collatz critical slope

```math
\frac{u}{n}\approx \frac{1}{\log_2 3},
```

the entropy of the row is about

```math
H_2(1/\log_2 3)\approx 0.9499555.
```

So a generic denominator of size comparable to $2^n$ overwhelms the number of
necklaces by a factor near $2^{0.050044n}$. Only rows where
$2^n-3^u$ is anomalously small can compete with the row count. This is exactly
the continued-fraction / linear-forms-in-logarithms difficulty: the hard
arithmetic is not the abstract quotient group, which is just cyclic, but the
volatile size and factorization of the modulus

```math
D(n,u)=2^n-3^u.
```

In this framing, Collatz asks for more than random behavior: it asks that the
specific Collatz residues $\rho(b)$ avoid `0` in these cyclic quotients for all
positive primitive necklaces except the known cycle, even at the exceptional
near-collision denominators where the random expected count is largest.

### 4. Generalize to Odd-Multiplier Maps

For generalized maps with odd multiplier $m$, the expected analogue uses
diagonal entries `-1` and `-m`, with the same cyclic `2` coupling. The proof
would have three explicit steps:

1. Show the determinant has only two full-cycle terms:

   ```math
   |\det A_{b,m}| = |2^n - m^u|.
   ```

2. Show every codimension-one minor has the forced-chain form

   ```math
   2^a m^c,
   ```

   where $a$ counts forced cyclic `2` entries and $c$ counts odd-multiplier
   diagonal entries left outside the chain.

3. Since $\gcd(2,m)=1$, choose a principal cofactor to avoid `2`, and if the
   word has an odd-multiplier row, delete that row and the following column to
   avoid `m`. The all-zero word again has a unit principal cofactor.

These steps would give $\Delta_{n-1}=1$ and hence

```math
\operatorname{SNF}(A_{b,m})
  =
  \operatorname{diag}(1,\ldots,1, |2^n-m^u|).
```

This is not written as a proved theorem here only because the note is scoped to
the `3x+1` matrix. The remaining work is to write the three steps above with
$m$ replacing `3` throughout; if they check out as expected, this gives a
uniform lattice formulation for the generalized `mx+k` notebooks.

## Relation to Current Notes

`cycles.md` remains the source for the rational-cycle framework and the tested
$\rho$ formulas. This note is a side program: it asks whether the sparse cyclic
matrix family has a simple enough integer-lattice structure to become a useful
research object in its own right.

The reusable helpers live in `collatz.cycles`:

- `cycle_linear_system_matrix`;
- `cycle_linear_system_cofactor_factor_exponents`;
- `cycle_linear_system_cofactor_abs`;
- `cycle_matrix_smith_invariant_factors`;
- `expected_cycle_matrix_smith_invariant_factors`;
- `has_expected_cycle_matrix_smith_form`;
- `has_expected_cycle_matrix_smith_form_fast`.
