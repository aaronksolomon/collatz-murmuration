# Independent delta review — global fragments and five exchanges

**Reviewer:** internal task `repair_review`, a noncoauthor reviewer and not a
separate SR02 identity. **Object:** TOPAZ2/02 Entry 2, sections 2.1–2.3,
including (T22-10)–(T22-12), the circular-cut statement and the positive
rational-fixed-point formulation. **Disposition: ACCEPT**, with the stated
target context and fragment language retained. The target-wide necessary
fragment bound is not a full-target exclusion.

TOPAZ2 formulated this global extension. This reviewer did not materially
coauthor Entry 2 or the underlying Entry 1. The completed independent
[Entry 1 review](fragment-review.md) is reused unchanged; this artifact
preserves the subsequently completed global delta review and its semantic
read-back against the delivered local text. No numerical research
execution, trajectory run, parameter enumeration, certificate replay or
formal checking was performed. Source reading, hashing and document checks
are not new research computation. No work file or remote file was edited.

## 1. Exact reviewed source and inherited premises

The inspected [TOPAZ2/02 work file](../2026-10-31-sr02-TOPAZ2-02-work.md)
was a local snapshot of 19,375 UTF-8 bytes, with:

- SHA-256: `83dd8d8223287d4414a95dacbe1757702f1bdb212249ddc6fab7d89de6ffeb01`.
- Locally calculated Git blob ID:
  `921b10f0523a7befbd401de21f1fdfe4b0f1b9cb`.
- Entry 2 began at `## Entry 2 —` and comprised the final 5,797 bytes.
  That exact suffix had SHA-256
  `77fde269ca731898ee5ddbbb47183a1eea077c8aa5c9fe1d277fd87b9fa52292`.

These hashes identify the reviewed local text, not remote publication or
canonical adoption. Later status text or later entries are outside this
snapshot; unchanged mathematical content can reuse this review.

The imported root bound is SRNP-R2 at source blob
`94c51247dee8be2cc1463d585cac57c8612497fb`. Its common context and root-cap
statement were read directly. They apply to every nontrivial positive
integer target of least shortcut period $n=10456$ and odd-source count
$u=6597$, and give

```math
605\le m\le c\le960407.
```

This cap is not restricted to low minima, E64 membership or a particular
first coefficient hit. It reaches the actual minimum through $m\le c$;
the proof does not identify the canonical cut with the numerical minimum.
The source explicitly uses no convergence basin, external period floor or
local-minimum-count assumption. The root cap's adopted finite evidence is
an inherited premise, not newly reproduced in this review.

The strongest-prior comparison retains the directly read ONYX2/02 audit
`9986f2b76d7d4b38d82ff5b16fcd16dd001e81e1`, JASPER2/03 review
`e9e61613cc62ab12e22ed7427af7d7679c9f2e28`, and AGATE2/02 proposal
`ac762dfbb31021c64ea97b82495d2b4281004acb`. The accepted repeated-block
gates and common-height argument are those reviewed in `fragment-review.md`.

## 2. Global minimum and sharper arithmetic — ACCEPT

Cut a hypothetical target at its actual minimum $m$. Every state is at
least $m\ge605$, so the positive-state hypotheses of the fragment argument
hold throughout the same native path. The initial bound is correct:

```math
11m+38\le11\cdot960407+38=10564515<2^{24}.
```

The proof bounds only the starting minimum by 960407. It does not apply
that cap to later states; the common-height envelope transports their
growth through all preceding fragments.

The exact inequality $3^{41}<2^{65}$ is correctly displayed and gives
$\lambda=\log_2 3<65/41$. It is elementary integer arithmetic, not an
E65 admission claim or a new dynamical assumption. Consequently,

```math
\frac{\log_2(27/16)}4<\frac{31}{164},
\qquad 3\log_2(3/2)<\frac{72}{41}.
```

The initial logarithmic size constant is 24, and the fragment remainder
adds 3. Thus the recurrence for the accumulated bit lengths is exactly

```math
p_0=0,\qquad
p_{j+1}<R p_j+\frac{72}{41}j+27,
\qquad R=\frac{195}{164}.
```

No proper-prefix expansion, determinant ceiling or first-hit sector is
used here.

## 3. Equality envelope and the 23-fragment cutoff — ACCEPT

The proposed solution

```math
F(q)=\frac{184500}{961}(R^q-1)-\frac{288}{31}q
```

obeys $F(0)=0$ and

```math
F(q+1)-R F(q)=\frac{72}{41}q+27.
```

Hence $p_q<F(q)$ for every $q\ge1$. Its monotonicity is explicit:

```math
F(q+1)-F(q)=\frac{1125R^q-288}{31}\ge27>0.
```

The displayed rational comparisons all check:

```math
R<119/100,\qquad
(119/100)^4<2(1+3/1000),\qquad
(119/100)^3<169/100.
```

For $t=3/1000$, comparison of the finite binomial expansion with the
geometric series using $\binom5j\le5^j$ gives
$(1+t)^5<1/(1-5t)=200/197$. Therefore

```math
R^{23}<32\frac{200}{197}\frac{169}{100}
=\frac{10816}{197}<55.
```

Since $184500/961<192$, discarding the negative linear term yields

```math
p_q<F(23)<192(55-1)=10368<10456
\qquad(1\le q\le23).
```

The required whole-word length is 10456. Thus its actual minimum-rooted
word has no representation by 23 or fewer periodic fragments. The
conclusion concerns the smallest admissible fragment count; representations
need not be unique. Every target requires at least 24 fragments at this
cut, in both low/high-minimum and proper/full-period first-hit sectors.

## 4. Arbitrary cuts, circular partitions and five exchanges — ACCEPT

A cyclic rotation of a linearly represented fragment word cuts at most
one fragment into two. Each resulting piece is still a finite contiguous
substring of the same periodic word. Rotation at an existing boundary
adds no piece, and empty pieces are discarded.

Accordingly, a target represented by at most 22 fragments at any displayed
cut would have at most 23 after moving the cut to its actual minimum,
contradicting the preceding result. No cap on the original displayed
state is needed.

The circular-partition formulation is also correct. Cutting at a boundary
of a circular partition gives a linear representation with the same number
of pieces. Thus every circular partition requires at least 23 pieces.
Cutting at the particular numerical minimum can split one of these pieces,
which is why the separate minimum-rooted linear lower bound is 24. The
two counts are not summed.

An exchange has Entry 1's meaning
$PXQZR\mapsto PZQXR$. It introduces at most four new boundaries in
the current fragment partition and then permutes its pieces. The argument
allows unequal lengths or weights and successive supports that overlap
or nest relative to earlier moves. Starting with the two fragments
$A^{1369}$ and $B^{2490}$, five exchanges therefore produce at most
$2+4\cdot5=22$ fragments. The preceding arbitrary-cut exclusion applies
to the complete move class, without an interval-alignment assumption or
enumeration of placements.

## 5. Positive rational fixed point and least-period transfer — ACCEPT

The delivered statement says every word in the five-exchange class has a
noninteger positive rational fixed point. This is stronger wording than
merely excluding an already assumed target and is justified as follows.

Every exchange preserves the full length and odd count $(n,u)=(10456,6597)$.
For any resulting word $W$, its affine fixed point is uniquely

```math
X=\frac{\rho(W)}{2^n-3^u}.
```

The denominator is the fixed positive $D$, and $\rho(W)>0$ because
$u>0$. Thus the positive rational fixed point always exists. If $X$ were
an ordinary integer, exact closure would force the entire prescribed word
to be native by the uncancellable-denominator argument already reviewed
in Entry 1. Its native trajectory would be a positive integer cycle.

Let $\ell$ be its least period and write $n=r\ell$. The native word
repeats the least-period itinerary $r$ times, so its total odd count also
has the form $u=r u_\ell$. The repetition factor $r$ therefore divides
both $n$ and $u$. Since $\gcd(10456,6597)=1$, one has $r=1$ and
$\ell=10456$. In particular it is a nontrivial cycle in precisely the
SRNP common target context. The imported root cap applies to its actual
minimum, yielding the fragment contradiction.

This proves the delivered nonintegrality formulation. It does not assume
that the displayed fixed point is already the minimum or satisfies the
minimum's numerical cap. Nor does it assume that exchanges preserve the
baseline determinant walk, rational height or phase.

## 6. Strongest-prior disposition and limitations

**ACCEPT** the target-wide necessary fragment restriction and the complete
arbitrary-cut five-exchange exclusion. The mechanism is inherited from
the repeated-block gate, but the global-root application and accounted
cyclic cut give a new quantified consequence.

The old TOPAZ2 fixed-region result required minimum-rooted alignment and
local block-count preservation. This exchange class permits cross-region
count movement and an arbitrary displayed cut. Conversely, unrestricted
within-block permutations can create many fragments, so the new theorem
does not absorb that entire older class. The earlier low-minimum A/B-order
restriction also does not supply this higher-minimum conclusion.

A4 imposes a different low-sector count of changed aligned blocks. A small
number of long exchanges may change many such blocks, so A4 does not
already exclude the present whole class. T3 concerns one equal-signature
exchange in selected fixed-end middles; the new statement concerns the
whole baseline word, five arbitrary exchanges and every displayed cut.
T2's single-exchange phase nonneutrality is a distinct statement. No
additional scalar charge is being added to any of these priors.

**RESTRICT** any broader interpretation. Arbitrary target words may require
many periodic fragments. The proof does not establish a full-row exclusion,
that 24 fragments can attain a target, that six exchanges suffice, an
unbounded repair-cost law, or a universal inability of native repairs to
compensate. The general target condition and the excluded move class must
retain their distinct quantifiers. No blocking mathematical correction to
the delivered Entry 2 is required.
