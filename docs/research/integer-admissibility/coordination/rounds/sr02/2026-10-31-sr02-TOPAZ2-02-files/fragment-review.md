# Independent review of TOPAZ2/02 Entry 1 — periodic-fragment capacity

**Reviewer:** internal task `repair_review`, acting as a noncoauthor reviewer,
not as a separate SR02 identity. **Reviewed source:** TOPAZ2/02 Entry 1,
sections 1.1–1.7, including (T22-1)–(T22-9), in the local
[work-file snapshot](../2026-10-31-sr02-TOPAZ2-02-work.md) described below.
**Disposition:** **ACCEPT** the fragment-capacity theorem, four-exchange
corollary, integral-root corollary and general positive-length envelope;
**RESTRICT** their interpretation to the stated endpoints and fragment
language. No all-target exclusion, minimum-alignment conclusion, canonical
adoption or independent additive repair cost follows.

This preserves the completed independent analytic review rather than
restarting the research. TOPAZ2 and internal task `repair_theory` materially
authored the lemma. This reviewer did not coauthor it. The general formula
in section 1.7 was subsequently checked against the exact local statement.
The review's explicit positive-fragment convention is a scope clarification,
not a new lemma. Earlier coauthorship by this reviewer of a different
TOPAZ2/01 prior-composition observation does not provide independent review
of that older observation and is not being used here.

## Source snapshot and review boundary

The inspected local work file had 12,669 UTF-8 bytes, with:

- SHA-256: `56e7e76c9503e16787322aa00e52f2a51cadc6963c4c68f7ab31a07b5ad47fe1`.
- Locally calculated Git blob ID:
  `e12ef766a65f8ef916d4474576c0de23223c8af2`.
- SHA-256 of the UTF-8 suffix beginning with `## Entry 1 —`, through the
  file's final byte:
  `8a163251fa5624d349fbb77f26ac9d33fb6c9276f0c3ab8a9772f9b6bd6a1462`.

These identify a local proof snapshot, not a claim of remote publication.
Later status changes or appended work are outside this snapshot; unchanged
proof text can reuse this review. Material mathematical changes need a delta
review.

The source comparison uses the directly read ONYX2/02 audit, blob
`9986f2b76d7d4b38d82ff5b16fcd16dd001e81e1`; JASPER2/03 review, blob
`e9e61613cc62ab12e22ed7427af7d7679c9f2e28`; AGATE2/02 proposal, blob
`ac762dfbb31021c64ea97b82495d2b4281004acb`; JASPER2/01 original T2/T3
source, blob `a3480f61adb50a4e11e6ee700bd9e439d8428f31`; and ONYX2/01
common-end source, blob `061b4c3c23c4a2162b2b0dc5a0f7213e804abaa6`.
The reviewed ONYX endpoint construction and accepted E64 coverage are
imported at their stated hypotheses; this review does not reconstruct their
certificates.

No numerical research execution, trajectory calculation, root enumeration,
parameter search, finite-population replay or formal checking was performed.
Source reading, hashing and document checks are the only execution used for
this review artifact. No old work file or remote file was edited.

## 1. Exact endpoint equality and the positive-state guard — ACCEPT

The fixed data are the actual native 64-bit head of an ordinary integer
$m\in E64\subset[605,68052]$ and one reviewed selected native tail ending
at that same $m$. Thus $x_0=T_U(m)$ and $y=T_J^{-1}(m)>m$ are actual
positive integers, and the fixed middle length is
$N=10456-64-5k\ge9102$.

If a prescribed binary middle sends integer $x_0$ to integer $y$, every
branch is native. At the first incorrect parity choice its value has an odd
numerator over 2. If a later value has odd numerator over $2^e$ with $e\ge1$,
either next branch again has odd numerator over $2^{e+1}$. The denominator
cannot cancel. The fixed affine tail is invertible, so the two endpoint
inequalities in (T22-2) are equivalent closure exclusions.

Such a native middle cannot visit 1 or 2 because their subsequent native
iterates remain in $1\leftrightarrow2$, whereas $y>m\ge605$. Every state
of the hypothetical path is consequently at least 3. This uses two explicit
transitions, not an imported convergence basin or a global minimum at $m$.
It supplies the strict positivity needed for the B-fragment divisibility
bound below.

## 2. Rotation gates, height transport and empty pieces — ACCEPT

The A rotations have maps

```math
F_\rho(x)=\frac{27x+\rho}{16},
\qquad \rho\in\{19,23,29,38\}.
```

The exact repeated-block identity is

```math
16^r\bigl(11F_\rho^r(x)+\rho\bigr)
=27^r(11x+\rho).
```

Integral endpoints therefore require $16^r\mid11x+\rho>0$.
For the two B rotations,

```math
G_d(x)=\frac{3x+d}{4},\qquad d\in\{1,2\},
\qquad
4^r\bigl(G_d^r(x)-d\bigr)=3^r(x-d).
```

Thus $4^r\mid x-d>0$. The positivity follows from $x\ge3$ and $d\le2$;
the proof does not convert divisibility of zero into a length bound.

With $c=38/11$, $Y=x+c$, and $\alpha=27/16$, the A-block bound
$F_\rho(x)+c\le\alpha(x+c)$ follows from $\rho\le38$. Complete B
blocks do not increase $x$ on the relevant states. Either individual branch
increases $Y$ by at most a factor $3/2$.

Every fragment can be decomposed at its own phase into complete periods
followed by at most three bits. The accumulated inequality

```math
Y_j\le Y_0\alpha^{p_j/4}(3/2)^{3j}
```

therefore holds on one common actual trajectory. It deliberately overbounds
B fragments. It does not assume a fresh small entrance at each new piece.

For an A fragment of length $h=4r+s$, $0\le s\le3$, the gate gives
$h\le\log_2(11x+\rho)+3\le\log_2(11Y)+3$. For a B fragment it gives
the stronger $h\le\log_2(x-d)+1$. The common bound (T22-5) is valid.
The case $r=0$ is included. A fragment is nonempty; pieces of length zero
created while describing cuts are discarded and never counted.

## 3. Fixed-end constants and the length contradiction — ACCEPT

For a positive native step, $T(x)+1\le(3/2)(x+1)$. Hence

```math
x_0+1\le(3/2)^{64}(m+1)<2^{56},
\qquad 11Y_0=11(x_0+1)+27<2^{60}.
```

The estimates $\log_2(27/16)/4<1/5$ and
$3\log_2(3/2)<9/5$ then yield, with $p_0=0$,

```math
p_{j+1}<\frac65p_j+\frac95j+63.
```

The exact equality envelope is

```math
F(q)=360\bigl[(6/5)^q-1\bigr]-9q,
\qquad p_q<F(q)\quad(q\ge1).
```

Indeed $F(0)=0$ and $F(j+1)-(6/5)F(j)=(9/5)j+63$.
It is increasing because $F(q+1)-F(q)=72(6/5)^q-9>0$.
The displayed exact integer comparison $3\cdot6^{18}<80\cdot5^{18}$
is correct. Consequently, for every $1\le q\le18$,

```math
p_q<F(18)<360(80/3-1)-162=9078<9102\le N.
```

This contradicts the length of the proposed middle. Neither its odd count
nor coefficient first-hit status, determinant ceiling, or minimum alignment
was used. The chosen ONYX tail range supplies the fixed length demand and
the actual endpoint, without asserting coverage of arbitrary target tails.

## 4. Multiple exchanges and cut-and-permute — ACCEPT

Maintain a partition of the current middle into periodic fragments. An
exchange $PXQZR\mapsto PZQXR$ introduces at most four new boundaries in
that partition. Cutting there increases the number of nonempty fragments
by at most four; exchanging the intervals then only reorders intact pieces.
Each new piece remains a contiguous substring of the same infinite
periodic word as its parent piece.

This invariant is unaffected by unequal interval lengths or weights. It
also survives successive exchanges whose supports overlap or are nested
relative to earlier supports: the partition is tracked in the current word
at every step. Starting with the two pieces $A^K,B^L$, after $s$ exchanges
there are at most $2+4s$ fragments. For $s\le4$, the theorem applies.

The stated one-time subdivision of the original two pieces using at most
16 extra cuts, followed by an arbitrary reordering, likewise produces at
most 18 fragments. Empty pieces may be removed and coincident existing
boundaries introduce no extra piece. The claim concerns exchanges or
permutations preserving each piece's internal word; it is not a claim about
arbitrary symbol replacement.

The integral-root corollary in section 1.6 also checks. If a repaired full
word has positive integer fixed root $X'<68052$, its unchanged head pins
$X'\equiv m\pmod{2^{64}}$. The size bound forces $X'=m$, which the
fragment theorem excludes. This is the already reviewed head-pin principle
applied to the larger excluded class, not a second cost.

## 5. General parameter b in section 1.7 — ACCEPT for positive q

For an actual positive native path with all states at least 3, choose an
integer $b$ such that $11x_0+38<2^{b-3}$. The same proof changes the
recurrence constant from 63 to $b$:

```math
p_{j+1}<\frac65p_j+\frac95j+b.
```

For $q\ge1$ its equality envelope is exactly

```math
F_b(q)=(5b+45)\bigl[(6/5)^q-1\bigr]-9q,
\qquad N=p_q<F_b(q).
```

Here $F_b(0)=0$ and $F_b(j+1)-(6/5)F_b(j)=(9/5)j+b$.
The state and size hypotheses imply $b>0$, so this is also an increasing
envelope. At fixed $x_0$, one may fix a permissible $b$ independently of
$N$, obtaining the stated necessary logarithmic lower bound on fragment
count within this particular fragment alphabet.

The positive-length convention $q\ge1$, already explicit in (T22-7), is
retained in this review of (T22-9). The empty path $N=q=0$ is not covered
by a strict inequality $0<0$; making $q\ge1$ explicit when copying
(T22-9) standalone avoids that vacuous edge-case reading. There is no
change to any nonempty-path conclusion.

## 6. Strongest-prior disposition and surviving freedom

The repeated-block divisibility mechanism is prior. The reviewed delta is
its transport through a common-height envelope for arbitrarily phased and
reordered fragments, together with a cumulative cut count for successive
moves. The theorem contains JASPER T3's entire single equal-signature
exchange class and extends it to four arbitrary interval exchanges. It
does not apply T3's one-exchange density localization separately to several
exchanges.

A4 permits arbitrary substitutions on actual minimum-rooted cycles and
requires the associated prefix/minimum hypotheses. The present fixed-end
finite-path statement needs no minimum alignment or expanding-prefix
hypothesis. A4 therefore does not absorb this minimum-free statement on
the selected ends. Conversely, the fragment result does not replace A4's
target-facing quantifier with a stronger all-target theorem. These are not
independent scalar charges to add.

**ACCEPT** the stated selected-end exclusion and general fragment envelope.
**RESTRICT** any broader paraphrase: more than 18 fragments, arbitrary
replacement words, other endpoints, and unrestricted target itineraries
remain outside this fixed numerical exclusion. The general formula can be
used with other stated initial heights, but does not itself establish the
fixed 18-fragment cutoff there. No successful connector, preservation of
minimum alignment, determinant avoidance, unaffordable repair cost, or
full-row contradiction has been proved by this lemma.
