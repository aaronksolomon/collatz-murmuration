# Independent A/B lattice and odd-run-parity review

Date: **2026-10-30**, America/Los_Angeles.
Reviewer: internal task **`/root/repair_review`**, supporting TOPAZ2.
Reviewed objects: the A/B-reordering lemma supplied by `repair_theory`, and
TOPAZ2's subsequent extension to isolated zeros and odd-length maximal odd
runs, restated precisely below.
Status: **ACCEPT the analytic implications and the two low-minimum applications
at the stated domains**, reusing the separately authored static checks in
[run-parity-review.md](run-parity-review.md) and
[independent-run-parity.json](independent-run-parity.json). This reviewer
inspected that evidence and ran no such check.
No remote edits, new numerical search, canonical adoption or full-row exclusion.

**Independence is per claim.** This reviewer did not coauthor either the
A/B-reordering lemma or TOPAZ2's broader odd-run-parity generalization.
The reviewer contributed to the earlier fixed-regional-block E64 composition
in [analytic-review.md](analytic-review.md), but that is a different claim.
The present review does not transfer that earlier composition's root envelope
or its authorship status to arbitrary block reorderings.

## 1. Sources and exact target

Use the common row $(n,u,z)=(10456,6597,3859)$ and
$D=2^{10456}-3^{6597}>0$.
The reviewed source is
[SRNP](../../../../direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md),
Git blob `94c51247dee8be2cc1463d585cac57c8612497fb`, particularly R2's
$605\le m\le c\le960407$ and R4's low-minimum proper-hit exclusion.
The complete adopted E64 set is in its
[independent receipt](../../sr01/2026-10-24-sr01-AGATE1-06-files/peer-gap-receipt.json),
Git blob `9472ec3c754365fe9c0eee1031b03d1dbf0d1868`.

No convergence basin, external period floor, minimum-count floor, prime-$D$
assumption or generic neutral-source premise is used. In a native return on
this coprime row, least period is automatically $n$: any smaller repeated
native period would make both $n$ and $u$ divisible by its repetition count.

## 2. Arbitrary cyclic orderings of the A/B block multiset

The class consists of arbitrary orderings, read cyclically, of exactly 1369
copies of $A=1110$ and 2490 copies of $B=10$. It is not restricted to a cyclic
rotation of the single word $A^{1369}B^{2490}$. Assume one native positive
integer cycle in this class, with actual numerical minimum $m>1$.

### 2.1 Root transfer to a block boundary — ACCEPT

For positive inputs, every odd shortcut step strictly increases its input.
Within an $A$ block its odd intermediates exceed its entrance, and its
endpoint also exceeds that entrance:

```math
T_A(x)-x=\frac{11x+19}{16}>0.
```

Within a $B$ block its odd intermediate exceeds its entrance, while for
$x>1$ its endpoint is smaller than its entrance. Thus a global minimum is
attained at a block boundary. It is **followed by $A$**, since a following
$B$ would immediately produce a smaller block endpoint. It is preceded by
$B$, since a preceding $A$ would have a smaller entrance.

Cyclic rotation by whole blocks preserves the arbitrary-order A/B class.
This is a licensed minimum-root transfer; it does not assert the corresponding
transfer for the earlier fixed regional block class.

### 2.2 Integral block lattice — ACCEPT

Put $x=1+30v$ at block boundaries. Exact substitution gives the transformed maps

```math
v\xmapsto{A}\frac{27v+1}{16},\qquad
v\xmapsto{B}\frac{3v}{4}.
```

For a full word their composition is

```math
v\longmapsto\frac{3^{6597}v+R}{2^{10456}},
\qquad R\in\mathbb Z.
```

Closure gives $Dv=R$. Since $x$ is integral, the reduced denominator of
$v=(x-1)/30$ divides 30. But $\gcd(D,30)=1$: $D$ is odd and prime to
three, while $10456=0\bmod4$ and $6597=1\bmod4$ give
$D=1-3=3\bmod5$. Therefore $v$ is an integer. Equivalently,
$D(x-1)=30R$ and coprimality force $30\mid x-1$.

The argument applies at every block rotation, so **every block entrance is
$1\bmod30$**. This is a necessary consequence of the same exact return and
the restricted grammar, not a second independent full-determinant budget.

At the minimum, the next block is $A$ and its endpoint has integral $v$;
therefore $27v_m+1=0\bmod16$, or $v_m=13\bmod16$.
The previous block is $B$, so its integral predecessor gives $3\mid v_m$.
Combining them yields

```math
v_m=45\pmod{48},\qquad
m=1351\pmod{1440}.
```

### 2.3 Terminal B-run bounds — ACCEPT

Let $s\ge1$ be the maximal terminal run of $B$ blocks before $m$.
Native integer endpoints in the transformed coordinate give

```math
v_m=3^s t,\qquad v_{\mathrm{before}}=4^s t,
\qquad t\in\mathbb Z_{>0}.
```

Because $v_m=13\bmod16$, the least possible positive residue of $t$ is

| $s\bmod4$ | 1 | 2 | 3 | 0 |
|---|---:|---:|---:|---:|
| $[13\cdot3^{-s}]_{16}$ | 15 | 5 | 7 | 13 |

Writing this residue as $\ell_s$,

```math
m\ge1+30\cdot3^s\ell_s.
```

The products $3^s\ell_s$ are nondecreasing: their successive transition
factors, repeated every four steps, are $1$, $21/5$, $39/7$ and $45/13$.
The global root cap gives $v_m\le32013$. At $s=8$ the lower bound is
$3^8\cdot13=85293$, so $s\le7$. The low cap $m\le68052$ gives
$v_m\le2268$. At $s=5$ the lower bound is $3^5\cdot15=3645$, so
$s\le4$ there. These are necessary bounds, not attained cycle parameters.

The value $s=1$ is impossible. By maximality of this terminal $B$ run, its
previous block is $A$, and

```math
T_B(T_A(x))=\frac{81x+73}{64}>x
```

for every positive $x$. This two-block segment cannot send an earlier
cycle state $x\ge m$ to the numerical minimum $m$. Thus

```math
2\le s\le7\quad\text{globally},\qquad
2\le s\le4\quad\text{when }m\le68052.
```

### 2.4 Initial A-run bound — ACCEPT

Let $r\ge1$ be the initial run of $A$ blocks after $m$. In transformed
coordinates,

```math
11T_A^r(v_m)+1=(27/16)^r(11v_m+1),
```

where $T_A$ in this display denotes $(27v+1)/16$.
Native integrality implies $16^r\mid11v_m+1>0$. Since
$v_m\le32013$, one has $11v_m+1\le352144<16^5$, giving $r\le4$.

If $r=4$, write $11v_m+1=65536k$ with $1\le k\le5$.
Reduction modulo 11 gives $9k=1\bmod11$, so the only possible $k$ in
that interval is 5. It gives $v_m=29789$, which is not divisible by three,
contradicting the preceding-$B$ condition. Therefore

```math
1\le r\le3.
```

### 2.5 Low-minimum E64 implication — ACCEPT with independent static evidence

If $m\le68052$, SRNP-R4 supplies full-period first hit, so the actual minimum
belongs to the adopted E64 set. The lattice condition then requires

```math
m\in E_{64}\cap\{x:x=1351\pmod{1440}\}.
```

The separately authored static review proves this intersection empty on
the complete accepted 70-entry E64 set. Therefore the entire A/B-reordering
class is excluded in this low-minimum sector. This reviewer reuses that
independent arithmetic; no intersection computation was run in this review.
Section 3's broader predicate subsumes this application.

For arbitrary ordering, the earlier $5457$ fixed-region comparator is not
available. The high-minimum sector is therefore not excluded by this E64
argument. The lattice and run bounds remain necessary conditions there.

## 3. Broader grammar: isolated zeros and odd maximal odd runs

This claim is TOPAZ2's generalization. The reviewer is a noncoauthor of its
analytic construction and implication.

Assume a target cycle whose cyclic parity word has no adjacent $00$ and
whose every maximal run of odd source inputs has positive odd length.
Because each zero is isolated and both symbols occur, the word decomposes
cyclically into exactly $z=3859$ blocks $1^r0$, with each $r$ odd.

### 3.1 Modulo-five and modulo-three transfer — ACCEPT

For any such block,

```math
T_{1^r0}(x)
=\frac12\left[(3/2)^r(x+1)-1\right].
```

Modulo five, $3/2=-1$. Since $r$ is odd,

```math
T_{1^r0}(x)=-x/2-1=2x-1\pmod5.
```

Thus every block induces the same affine map $f(x)=1+2(x-1)$ modulo five.
After $z=3859=3\bmod4$ blocks,

```math
f^z(x)=1+2^z(x-1)=3x-2\pmod5.
```

Closure forces $x=1\bmod5$. This holds at every block boundary, either
by rotating the word or because $f$ preserves the residue 1.
The number of blocks is essential: this argument would not force that
residue when $z=0\bmod4$.

Modulo three, the endpoint of any $1^r0$ block with $r\ge1$ is

```math
-\frac12=1\pmod3.
```

Every next block entrance is odd, by the isolated-zero hypothesis. Hence
all block entrances are simultaneously odd, $1\bmod3$ and $1\bmod5$,
so are **$1\bmod30$**.

### 3.2 The exact run length at the numerical minimum — ACCEPT

The actual minimum $m$ cannot be even, since its next state would be $m/2$.
Its preceding source cannot be odd, since an odd shortcut step strictly
increases every positive input. Thus the minimum is the first odd input of
a maximal odd run, and therefore a block boundary in this grammar.

For positive odd $m$,

```math
T_1^j(m)+1=\frac{3^j(m+1)}{2^j}.
```

If $q=\nu_2(m+1)$, every $j<q$ gives an odd state, whereas $j=q$ gives
an even state. Therefore the maximal initial run of odd source inputs has
length **exactly** $\nu_2(m+1)$. Positivity excludes the exceptional
$m=-1$ case of an infinite odd run. The hypothesis that every maximal odd
run has odd length consequently gives

```math
m=1\pmod{30},\qquad \nu_2(m+1)\text{ is odd}.
```

### 3.3 Low-minimum pattern implication — ACCEPT with independent static evidence

On the low sector $m\le68052$, SRNP-R4 again puts the actual minimum in E64.
The broader grammar would require

```math
m\in E_{64}\cap
\{x:x=1\pmod{30},\ \nu_2(x+1)\text{ is odd}\}.
```

The independent static review proves this intersection empty. Its complete
$1\bmod30$ subset consists of

| $m$ | $\nu_2(m+1)$ |
|---:|---:|
| 4591 | 4 |
| 24091 | 2 |
| 41791 | 6 |
| 50971 | 2 |
| 54271 | 10 |
| 54511 | 4 |

All six valuations are even. Every low-minimum target therefore satisfies
the precise cyclic disjunction

```math
\text{the cyclic word contains }00,
\quad\text{or some maximal odd run has even length}.
```

This is the negation of the stated grammar, not a stronger restriction on
all zero spacing or all odd-run lengths. Cyclic adjacency includes the
chosen root boundary. This conclusion subsumes the low-minimum A/B
reordering exclusion, because its odd runs have lengths one or three and
its zeros are isolated. Equivalently, $m=1351+1440k$ gives
$m+1=8(169+180k)$, so $\nu_2(m+1)=3$ and the A/B static predicate is
contained in the broader rejected predicate. The two emptiness claims are
not independent obstructions.

No high-minimum exclusion follows: the E64 certificate covers only its
stated interval, and no new root bound or transfer to a larger interval has
been proved. Globally the conclusion here is the conditional block-lattice
and odd-run-valuation restriction under the grammar hypotheses.

### 3.4 At least two even-length odd runs — ACCEPT

If there is no cyclic $00$, the number of maximal odd runs is exactly
$z=3859$. Let $N_{\mathrm{even}}$ be the number of those runs with even
length and $N_{\mathrm{odd}}$ the number with odd length. Reduction of the
sum of their lengths modulo two gives

```math
N_{\mathrm{odd}}=u\pmod2,
\qquad
N_{\mathrm{even}}=z-u=0\pmod2.
```

Consequently a required even-length run cannot be the only one. Combining
with §3.3 strengthens the low-minimum necessary condition to

```math
\boxed{\text{cyclic }00\text{ occurs, or there are at least two
even-length maximal odd runs}.}
```

This parity step is analytic and uses no further finite check.

## 4. A two-bit rational escape from the excluded grammar — ACCEPT

This construction and its bounds were supplied by TOPAZ2; the reviewer did
not coauthor them. Use the SRAT-R3 baseline word
$W_0=A^{1369}B^{2490}$, its positive rational minimum $X_0$, and its local
$\eta=2^{10456}/3^{6597}-1$. The exact imported bounds and formula are in
[SRAT](../../../../direct-exclusion/actual-orbit-packing/results/SR01-attainment-results.md),
Git blob `dda26f5427b55aac9c179a15e02db4944cf015a2`.

Swap the source bits at zero-based indices 3 and 4. The first eight bits
change from $11101110$ to $11110110$. Their maximal odd-run lengths become
4 and 2; all remaining odd runs still have length 3 or 1. The word has no
cyclic $00$ and has exactly two even-length maximal odd runs. It differs
from $W_0$ in exactly two physical bits and retains the same total counts.

Only the prefix at boundary 4 changes its odd count, by adding one odd
source. Its determinant therefore decreases by 1054. Every other prefix
determinant is unchanged. All proper determinant values remain strictly
negative, so the full-period first hit, seam avoidance and unique displayed
rational minimum follow exactly as for the baseline. No claim about a
native integer root is supplied by this reasoning.

For an adjacent replacement $01\to10$ at position 3, there are three
preceding odd inputs and $u-4$ following ones. The replacement decreases
the pair's affine output by $1/4$. Propagating that change through the
same suffix and multiplying by the full denominator gives

```math
\rho(W')-\rho(W_0)=-2^3\,3^{u-4},
\qquad
X'=X_0-\frac{8}{81\eta}.
```

Both the sign and the ternary exponent are correct. SRAT-R3 proves
$1-(1+\eta)(3/4)^{2490}>3/4$, $0<\eta<2/665$, and
$X_0=1+[30/(11\eta)][1-(1+\eta)(3/4)^{2490}]$. Therefore

```math
X'>1+\frac{45/22-8/81}{\eta}
=1+\frac{3469}{1782\eta}
>1+\frac{2306885}{3564}>605.
```

Also $X'<X_0<68052$. Thus this same repaired word pays positive rational
exact return, a true minimum in the low interval, full-period first hit,
no zero seam, no $00$, and exactly two even-length odd runs.

It escapes the newly rejected odd-run-parity grammar by a two-bit change
while retaining those rational geometric conditions. No ordinary integer
attachment, native integer full itinerary, or integer return is asserted.
The result shows that the new necessary pattern alone does not
supply an increasing repair cost; no unrestricted or asymptotic repair-cost
law is proved or refuted.

## 5. Final dispositions and evidence boundary

| Unit | Verdict and limitation |
|---|---|
| A/B minimum occurs at a block boundary | ACCEPT; arbitrary cyclic block order is preserved by rerooting. |
| Integral transformed coordinate and $m=1351\bmod1440$ | ACCEPT; exact necessary consequence of same-word closure and grammar. |
| Terminal $B$ bounds and initial $A$ bound | ACCEPT; necessary parameters, no attained cycle asserted. |
| Low A/B exclusion | ACCEPT with independent static E64 evidence; subsumed by the broader run-parity predicate. |
| General odd-run block action modulo five | ACCEPT; uses odd run length and exactly $z=3859$ isolated zeros. |
| $\nu_2(m+1)$ equals the initial odd-run length | ACCEPT; the root is the actual positive numerical minimum. |
| Low-minimum $00$/even-odd-run disjunction | ACCEPT with independent static E64 evidence. |
| At least two even-length odd runs when there is no $00$ | ACCEPT by parity of $u$ and $z$. |
| Two-bit rational escape and numerator/root change | ACCEPT; same-word rational geometry, no ordinary integer attachment. |
| High-minimum exclusion or reuse of the $5457$ envelope | NOT ESTABLISHED; the envelope is not transported to arbitrary block order. |
| Full SR02 target exclusion | NOT ESTABLISHED. |

The existing E64 source is a shared accepted prior, not an independently
recomputed certificate in this review. The separately authored static review
reports `PASS_INDEPENDENT_STATIC_PREDICATES` and preserves both empty
intersections, the six valuation controls and the fixed endpoint scalars.
It explicitly qualifies the local source copy as JSON-identical to the pinned
receipt with one extra final newline; this file does not claim byte identity.
The analytic transfer and independent static evidence together support the
scoped low-sector applications. These deductions do not authorize further
row, height, grammar or trajectory expansion.
