# AB Hamming-2 Deficit Proof Sequence

Date: 2026-06-09

Status: proof scaffold with proved adjacent Green-kernel template, proved
bounded-$\Lambda$ adjacent transfer-product bound, and certificate-based
routing probes.  This note records a clean algebraic route toward the
row-scaled AB-local Hamming-`2` candidate-deficit statement exposed by
`tools/probe_scale_cap_ab_h2_deficit_scaling.py`.  Independent review on
2026-06-09 found that the attempted one-defect $A/B$ closure was too broad:
the first strict ceiling violation need not occur at $\ell=1$.  The active
remaining task is the edge-alignment/dominance theorem: prove that every
dangerous Hamming-`2` shell maximizer routes to an exact adjacent AB alignment
or to the bounded-$\Lambda$ $A/B$ one-transfer endpoint.

## Scope

The target is deliberately narrow.  Fix a positive-denominator row $(n,u)$ and
let $A$ be the AB / balanced mechanical parity word in that row.  For a
Hamming-`2` fixed-row perturbation $B$ in the strict high-floor AB-local regime,
prove a row-scaled candidate-minimum deficit

```math
M(A)-M(B)\ge \frac{c}{n},
```

where

```math
M(b)=\min_j \log_2 \frac{\rho_j(b)}{D(n,u)}
```

and $c>0$ is allowed to depend on a controlled row-density range but not on
$n$.  Current data suggest the nearest competitor has signature
`dm=-1, d1=+1, d0=+1`, so the first proof attempt should focus on that
merge/split class.

This is a localization lemma, not a cycle-exclusion theorem.  Its expected
use is to certify the symbolic high-floor candidate edge before integrality,
profile-cap, and residue filters are reintroduced.

## Explicit Hamming-2 Statement

There are two levels of statement in this note.

### Full Hamming-2 Target

Fix a positive-denominator AB row $(n,u)$ in a controlled density range, and
let $A$ be the AB / balanced mechanical parity word.  There should be a
constant $c>0$, depending only on the density range and denominator-defect
control, such that every non-AB fixed-row word $B$ with exact Hamming distance
`2` from the AB necklace satisfies

```math
M(A)-M(B)\ge \frac{c}{n}.
```

Equivalently, the nearest symbolic candidate-minimum competitors to AB are at
least row-scaled distance $c/n$ below AB throughout the exact Hamming-`2`
neighborhood.  Earlier versions framed this as a strict high-floor/cap shell
statement.  The cleanup normal form below suggests the stronger exact-H2
statement is the right target: if every non-endpoint exact H2 word cleans up to
an endpoint with larger $M$, the global exact-H2 maximizer must itself be an
endpoint.  The Hamming-`4+` work is an extension problem: it asks whether
farther local perturbations decompose into Hamming-`2` losses, are easier, or
require a separate cancellation template.

### Proved Local Template

The result actually proved below is the adjacent AB-alignment Hamming-`2`
template.  If $B$ is obtained from $A$ by moving one AB one left across an
adjacent zero,

```math
A_q=0,\quad A_p=1,\quad q=p-1,
\qquad
B_q=1,\quad B_p=0,
```

and if an AB-minimizing coordinate $s$ is the comparison well with transfer
product

```math
K=K_B(p+1,s)\ge\eta>0,
```

then

```math
M(A)-M(B)\ge \frac{\eta}{4n\log 2}.
```

In the strictly local zero-zero case, $K=1/2$, so this gives the explicit
bound

```math
M(A)-M(B)\ge \frac{1}{8n\log 2}.
```

The Green-kernel inequality and the bounded-$\Lambda$ transfer-product lower
bound for this template are no longer missing steps.  The uncovered
Hamming-`2` cases below are intended to be handled by zero cleanup and the
bounded-$\Lambda$ $A/B$ one-transfer gap bound.  The remaining item for a fully
quantified theorem is to prove, in theorem language, that every dangerous
shell maximizer reaches an exact adjacent AB alignment or an $A/B$
one-transfer endpoint.

To turn the target into a theorem, the remaining statement-level details are:

1. specify the exact row-density strip and whether constants are uniform on a
   closed substrip;
2. define the strict high-floor/cap shell in theorem language, rather than by
   probe flags;
3. state whether nonprimitive rows are included or reduced to primitive rows;
4. prove the edge-alignment/dominance statement that produces an exact
   adjacent AB alignment or an $A/B$ one-transfer endpoint;
5. extract the explicit constant $c$ from the adjacent product bound and the
   bounded-$\Lambda$ $A/B$ one-transfer bound.

## Imported Facts

Use the existing rational-cycle numerator setup rather than restating it as a
new object:

- `cycles.md` and `torus-cycle-closure-equation.md` establish the candidate
  coordinate identity $x_j=\rho_j/D(n,u)$.
- `rho-local-ladder-proof-work.md` records the full cyclic $\rho$ vector and
  the root-switch obstruction for local swaps.
- `ab-minimax-development-notes.md` already isolates fixed-row bit swaps as a
  numerator-only question because $D(n,u)$ is unchanged.
- `integer-tree-cylinder-program.md` records the current empirical Hamming-`2`
  deficit data and the falsification of a fixed `0.04` bit margin.

## Algebraic Reduction

For a fixed row, the denominator

```math
D=D(n,u)=2^n-3^u
```

is constant.  Thus comparing candidate minima is equivalent to comparing the
minimum cyclic numerator:

```math
M(A)-M(B)
=\log_2 \rho_{\min}(A)-\log_2 \rho_{\min}(B).
```

So a $c/n$ bit deficit follows from a relative numerator deficit

```math
\rho_{\min}(B)
\le
\rho_{\min}(A)\left(1-\frac{\kappa}{n}\right),
```

with $c=\kappa/\log 2+O(n^{-1})$ after converting
$-\log_2(1-\kappa/n)$.

The proof should therefore be an inequality for integer numerator vectors, not
a floating-point scale/cap argument.

## Step 1: Exact Two-Impulse Recurrence

For any parity word $b$, the candidate coordinate recurrence gives

```math
\rho_{j+1}(b)
=
\frac{(1+2b_j)\rho_j(b)+b_jD}{2}.
```

Let $B=A+\sigma$, where $\sigma_p=-1$ at the removed AB one, $\sigma_q=+1$ at
the inserted one, and $\sigma_j=0$ otherwise.  Define

```math
\delta_j=\rho_j(B)-\rho_j(A).
```

Then the perturbation obeys the exact forced recurrence

```math
\delta_{j+1}
=
\frac{1+2B_j}{2}\delta_j
+\sigma_j\left(\rho_j(A)+\frac{D}{2}\right).
```

Away from the two flipped sites this is homogeneous.  At the removed one there
is a negative impulse; at the inserted one there is a positive impulse.  The
full-cycle product is

```math
\mu=\prod_{j=0}^{n-1}\frac{1+2B_j}{2}
=\frac{3^u}{2^n}<1.
```

Therefore the periodic solution for $\delta_\bullet$ is unique.

**Checkpoint 1.** Add a tiny validator that computes $\delta_\bullet$ both by
direct numerator vectors and by this two-impulse recurrence for all Hamming-`2`
moves in small rows.

## Step 2: Positive Green Kernel

Define the forward transfer product in $B$

```math
K_B(a,b)
=
\prod_{h\in[a,b)}
\frac{1+2B_h}{2},
```

where the interval is cyclic and empty products are `1`.  The recurrence above
has the real positive Green representation

```math
\delta_s
=
\frac{1}{1-\mu}
\sum_{t\in\{p,q\}}
K_B(t+1,s)\,
\sigma_t\left(\rho_t(A)+\frac{D}{2}\right).
```

This is the first useful simplification: every Hamming-`2` perturbation is a
difference of two positive kernels, not an arbitrary vector.

The desired numerator deficit is

```math
\exists s:\quad
\rho_s(A)+\delta_s
\le
\rho_{\min}(A)\left(1-\frac{\kappa}{n}\right).
```

Equivalently,

```math
\exists s:\quad
\frac{\delta_s}{\rho_{\min}(A)}
\le
-
\frac{\rho_s(A)-\rho_{\min}(A)}{\rho_{\min}(A)}
-\frac{\kappa}{n}.
```

Thus the proof must find a low AB well where the negative impulse wins by more
than the AB well slack plus $\kappa/n$.

**Checkpoint 2.** For the current best Hamming-`2` witnesses, report the two
impulse sites, the minimizing site $s$, the two kernel terms, and the AB well
slack.  This should identify the exact inequality the proof has to certify.

## Step 3: AB Product Bounds

For an arc $I$ of length $L$, the transfer product is

```math
K_A(I)=2^{-L}3^{\#_1(A\cap I)}.
```

The balanced mechanical property gives bounded prefix discrepancy:

```math
\left|\#_1(A\cap I)-\frac{uL}{n}\right|\le 1
```

for every cyclic arc $I$.  Hence

```math
3^{-1}2^{-R L/n}
\le
K_A(I)
\le
3\,2^{-R L/n},
\qquad
R=n-u\log_2 3.
```

The same estimates hold for a one-swap $B$ away from the two local defect
sites, with a bounded constant loss.  These product bounds are probably enough
to prove qualitative AB dominance, but the $1/n$ constant requires the sharper
integer spacing of the nearest AB arcs, not only the coarse discrepancy bound.

**Checkpoint 3.** Separate Hamming-`2` moves into:

```text
large arc/product imbalance -> constant or visibly larger deficit
nearest balanced merge/split -> possible c/n deficit
```

The data say the second class is the only dangerous one.

## Step 4: Canonical Merge/Split Inequality

In the observed nearest class, the local run signature is

```text
H=2, dm=-1, d1=+1, d0=+1.
```

This means the move merges two local minima and creates one longer one-run and
one longer zero-run.  In AB-block language, it should correspond to shifting a
single local `B`-mass one slot through the balanced `A/B` necklace.

The hoped-for core lemma is:

```math
\min_s
\left[
\rho_s(A)-\rho_{\min}(A)+\delta_s
\right]
\le
-\frac{\kappa}{n}\rho_{\min}(A)
```

for every nontrivial canonical merge/split Hamming-`2` move.

A plausible proof strategy:

1. express the two impulse sites in AB-block coordinates;
2. use the Green formula to reduce the inequality to a two-arc comparison;
3. use Christoffel/mechanical spacing to show the best possible two-arc
   cancellation still leaves an imbalance of size $\kappa/n$;
4. prove the finite set of local AB contexts separately, since only the
   floor/ceiling gaps around $n/u$ can occur.

This is where the constant should emerge.  If the best imbalance is exactly
the difference between two adjacent admissible mechanical arc lengths, then
$1/n$ is sharp and a fixed bit margin cannot be recovered.

**Checkpoint 4.** Build a symbolic table of the nearest witness class by row:
changed AB-block indices, arc lengths, kernel ratio, AB well slack, exact
deficit, and `lead*n`.  The table should make the candidate $\kappa$ visible.

### Lemma: AB Trough Size Bound

Let the row be in the AB theorem strip $v=n-u$, $v\le u<2v$, and $D>0$.  Write
the AB block counts as

```math
a=2v-u,
\qquad
b_B=u-v.
```

Assume $b_B\ge1$.  For the AB word $A$,

```math
\rho_{\min}(A)\le n2^n.
```

**Proof.**  Use the boundary formula from `ab-minimax-proof.md`.  For the
upper-mechanical AB trough,

```math
x_{\min}(A)
=
\frac13
+
\frac{2/3}{1-R}
\left[
1+
\sum_{\ell=1}^{b_B-1}
\left(\frac98\right)^\ell
\left(\frac34\right)^{A_\ell}
\right],
```

where

```math
R=\left(\frac34\right)^a\left(\frac98\right)^{b_B}
=\frac{3^u}{2^n}<1,
```

and the mechanical trough has

```math
A_\ell=\left\lceil\frac{\ell a}{b_B}\right\rceil.
```

Set

```math
\lambda=
\frac98\left(\frac34\right)^{a/b_B}.
```

Then $\lambda^{b_B}=R<1$, hence $\lambda<1$.  Since
$A_\ell\ge \ell a/b_B$, each summand is at most $\lambda^\ell\le1$.  Therefore
the bracket is at most $b_B$.  Also

```math
\frac{1}{1-R}=\frac{2^n}{D}.
```

Multiplying by $D$ gives

```math
\rho_{\min}(A)
=D x_{\min}(A)
\le
\frac{D}{3}+\frac{2}{3}2^n b_B
\le
\frac13 2^n+\frac23 n2^n
\le n2^n.
```

This proves the bound.  $\square$

The bound is intentionally crude.  In the checked rows through $(80,50)$,
`rho_min(AB)/(n*2^n)` is about `0.08--0.15`, so the useful constant is much
larger empirically.  The point of this lemma is only to close a uniform
$1/n$-scale proof for local adjacent templates.

### Proposition: Adjacent AB-Alignment Template

Let $A$ be the AB word in the same row, and let $B$ be obtained by moving one
AB one step left across an adjacent zero:

```math
A_q=0,\quad A_p=1,\quad q=p-1,
\qquad
B_q=1,\quad B_p=0.
```

Let $s$ be an AB-minimizing coordinate:

```math
\rho_s(A)=\rho_{\min}(A),
```

and assume $s$ is used as the comparison coordinate for this template.  Define

```math
K=K_B(p+1,s)
=
\prod_{h\in[p+1,s)}
\frac{1+2B_h}{2}.
```

Then

```math
\rho_s(B)-\rho_s(A)=-K2^{n-2}.
```

Consequently, if $K\ge\eta>0$, then

```math
M(A)-M(B)
\ge
\frac{\eta}{4n\log 2}.
```

**Proof.**  Apply the Green formula with the removed site $p$ and inserted site
$q=p-1$.  Because $B_p=0$,

```math
K_B(q+1,s)=K_B(p,s)=\frac12K_B(p+1,s)=\frac{K}{2}.
```

The two-impulse expression at $s$ is therefore

```math
\delta_s
=
\frac{K}{1-\mu}
\left[
-\left(\rho_p(A)+\frac{D}{2}\right)
+
\frac12\left(\rho_q(A)+\frac{D}{2}\right)
\right].
```

Since $A_q=0$ and $p=q+1$, the AB recurrence gives

```math
\rho_p(A)=\frac{\rho_q(A)}{2}.
```

The bracket collapses to $-D/4$, so

```math
\delta_s
=
-\frac{KD}{4(1-\mu)}.
```

With $\mu=3^u/2^n$ and $D=2^n-3^u$, we have

```math
1-\mu=\frac{D}{2^n},
```

and hence

```math
\delta_s=-K2^{n-2}.
```

Since $\rho_s(A)=\rho_{\min}(A)$,

```math
\rho_{\min}(B)
\le
\rho_s(B)
=
\rho_{\min}(A)-K2^{n-2}.
```

Using the AB trough bound,

```math
\frac{\rho_{\min}(A)-\rho_{\min}(B)}{\rho_{\min}(A)}
\ge
\frac{K2^{n-2}}{n2^n}
=
\frac{K}{4n}
\ge
\frac{\eta}{4n}.
```

Finally,

```math
M(A)-M(B)
\ge
-\log_2\left(1-\frac{\eta}{4n}\right)
\ge
\frac{\eta}{4n\log 2}.
```

$\square$

The truly local adjacent-zero class has $K=1/2$, giving the explicit bound

```math
M(A)-M(B)\ge \frac{1}{8n\log 2}.
```

The row $(27,17)$ adjacent zero-slack tie has a longer arc but still has a
large transfer product (`logK=-1.15037`, so $K\approx0.45$).  The proposition
therefore covers it once the tied adjacent representative is selected.

The comparison coordinate $s$ is chosen from the AB minima, not from the
minimizers of $B$.  Thus an exact adjacent AB alignment is already sufficient:
the proof evaluates $\rho_s(B)$ at an AB trough and uses
$\rho_{\min}(B)\le\rho_s(B)$.  No extra theorem is needed to show that the
Hamming-`2` word's own minimizing coordinate has zero AB-well slack.  The
endpoint certificates in the routing probes are useful audit data, but they
are stronger than the adjacent proposition requires.

### Lemma: Adjacent Transfer Product Bound

Let $A$ be the upper mechanical AB word in a positive-denominator row and set

```math
\Lambda=n-u\log_2 3.
```

Let $B$ be obtained from $A$ by moving one AB one left across an adjacent zero,
with $q=p-1$, $A_q=0$, $A_p=1$, $B_q=1$, and $B_p=0$.  For any comparison
coordinate $s$, define

```math
K=K_B(p+1,s).
```

Then

```math
K\ge \frac{2^{-\Lambda}}{24}.
```

Consequently, if $\Lambda\le\Lambda_0$, the adjacent AB-alignment template has
the uniform row-scaled deficit

```math
M(A)-M(B)\ge \frac{2^{-\Lambda_0}}{96n\log 2}.
```

**Proof.**  Let $I=[p+1,s)$ be the cyclic bit arc defining $K$.  The removed
site $p$ is not in $I$.  The only changed site that can lie in $I$ is the
inserted site $q$, and there the transfer factor changes from $1/2$ to $3/2$.
Thus

```math
K_B(I)\ge K_A(I).
```

Now lower-bound $K_A(I)$.  Write the AB block counts as $(a,b)$ and let
$M=a+b$ be the number of blocks.  Remove from the ends of $I$ the incomplete
AB blocks, leaving a full block arc $J$.  At most four bit factors are removed,
and every bit factor is at least $1/2$, so

```math
K_A(I)\ge 2^{-4}K_A(J).
```

If $J$ contains $m$ full blocks and $b_J$ of them are $B$ blocks, then

```math
K_A(J)
=
\left(\frac34\right)^{m-b_J}
\left(\frac98\right)^{b_J}.
```

Set

```math
\alpha=
\left(\frac34\right)^{1-b/M}
\left(\frac98\right)^{b/M}.
```

Then

```math
\alpha^M
=
\left(\frac34\right)^a\left(\frac98\right)^b
=
\frac{3^u}{2^n}
=2^{-\Lambda}<1.
```

The upper mechanical block necklace is balanced, so every full block arc has

```math
b_J-\frac{bm}{M}\ge -1.
```

Therefore

```math
K_A(J)
=
\alpha^m
\left(\frac32\right)^{b_J-bm/M}
\ge
\frac23\,\alpha^m
\ge
\frac23\,\alpha^M
=
\frac23\,2^{-\Lambda},
```

because $0<\alpha<1$ and $m\le M$.  Combining the two estimates gives

```math
K=K_B(I)\ge K_A(I)\ge 2^{-4}\frac23\,2^{-\Lambda}
=
\frac{2^{-\Lambda}}{24}.
```

Substitute $\eta=2^{-\Lambda_0}/24$ into the adjacent AB-alignment proposition to
get the stated bit deficit.  $\square$

### Lemma: Alignment Choice

The AB object is a necklace.  Let $A^{(r)}$ be any cyclic rotation of the AB
word.  Then

```math
M(A^{(r)})=M(A),
```

and the cyclic numerator vector is only reindexed.  Therefore, if a fixed word
$B$ is Hamming-`2` from more than one AB rotation, the proof may use any exact
Hamming-`2` alignment of $B$ with the AB necklace.

In particular, if one alignment labels $B$ as a two-step nonzero-slack move but
another exact Hamming-`2` alignment labels the same word as adjacent, then $B$
is already covered by the adjacent AB-alignment proposition.  The
candidate value $M(B)$ does not depend on which AB alignment is used for the
proof.

**Proof.**  Cyclic rotation only changes the root index of the parity word.
The denominator $D(n,u)$ is unchanged, and the cyclic numerator coordinates are
permuted.  Thus the coordinate minimum and $M$ are invariant under rotation.
The Hamming-`2` proof compares $B$ against an AB rotation solely to identify
the two impulses and a comparison well.  Any exact Hamming-`2` alignment
therefore gives a valid Green-kernel representation.  $\square$

### Proposition: Mixed-Block Ladder Dominance

Let an AB rotation contain the local window

```text
10110
```

and let $U$ be the uncovered Hamming-`2` word obtained by replacing this window
with

```text
11100.
```

Let $C$ be the split comparator

```text
11010.
```

Then $C$ is an adjacent-covered Hamming-`2` word, and

```math
M(C)>M(U).
```

**Proof.**  The uncovered word has a mixed long boundary block

```math
(r,s)=(3,2),
```

namely `11100`.  The comparator is exactly the AB-minimax Lemma 1 replacement
from `ab-minimax-proof.md`:

```math
(r,s)\longrightarrow(r-1,1),(1,s-1),
```

which sends

```text
11100 \longrightarrow 11010.
```

The proof of Lemma 1 shows that this count-preserving replacement strictly
raises the global cyclic minimum: the old and new local arcs have the same
multiplier, the new additive term is larger, and every new intermediate
boundary stays at least at the old global floor.  The row denominator is
unchanged, so strict increase of the cyclic minimum is exactly

```math
M(C)>M(U).
```

Finally, relative to the same AB rotation, `11010` differs by moving the one in
the `10` block left across the adjacent zero, hence it is adjacent-covered.
$\square$

### Theorem: Hamming-2 Completion Under Edge Alignment

Fix a positive-denominator AB row $(n,u)$ in the AB theorem strip, and let
$\mathcal{S}_{2}$ be a strict high-floor/cap Hamming-`2` shell around the AB
necklace.  Suppose there is a constant $\eta>0$ such that at least one
candidate-minimum maximizer

```math
B_\ast\in\arg\max_{B\in\mathcal{S}_{2}} M(B)
```

has an exact adjacent AB alignment with transfer product $K\ge\eta$.  Then
every $B\in\mathcal{S}_{2}$ satisfies

```math
M(A)-M(B)\ge \frac{\eta}{4n\log 2}.
```

**Proof.**  By the adjacent AB-alignment proposition and the alignment-choice
lemma,

```math
M(A)-M(B_\ast)\ge \frac{\eta}{4n\log 2}.
```

Since $B_\ast$ maximizes $M$ over $\mathcal{S}_{2}$,

```math
M(B)\le M(B_\ast)
```

for every $B\in\mathcal{S}_{2}$.  Hence

```math
M(A)-M(B)\ge M(A)-M(B_\ast)
\ge \frac{\eta}{4n\log 2}.
```

$\square$

Thus the Hamming-`2` proof is complete for any shell whose edge maximizer has a
covered adjacent AB alignment.  The remaining row-uniform task is the
edge-alignment lemma: prove that every dangerous strict high-floor Hamming-`2`
edge maximizer has such an adjacent alignment, or else has a strictly larger
deficit by another endpoint template.

### Theorem: Hamming-2 Completion Under Ladder Normal Form

The previous theorem remains true under the following slightly weaker normal
form.  Suppose every candidate-minimum maximizer of $\mathcal{S}_{2}$ either:

1. is an adjacent-covered word with an exact adjacent AB alignment; or
2. is an uncovered mixed-block word of the form `10110 -> 11100`, whose split
   comparator `11010` also lies in $\mathcal{S}_{2}$ and has an exact adjacent
   AB alignment.

If the adjacent AB-alignment endpoints in $\mathcal{S}_{2}$ have transfer product
$K\ge\eta>0$, then every $B\in\mathcal{S}_{2}$ satisfies

```math
M(A)-M(B)\ge \frac{\eta}{4n\log 2}.
```

**Proof.**  If an edge maximizer has an exact adjacent AB alignment, apply the
edge-alignment completion theorem.  If an edge maximizer is uncovered
mixed-block, the mixed-block ladder dominance proposition gives a comparator
$C$, adjacent-covered by the normal-form assumption, with

```math
M(C)>M(B_\ast),
```

contradicting maximality of $B_\ast$ unless a covered edge is at least as good.
Thus some adjacent-covered word is an edge maximizer, and the previous
theorem applies.  $\square$

The zero-cleanup and one-defect $A/B$ lemmas below subsume this normal-form
condition.  The mixed-block theorem remains useful because it identifies the
dominant uncovered non-$A/B$ class seen in the probes and ties it directly to
AB-minimax Lemma 1.

### Lemma: Hamming-2 Zero Cleanup

Let $B$ be an exact Hamming-`2` perturbation of an AB rotation $A$, and suppose
$B$ is not an $A/B$ word.  Then there is an exact Hamming-`2` word $B'$ in the
same fixed row such that

```math
M(B')>M(B),
```

and $B'$ is closer to the $A/B$ class in the sense that one zero-run defect has
been shortened.  Repeating this process reaches an $A/B$ Hamming-`2` word or an
adjacent-covered Hamming-`2` word.

**Proof.**  AB words have only isolated zero-runs and one-runs of length `1` or
`2`.  A non-$A/B$ exact Hamming-`2` perturbation therefore has a unique
zero-defect created by changing one AB one into a zero.  The inserted one only
removes an isolated AB zero elsewhere.

Apply Lemma 1 of `ab-minimax-proof.md` to the zero-run defect.  In the mixed
long-block case, the local replacement

```math
(r,s)\longrightarrow(r-1,1),(1,s-1)
```

moves the defect zero one step through an adjacent one-run.  In the transported
zero-defect case, the replacement

```math
L_r A^k C_s\longrightarrow L_{r-1}A^{k+1}C_{s-1}
```

does the same after the intervening $A$ corridor.  The proof of Lemma 1 shows
that the global cyclic minimum strictly increases.

Because the starting word differs from $A$ at only the inserted one and the
removed one, this local move simply relocates the removed-one defect inside the
same AB defect corridor; it does not create a second defect elsewhere.  Hence
the result is still exact Hamming-`2` from the same AB necklace.  The zero-run
defect is shorter, so the process terminates.  $\square$

### Lemma: Constructive H2 Cleanup Route

Fix an exact Hamming-`2` alignment of $B$ against an AB rotation $A$.  Let
$q$ be the inserted site and $p$ the removed-one site.  If $B$ is not already
an $A/B$ one-transfer word and $p$ is not adjacent to $q$, define $p'$ to be
the previous AB-one site before $p$ along the cyclic arc from $q$ to $p$.
Let $B'$ restore the one at $p$ and remove the one at $p'$.

Then $B'$ is still exact Hamming-`2` from the same AB rotation, and

```math
M(B')>M(B).
```

Repeating this predecessor-one cleanup reaches either an adjacent Hamming-`2`
word or an $A/B$ one-transfer endpoint.

**Proof.**  The move only changes which AB one is used as the removed-one
defect; the inserted site $q$ is fixed.  Hence the word remains exact
Hamming-`2` from the same AB rotation.  Locally, the replacement is the
AB-minimax Lemma 1 split move on the mixed long block created by the two
defects.  In the simplest uncovered case it is exactly

```text
11100 -> 11010.
```

If there is an intervening AB corridor, the same move is the transported
version

```math
L_r A^k C_s\longrightarrow L_{r-1}A^{k+1}C_{s-1}.
```

Lemma 1 gives strict increase of the global cyclic minimum, hence strict
increase of $M$.  Each cleanup step moves the removed-one defect to an earlier
AB one on the finite arc from $q$ to $p$, so the process terminates.  If the
endpoint has adjacent defects, it is an adjacent Hamming-`2` word.  If the
cleanup never creates a non-$A/B$ zero defect, the endpoint is an $A/B$
one-transfer word.  $\square$

### Audit Definition: Certified Adjacent Endpoint

An exact Hamming-`2` word $C$ has a certified adjacent endpoint relative to the
AB necklace if there is a cyclic AB rotation $A^{(r)}$ and sites $q,p$ such
that

```math
q=p-1,\qquad A^{(r)}_q=0,\qquad A^{(r)}_p=1,\qquad
C_q=1,\qquad C_p=0,
```

and there is a comparison coordinate $s$ with

```math
\rho_s(A^{(r)})=\rho_{\min}(A).
```

Equivalently, the endpoint is not merely "adjacent" as a Hamming pattern; the
comparison well used by the Green formula is an actual AB minimum well.  In the
probe output this is recorded as

```text
endpoint=shift ..., insert q, remove p, min s, slack*n=0, logK=...
```

where `slack*n=0` means

```math
\frac{\rho_s(A^{(r)})-\rho_{\min}(A)}{\rho_{\min}(A)}\,n=0.
```

This certificate is stronger than the intrinsic condition needed by the
adjacent AB-alignment proposition.  The proposition only needs an adjacent
alignment and then evaluates at any AB-minimizing coordinate.  The certificate
instead verifies that the Hamming-`2` word's own Green diagnostic minimizer is
also an AB minimum well.  This is useful for auditing the classifier labels
`adjacent-zero-local` and `adjacent-zero-slack`, but it should not be treated as
an extra proof obligation.

### Lemma: Certified Adjacent Endpoint Suffices

If a shell maximizer routes by nondecreasing $M$ to a certified adjacent
endpoint $C$, then under $\Lambda\le\Lambda_0$ it has the row-scaled deficit

```math
M(A)-M(C)\ge \frac{2^{-\Lambda_0}}{96n\log 2}.
```

Consequently the original shell maximizer has at least the same deficit.

**Proof.**  The certificate supplies, in particular, an exact adjacent AB
alignment.  The adjacent
transfer-product bound gives

```math
K\ge \frac{2^{-\Lambda_0}}{24}.
```

Substitution in the adjacent AB-alignment proposition gives the displayed
deficit.  Since the route to $C$ does not decrease $M$, the starting maximizer
is no larger than $C$ and therefore has at least the same deficit from $A$.
$\square$

The remaining global subtlety is therefore an existence statement: prove that
every dangerous shell maximizer has a nondecreasing route to either an exact
adjacent AB alignment or the bounded-$\Lambda$ $A/B$ one-transfer endpoint.
The current probes verify the stronger certificate explicitly for the checked
rows.

### H2 Close Reduction After The Adjacent Simplification

The preceding simplification changes the last H2 gap.  We do not need to prove
that the endpoint reached by cleanup has the Hamming-`2` word's own minimizer
at an AB trough.  We only need the endpoint to be adjacent-covered relative to
some AB rotation.

Thus the proof can close through the following route-normal-form statement:

> Every non-AB exact Hamming-`2` shell maximizer is either an $A/B$
> one-transfer endpoint, has an exact adjacent AB alignment, or admits a
> predecessor-one cleanup step $B\mapsto B'$ with $M(B')>M(B)$ and $B'$ still
> in the same admissible shell.

If this statement is proved, a shell maximizer cannot be in the third case.
It is therefore an endpoint.  Adjacent endpoints are handled by the adjacent
AB-alignment proposition and adjacent transfer-product bound; $A/B$
one-transfer endpoints are handled by the bounded-$\Lambda$ $A/B$ lemma.

This is now the clean H2 proof obligation.  The endpoint-certificate probe is
still useful because it checks a stronger property in the rows studied, but the
formal proof should target adjacent coverage plus monotone cleanup.

### First-Principles Close Target: Restricted Outer Ascent

The proof should not be inferred from route frequencies.  The right algebraic
lever is already present in `ab-minimax-proof.md`: Lemma 1 proves that every
zero-run defect has a count-preserving local replacement which strictly raises
the global cyclic minimum.  The H2-specific task is to prove that, when the
defect was created by one Hamming-`2` deletion from AB, the Lemma-1 replacement
can be chosen inside the same Hamming-`2` shell.

Let $A$ be an AB rotation, and let $B$ be obtained from $A$ by deleting the AB
one at $p$ and inserting a one at the AB zero $q$:

```math
A_p=1,\quad A_q=0,\qquad
B_p=0,\quad B_q=1.
```

If $q=p-1$, then $B$ is already adjacent-covered.  Otherwise the deletion at
$p$ creates a zero-run of length at least `2`, while the insertion at $q$
creates a longer one-run.  The desired restricted-ascent lemma is:

> If $B$ is not adjacent-covered and is not already an $A/B$ one-transfer
> endpoint, then the zero-defect move from Lemma 1 of `ab-minimax-proof.md`
> produces another exact Hamming-`2` word $B'$ relative to the same AB rotation,
> with $M(B')>M(B)$.

In run notation, this is just the two Lemma-1 cases with the H2 geometry made
explicit:

1. **Mixed long block.**  The local pattern is the split

   ```math
   (r,s)\longrightarrow(r-1,1),(1,s-1),
   ```

   with $r,s\ge2$.  In the smallest AB edge case this is

   ```text
   11100 -> 11010.
   ```

   The move restores one zero-defect site and deletes the nearest predecessor
   AB one, so the word remains exact Hamming-`2` from the same AB rotation.
   Lemma 1 supplies the strict inequality $M(B')>M(B)$.

2. **Transported zero defect.**  The full Lemma-1 local pattern is

   ```math
   L_r A^k C_s
   \longrightarrow
   L_{r-1}A^{k+1}C_{s-1},
   \qquad L_r=(r,1),\quad C_s=(1,s),
   ```

   where the intervening blocks are all $A=(1,1)$.  The additive-term
   computation in Lemma 1 gives the strict increase of $M$ for this full
   transported rewrite.

For the exact-H2 theorem, the full transported rewrite is a guide rather than
the final move: when $k>0$ it is generally a multi-site block rewrite, while
the H2 cleanup route must remain exact Hamming-`2`.  The exact-H2 local
predecessor move splits into two two-site subcases.

If the restored AB one is the singleton after the zero defect, the local
replacement is

```math
(r,s)\longrightarrow(r-1,s-1),(1,1),
\qquad r\ge3,\ s\ge2.
```

Its arc gain is

```math
F_{1,1}\!\circ F_{r-1,s-1}(y)-F_{r,s}(y)
=2^{-s-2}(2^s-2)>0,
```

and the new intermediate boundary is above the old exit on positive cycles:

```math
F_{r-1,s-1}(y)-F_{r,s}(y)
=
\frac{2^{-2r-s}}{3}\left(6^r y-3\cdot4^r\right)>0
\quad (y>1,\ r\ge3).
```

If the restored AB one is the first one of a `B=110` block, the direct
predecessor transfer can fail to be monotone.  The correct exact-H2 comparator
is instead the mixed split over the following singleton block:

```math
(r,s),(1,1)\longrightarrow(r-1,s),(2,1),
\qquad r\ge3,\ s\ge2.
```

Its same-endpoint arc gain is

```math
F_{2,1}\!\circ F_{r-1,s}(y)-F_{1,1}\!\circ F_{r,s}(y)
=\frac38(1-2^{-s})>0.
```

The remaining classification step is combinatorial: prove that every
non-adjacent non-$A/B$ exact-H2 word exposes either the head split, the
singleton-tail transfer, or the `B`-first mixed split as an exact-H2 comparator
after possibly changing AB alignment.  With that classification, the
termination measure is the number of AB one-sites on the cyclic arc from $q$
to $p$, and iteration reaches either an adjacent-covered Hamming-`2` word or an
$A/B$ exact-H2 endpoint.

This is the main first-principles gap.  Once it is written carefully, the H2
completion no longer depends on a data-derived route classification:

```text
restricted Lemma-1 ascent
  => shell maximizer is adjacent-covered or A/B one-transfer
  => adjacent/A-B quantitative endpoint bound
  => row-scaled H2 deficit.
```

The delicate point is not the size of the search space.  It is the local
compatibility assertion: the global zero-defect ascent from `ab-minimax-proof.md`
must be pinned to the H2-created defect so that it stays inside the exact-H2
shell.  That is a finite combinatorial statement about AB run geometry, and it
is the next proof step.

### Symbolic Affine Cleanup Certificate

Implemented `tools/probe_scale_cap_ab_h2_affine_cleanup.py` to verify the
local affine identities used in the restricted-ascent lemma.  Report:

- `working_data/scale_cap_ab_h2_affine_cleanup_certificates_20260610.md`

With

```math
F_{r,s}(y)=\frac{3^r}{2^{r+s}}y+1-2^{-s},
```

Sympy reduces the mixed-block split residual to zero:

```math
F_{1,s-1}\!\circ F_{r-1,1}(y)-F_{r,s}(y)
=2^{-s-1}>0.
```

For the transported defect, using

```math
A^k(y)=2+\left(\frac34\right)^k(y-2),
```

the verifier reduces

```math
F_{1,s-1}\!\circ A^{k+1}\!\circ F_{r-1,1}(y)
-
F_{1,s}\!\circ A^k\!\circ F_{r,1}(y)
```

to

```math
\frac{2^{-s}}{8}
\left(16-9\left(\frac34\right)^k\right)
\ge
\frac78\,2^{-s}>0.
```

Thus the affine algebra needed by the exact-H2 cleanup is now independently
checked in the useful local cases:

- head split: `(r,s) -> (r-1,1),(1,s-1)`;
- singleton-tail transfer: `(r,s) -> (r-1,s-1),(1,1)`;
- `B`-first mixed split: `(r,s),(1,1) -> (r-1,s),(2,1)`.

The direct `B`-first predecessor transfer is intentionally not used: it can
lower $M$ in low-floor exact-H2 examples.  The remaining proof target is
therefore the combinatorial alignment/classification lemma, not more affine
simplification.

### Combinatorial Cleanup Classification

The classification can be made finite because an AB word has isolated zeros
and one-runs only of length `1` or `2`.  In any exact Hamming-`2` perturbation
of an AB rotation, the deleted one is one of exactly three local AB types:

```text
singleton:       010 -> 000
first of B:      0110 -> 0010
second of B:     0110 -> 0100
```

The inserted one changes some AB zero

```text
101 -> 111
```

In the local-corridor subcase, the inserted one lies in the one-run immediately
preceding the zero-run defect after a suitable AB alignment.  Then the
non-$A/B$ defect is a single long block, with one of the following certified
comparators:

1. **Deleted second bit of `B`.**  The zero defect begins immediately after the
   predecessor one, so the head split applies:

   ```math
   (r,s)\longrightarrow(r-1,1),(1,s-1).
   ```

2. **Deleted singleton.**  The restored site is a singleton after the zero
   defect, so the singleton-tail transfer applies:

   ```math
   (r,s)\longrightarrow(r-1,s-1),(1,1).
   ```

3. **Deleted first bit of `B`.**  The direct predecessor transfer may fail.
   Instead use the mixed split over the following singleton block:

   ```math
   (r,s),(1,1)\longrightarrow(r-1,s),(2,1).
   ```

In all three cases the comparator preserves the row and has a strictly larger
local affine arc.  The changed sites are again one AB one and one AB zero; in
the third case the proof may use the alignment-choice lemma to view the
comparator against the adjacent AB rotation.  Hence the comparator is exact
Hamming-`2` from the AB necklace and is adjacent-covered or closer to the
adjacent endpoint.

This closes the local-corridor non-$A/B$ cleanup mechanism modulo a final
bookkeeping proof: write the local indices explicitly for the three displayed
AB patterns and check that the comparator's two defects are exactly the
displayed AB one/zero pair.  No further analytic inequality is needed for this
local-corridor step.

The bookkeeping proof is as follows.  Root the current word at the `01`
boundary immediately before the long mixed block created by the H2 insertion,
and write that block as $1^r0^s$.  The last one in the block is the predecessor
AB one $p'$.  The deleted AB one $p$ is determined by its local AB type.

- If $p$ is the second bit of a `B` block, then $p$ is the first zero of the
  current zero-run.  Replacing $p'$ by that first zero gives

  ```math
  1^r0^s\longrightarrow 1^{r-1}01\,0^{s-1},
  ```

  i.e. the head split.  The new defects are adjacent across the displayed
  `01`, so the comparator is adjacent-covered.

- If $p$ is a singleton one, then $p$ is followed by an AB zero.  Replacing
  $p'$ by $p$ gives

  ```math
  1^r0^s\longrightarrow 1^{r-1}0^{s-1}10,
  ```

  i.e. the singleton-tail transfer.  Since the inserted H2 one has merged two
  neighboring AB one-runs, $r\ge3$; since deleting a singleton creates
  `000`, $s\ge3$ before possible endpoint shortening.  The affine certificate
  above gives strict ascent and the new zero defect is one AB one closer to the
  inserted site.

- If $p$ is the first bit of a `B` block, then the remaining second bit of the
  `B` block supplies the following singleton block in the current run
  decomposition.  The monotone comparator is

  ```math
  1^r0^s10\longrightarrow1^{r-1}0^s110,
  ```

  i.e. `(r,s),(1,1) -> (r-1,s),(2,1)`.  This keeps the word exact H2 from the
  AB necklace after rotating the AB alignment to the adjacent boundary, and its
  affine certificate is strictly positive.

These three cases exhaust the possible deleted-one positions in an AB word
once the inserted and deleted defects lie in one local corridor.

This does **not** exhaust every exact-H2 word.  If the changed sites do not sit
in one local cleanup corridor, the word can retain residual defects such as an
overloaded one-run or a separated long one-run/zero-run pair.  Those classes
occur in full exact-H2 audits and are not closed by the local-corridor
bookkeeping lemma.

The first residual-defect audit is deliberately phrased as a falsification test
for the naive floor-only version of the exclusion.  The corrected tool
`tools/probe_scale_cap_ab_h2_separated_defect.py` first separates
proof-adjacent alignments, then A/B endpoints, local-corridor words with a
measured improving certified comparator landing on AB or exact H2, and finally
residual-defect leftovers.  In row $(27,17)$ it finds:

| class | count | max floor | lead$\cdot n$ |
| --- | ---: | ---: | ---: |
| adjacent-covered | `243` | `0.972437` | `1.088721` |
| A/B endpoint | `27` | `0.924533` | `3.056482` |
| local corridor | `1296` | `0.948320` | `2.066971` |
| residual defect | `2268` | `0.917312` | `3.361936` |

The earlier broader residual bucket had mixed in adjacent-covered words,
especially the high-floor overloaded-one-run class with defect inventory
`o1/z0`.  Once adjacent-covered words are separated, true residuals are much
farther from the edge in the checked rows.  A small sweep over rows $(12,7)$,
$(16,10)$, $(20,12)$, $(23,14)$, $(27,17)$, and $(64,40)$ keeps positive
residual margins; the tight residual rows in that sweep are $(23,14)$ with
scaled lead about `3.024783` and $(27,17)$ with scaled lead about `3.361936`.
Row $(64,40)$ has true residual max floor `0.957452` but scaled lead
`4.014624`, so floor alone is still not a proof.  The remaining lemma should
therefore be stated as a profile-score or candidate-edge exclusion, organized
by the oriented H2 transport.

The cap-independent orientation audit
`tools/probe_scale_cap_ab_h2_orientation_audit.py` generates every exact-H2 word
by flipping one AB one and one AB zero over all AB rotations, deduplicates by
word for scoring, and then records alignment-event signatures
`(route, delta, deleted type, insertion context, defects)`, where
`delta = (removed - inserted) mod n`.  This cleanly separates:

- AB rotations that are exact H2 from another AB rotation;
- proof-adjacent classes with `delta = 1`, including the high-floor `o1/z0`
  overloaded-one-run class;
- the local-corridor split classes;
- true residual classes, whose best checked signatures begin at defect
  inventory `o2/z1`.

For the best true residual in row $(27,17)$, the same orientation audit also
prints a Green-kernel diagnostic:

| lead$\cdot n$ | rel def$\cdot n$ | AB slack$\cdot n$ | neg | pos | net | valid |
| ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `3.361936` | `2.232586` | `0.000000` | `-17.299544` | `17.216856` | `-0.082688` | yes |

The minimizer is the AB minimizer itself in this example, so there is no AB
well slack to spend.  The residual deficit is instead a direct Green imbalance:
the removal impulse dominates the insertion impulse at the trough.  This
suggests the next proof lemma should be an oriented residual Green-margin
inequality, not another local cleanup lemma.

For the best true residual signatures, the Green imbalance factorizes through
the short bridge from the inserted site to the removed site.  In the checked
rows, that bridge has length `3`, one one-bit, and transfer factor `3/8`.
The residual inequality is therefore equivalent, in these cases, to a local AB
numerator ratio beating this bridge transfer:

```math
\frac{2\rho_{\text{removed}}(A)+D}
     {2\rho_{\text{inserted}}(A)+D}
>
\frac38.
```

The orientation audit reports the ratio divided by `3/8`; for the best true
residuals it is above `1` in all checked rows, with the tight row $(27,17)$ at
about `1.004803`.  This turns the residual proof target into a precise AB
trough-ratio inequality for the `delta=3`, first-of-`B`, `B->A`, `o2/z1`
signature.

Implemented `tools/probe_scale_cap_ab_h2_residual_green_factor.py` to certify
this local factor symbolically.  If
$x=\rho_{\text{inserted}}(A)$, then the AB bridge bits `0,1,0` give

```math
\rho_{\text{removed}}(A)=\frac38x+\frac14D,
```

while the H2 short bridge bits `1,0,0` have transfer `3/8`.  Therefore

```math
\frac{2\rho_{\text{removed}}(A)+D}
     {2\rho_{\text{inserted}}(A)+D}
-
\frac38
=
\frac{9D}{8(D+2x)}
>0.
```

This closes the Green sign for the observed best residual signature once the
minimizing trough and bridge factorization hypotheses are pinned
combinatorially.

The same tool also certifies a recursive AB-block bridge rule.  Let $g$ be the
coefficient of $D$ in the local residual impulse gap for the current bridge
word after the inserted zero.  Appending one full AB block gives

```math
g\mapsto \frac34g+\frac38
\qquad\text{for } A=10,
```

and

```math
g\mapsto \frac98g+\frac{9}{16}
\qquad\text{for } B=110.
```

Both increments are positive, so strict positivity of the bridge impulse gap is
preserved by arbitrary full AB-block extensions.  In particular, any residual
bridge whose block word begins with the observed `A` bridge has local impulse
gap at least `9D/16`; longer bridges only improve this local gap before the
tail-transfer factor is applied.

The same recursion is even cleaner at bit resolution.  Appending one bit gives

```math
g\mapsto \frac12g+\frac14
\qquad\text{for bit }0,
```

and

```math
g\mapsto \frac32g+\frac14
\qquad\text{for bit }1.
```

Again the increment is positive.  Thus any forward residual bridge has positive
local impulse gap; the AB-block structure is only needed for the separate
tail-transfer lower bound and for the combinatorial pinning of which trough is
being compared.

More explicitly, if $s$ is the comparison trough and
$K_{\text{tail}}=K_B(p+1,s)$ is the tail transfer from the removed site to
that trough, the exact Green formula gives

```math
\delta_s
=
-\frac{K_{\text{tail}}}{1-\mu}
\left[
\left(\rho_{\text{removed}}(A)+\frac D2\right)
-\frac38\left(\rho_{\text{inserted}}(A)+\frac D2\right)
\right]
=
-K_{\text{tail}}\frac{9}{16}2^n.
```

Thus any residual word in this pinned signature satisfies

```math
\frac{\rho_{\min}(A)-\rho_{\min}(B)}{\rho_{\min}(A)}
\ge
\frac{9K_{\text{tail}}2^n}{16\rho_{\min}(A)}.
```

Using the existing crude bound $\rho_{\min}(A)\le n2^n$ and the adjacent
transfer-product lower bound $K_{\text{tail}}\ge 2^{-\Lambda}/24$ would give

```math
M(A)-M(B)
\ge
\frac{3\,2^{-\Lambda_0}}{128n\log 2}
```

for bounded $\Lambda\le\Lambda_0$, once the residual bridge and tail-transfer
hypotheses are proved.  The remaining work is therefore combinatorial rather
than analytic: prove that every candidate-edge true residual either has this
`delta=3`, first-of-`B`, `B->A`, `o2/z1` Green bridge, or lies in a signature
with a larger already-certified deficit.

The corrected proof target is therefore the edge/shell statement:

> a candidate-edge maximizer in the strict high-floor shell has its two defects
> in one local corridor, hence one of the three certified comparators applies;
> residual-defect exact-H2 words are excluded from the edge shell by a
> profile-score bound.

This returns the H2 theorem to the shell/edge formulation rather than the
overstrong full exact-H2 cleanup theorem.

### A/B Endpoint Classification

Once cleanup reaches the $A/B$ block class, endpoint classification is also
finite and is best stated in block/gap coordinates, not by enumeration.

Let $T$ be the upper mechanical $A/B$ necklace with block counts $(a,b)$ and
gap vector

```math
g=(g_0,\ldots,g_{b-1}),
```

where $g_i$ counts the number of $A$ blocks after the $i$th $B$ block.  Let
$C$ be another $A/B$ word with the same block counts and suppose the bit words
for $C$ and some rotation of $T$ have exact Hamming distance `2`.

Because both words have isolated zeros and one-runs only of length `1` or `2`,
the two bit flips can only move one zero across one neighboring block boundary.
Equivalently, in the block word they exchange one adjacent pair

```text
AB <-> BA.
```

A non-adjacent block displacement would move one zero across at least two
boundaries and would create at least four bit mismatches.  Thus exact H2 inside
the $A/B$ class is exactly one adjacent $A/B$ transposition.

There are two orientations:

1. If the transposition is proof-adjacent in the bit word, then $C$ already has
   an exact adjacent AB alignment and is handled by the adjacent Green
   template.
2. In the opposite orientation, the block transposition moves one $A$ from
   the source gap $g_i$ to the predecessor gap $g_{i-1}$:

   ```math
   g_i\mapsto g_i-1,\qquad
   g_{i-1}\mapsto g_{i-1}+1.
   ```

   This is exactly the $A/B$ predecessor-gap one-transfer endpoint handled by
   the bounded-$\Lambda$ $A/B$ lemma.

Implemented `tools/probe_scale_cap_ab_h2_endpoint_classification.py` as an
audit of this block/gap statement.  Report:

- `working_data/scale_cap_ab_h2_endpoint_classification_rows_12_80_20260610.md`

Rows $(12,7)$ through $(80,50)$ have zero unresolved exact-H2 $A/B$ endpoints:
each is adjacent-covered or one predecessor-gap transfer.

### Strong Sufficient Theorem: Exact H2 Deficit From Full Cleanup Normal Form

Assume the constructive H2 cleanup route is valid for every exact Hamming-`2`
word relative to the AB necklace:

1. if the word is not an $A/B$ one-transfer endpoint and has no exact adjacent
   AB alignment, there is another exact Hamming-`2` word $B'$ with
   $M(B')>M(B)$;
2. iterating this operation reaches either an exact adjacent AB alignment or an
   $A/B$ one-transfer endpoint.

Then, on any row family with

```math
\Lambda=n-u\log_2 3\le\Lambda_0,
```

every non-AB exact Hamming-`2` word $B$ satisfies

```math
M(A)-M(B)\ge
\frac{2^{-\Lambda_0}}{96n\log 2}.
```

**Proof.**  Starting from $B$, iterate cleanup until reaching an endpoint $C$.
Each nontrivial cleanup step strictly increases $M$, so

```math
M(B)\le M(C).
```

If $C$ has an exact adjacent AB alignment, the adjacent AB-alignment
proposition and adjacent transfer-product bound give

```math
M(A)-M(C)\ge
\frac{2^{-\Lambda_0}}{96n\log 2}.
```

If $C$ is an $A/B$ one-transfer endpoint, the bounded-$\Lambda$ $A/B$ lemma
gives the stronger bound

```math
M(A)-M(C)\ge
\frac{2^{-\Lambda_0}}{8n\log 2}.
```

In either case,

```math
M(A)-M(B)\ge M(A)-M(C)
\ge
\frac{2^{-\Lambda_0}}{96n\log 2}.
```

$\square$

This theorem would remove the shell-stability concern from H2, but it is
stronger than the current evidence supports.  A full exact-H2 route audit below
finds lower-floor `nonzero-slack-other` words that are not routed by the
current cleanup mechanisms.  The active target is therefore weaker and more
natural: prove that a candidate-minimum maximizer cannot lie in those
unrouted classes.

### Spike: Full Exact-H2 Route Audit (2026-06-10)

Ran the routing audit with `floor>=0` and a large weighted-cost cap so it covers
the full exact Hamming-`2` neighborhood around AB, not only the high-floor
slice:

- `working_data/scale_cap_ab_h2_routing_full_h2_rows_12_40_w10_20260610.md`

The result is mixed in the useful way:

1. In every checked row, the best exact H2 word is still adjacent-covered.
2. The best non-adjacent routed word is `split-to-adjacent`, and is already
   well below the adjacent edge.
3. There are unresolved `nonzero-slack-other` words in the full H2
   neighborhood, but their deficits are much larger than the edge deficit.

Representative row-scaled deficits:

| row | best adjacent | best split route | best unresolved |
|---|---:|---:|---:|
| $(12,7)$ | `1.13749` | `2.63759` | `3.54748` |
| $(16,10)$ | `1.21960` | `2.34230` | `4.52424` |
| $(20,12)$ | `1.63532` | `3.14643` | `11.6559` |
| $(23,14)$ | `0.977941` | `1.85794` | `5.28985` |
| $(27,17)$ | `1.08872` | `2.06697` | `4.55468` |
| $(40,25)$ | `1.29592` | `2.45423` | `14.1163` |

This rules out the overstrong claim that every exact H2 word should clean up by
the current route.  It supports the edge-normal-form claim instead:

> every exact H2 candidate-minimum maximizer is adjacent-covered, or is
> dominated by a nondecreasing cleanup/split comparator that is adjacent-covered
> or $A/B$ one-transfer.

For the proof, routed non-adjacent classes are handled by dominance.  The
unresolved `nonzero-slack-other` class needs either a direct lower bound or a
structural exclusion from candidate-edge status.

### Attempted Lemma: One-Defect A/B Gap Bound

Work in the $A/B$ block family with counts

```math
a=2v-u,\qquad b=u-v,\qquad b\ge1.
```

Assume the density range is restricted so

```math
C_{\!A/B}=\sup \left\lceil\frac{a}{b}\right\rceil<\infty.
```

The attempted claim was: if $G$ is an $A/B$ Hamming-`2` word that is not an AB
rotation, then

```math
M(A)-M(G)\ge
\frac{1}{n\log 2}\,
\frac{3}{16}
\left(\frac34\right)^{C_{\!A/B}}.
```

Equivalently, every non-AB $A/B$ Hamming-`2` word would have a row-scaled
deficit with an explicit constant depending only on the density strip.

**Attempted proof.**  Root $G$ at a trough supplied by Lemma 4 of
`ab-minimax-proof.md`.  The attempted proof assumed that since $G$ is a
one-defect $A/B$ perturbation of the upper mechanical word but is not itself
mechanical, some predecessor gap is larger than the mechanical ceiling gap.
Thus for $\ell=1$ at this trough,

```math
A_{i,1}(G)\ge
\left\lceil\frac{a}{b}\right\rceil+1.
```

The AB trough has the corresponding ceiling value
$\lceil a/b\rceil$.  In the boundary formula

```math
\zeta_i(g)
=
\beta\left[
1+
\sum_{\ell=1}^{b-1}
\left(\frac98\right)^\ell
\left(\frac34\right)^{A_{i,\ell}}
\right],
\qquad
\beta=\frac{2/3}{1-R},
```

the $\ell=1$ term alone gives the loss

```math
\Delta x
\ge
\beta\left(\frac98\right)
\left[
\left(\frac34\right)^{\lceil a/b\rceil}
-
\left(\frac34\right)^{\lceil a/b\rceil+1}
\right]
=
\beta\,\frac{9}{32}
\left(\frac34\right)^{\lceil a/b\rceil}.
```

Multiplying by $D$ and using $D/(1-R)=2^n$ gives the numerator gap

```math
\rho_{\min}(A)-\rho_{\min}(G)
\ge
\frac{3}{16}
\left(\frac34\right)^{C_{\!A/B}}
2^n.
```

With the AB trough bound $\rho_{\min}(A)\le n2^n$, the relative numerator
deficit is at least

```math
\frac{1}{n}\,
\frac{3}{16}
\left(\frac34\right)^{C_{\!A/B}}.
```

Converting relative numerator deficit to bit deficit would give the stated
bound.

This lemma is deliberately scoped to one-defect $A/B$ words.  It does not
claim the full local-ladder theorem.

**Review status.**  The $\ell=1$ overload assertion is false as stated.  A
nonmechanical one-swap $A/B$ gap vector can keep every individual gap inside
the mechanical floor/ceiling range, with the first strict ceiling violation at
a longer interval.  One explicit family has $a=b+1$ and a one-transfer
competitor of the form

```text
(1, ..., 1, 2, 0, 2),
```

where the first strict excess can occur at $\ell=b-1$.  The safe replacement is
a bounded-arc version: if a ceiling root has some strict excess at
$\ell\le L_0$, then the boundary formula gives a row-scaled deficit with
constant depending on $L_0$ and the density/denominator strip.

The stronger replacement below is better for cycle-relevant rows: bounded
denominator defect $\Lambda=n-u\log_2 3$ controls every possible overload
length at once.

### Lemma: A/B One-Transfer Gap Under Bounded Lambda

Let $(n,u)$ be a positive-denominator AB row with

```math
\Lambda=n-u\log_2 3>0.
```

Let $A$ be the upper mechanical $A/B$ word with gap counts $(a,b)$, $b\ge1$,
and let $G$ be a non-AB $A/B$ word obtained from $A$ by one predecessor gap
transfer.  Then

```math
M(A)-M(G)\ge \frac{2^{-\Lambda}}{8n\log 2}.
```

In particular, on any row family with $\Lambda\le\Lambda_0$,

```math
M(A)-M(G)\ge \frac{2^{-\Lambda_0}}{8n\log 2}.
```

**Proof.**  Work in gap coordinates, where $g^\uparrow$ is the upper
mechanical gap vector.  By the ceiling-rotation lemma in
`ab-minimax-proof.md`, the nonmechanical gap vector $g$ has a root $i$ such
that every proper predecessor arc sum dominates the ceiling profile:

```math
A_{i,\ell}(g)\ge \left\lceil \frac{\ell a}{b}\right\rceil,
\qquad 1\le\ell\le b-1.
```

Since $g$ is not a rotation of $g^\uparrow$, not all these inequalities can be
equalities at a ceiling root.  Hence for some proper interval length $\ell$,

```math
A_{i,\ell}(g)\ge \left\lceil \frac{\ell a}{b}\right\rceil+1.
```

In the boundary formula, this single strict excess decreases the corresponding
term by at least

```math
\beta
\left(\frac98\right)^\ell
\left[
\left(\frac34\right)^{\lceil \ell a/b\rceil}
-
\left(\frac34\right)^{\lceil \ell a/b\rceil+1}
\right]
=
\frac{\beta}{4}
\left(\frac98\right)^\ell
\left(\frac34\right)^{\lceil \ell a/b\rceil},
```

where

```math
\beta=\frac{2/3}{1-P},
\qquad
P=\left(\frac34\right)^a\left(\frac98\right)^b
=\frac{3^u}{2^n}=2^{-\Lambda}.
```

Set

```math
\lambda=\frac98\left(\frac34\right)^{a/b}.
```

Then $\lambda^b=P=2^{-\Lambda}<1$, so $\lambda<1$.  Since
$\lceil \ell a/b\rceil\le \ell a/b+1$,

```math
\left(\frac98\right)^\ell
\left(\frac34\right)^{\lceil \ell a/b\rceil}
\ge
\frac34\lambda^\ell
\ge
\frac34\lambda^b
=
\frac34\,2^{-\Lambda}.
```

Therefore the candidate boundary loss is at least

```math
\frac{3\beta}{16}2^{-\Lambda}.
```

Since $x_{\min}(G)\le x_i(G)$ at the selected ceiling root, this is also a
valid lower bound for $x_{\min}(A)-x_{\min}(G)$.

Multiplying by $D=2^n-3^u$ and using $D/(1-P)=2^n$ gives a numerator loss

```math
\rho_{\min}(A)-\rho_{\min}(G)
\ge
\frac18\,2^{n-\Lambda}.
```

The AB trough-size bound gives $\rho_{\min}(A)\le n2^n$, hence

```math
\frac{\rho_{\min}(A)-\rho_{\min}(G)}{\rho_{\min}(A)}
\ge
\frac{2^{-\Lambda}}{8n}.
```

Finally, converting relative numerator deficit to bits gives the stated bound.
$\square$

This lemma explains why the long-corridor examples are useful negative data
but not a contradiction to the near-critical program.  If $\Lambda$ grows
linearly, the bound decays like $2^{-\Lambda}/n$ and the row-scaled margin can
collapse.  If $\Lambda$ is bounded, even a first strict overload at
$\ell\asymp b$ still gives a uniform $c/n$ gap.

### Conditional Shell Theorem: Hamming-2 Deficit

The exact-H2 theorem above is the cleaner target.  The older shell formulation
is still useful when a later argument wants to restrict attention to a
particular admissible high-floor/cap family.  Fix a closed density strip inside
the positive-denominator AB theorem strip with $b=u-v\ge1$, and assume the
denominator defect is bounded:

```math
\Lambda=n-u\log_2 3\le\Lambda_0.
```

Assume every Hamming-`2` shell maximizer can be routed, by alignment choice and
zero-cleanup moves that do not decrease $M$, to either:

1. an exact adjacent AB alignment; or
2. a non-AB one-transfer endpoint in the $A/B$ gap model.

Then every non-AB exact Hamming-`2` word $B$ in that shell satisfies

```math
M(A)-M(B)\ge \frac{c_2}{n},
```

where one may take

```math
c_2
=
\frac{2^{-\Lambda_0}}{96\log 2}.
```

**Proof.**  Let $B_\ast$ be a shell maximizer.  By assumption, it routes without
decreasing $M$ to either an exact adjacent AB alignment or a non-AB $A/B$
one-transfer endpoint.  In the adjacent case, combine the adjacent
AB-alignment proposition with the adjacent transfer product bound:

```math
M(A)-M(B_\ast)\ge \frac{2^{-\Lambda_0}}{96n\log 2}.
```

In the $A/B$ endpoint case, the bounded-$\Lambda$ one-transfer lemma gives the
stronger bound

```math
M(A)-M(B_\ast)\ge \frac{2^{-\Lambda_0}}{8n\log 2}.
```

Since $B_\ast$ maximizes $M$ over the shell, every shell word has at least the
same deficit from $A$.  $\square$

The remaining proof tasks are therefore:

1. prove an oriented-transport profile-score exclusion for true residual
   exact-H2 words, reducing candidate-edge maximizers to adjacent-covered,
   A/B endpoint, or local-corridor cases;
2. tighten the cyclic wraparound bookkeeping in the local-corridor cleanup
   classification, making the allowed AB alignment change explicit in the
   `B`-first mixed-split case;
3. package the adjacent and $A/B$ endpoint constants into the H2 shell theorem;
4. keep the overstrong full exact-H2 theorem only as a conditional result.

The local adjacent-zero class has $K=1/2$.  The corrected row $(27,17)$
long-arc adjacent edge has $K\approx0.45$, while row $(23,14)$ has the smaller
long-arc value $K=3^9/2^{16}\approx0.30034$.  Larger sampled rows return to
the local $K=1/2$ class.  The adjacent transfer product lemma above proves the
needed uniform bound under $\Lambda\le\Lambda_0$, though the constant
$2^{-\Lambda_0}/24$ is intentionally crude relative to observed values.

### Spike: Green-Kernel Diagnostic (2026-06-09)

Implemented `tools/probe_scale_cap_ab_h2_green.py` to inspect the fragile part
of this proof sequence.  The first report is:

- `working_data/scale_cap_ab_h2_green_rows_16_80_w035_20260609.md`

The recurrence itself is not the hard step: every checked best Hamming-`2`
witness validates the exact two-impulse recurrence, and the Green net matches
the direct numerator-vector delta.

The interesting split is in the Green cancellation:

```text
common large-row class:
  remove p, insert p-1, minimizer p+2
  remove arc length 1, zero ones
  insert arc length 2, zero ones
  AB well slack = 0
```

Rows $(32,20)$, $(40,25)$, $(64,40)$, and $(80,50)$ are in this class.  In this
case the Green expression collapses algebraically.  Let $q=p-1$ be the inserted
site, so $A_q=0$, $A_p=1$, $B_q=1$, and $B_p=0$.  If the minimizing site is
$s=p+2$ and both transfer arcs pass only through zero bits, then

```math
\delta_s
=
\frac{1}{1-\mu}
\left[
-\frac{\rho_p(A)+D/2}{2}
+\frac{\rho_q(A)+D/2}{4}
\right].
```

Because $A_q=0$, the AB recurrence gives $\rho_p(A)=\rho_q(A)/2$.  Therefore

```math
\delta_s
=
-\frac{D}{8(1-\mu)}
=
-\frac{2^n}{8}.
```

After normalization by $\rho_{\min}(A)$, the relative numerator deficit is

```math
\frac{\rho_{\min}(A)-\rho_{\min}(B)}{\rho_{\min}(A)}
=
\frac{2^n}{8\rho_{\min}(A)}
```

provided $s$ is also an AB-minimizing coordinate.  Thus the $1/n$ scale in
this class reduces to an AB-minimum size estimate:

```math
\rho_{\min}(A)\le C n 2^n.
```

This is much cleaner than a generic two-arc cancellation inequality.

The more tenuous cases are the rows where the first selected Hamming-`2`
alignment is not in this adjacent zero-zero class.  In the original
single-alignment Green report, row $(27,17)$ had nonzero AB well slack:

```text
lead*n = 1.08872
relative-deficit*n = 0.744195
AB-well-slack*n = 1.11629
negative Green term = -17.973
positive Green term = 17.9041
```

That alignment is not explained by the simple $D/8$ cancellation alone.
However, the corrected template classifier and the endpoint-certified routing
audit below show that the same edge word also has an exact adjacent AB
alignment, and in fact satisfies the stronger endpoint certificate in checked
rows.  Thus row $(27,17)$ is no longer evidence for a separate
nonzero-slack Hamming-`2` edge template.

Proof difficulty after this spike, the adjacent-template lemma, and the
alignment-choice correction:

1. **Low:** derive and validate the two-impulse recurrence.
2. **Done for adjacent zero-slack templates under bounded $\Lambda$:** the
   Green expression gives $\delta_s=-K2^{n-2}$, the adjacent product lemma
   gives $K\ge2^{-\Lambda}/24$, and the AB trough bound gives a
   $2^{-\Lambda_0}/(96n\log 2)$ bit gap on $\Lambda\le\Lambda_0$ rows.
3. **Done crudely:** $\rho_{\min}(A)\le n2^n$ in the AB theorem strip.
4. **Reduced:** prove when the best Hamming-`2` edge has an exact adjacent AB
   alignment.  The apparent two-step ties in rows $(23,14)$ and $(27,17)$ are
   alignment artifacts, not independent templates.
5. **High:** extend from Hamming-`2` to interacting Hamming-`4` and larger
   local balls.

The next best probe is therefore not a wider brute-force search.  It is a
template classifier plus endpoint certificate for best Hamming-`2` witnesses:
adjacent zero-local, adjacent zero-slack, zero-slack-other,
nonzero-slack-other, and the actual AB-minimum comparison well.  The active
1024-row jobs should be read first through that classification.

### Spike: Corrected Template Classifier (2026-06-09)

Implemented `tools/probe_scale_cap_ab_h2_template_classifier.py` and ran the
rows where the apparent Hamming-`2` edge looked problematic:

- `working_data/scale_cap_ab_h2_template_rows_16_80_w035_completion_20260609.md`

The first version of the classifier chose a single best AB alignment from
`ab_distance`.  That made rows $(23,14)$ and $(27,17)$ appear to have a genuine
`two-step-nonzero-slack` edge.  A direct alignment audit showed that these
words have two exact Hamming-`2` alignments with the AB necklace: one two-step
alignment and one adjacent alignment.  By the alignment-choice lemma, the proof
should use the adjacent alignment.

After repairing the classifier to choose the best proof template among all
exact Hamming-`2` AB alignments, the edge rows are adjacent zero-slack:

```text
row (23,14), floor>=0.95:
  adjacent-zero-slack: best lead = 0.0425192 bits, lead*n = 0.977941

row (27,17), floor>=0.95:
  adjacent-zero-slack: best lead = 0.040323 bits, lead*n = 1.08872
```

The corrected row $(27,17)$ report has no two-step edge class:

```text
floor>=0.95:
  adjacent-zero-slack: count 216, best lead*n = 1.08872
  adjacent-zero-local: count 27, best lead*n = 1.2102
```

This is a meaningful correction.  The old two-step label was a coordinate
choice, not a new proof obstruction.  The routing audit below strengthens this
from a label statement to an endpoint certificate.  The current evidence
through row $(80,50)$ is:

1. the Hamming-`2` edge maximizer has an exact adjacent AB alignment after
   proof-friendly alignment, and checked rows satisfy the stronger endpoint
   certificate;
2. zero-slack-other and nonzero-slack-other templates have strictly larger
   observed deficits;
3. the remaining proof task is to prove this edge-alignment/dominance
   statement uniformly, not to handle a separate two-step Green cancellation.

Only if a future large row has a strictly better nonzero-slack class should the
Green-kernel proof surface broaden to the full two-arc slack inequality.

### Spike: Adjacent Transfer Product Audit (2026-06-09)

Implemented `tools/probe_scale_cap_ab_h2_adjacent_k_audit.py` to compare the
observed adjacent-template transfer product against the proved bound

```math
K\ge \frac{2^{-\Lambda}}{24}.
```

Report:

- `working_data/scale_cap_ab_h2_adjacent_k_rows_16_80_w035_20260609.md`

The observed transfer products are much larger than the deliberately crude
constant.  The smallest observed ratio `K / (2^-Lambda/24)` in rows
$(16,10)$ through $(80,50)$ is about `11.24`, occurring at row $(27,17)$:

```text
row (23,14): K = 0.300339, bound = 0.0237573
row (27,17): K = 0.450508, bound = 0.0400904
local rows:  K = 0.5
```

This audit is not needed for the proof, but it validates that the product
lemma is proving the intended quantity and that the constant is conservative.

### Spike: Ladder Dominance Audit (2026-06-09)

Implemented `tools/probe_scale_cap_ab_h2_ladder_dominance.py` to audit the
remaining uncovered edge class:

- `working_data/scale_cap_ab_h2_ladder_dominance_rows_16_80_w035_20260609.md`

For each checked row, the best uncovered Hamming-`2` word has the same local
normal form:

```text
AB window:          10110
uncovered edge:     11100
split comparator:   11010
```

The split comparator is adjacent-covered and has strictly larger candidate
minimum than the uncovered word:

| row | best covered - best uncovered | split gain |
|---|---:|---:|
| $(16,10)$ | `0.0701691` | `0.0603515` |
| $(20,12)$ | `0.0755557` | `0.0650013` |
| $(23,14)$ | `0.0382608` | `0.0328567` |
| $(27,17)$ | `0.0362315` | `0.0311109` |
| $(32,20)$ | `0.0355595` | `0.0305329` |
| $(40,25)$ | `0.0289577` | `0.0248563` |
| $(64,40)$ | `0.0192759` | `0.0165379` |
| $(80,50)$ | `0.016123` | `0.0138307` |

This is not just empirical numerology: the strict split gain is exactly
AB-minimax Lemma 1 in the local window `11100 -> 11010`.  The formal
zero-cleanup lemma above generalizes the same mechanism beyond the top
observed mixed-block witness.

### Spike: H2 Routing Audit (2026-06-09)

Implemented `tools/probe_scale_cap_ab_h2_routing_audit.py` to classify every
selected AB-local Hamming-`2` shell word into the proof routes.  The current
version also attaches the stronger endpoint certificate whenever a route ends
at the adjacent proposition:

- `adjacent`: already has an exact adjacent AB alignment;
- `split-to-adjacent`: one Lemma-1 split `11100 -> 11010`;
- `cleanup-to-adjacent`: a finite predecessor-one cleanup chain ending in an
  an exact adjacent AB alignment;
- `ab-one-transfer`: an $A/B$ one-transfer endpoint handled by the
  bounded-$\Lambda$ $A/B$ lemma;
- `unresolved`: no route found by these mechanisms.

Report:

- `working_data/scale_cap_ab_h2_routing_rows_16_80_w035_20260609.md`

Rows $(16,10)$ through $(80,50)$ have no unresolved Hamming-`2` words in the
checked high-floor cohorts.  In every checked cohort with Hamming-`2` words,
the candidate-minimum maximizer is already adjacent.  The best non-adjacent
word, when present, is always the one-step split route.  The report lines now
include the proof endpoint in the form

```text
endpoint=shift r, insert q, remove p, min s, slack*n=0, logK=...
```

so the audit is checking the actual AB-minimum comparison well, not only the
template classifier label.

Representative row summary:

| row | cohort | adjacent best lead*n | best non-adjacent route | best non-adjacent lead*n | unresolved |
|---|---|---:|---|---:|---:|
| $(23,14)$ | `floor>=0.9` | `0.977941` | `split-to-adjacent` | `1.85794` | `0` |
| $(27,17)$ | `floor>=0.9` | `1.08872` | `split-to-adjacent` | `2.06697` | `0` |
| $(40,25)$ | `floor>=0.95` | `1.29592` | `split-to-adjacent` | `2.45423` | `0` |
| $(80,50)$ | `floor>=0.95` | `1.45666` | `split-to-adjacent` | `2.7465` | `0` |

This is strong evidence that the Hamming-`2` theorem can be closed through the
bounded-$\Lambda$ adjacent and $A/B$ endpoint lemmas.  The formal item left is
the edge-alignment/dominance theorem that guarantees these adjacent endpoints
for all dangerous shell maximizers.  The endpoint certificate is stronger than
needed and should be treated as audit evidence, not the theorem hypothesis.

### Spike: A/B Overload Audit (2026-06-09)

Implemented `tools/probe_scale_cap_ab_h2_ab_overload_audit.py` to test the
review objection to the attempted $A/B$ lemma:

- `working_data/scale_cap_ab_h2_ab_overload_rows_16_80_corridors_w035_20260609.md`
- `working_data/scale_cap_ab_h2_ab_overload_rows_1024_w035_20260609.md`

The audit scores only one-transfer $A/B$ Hamming-`2` neighbors of the upper
mechanical word, so it can include large rows without full fixed-row
enumeration.  It records the first strict ceiling-overload length at a ceiling
root and compares the observed `lead*n` against the bounded-$\Lambda$ lemma's
guaranteed row-scaled bit margin

```math
\frac{2^{-\Lambda}}{8\log 2}.
```

The short-overload hypothesis is false in the form originally imagined.  In
row $(1024,646)$,

```text
Lambda = 0.114225
best A/B transfer first ell = 134
best A/B transfer lead*n = 1.58403
bounded-Lambda lower bound*n = 0.166609
```

Thus bounded $\Lambda$, not bounded first-overload length, is the right
condition.  Long first overloads are harmless near the critical denominator
line because the boundary-formula weight is still bounded below by
$2^{-\Lambda}$.

The long-corridor negative family remains important because it shows what
happens when $\Lambda$ is not bounded.  For $A/B$ counts $(b+1,b)$, i.e. rows
$(5b+2,3b+1)$, the best one-transfer competitor has gap tail
`(1, ..., 1, 2, 0, 2)` and first strict overload $\ell=b-1$:

| row | $\Lambda$ | first $\ell$ | lead*n | bound*n |
|---|---:|---:|---:|---:|
| $(152,91)$ | `7.76841` | `29` | `0.0540086` | `0.000827103` |
| $(302,181)$ | `15.1218` | `59` | `0.000652407` | `0.00000505793` |
| $(402,241)$ | `20.024` | `79` | `0.0000290401` | `0.000000169141` |

This gives a clean negative characterization: high floor and tiny weighted
loss alone do not imply a uniform Hamming-`2` row-scaled gap.  A meaningful
theorem needs either bounded $\Lambda$ or an equivalent lower bound on the
boundary-formula term.

## Step 5: Convert Numerator Deficit To Bit Deficit

Once the numerator inequality is available, the bit-scale statement is
automatic.  If

```math
\rho_{\min}(B)\le \rho_{\min}(A)\left(1-\frac{\kappa}{n}\right),
```

then

```math
M(A)-M(B)
\ge
-\log_2\left(1-\frac{\kappa}{n}\right)
\ge
\frac{\kappa}{n\log 2}
```

for $n>\kappa$.  This gives the desired row-scaled candidate-minimum deficit.

## Step 6: Extension Beyond Hamming-2

The Hamming-`2` proof would not by itself control all AB-local words.  The next
extension should be attempted in this order:

1. **Noncanonical Hamming-`2`:** show larger product imbalance gives a stronger
   gap than the canonical merge/split class.
2. **Separated Hamming-`4`:** decompose into two Hamming-`2` moves whose
   negative wells do not cancel.
3. **Interacting Hamming-`4`:** enumerate the finite local interaction types
   and prove or table-certify the exceptional cases.
4. **Higher local balls:** use weighted distance and floor loss to prune moves
   whose defects cannot remain in the strict high-floor regime.

This keeps the proof aligned with the empirical split in
`integer-tree-cylinder-program.md`: candidate-minimum threats are Hamming-`2`,
while high-floor slack improvements are local but not candidate-edge threats.

## Complex Methods

There is a possible complex/Fourier formulation: write the cyclic recurrence as
a linear equation on a weighted shift and invert it with characters or a
transfer matrix.  That may be useful for exact closed forms, but it is not the
first tool to use.

The Green kernel above is real, positive, and order-preserving.  Since the goal
is a minimum-coordinate inequality, positivity is more valuable than spectral
diagonalization.  Complex methods should be reserved for one of two situations:

1. the two-arc Green expression refuses to simplify in real variables;
2. residue questions $D\mid\rho_j$ are reintroduced after the symbolic
   candidate edge has been localized.

## Falsification Points

This proof sequence can fail in specific ways:

- the best Hamming-`2` move may not always be the canonical merge/split class;
- a Hamming-`2` edge maximizer may lack any exact adjacent AB alignment;
- the two-arc cancellation may be smaller than $c/n$ along some row subsequence;
- AB well slack may absorb the entire Green-kernel imbalance;
- Hamming-`4` interacting moves may tie or beat the best Hamming-`2` competitor;
- the high-floor condition may not exclude the problematic higher-Hamming
  cancellations.

The active 1024-row jobs should be read against these failure modes.  If
`lead*n` stays bounded away from zero and the same move signature persists, the
real Green-kernel proof remains the most plausible first proof.
