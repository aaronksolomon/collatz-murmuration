# $\rho$ Work And Cycle-Exclusion Bridge Directions

This note is about the bridge from fixed-row $\rho$ geometry to the larger
Collatz cycle-exclusion problem.  It is intentionally separate from the
current RLL proof program in
[`rho-ll-directions.md`](../rho-local-ladder/rho-ll-directions.md).

The canonical broader IA synthesis is
[`../integer-admissibility/integer-admissibility-directions.md`](../integer-admissibility/directions/integer-admissibility-directions.md).

The goal is not to claim that the local-ladder theorem by itself excludes
cycles.  The goal is to preserve the structural ideas that may transfer:
primitive quotient, orbit-fiber rigidity, contact constraints, weighted
repayment, and floor-loss behavior.

## Basic Link

For a parity word $b$ of length $n$ with $u$ one-bits, the repository uses the
one-division branch convention

```math
T_0(x)=\frac{x}{2},
\qquad
T_1(x)=\frac{3x+1}{2}.
```

The composed map has affine form

```math
T_b(x)=\frac{3^u x+\rho(b)}{2^n}.
```

A genuine cycle itinerary must satisfy the corresponding integer closure
conditions involving the row denominator

```math
D(n,u)=2^n-3^u
```

and the numerator $\rho(b)$.  Thus $\rho$ is not a side statistic: it is the
affine numerator that participates directly in integer admissibility.

## Why Local-Ladder Work Is Relevant

The local-ladder project studies fixed-row cyclic $\rho$ geometry.  Its
immediate target is local ascent of the cyclic minimum of $\rho$ toward the
balanced row endpoint.  That is not identical to cycle exclusion, but it is
revealing structural laws that are likely useful in the cycle problem:

- primitive words are the correct top-level domain, because repeated words
  descend to lower rows;
- fixed-row geometry decomposes along comparison orbits;
- contact sets impose rank constraints;
- ordinary cyclic gluing is the hard obstruction;
- weighted repayment depends on the true row weight, not only counts.

These are exactly the kinds of mechanisms needed for cycle-like words that
avoid obvious floor loss.

## Cycle-Exclusion Split Suggested By The Work

For potential cycle words in rows close to the critical log-slope, a useful
high-level split is:

1. **Large variation / floor-loss words.**
   These have enough max-min or local variation that integer iteration should
   lose height, miss divisibility, or fall back into known basins.
2. **Cycle-like rigid words.**
   These avoid easy floor loss by being highly structured.  They should then
   be vulnerable to rigidity arguments: primitive-root descent, contact-rank
   constraints, orbit-fiber conservation, or incompatibility of ordinary
   gluing with integer closure.

The $\rho$ local-ladder work is developing tools mainly for the second class.
It explains how apparently flexible cyclic words become rigid when orbit
conservation, contacts, and primitive gluing are imposed simultaneously.

## Discrete Rigidity View

A recurring local equation in the $\rho$ work is

```math
\gamma_i-\gamma_{i+\tau}=c_i+e_i,
```

with terminal-full specialization

```math
\gamma_i-\gamma_{i+\tau}=2c_i.
```

Locally, this equation has many solutions: orbit constants, kernel
directions, and finite-state profiles.  Most of that freedom disappears once
the word must also satisfy:

```text
plateau optimization
contact constraints
ordinary cyclic gluing
primitivity
```

This is the same kind of rigidity one expects in cycle-like integer
itineraries.  A cycle candidate can locally satisfy many congruences, but the
global cyclic closure and integer admissibility should make most local
freedom incompatible with primitivity.

## Two Cyclic Geometries

The $\rho$ work repeatedly uses two cyclic orders:

- ordinary translation by $1$, the physical order of the gap word and
  centered walk;
- translation by $\tau=r-q$, which decomposes comparison geometry into
  solvable orbit fibers.

The local equations simplify in $\tau$-coordinates.  Plateau extrema,
ordinary interval sums, and integer-floor effects live in ordinary order.  The
main obstruction is the compatibility of these two coordinate systems.

This two-action viewpoint may transfer to the cycle problem: a word may be
locally regular in one induced coordinate system but fail to close in the
ordinary integer dynamics.

## Contact And Transversal Rigidity

The terminal-full branch produced a useful pattern:

```text
zero-return contacts
-> return-equality matrix
-> rank m-1
-> normalized orbit-constant rigidity
```

If the zero-transversal has a nontrivial ordinary stabilizer, stabilizer
descent forces gap periodicity and therefore primitive-root descent.  If the
transversal has no stabilizer, the current theory looks for direct weighted
repayment or finite exceptional geometry.

For cycle exclusion, this suggests looking for contact or tight-cut sets in
integer-admissibility coordinates.  A rank-rigidity theorem for those contacts
could turn many cycle-like candidates into lower-row quotients or impossible
gluing systems.

## Floor Loss And $\rho$

Floor loss ultimately depends on affine numerators and row denominators.
The $\rho$ coordinate records the numerator contribution of a parity word:

```math
x=\frac{\rho(b)}{2^n-3^u}
```

in a formal cycle closure.  Large variation in rooted $\rho$ values, or in
the associated centered-walk/slack coordinates, should correspond to a word
being poorly aligned for integer closure.  The exact bridge from local
$\rho$ variation to floor loss is not automatic, but it is plausible that the
same weighted repayment inequalities detect the structures that repel integer
cycles.

The important caution is that local-ladder ascent is a row geometry statement;
integer admissibility is stricter and arithmetic.  The bridge requires
additional divisibility/floor-loss lemmas.

This caution should not be misread as a requirement that ladder moves preserve
admissibility.  RLL is a comparison layer used to understand the fixed-row
structure around an original potential admissible word.  IA must import that
original word into an RLL-addressable family; it does not claim that every word
on a monotone comparison path is itself divisible or cycle-admissible.

## Exceptional Compatible Geometries

The $N=4$ terminal-full family is important evidence.  It is:

- primitive and aperiodic;
- constant-baseline;
- terminal-full;
- trivial in zero-transversal stabilizer;
- still strongly positive in geometric and exact slack.

This shows that rigidity is not simply “periodic or impossible.”  Some
finite compatible geometries can exist and still repay directly.  In a cycle
exclusion program, analogous finite exceptions should be isolated and then
discharged by exact arithmetic or explicit slack bounds.

## Candidate Bridge Program

1. **Keep exact $\rho$ results separate.**
   Use `rho-local-ladder-results-v3.md` as the standalone source of proved
   local-ladder lemmas, closed subcases, empirical claims, and current theorem
   targets.
2. **Identify cycle-like contact structures.**
   Search for integer-admissibility analogues of zero returns, tight cuts,
   or pinned contacts.
3. **Relate $\rho$ variation to floor loss.**
   Prove exact implications from weighted slack, barycentric transport, or
   rooted $\rho$ spread to integer floor loss or denominator obstruction.
4. **Use primitive-root descent consistently.**
   Repeated words belong to lower rows; the bridge should treat them as
   quotient cases, not as new hard samples.
5. **Classify finite compatible exceptions.**
   The $N=4$ terminal-full family is the model for how a small exceptional
   structure should be handled: identify it structurally, then prove direct
   repayment or arithmetic exclusion.

The current RLL proof queue itself is maintained in
[`rho-ll-directions.md`](../rho-local-ladder/rho-ll-directions.md).  Arithmetic residue evolution
along comparison moves may be explored as a downstream diagnostic, but it is
not a prerequisite for RLL and should not replace the selector-repayment
program.

## Sharpened Entrance-Theorem Formulation

The missing bridge is more precise than a general relation between $\rho$
variation and floor loss.  Let

```math
\rho_{\min}([\boldsymbol\gamma])=\min_iF_i(\boldsymbol\gamma),
\qquad
m(\boldsymbol\gamma)=\frac{\rho_{\min}(\boldsymbol\gamma)}{D},
```

and let $\gamma_A$ be the AB mechanical maximizer with floor $m_A=m(\gamma_A)$.  Define

```math
\Delta_{\rho,\min}(\boldsymbol\gamma)
=
\rho_{\min}(\gamma_A)-\rho_{\min}(\boldsymbol\gamma),
\qquad
\Delta_m(\boldsymbol\gamma)=m_A-m(\boldsymbol\gamma)=\frac{\Delta_{\rho,\min}(\boldsymbol\gamma)}{D}.
```

The immediate Archimedean branch is exact:

```math
\Delta_m(\boldsymbol\gamma)>\{m_A\}
\quad\Longrightarrow\quad
\lfloor m(\boldsymbol\gamma)\rfloor<\lfloor m_A\rfloor.
```

The bridge problem is therefore a near-equality classification on the
residual window

```math
0\le\Delta_m(\boldsymbol\gamma)\le\{m_A\}.
```

A useful target is:

```math
\text{zero AB-relative floor loss}
\Longrightarrow
\begin{cases}
\text{an explicitly classified near-mechanical defect family},\\
\text{a nontrivial return/contact system},\\
\text{an imprimitive quotient},\\
\text{a terminal-full or other finite affine-monodromy family}.
\end{cases}
```

This is an **entrance theorem** into the local-ladder machinery, not another
local-ladder inequality.  The taxonomy is conjectural and must allow new
families: existing weighted-survivor experiments show that raw defect count,
centered range, and distance from the distinguished AB word do not by
themselves classify tight survivors.

## Green-Response Dichotomy

The constant-slope Green kernel in terminal-full coordinates suggests a
broader bridge mechanism.  Seek an exact AB-relative defect representation

```math
\Delta_m(\boldsymbol\gamma)=\langle K,\mathcal F(e)\rangle
```

or a finite sum of such responses, where $e$ records directed defects from the
mechanical word and $K$ is the appropriate positive or signed Green kernel.
The intended dichotomy is:

```math
\text{large Green response}
\Longrightarrow
\text{AB-relative floor loss},
```

while

```math
\text{anomalously small Green response}
\Longrightarrow
\text{cancellation identities and return rigidity}.
```

The first branch belongs to the Archimedean AB analysis.  The second should
produce the contacts, rank constraints, and optimized affine monodromy that
RLL can close.  No such general Green representation or dichotomy is currently
proved; this is a research architecture for the missing entrance theorem.

## Directed Near-Equality Census

A first discriminating experiment should classify exact zero-floor-loss and
small-$\Delta_m$ words in selected convergent or theorem-scope rows.  Record:

- $\Delta_{\rho,\min}$, $\Delta_m$, and exact floor loss;
- a root-aligned balance/defect representation, not only Hamming distance;
- return/contact rank and terminal-full status;
- primitivity and zero-transversal stabilizer;
- orbit order $N$ and optimized $\Gamma$;
- the optimized Green margin $\mathcal R-\Theta$ when defined.

The purpose is taxonomy discovery: either the residual words concentrate in
known rigid families, or the census identifies the missing family that an
entrance theorem must include.  This should run in parallel with, not replace,
the optimized Green-margin theorem attempt inside RLL.

## Working Bridge Principle

A primitive cycle-like word that avoids easy floor loss should be forced into
a rigid gluing system.  Such a system should then produce one of:

```text
primitive-root descent
contact-rank contradiction
positive weighted repayment / floor loss
finite explicitly discharged exception
```

The $\rho$ local-ladder work is valuable because it is uncovering the
language and mechanisms for this rigidity: orbit fibers, conservation,
contacts, ordinary gluing, signed phase/carry data, and true weighted
repayment.
