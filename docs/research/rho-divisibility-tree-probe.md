# $\rho$ Divisibility In The Fixed-Row Ascent Graph

## Purpose

This note records the first direct test of the user's question:

```text
If fixed-row words are organized by the local-ladder / rho-ascent structure,
where do the integer divisibility hits D | rho occur?
```

The tool is:

- `tools/probe_rho_divisibility_tree.py`
- `tools/probe_rho_integer_tree.py`

It enumerates exact small positive-denominator rows, deduplicates by parity
necklace, ranks words by $\rho_{\min}$ / floor, and places denominator
absorption inside a simple fixed-row graph.

Scope clarification: this note studies **cyclic closure** for the ordinary
integer fiber $q=1$:

```math
D(n,u)=2^n-3^u \mid \rho(b).
```

It does not study finite-word realization in $Q_{\text{odd}}$ fibers.  In a
stable denominator fiber $q$, every finite word is realized by infinitely many
integer numerators satisfying

```math
p\equiv q r_b\pmod {2^n}.
```

The cyclic question is much narrower: does the word's rational fixed point
land back in the desired fiber, or in the ordinary integer case, in
$\mathbb Z$?

The integer-tree extension keeps both views visible.  For each fixed-row word
it records the actual integer residue cylinder

```math
x\equiv r_b\pmod {2^n}
```

that realizes the word, the least positive integer witness in that cylinder,
the integer witness nearest to the rational fixed point $\rho(b)/D(n,u)$, and
the resulting $n$-step endpoint gap.

## Graph Model

For a fixed row $(n,u)$:

- vertices are fixed-weight parity necklaces;
- undirected edges swap adjacent unequal cyclic bits, then canonicalize;
- oriented edges point from lower to higher $\rho_{\min}$;
- top vertices are the row's highest $\rho_{\min}$ words, usually the
  Christoffel / balanced high-cycle frontier.

For each vertex the probe records:

- $\rho_{\min}$ rank percentile and floor ratio;
- $\gcd(D,\rho)$ and whether $D\mid\rho$;
- monotone depth to the top under strictly increasing $\rho_{\min}$, where
  available;
- undirected distance to the top;
- cyclic interval discrepancy;
- local-minimum count and max run lengths;
- largest run-block numerator contribution as a share of $\rho$.

This is not a proof of the local-ladder theorem.  It is a practical diagnostic
for how arithmetic absorption is distributed over the numerator geometry.

## First Exact Rows

Primitive positive rows through $(24,15)$ give a clean negative result for
exact integrality:

```text
rows checked: (5,3), (6,3), (8,5), (10,6), (12,7),
              (15,9), (18,11), (20,12), (24,15)
nontrivial exact D | rho hits: 0
```

Including imprimitive rows recovers only the trivial-cycle repetitions
`10`, `1010`, `101010`, and so on at the top of the relevant rows.

## Partial Absorption Is Broad

The more informative result concerns partial absorption.  In rows where
$\gcd(D,\rho)>1$ occurs often, it is not confined to the high-$\rho$ /
Christoffel frontier.

Representative rows:

```text
row (15,9):  all median rank pct 0.500; gcd>1 median 0.553;
row (18,11): all median rank pct 0.500; gcd>1 median 0.505;
row (20,12): all median rank pct 0.500; gcd>1 median 0.490;
row (24,15): all median rank pct 0.500; gcd>1 median 0.503.
```

So partial denominator absorption is approximately spread across the
$\rho_{\min}$ ascent landscape, at least at this resolution.  The high frontier
can contain small absorption, but large absorption can land deep in the middle
of the ranking:

```text
row (20,12): gcd 1753 at rank 2142/6288, floor 0.543;
row (24,15): gcd 186793 at rank 40627/54477, floor 0.411.
```

One final high-floor shell check confirms the same conclusion.  In the highest
$\rho$ neighborhoods, exact hits remain absent and large absorption is usually
not improved:

```text
row (18,11), floor >= 0.9: 15 words, 0 with gcd>1;
row (20,12), floor >= 0.9: 2 words, best gcd 5;
row (24,15), floor >= 0.9: 19 words, best gcd 13;
row (24,15), all words: best gcd 186793 at floor 0.411.
```

This reinforces the current working view:

```text
rho-height geometry and denominator divisibility are largely orthogonal.
```

## Actual Integer Cylinders On The Tree

The integer-cylinder probe answers a related but different question:

```text
Every finite word is realized by ordinary Collatz integers.  Where do those
actual integer witnesses sit relative to the rho tree and the rational fixed
point rho/D?
```

For a word $b$ with $u$ odd steps, the $n$-step iterate has the form

```math
T_b^n(x)=\frac{3^u x+\rho(b)}{2^n}.
```

The rational fixed point is $x_*=\rho(b)/D(n,u)$, while the ordinary integer
starts realizing the word lie in one parity cylinder $x\equiv r_b\pmod {2^n}$.
The probe chooses the cylinder point nearest $x_*$ and records

```math
\left|T_b^n(x)-x\right|
  =\frac{|\,\rho(b)-D(n,u)x\,|}{2^n}.
```

This separates three facts that are easy to blur:

- every fixed-row word has infinitely many ordinary integer realizations;
- $D\mid\rho$ is exactly the cyclic integer fixed-point condition;
- nearest integer-cylinder returns can be measured even when cyclic closure
  fails.

The first rows show that the top of the $\rho$ tree is not automatically the
best integer near-return region.  Representative primitive-row output:

```text
row (8,5):
  top rho word rank 1:      word 11011010, nearest start 123, gap 5
  best near-return word:    word 11101100, nearest start 39,  gap 1

row (12,7):
  top rho word rank 1:      word 110101101010, nearest start 3691, gap 1719
  best near-return word:    word 111011000110, nearest start 39,   gap 17

row (18,11):
  top rho word rank 1:      word 110110101101011010, nearest start 227195, gap 73663
  best near-return word:    word 111110011110001010, nearest start 479,    gap 154

row (20,12):
  top rho word rank 1:      word 11100110101101011010, nearest start 380599, gap 187701
  best near-return word:    word 11101101101001010110, nearest start 679,    gap 333
```

The normalized return quality is still weak in these rows: the endpoint gap is
often a large fraction of the start.  Thus the actual-integer tree map supports
the same negative conclusion as the divisibility map, but in a sharper form:

```text
rho organizes rational fixed-point height; the parity cylinder residue
controls which ordinary integers can sample that height.
```

The obstruction is not that integer witnesses are absent.  They are present
for every word.  The obstruction is that the relevant residue cylinder usually
misses the rational fixed point by enough that the realized integer trajectory
does not close or nearly close in a strong dynamical sense.

## Top Frontier And Trivial Repetitions

When imprimitive necklaces are included in rows $(2m,m)$, the repeated trivial
cycle appears exactly where expected:

```text
row (4,2):  exact word 1010 at rank 1;
row (6,3):  exact word 101010 at rank 1;
row (8,4):  exact word 10101010 at rank 1;
row (10,5): exact word 1010101010 at rank 1.
```

This is consistent with Knight's high-cycle result and the AB/Christoffel
frontier: the exact balanced frontier is integer-hostile except for the
trivial-cycle repetitions.

## Caveats

- The graph uses adjacent bit swaps, not the full specialized gap-transfer
  graph from the local-ladder proof work.  It is sufficient for placement but
  should not be treated as the theorem's exact tree.
- With `--primitive-only`, monotone paths can be broken by imprimitive
  intermediate vertices; a missing monotone depth is therefore a graph-filter
  artifact, not evidence against local ascent.
- Exact enumeration grows quickly; row $(24,15)$ already has `54477`
  primitive necklaces.

## Current Take

The test does not reveal a promising arithmetic layer sitting on top of the
$\rho$ ladder.  It instead sharpens a negative conclusion:

```text
The local-ladder / Christoffel structure organizes numerator height.
The observed denominator absorption does not follow that organization.
```

This does not make the $\rho$ work useless.  It clarifies what it can and
cannot currently do:

- it can describe the rational fixed-row coordinate landscape;
- it can identify the high-cycle / Christoffel frontier and near-frontier
  defects;
- it can be carried back to exact integer parity cylinders and endpoint gaps;
- it can provide controlled neighborhoods for future residue probes;
- it does not, by itself, explain when $D\mid\rho$.

The next analytic bridge would need new machinery for residues of structured
weighted sums, not just a better ordering of $\rho_{\min}$ values.
