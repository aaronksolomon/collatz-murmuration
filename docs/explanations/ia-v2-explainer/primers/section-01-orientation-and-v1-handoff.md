## §1. Orientation

> **Status: Proved framework.** The class-level unification stated here is
> RE-R6. The cycle equation and legal-bridge reconstruction recalled below are
> exact. This document does not claim a proof of the Collatz conjecture.

### The point of departure

This document begins with the arithmetic object developed in V1 and then
changes coordinates several times. The changes of coordinate are the subject
of Part I; the polynomial consequences occupy Part II; Part III extends the
same construction beyond coprime rows. A short reconstruction of the V1
starting point is therefore more useful than a list of imported symbols.

Labels such as ML-R4, RE-R1, and RT-R4 are stable identifiers for results in
the source files linked at the end of the document. They provide
cross-references and provenance; knowing the labels is not a prerequisite
for following the explanation.

The shortcut Collatz branches are

```math
T_0(x)=\frac{x}{2},
\qquad
T_1(x)=\frac{3x+1}{2}.
```

A binary word

```math
w=(w_0,\ldots,w_{n-1})\in\{0,1\}^n
```

specifies which branch to apply at each of $n$ successive steps. Let $u$ be
the number of one-bits and let $z=n-u$ be the number of zero-bits. Composing
the affine branches gives

```math
2^nT_w(x)=3^ux+\rho(w),
```

where the order-sensitive translation numerator is

```math
\rho(w)
=
\sum_{j=0}^{n-1}
w_j2^j3^{\sum_{m=j+1}^{n-1}w_m}.
```

The factors have a direct origin. A one-bit at position $j$ contributes the
current denominator $2^j$ to the affine numerator; each later one-bit
multiplies that contribution by another factor of $3$.

If the prescribed composition returns to its starting value, then
$T_w(x)=x$, so

```math
Dx=\rho(w),
\qquad
D:=2^n-3^u.
```

When $D\ne0$, the word therefore has one rational fixed coordinate,

```math
x=\frac{\rho(w)}{D}.
```

This rational return exists for the branch composition before any
integrality claim has been made. In the positive-denominator region
$D>0$, the fixed coordinate is a positive integer exactly when
$D\mid\rho(w)$. The prescribed-parity realization then propagates it through
an actual integral shortcut orbit with the indicated parity word. V1 called
this condition **integer admissibility**.

This distinction remains important throughout V2. A branch word always
describes an affine calculation. An integer Collatz cycle requires the
resulting periodic profile to lie in the integer lattice and, where least
period is asserted, not to be a repetition of a shorter orbit.

### Rows, roots, and necklaces

The pair $(n,u)$ specifies a **row**: all ordered binary words of length $n$
with $u$ one-bits. A cyclic orbit has no preferred starting point, but its
written word does. A word with a chosen starting position is **rooted**.
Moving the root rotates the word and changes the displayed value of
$\rho(w)$, because the powers of $2$ and $3$ are attached to positions.

The collection of all rotations is the word’s **necklace**, written $[w]$.
Thus a row fixes only the two counts $(n,u)$; a necklace fixes a cyclic
ordering; a root chooses one phase of that ordering. Results involving a
particular numerator, a bridge, or a sparse polynomial must say which of
these levels they use.

For a positive nontrivial cycle, the familiar cycle strip is

```math
u<n<2u,
\qquad
0<z<u,
\qquad
D>0.
```

The two sides have different sources. Positivity of
$Dx=\rho(w)>0$ forces $D>0$, hence
$2^n>3^u$ and $n>u\log_2 3>u$. For the upper side, write the orbit in terms
of its odd members and the zero gaps between them. No odd member of a
nontrivial cycle is $1$, so one complete odd-to-odd step satisfies a strict
factor bound; multiplying those bounds around the orbit gives
$2^n<4^u$, hence $n<2u$. V2 imports this strip as a domain restriction. It
does not reprove the stronger cycle-length bounds used later in §10.

The domain narrows in stages. Sections 2–3 apply to every rooted
positive-$D$ word. Section 4 assumes a coprime row,
$\gcd(n,u)=1$, equivalently $\gcd(u,z)=1$. The full bridge/Knight comparison
in §§5–6 is made where the legal, canonical, and coprime hypotheses overlap.
Sections 7–9 retain the coprime legal-bridge setting; §10 resets to every
positive-$D$ row for its separate zero- and singleton-bridge arguments.
Part III then develops its transfer framework on every positive-$D$ row.

### The mechanical reference and legal bridges

On a coprime row in the cycle strip $0<z<u$, list the $u$ odd steps
cyclically and record the number of intervening zero-steps. The balanced
reference distribution is encoded by

```math
a_t
=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor
\in\{0,1\},
\qquad
0\leq t<u.
```

These increments place the $z$ zero-steps as evenly as the integer row
allows. They define the **mechanical word** used as the reference
configuration.

A **legal bridge** records a controlled departure from that reference. It is
a sequence

```math
L=(L_0,\ldots,L_u)
```

satisfying

```math
L_0=L_u=0,
\qquad
L_t\in\mathbb Z_{\geq0},
\qquad
L_{t+1}\leq L_t+a_t.
```

The actual zero gaps and odd-step positions are then

```math
\gamma_t=a_t+L_t-L_{t+1},
\qquad
j_t=t+\left\lfloor\frac{tz}{u}\right\rfloor-L_t.
```

The bridge inequality is precisely what makes every $\gamma_t$ nonnegative.
The endpoint condition makes the gaps telescope to
$\sum_t\gamma_t=z$. Hence $L$ reconstructs an odd-rooted word $w(L)$ rather
than merely describing a numerical profile. The mechanical word is
$L=\mathbf0$.

Every cyclic zero-gap word on a coprime row has a unique odd-rooted rotation
that produces a legal bridge. This is the **canonical root** used in the
bridge and polynomial constructions. For that root, the numerator becomes

```math
F(L)
=
\sum_{t=0}^{u-1}2^{j_t}3^{u-1-t},
```

and integer admissibility is again the same divisibility condition:

```math
D\mid F(L).
```

The bridge does not replace the word. It is a canonical coordinate for the
same rooted cyclic data, chosen so that nonnegativity, height, and support can
be studied directly.

The relation is especially transparent in cumulative-zero coordinates. Put
$c_t=\lfloor tz/u\rfloor$. The mechanical word follows $c_t$, while a legal
bridge follows $c_t-L_t$. Its successive rises are exactly the actual gaps
$\gamma_t$, so legality says that the lower path never steps downward; the
endpoint anchors make it rejoin the mechanical path at $(u,z)$.

![The mechanical cumulative-zero path and two legal bridges on row $(8,5)$, together with their reconstructed rooted words.](../figures/fig_mechanical_legal_bridges.png)

*Mechanical-reference diagram. The exact vertical separation from the
mechanical reference is $L_t$; the three paths are nudged by at most $0.035$
horizontal and $0.06$ vertical display units so coincident segments remain
visible, and white rings mark their true shared endpoints. The boxed gap
labels are annotations, not path segments. Example 3.6 redistributes the
three zero-steps, while the second legal bridge moves all three to the closing
gap. Line style, marker shape, and color carry the same identities in the path
and word views.*

The row $(n,u)=(5,3)$ gives a compact example that will continue in §2. Here
$z=2$, $D=5$, and

```math
(a_0,a_1,a_2)=(0,1,1).
```

The mechanical bridge $L=(0,0,0,0)$ therefore has zero gaps
$(0,1,1)$ and odd positions

```math
(j_0,j_1,j_2)=(0,1,3).
```

The resulting rooted word is

```math
w=(1,1,0,1,0),
```

with

```math
\rho(w)=3^2+2\cdot3+2^3=23.
```

Its branch composition has the rational fixed coordinate $23/5$, but
$5\nmid23$, so this word does not give an integer cycle. The same object can
now be described at four levels: it belongs to row $(5,3)$; its rotations
form one necklace; the displayed orientation selects a root; and the
mechanical bridge $L=\mathbf0$ supplies the canonical odd-step coordinate.

A nonzero bridge on the same row is

```math
L=(0,0,1,0).
```

It is legal because each rise is bounded by the corresponding mechanical
increment. Its gaps are $(0,0,2)$, its odd positions are $(0,1,2)$, and its
word is $(1,1,1,0,0)$. The numerator changes to

```math
F(L)=3^2+2\cdot3+2^2=19.
```

This second word is also nonadmissible because $5\nmid19$. The point of the
example is not the exclusion—both failures are already visible from the
scalar congruence—but the exact passage from a bridge to a rooted word and
then to its numerator. Later sections retain the bridge long enough to use
its height and support before reducing to the same congruence.

### What Resonant Extension unifies

V1 produced several tests that appeared to arise from different mechanisms.
RE-R6 identifies a common class-level core among six of them. At a canonical
odd-step root, the cyclic matrix class, the carry class, the odd-phase
cokernel class, the weighted bridge class, the Laurent or Knight-ring
coordinate, and the triangular monodromy extension class all vanish under
the same condition:

```math
D\mid\rho(w).
```

This is an exact identification, but it is not a claim that the six
representatives are interchangeable. A bounded carry vector retains
threshold information. A legal bridge retains positivity and height. A
Laurent polynomial retains support. The canonical root retains a refinement
that disappears after immediate reduction to one residue modulo $D$.

The distinction explains the organization of the sequel. Part I proves that
the six coordinates represent one obstruction and records what each
representative still remembers. Part II chooses the bridge-polynomial
coordinate because its support and coefficient size can be constrained.
Part III restores the sheet coordinate lost when $\gcd(n,u)>1$.

![Framework overview: the shared RE obstruction class and the separate representative structures developed in V2 and RT.](../figures/fig01_arc_overview.png)

*Figure 1. The class-level maps meet at one divisibility obstruction. The
outgoing branches represent additional structure carried by distinguished
representatives; they are not additional independent congruence tests.*

### Scope of the sequel

The results explained here reorganize and sharpen the integer-admissibility
problem. They include exact algebraic identities, finite inequalities, and
some asymptotic exclusions under stated hypotheses. They do not prove that
every remaining parity word is impossible, and they do not turn several
coordinates of the same class into several probabilistically independent
obstructions. Each later section will state both the conclusion it obtains
and the information lost in reaching it.
