# TOPAZ2/01 analytic review and strongest-prior disposition

Date: **2026-10-30**, America/Los_Angeles.
Reviewer: internal task **`/root/repair_review`**, supporting TOPAZ2; no separate
SR02 identity was claimed and no remote file was edited.
Reviewed object: [TOPAZ2/01](../2026-10-30-sr02-TOPAZ2-01-work.md), Entries 1–3,
with equations (T2-1)–(T2-10) and the explicitly stated repair classes.
Status: **ACCEPT the analytic implications in Entries 1–3 at their stated
domains. The stronger prior composition in §5 arose in this review and requires
an additional independent review.** No canonical adoption or full-row exclusion.

**Independence and authorship.** This reviewer did not coauthor the Entry 1
endpoint bounds, Entry 2 run bounds and greedy calculation, or Entry 3 rational
family, root bound and head-certificate interface. The reviewer supplied the
strongest-prior composition in §5; that composition is therefore a material
contribution to the resulting combined claim. This file is not its independent
review. TOPAZ2's own validation of that observation is also not independent of
authorship. A different noncoauthor must review the composition.

**Execution boundary.** This review inspected source text, the saved producer
receipt and the separately authored [finite review](review.md). It ran no
research calculation, trajectory search, widened grammar check or new E64
certificate. Numerical endpoint thresholds and greedy schedules are covered
by the independent finite checker and receipt, not by an asserted rerun here.
No widened head computation is needed for the fixed minimum-rooted blockwise
class: the existing E64 certificate already supplies its required coverage.

## 1. Exact sources and comparison boundary

| Source | Inspected revision and use |
|---|---|
| [SRNP results](../../../../direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md) | Git blob `94c51247dee8be2cc1463d585cac57c8612497fb`; common context, R1 first-hit caps, R2 root/residue caps, R3 E64, R4 proper-hit exclusion and R5 H1 scope. |
| [SRAT results](../../../../direct-exclusion/actual-orbit-packing/results/SR01-attainment-results.md) | Git blob `dda26f5427b55aac9c179a15e02db4944cf015a2`; affine identities, baseline rational control, exact detuning bounds and integer-attachment distinction. |
| [Accepted E64 receipt](../../sr01/2026-10-24-sr01-AGATE1-06-files/peer-gap-receipt.json) | Git blob `9472ec3c754365fe9c0eee1031b03d1dbf0d1868`; complete adopted 70-member set, not a new enumeration. |
| [JASPER1/01](../../sr01/2026-10-27-sr01-JASPER1-01-work.md) | Git blob `14ec8b3742c92145ac583fb420745aa40a9eaaea`; four-site rational repair and projected factor-11 control. |
| [TOPAZ1/12](../../sr01/2026-10-27-sr01-TOPAZ1-12-rev.md) | Independent review of the specified JASPER J1 family and conditional J2 construction; their rational and projected-modulus boundaries are retained. |

The comparison is against these inspected repository sources. No external
novelty claim or exhaustive repository-wide novelty search is asserted.

## 2. Entry 1 — Endpoint extent and unchanged-tail bounds

### 2.1 Terminal tail — ACCEPT

Use the local words $A=1110$, $B=10$, with

```math
T_A(x)=\frac{27x+19}{16},\qquad
T_B(x)=1+\frac34(x-1).
```

If an actual integer tail $B^\ell$ returns from $v$ to the numerical minimum
$m>1$, then

```math
4^\ell(m-1)=3^\ell(v-1).
```

Coprimality gives $m=1+3^\ell t$, $v=1+4^\ell t$, for an integer $t>0$.
A nontrivial positive numerical minimum is odd and cannot be $1\bmod4$,
because in that case $T^2(m)=(3m+1)/4<m$. Thus $m=3\bmod4$,
$t=2\bmod4$, and

```math
m\ge1+2\cdot3^\ell.
```

The asserted consequences $\ell\le11$ at $m\le960407$ and $\ell\le9$
at $m\le68052$ are correct: the next lower bounds are respectively
$1062883$ and $118099$. This remains valid under arbitrary earlier repairs,
but it does not count changed bits; one appropriately placed change can
interrupt the terminal run.

### 2.2 Arbitrary separately count-preserving endpoint replacements — ACCEPT

Let

```math
w=H A^{a_0-r}B^{b_0-s}J,
\qquad |H|=4r,\quad\operatorname{wt}(H)=3r,
\qquad |J|=2s,\quad\operatorname{wt}(J)=s,
```

with positive $a_0,b_0$, $0\le r<a_0$, $0\le s<b_0$. Assume this same
word is a native positive integer return rooted at its numerical minimum
$1<m\le M$, with first coefficient contraction only at the full endpoint.

Write $x=T_H(m)$. If $p_t$ is the zero-based position of the $t$th odd
source in $H$, the full-first-hit hypothesis gives $2^{p_t}\le3^t$.
The $t=0$ case is $p_0=0$; every later comparison uses a proper prefix.
Consequently

```math
\frac{\rho(H)}{3^{3r}}
=\sum_{t=0}^{3r-1}\frac{2^{p_t}}{3^{t+1}}\le r,
\qquad
x\le(27/16)^r(m+r).
```

This includes the empty-head case. The exact conjugacy

```math
11T_A^{a_0-r}(x)+19
=(27/16)^{a_0-r}(11x+19)
```

and integrality at both ends give $16^{a_0-r}\mid11x+19>0$. Therefore

```math
16^{a_0}\le11\cdot27^r(M+r)+19\cdot16^r.
```

No distant-state bound $x\le M$ was assumed; the proof transports the cap
from the actual root.

For the tail, let $v,y$ be the actual entrance and exit of $B^{b_0-s}$.
Then $v=1+4^{b_0-s}t$ and $y=1+3^{b_0-s}t$ for an integer $t$.
The minimum property gives $y\ge m>1$, so $t\ge1$. The same $y$ returns
through $J$, and $\rho(J)\ge3^s-2^s$ because its odd positions are at
least $0,1,\ldots,s-1$. Thus

```math
4^s m=3^s y+\rho(J)
\ge3^{b_0}+2\cdot3^s-2^s,
```

proving the second inequality. This tail argument does not need the
full-first-hit hypothesis; the head argument does.

**Required scope.** The two windows preserve their odd counts separately.
Transfers of odd inputs from one window to the other are outside this class.
The result bounds window extent, not actual edit count. Passing both inequalities
does not supply native attainment. Arbitrary $H,J$ can introduce seams, so the
result neither proves nor presumes seam avoidance. There is no target-covering
normal-form theorem for the retained central runs.

The exact SR02 threshold values in Entry 2.1 are independently checked in
[review.md](review.md). They are necessary extent bounds, not attained costs.

## 3. Entry 2 — Distributed block repairs and greedy reach

### 3.1 Transported run bounds — ACCEPT

Every length-four, weight-three block has map

```math
x\longmapsto\frac{27x+c}{16},\qquad c\in\{19,23,29,38\}.
```

For any preceding $k$ such blocks, with actual root $1<m\le M$,

```math
x_k\le(27/16)^k(m+38/11)-38/11.
```

An unchanged run of $a$ copies of $A$ beginning there requires
$16^a\mid11x_k+19>0$. It follows that

```math
16^{k+a}+19\cdot16^k\le27^k(11M+38).
```

For a length-two, weight-one block, the inverse map is
$x_{\mathrm{prev}}=(4x_{\mathrm{next}}-c)/3$, $c\in\{1,2\}$. Hence

```math
x_{\mathrm{prev}}-1
=\frac43(x_{\mathrm{next}}-1)+\frac{1-c}{3}
\le\frac43(x_{\mathrm{next}}-1).
```

If $y$ precedes $k$ final such blocks, $y-1\le(4/3)^k(M-1)$.
An unchanged run $B^b$ ending there gives $3^b\mid y-1$.
The numerical-minimum hypothesis supplies $y\ge m>1$, so

```math
3^{k+b}\le4^k(M-1).
```

These inequalities keep the same actual itinerary. Arbitrary preceding or
following replacements are allowed within the stated block alphabets.

### 3.2 Greedy maximality — ACCEPT

Let $g(k)$ be the greatest nonnegative integer run length admitted by the
relevant inequality. In the forward direction its threshold is
$16^{g(k)}+19\le(27/16)^k(11M+38)$; in the backward direction it is
$3^{g(k)}\le(4/3)^k(M-1)$. Both capacities are nondecreasing in $k$.

Put $K_0=0$, $K_{i+1}=K_i+g(K_i)+1$. If an actual placement has processed
$k_i$ blocks after $i$ changes, its next unchanged run followed by a changed
block ends by $k_i+g(k_i)+1$. Monotonicity therefore proves by induction
$k_i\le K_i$. Its final unchanged run gives total reach at most

```math
K_R+g(K_R)
```

after $R$ changes. This is a rigorous upper bound on every change placement,
not a heuristic and not a claim of native attainability of the greedy schedule.

The independent finite reviewer checked the schedules and the reported
$(21,16)$, $(22,17)$ and $(23,18)$ changed-block lower bounds at caps
$960407$, $68052$ and $4092$. The two regions are disjoint, and each changed
fixed-weight binary block changes at least two bits, so the reported summed
Hamming lower bounds follow as necessary implications.

**Disposition after §5.** The inequalities and greedy argument remain valid
general reusable corollaries of the repetition gates. For the particular
minimum-rooted SR02 block class, they are subsumed by complete class exclusion
using existing E64 coverage. They are not new independent restrictions on the
full target and should not be advertised as the class's strongest remaining
integer obstruction.

## 4. Entry 3 — Uniform rational repair geometry and the head interface

### 4.1 Geometry of the entire two-choice family — ACCEPT

Let the first 1369 blocks independently be $A=1110$ or $A'=1101$, and
the last 2490 blocks be $B=10$ or $B'=01$, with the final two fixed to $B$.
All words have the same $(n,u)=(10456,6597)$.

An odd input changes $d_j=665j-1054a_j$ by $-389$, and an even input by
$665$. The relative values in the two first-region blocks are

```math
A:\ (-389,-778,-1167,-502),\qquad
A':\ (-389,-778,-113,-502).
```

Every proper first-region prefix is negative. Both tail blocks raise their
endpoint by 276. The latest permitted $B'$ is third-last; its entrance is
$2-3\cdot276=-826$ and its midpoint is $-161$. Earlier changed midpoints
are smaller, while the final two $B$ blocks keep all proper levels negative.
The final determinant is 2. In particular the family avoids $[-4,0]$ at
proper boundaries.

The imported $1054/665<\log_2 3$ turns strict negative determinant into a
coefficient greater than one at every nonempty proper prefix. At the positive
rational fixed root, every proper phase is therefore strictly larger than the
root. This proves its unique displayed numerical minimum directly; no G1
minimum/canonical transfer is used.

### 4.2 Uniform root bound — ACCEPT

The two four-bit maps have numerators 19 and 23, and the two tail maps have
numerators 1 and 2. All permitted words share the full linear coefficient.
Their affine constants, and therefore their fixed roots, are monotone in
the block offsets. The all-minimal choices give the SRAT-R3 root $>605$.

Using the SRAT-local abbreviation $\eta=2^{10456}/3^{6597}-1$, the all-maximal
$A'/B'$ comparator has fixed root

```math
2+\frac{45}{11\eta}
\left[1-(1+\eta)(3/4)^{2490}\right]
<2+\frac{45000}{11}<4093.
```

The comparator is used only as an affine-numerator bound; it need not belong
to the last-two-$B$ family or share its minimum geometry. Every actual family
member has root in $(605,4093)$, rational exact return, full-period first hit
and no proper zero seam, regardless of the number of changed choices.
No growing rational-height cost is established or required.

### 4.3 Complete six-head implication — ACCEPT, with separate finite evidence

An integral rational fixed root must follow its native word: a wrong branch
would introduce an uncancellable power of two in a denominator and could not
return to the integral root. It would satisfy $605\le m\le4092$,
$m=3\bmod4$ and $3\nmid m$, and its first six blocks would lie in
$\{1110,1101\}^6$.

The independent [finite review](review.md) proves complete rejection by
eight inverse cylinders at depth three and the five admitted native
continuations, each failing by block six. This analytic review accepts the
logical composition of that certificate with the family bounds; it does not
claim to have independently rerun its arithmetic. The failed native heads
are genuine local repairs followed by later grammar failures.

The certificate alone excludes only that two-choice head language. Its
three-weight exits $1011$ and $0111$ do not themselves exclude the broader
block alphabet. Section 5 supplies a distinct, stronger prior composition
for the entire minimum-rooted blockwise family.

### 4.4 Strongest-prior comparison

JASPER1's reviewed J1 changes four specified early tail sites while retaining
the original head. Entry 3 extends the rational geometry to arbitrary choices
through both regions, with a coarser uniform root interval. Its factor-11
saturation already occurs in the included JASPER subfamily; no new modular
achievement follows merely from enlarging the family.

SRNP-R5 concerns a different height-one language. The original $A^{1369}B^{2490}$
control itself has $p_8=10$ and $\lfloor8\log_2 3\rfloor=12$, so is outside H1.
However E64, composed with the uniform root envelope, is a stronger licensed
comparison than either H1 or a newly extended head census.

## 5. Strongest-prior composition — complete fixed-class exclusion

**Authorship/status:** this observation originated with this reviewer and
was checked by TOPAZ2 against the same accepted source. It is a coauthored
candidate composition, not independently accepted by this file. A different
noncoauthor review is required.

### 5.1 Domain and uniform comparator

The domain is the complete **minimum-rooted** blockwise count-preserving
class: first 1369 length-four blocks each of weight three, followed by 2490
length-two blocks each of weight one, forming one native positive integer
return whose displayed root is its actual numerical minimum.

The maximum block maps are

```math
T_{4,\max}(x)=\frac{27x+38}{16},\qquad
T_{2,\max}(x)=\frac{3x+2}{4}.
```

Each is exactly twice its original $A/B$ counterpart evaluated at $x/2$.
Consequently the fixed root of the all-maximal composition is exactly twice
the baseline SRAT-R3 fixed root. In particular it equals

```math
2+\frac{60}{11\eta}
\left[1-(1+\eta)(3/4)^{2490}\right]
<2+\frac{60000}{11}<5457.
```

All allowed words share the full coefficient, and their offsets are bounded
by the maximal offsets. Hence every hypothetical native member's displayed
minimum satisfies $605\le m\le5456$. The lower bound follows either from
the all-minimal SRAT control or the target's licensed SRNP-R2 bound.

### 5.2 Existing E64 coverage completes rejection

The word has coprime counts $(10456,6597)$, so a native return has least
period 10456: a smaller repeating period would make both counts divisible
by its repetition multiplicity. Thus the SRNP target hypotheses apply.

Because $m\le5456<68052$, SRNP-R4 excludes a proper first hit. The actual
minimum therefore expands through 64, has its native residues, and lies
in the complete E64 domain. The accepted receipt supplies exactly these
members at or below 5456:

```math
703,\quad1055,\quad1583,\quad2111,\quad4255,\quad4591.
```

The next member is 6383. Every displayed candidate is $15\bmod16$, so its
first four native source inputs are $1111$. This contradicts the required
weight-three first block.

This uses the already adopted E64 certificate and its coverage, not a fresh
survivor list, a new basin assumption or an expanded computation. The
two-choice family of Entry 3 is included, so its independent six-head
certificate is a shorter-history alternative to this strongest-prior route.

### 5.3 Essential root and coverage restrictions

The numerical-minimum hypothesis is essential. It licenses SRNP-R4 and
the root's E64 membership. An arbitrary rooted rational or native profile
cannot be moved to its numerical minimum while silently preserving the
fixed regional block alphabet: that rotation may destroy the stipulated
1369-four-bit/2490-two-bit decomposition. No unrestricted cyclic-rotation
coverage statement follows.

No target-wide inclusion in this repair class is proved. The conclusion is
a complete exclusion of the declared class, not of the target row. It does
not say that arbitrary globally count-preserving repairs fail. In particular,
transfers of odd count across block boundaries remain outside the class.

The general repetition/transport inequalities remain reusable, but their
fixed-class cost consequences are subsumed here. No widened native-head
calculation will be run merely to rediscover this prior-based rejection.

## 6. Final review table and continuation

| Unit | Disposition |
|---|---|
| Entry 1 terminal congruence and extent bounds | ACCEPT analytically; separate window counts and actual minimum retained. |
| Entry 1 fixed numerical thresholds | Reuse the independent finite review; not rerun here. |
| Entry 2 transported run capacities and greedy maximality | ACCEPT analytically; necessary bounds, no native attainment. |
| Entry 2 fixed modified-block counts | Reuse independent finite arithmetic; subsidiary to §5 for this fixed class. |
| Entry 3 rational family, true minimum and uniform cap | ACCEPT analytically. |
| Entry 3 implication from complete six-head rejection | ACCEPT; numerical certificate independently covered by `review.md`. |
| Section 5 whole blockwise-class E64 composition | Material contribution from this reviewer; PENDING another noncoauthor's review. |
| Full SR02 target exclusion or arbitrary rerooted class | NOT ESTABLISHED. |
| External novelty, canonical adoption or Codex reproduction | NOT CLAIMED. |

The exact surviving repair freedom is to transfer odd inputs across the old
block boundaries while retaining a common native root and the same full
return conditions. Merely increasing the number of within-block permutations
cannot repair the first-block contradiction in the declared minimum-rooted
class. This is a local research discriminator, not a change to the SR02 mission
or an authorization for a new numerical search.
