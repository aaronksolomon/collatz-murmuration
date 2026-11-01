# Independent outline review — joint A/B fragment capacities

**Current review status:** the exact delivered Entry 6, through section 6.6,
is independently **ACCEPTED** at the section snapshot recorded in section 8
below. The pending statements in the initial outline checkpoint are
historical and are closed by that read-back. No subsequent circular-cut
extension is included in this acceptance.

**Reviewer:** internal task `repair_review`, acting as a noncoauthor and not
as a separate SR02 identity. **Source at this checkpoint:** the parent-provided
joint-resource proof outline for prospective TOPAZ2/02 Entry 6. **Disposition:
ACCEPT the outlined theorem and stated corollaries.** Exact delivered-text
read-back and its source snapshot are pending; this artifact does not yet
certify a work-file revision of Entry 6.

The parent formulated the joint extension. This reviewer did not materially
coauthor it. The completed independent analytic review is preserved here;
it is not a new derivation, search or experimental result. No research code,
trajectory execution, parameter enumeration, numerical certificate replay
or formal checking was performed. Source reading and document checks are
the only execution associated with preservation of this review.

The reviewed conclusions are: at least 31 fragments at the actual minimum;
at least 30 at any displayed cut; exclusion of six arbitrary successive
interval exchanges; and exclusion of seven exchanges when the resulting
displayed root is the actual minimum. A subsequently proposed circular-cut
extension is being challenged separately and is **not certified here**.
In particular, this review does not accept an arbitrary-root seven-exchange
exclusion.

## 1. Common witness, density demand and inherited scope — ACCEPT

Take one actual target cycle on the row $(n,u)=(10456,6597)$, cut at its
actual numerical minimum $m$. The unchanged SRNP-R2 premise, source blob
`94c51247dee8be2cc1463d585cac57c8612497fb`, supplies
$605\le m\le960407$ in every first-hit sector. Every state of the cycle
is consequently at least 605. No E64 membership, proper-prefix expansion,
canonical/minimum identification or peak-height cap is assumed.

Choose one representation of this same word by $a$ nonempty fragments
of $A^\infty=(1110)^\infty$ and $b$ nonempty fragments of
$B^\infty=(10)^\infty$. Let $q=a+b$, and let $L_A,L_B$ be their total
assigned lengths. A short piece may admit either alphabet label, but one
labeling is fixed and used for both capacity bounds.

An A fragment's odd count differs from three quarters of its length by
at most $3/4$. A B fragment's odd count differs from half its length by
at most $1/2$. Therefore

```math
u=\frac34L_A+\frac12L_B+\varepsilon,
\qquad |\varepsilon|\le\frac{3a+2b}{4},
\qquad L_A+L_B=10456.
```

Using $u=6597$ gives

```math
L_A=5476-4\varepsilon,\qquad
L_B=4980+4\varepsilon,
\qquad
|L_A-5476|=|L_B-4980|\le3a+2b.
```

This is the exact joint length demand. It does not assume independent
errors or separate optimizing representations.

## 2. Forward A capacity — ACCEPT

Reuse the independently reviewed shift $Y=x+38/11$ from
[Entry 1's review](fragment-review.md). Complete A rotations multiply $Y$
by at most $27/16$; complete B rotations do not increase $Y$ on the actual
states. Each leftover bit increases $Y$ by at most $3/2$.

Before the next A fragment, let $i$ be the number of completed A fragments
and $p$ their cumulative length. They contribute at most $3i$ leftover
bits, and all B fragments together contribute at most $b$. Since
$11m+38<2^{24}$, $\log_2(27/16)/4<1/5$ and
$\log_2(3/2)<3/5$,

```math
\log_2(11Y)<24+\frac p5+\frac{9i}{5}+\frac{3b}{5}.
```

Counting even not-yet-encountered B remainders in this bound only enlarges
the upper estimate. The native A gate bounds the next fragment's length
by $\log_2(11Y)+3$. Hence its cumulative A length satisfies

```math
p_{i+1}<\frac65p_i+\frac95i+27+\frac35b,
\qquad p_0=0.
```

The equality envelope is exactly

```math
U_A(a,b)=(180+3b)\bigl[(6/5)^a-1\bigr]-9a,
\qquad L_A<U_A(a,b)\quad(a\ge1).
```

It accounts for growth caused by all preceding fragments; it does not
restart each run at the original small minimum.

## 3. Reverse orientation, positive gate and B capacity — ACCEPT

Traverse the same actual cycle backward from the same $m$, with $S=x+1$.
For a complete rotated A block with numerator offset
$\rho\in\{19,23,29,38\}$,

```math
S_{\rm prev}=\frac{16S_{\rm next}+11-\rho}{27}
<\frac{16}{27}S_{\rm next}.
```

For a complete rotated B block with offset $d_B\in\{1,2\}$,

```math
S_{\rm prev}=\frac{4S_{\rm next}-d_B-1}{3}
<\frac43S_{\rm next}.
```

Each individual inverse branch multiplies $S$ by at most 2. All values
remain positive because these are transitions of the actual cycle.

**The right-end decomposition is essential and correct.** Decompose each
fragment into a full-period suffix and a leftover prefix. Traversing
backward encounters the full periods first and then at most three prefix
bits for an A fragment or one for a B fragment. The rotated block used
at the right need not have the same phase as the left-aligned block in
the forward proof; both estimates are uniform over their respective
rotations.

Before the next backward B fragment, let $i$ count completed B fragments
and $p$ their cumulative length. At most $i$ B-remainder bits and $3a$
A-remainder bits have been used. With $m+1<2^{20}$,

```math
\log_2 S<20+\frac{\log_2(4/3)}2p+i+3a.
```

For the next B fragment of length $h=2r+s$, $0\le s\le1$, its
full-period suffix ends at the actual right endpoint $y$. The exact gate is

```math
3^r\mid y-d_B>0.
```

The strict positivity follows from $y\ge m\ge605$ and $d_B\le2$.
Thus $h\le2\log_3 S+1$. Combining before rounding coefficients gives

```math
p_{i+1}<\frac2\lambda p_i+\frac2\lambda i
             +\frac{40+6a}{\lambda}+1.
```

The elementary inequality $3^{12}>2^{19}$ supplies
$\lambda>19/12$, so

```math
p_{i+1}<\frac{24}{19}p_i+\frac{24}{19}i
                  +\frac{499+72a}{19},
\qquad p_0=0.
```

Its equality envelope is

```math
U_B(a,b)=\frac{2951+360a}{25}
             \bigl[(24/19)^b-1\bigr]-\frac{24}{5}b,
\qquad L_B<U_B(a,b)\quad(b\ge1).
```

Both the coefficient and the constant check. In particular, the linear
subtraction coefficient is $(24/19)/(5/19)=24/5$; the exponential
coefficient is $(2951+360a)/25$.

## 4. Complete two-case contradiction for q at most 30 — ACCEPT

Assume $a+b\le30$. If $a=0$, then $L_A=0$ contradicts the density
lower bound $L_A\ge5476-2b>0$. If $b=0$, then $L_B=0$ contradicts
$L_B\ge4980-3a>0$. The strict envelope statements therefore only need
to be applied with their positive fragment counts.

### Case A: a at most 18

$U_A(a,b)$ increases with $b$, so replace $b$ by $30-a$. For
$f(a)=U_A(a,30-a)$,

```math
f(a+1)-f(a)=\frac{252-3a}{5}(6/5)^a-6>0
\qquad(0\le a\le17).
```

Consequently, using the already checked exact comparison
$3\cdot6^{18}<80\cdot5^{18}$,

```math
L_A<U_A(18,12)
<216(80/3-1)-162=5382.
```

But $3a+2b\le60+a$, so

```math
L_A\ge5476-(60+a)\ge5398.
```

These inequalities are incompatible.

### Case B: a at least 19

Then $b\le11$. $U_B(a,b)$ increases with $a$, so replace $a$ by
$30-b$. For $g(b)=U_B(30-b,b)$,

```math
g(b+1)-g(b)=\frac{12023-360b}{95}(24/19)^b+\frac{48}{5}>0
\qquad(0\le b\le10).
```

The exact comparison $2\cdot24^{11}<27\cdot19^{11}$ is correct.
At $(a,b)=(19,11)$ it gives

```math
L_B<U_B(19,11)
<\frac{9791}{2}-\frac{264}{5}
=\frac{48427}{10}=4842.7.
```

Meanwhile, $3a+2b\le3(a+b)\le90$, so

```math
L_B\ge4980-90=4890.
```

This also contradicts the capacity. The two cases cover every
representation with $a+b\le30$. A minimum-rooted target therefore
requires at least 31 periodic fragments.

## 5. Reviewed cut transfer and exchange corollaries

The reviewed outline uses only the existing one-cut transfer: moving an
arbitrary displayed cut to the actual minimum splits at most one fragment.
Thus a target with at most 29 fragments at any displayed cut would have
at most 30 at its minimum, impossible. Every displayed cut needs at least
30 fragments.

Starting with the two baseline fragments, six successive interval exchanges
produce at most $2+4\cdot6=26$ displayed fragments, or at most 27 after
rerooting. This entire class is excluded. The exchange definition and
current-partition accounting remain those independently reviewed in
Entries 1–2: unequal lengths and weights are allowed, as are successive
supports that overlap or nest relative to earlier moves.

Seven exchanges produce at most 30 fragments. The present argument excludes
them if their resulting displayed root is the actual minimum. At an
arbitrary displayed root, rerooting could instead produce 31, so this
outline alone does not reject the entire seven-exchange class. No later
optimization of that circular-cut step is accepted in this artifact.

For a nonintegrality formulation on the original row, the already reviewed
Entry 2 transfer remains applicable: each exchanged word has positive
rational fixed point $\rho/D$; an integer fixed point forces native
execution; and a repetition factor would divide both 10456 and 6597,
forcing least period 10456. The applicable target contradiction can then
be used with its actual cut hypothesis retained.

## 6. Joint resource interpretation and strongest-prior scope

The row counts force both assigned lengths to be large. The forward and
backward native capacities constrain them using the same allocation
$(a,b)$ on the same connected cycle. This is a genuine joint demand–capacity
argument, not a sum of independent endpoint penalties. Its cross-dependence
through the other fragment type's possible remainders is retained in both
envelopes.

The new global count and six-exchange consequence strengthen and absorb
Entry 2's weaker global count and five-exchange consequence. The earlier
proof remains a valid historical checkpoint. This does not automatically
absorb Entry 1's fixed-ONYX-middle result: that result has a finite-path
quantifier, and its retained head and tail may themselves contain many
fragments.

The result applies in both low/high-minimum and proper/full-period
first-hit sectors through SRNP-R2. It does not cap every state by the
minimum cap. Arbitrary target words may require many fragments; no
full-row exclusion, sufficiency of a larger move count, or universal
noncooperation of repairs is established. These capacities are not added
to A4's aligned-block count as separate scalar charges.

## 7. Delivered-text read-back — pending at this checkpoint

The source for the acceptance above is the parent-provided proof outline,
not a saved Entry 6 revision. A later append to this review should identify
the exact delivered Entry 6 bytes and record whether their hypotheses,
formulas, cut counts and conclusions match the accepted outline. No
prospective approval of changed mathematics or the separately challenged
circular-cut extension is implied.

## 8. Exact delivered Entry 6 read-back — ACCEPT

The local [TOPAZ2/02 work file](../2026-10-31-sr02-TOPAZ2-02-work.md) was
read from the heading `## Entry 6 — One cycle must supply both A length and
B length` through the end of section 6.6. The exact reviewed section has
**9,057 UTF-8 bytes**, beginning at `## Entry 6 —`, with SHA-256:

```text
e526dcd346d85c1c2ed685efb01584309e66dafc7d377f349bfdfc9ca3e77cf1
```

The section ended at the then-current file end. Its byte count and digest
identify the reviewed prefix from that heading if later work is appended.
No whole-file header hash is required to reuse the review. This is a local
source snapshot, not a claim of remote delivery. Entry 7 or later work is
outside this read-back.

### 8.1 Match to the accepted outline

Sections 6.1–6.5 match the accepted outline. In particular, the delivered
text keeps one fixed labeling in both bounds, the right-end decomposition
and its potentially different rotation, the strict positivity of the
backward gate, both exact recurrence solutions, both monotonicity checks,
the actual-minimum count of 31, and the one-extra-fragment rerooting
allowance. It states six-exchange exclusion at any displayed root and
seven-exchange exclusion only at a minimum-aligned displayed root. The
positive-integer-fixed-point transfer retains native execution and the
coprime-row least-period argument.

The stronger source comparison in section 6.6 also matches this review:
Entry 2's weaker global result is absorbed, Entry 1's selected finite-path
scope is not automatically absorbed, and no A4 edit count or other
independent charge is added. No mathematical correction to sections
6.1–6.5 is required.

### 8.2 Added 31-fragment relaxation allocation — ACCEPT at its stated scope

Section 6.6 adds the assignment

```math
a=19,\quad b=12,\quad \varepsilon=0,
\quad L_A=5476,\quad L_B=4980.
```

It satisfies the aggregate density equations and has $a+b=31$.
The two additional lower estimates check analytically.

First, $(6/5)^5>12/5$ and $(6/5)^4>2$, so

```math
(6/5)^{19}> (12/5)^3\cdot2=3456/125.
```

Substitution into the reviewed A envelope gives

```math
U_A(19,12)
>216\left(\frac{3456}{125}-1\right)-171
=\frac{698121}{125}>5476.
```

Second, $2\cdot24^4>5\cdot19^4$ implies $(24/19)^4>5/2$.
Cubing gives $(24/19)^{12}>125/8$, and therefore

```math
U_B(19,12)
>\frac{9791}{25}\left(\frac{125}{8}-1\right)-\frac{288}{5}
=\frac{1134027}{200}>4980.
```

The positive full-period partitions exist: $L_A/4=1369$ A periods can
be divided among 19 nonempty pieces, and $L_B/2=2490$ B periods among
12 nonempty pieces. Such a literal partition can be nonminimal; nothing
in this feasibility check asserts minimal fragment count.

The source correctly calls this an assignment in the **aggregate
relaxation**. It is not native attainment, a fixed-point witness, sharpness
of the number 31, or a word passing the inequalities under every possible
fragment representation. Nor does it rule out further restrictions on
the same cycle that eliminate such assignments. The added paragraph is
accepted with exactly these limits.

### 8.3 Final delivered-text disposition

**ACCEPT** the exact Entry 6 snapshot, including the new section 6.6
relaxation estimates. The outline's independent review is reused, and
the added arithmetic and quantifiers have received this independent
semantic delta check. No research execution or new mathematical
coauthorship resulted. No later circular-cut improvement or arbitrary-root
seven-exchange theorem is prospectively certified.
