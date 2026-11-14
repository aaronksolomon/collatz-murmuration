# Independent review — JASPER's terminal-minimum capacity and rank feedback

Reviewer: `/root/rewrite_review`, independent noncoauthor semantic reviewer
supporting QUARTZ3's second SR03 wave. Date: **2026-11-13,
America/Los_Angeles (2026-11-14 UTC)**.

**Verdict: ACCEPT** JASPER3/02 §§2–3 at remote Git blob
`6e69a16dfa3d354d45a5639a58ee939498882101`, with the provenance detail and
scope restrictions below. The finite terminal-filtered capacity, common-phase
crossing error, same-minimum canonical feedback and conditional smallest-count
episode conclusions are valid. No mathematical correction is required.

This is independent analytic review, not material authorship, canonical
adoption, computational verification or an external novelty certificate.
No arithmetic program, residue sweep, trajectory, catalogue, census, numerical
search, formal elaboration or remote edit was performed. All finite tables
and displayed arithmetic were checked analytically. Tools were used only for
source retrieval, source/document inspection, document hashes and writing
this receipt.

## 1. Exact reviewed bytes and source cutoff

The supplied local snapshot read in full was
`source2/JASPER3-02-6e69a16.md`, with SHA256

```text
5f5e129e5f49bc61043f7ce8673c5b614c05c59115159c9382aa1528fd8c19e3
```

Its local Git-object hash is
`f6f93ccbac49801b33906f6b2ab5b2f3bc317e74`, rather than the remote pin.
This difference was investigated, not assumed harmless. I fetched the fixed
GitHub `git/blobs/6e69a16dfa3d354d45a5639a58ee939498882101` endpoint and
compared its complete returned text with the local snapshot. The 13608
characters of remote content agree exactly with the start of the 13609-character
local snapshot; the latter adds precisely one final newline. No mathematical
or other textual difference precedes it. The supplied snapshot was preserved.
Hashing the local bytes with only that extra newline removed gives the exact
remote Git blob `6e69a16dfa3d354d45a5639a58ee939498882101` and SHA256
`1ba5bea0ad0ee75634238b037f2f51710ca39e74f6a96b971abe2507e270f35c`.

The acceptance therefore applies to the stated remote revision's actual
mathematics, not merely a similarly named local file. It does not cover
future JASPER edits, subsequent connector refinements or a changed summary
assembled elsewhere.

| Inspected source | Exact remote Git blob / provenance | Role |
|---|---|---|
| JASPER3/02 work, §§2–3 | `6e69a16dfa3d354d45a5639a58ee939498882101`; fixed-blob endpoint fetched and full text compared as above | Actual reviewed claim and calibration. |
| Adopted SRBC common context, R1/R2 and proofs | `9c3d650e8454f42145fe9bde22e4ec238c443243` | Same band map, at most $b+1$ word cells, disjoint images, odd-terminal cylinder, canonical slots and charge. Local snapshot's Git hash matches exactly. |
| JASPER3/02 `terminal_capacity_contribution.md` | `aceebfa96111ba560e3ad8c27bd120f9dd26c5ee` | Actual half-open endpoint table and arithmetic interval model, independently read and checked. |
| JASPER3/02 `prior_comparison.md` | `7a770a50ebd65fd8fef502fb622a4a6b96e55896` | Located prior predicates and claimed comparison limits; this is an authors' comparison receipt, not a proof license. |
| QUARTZ2/04 `all-height-support-source.md`, §§5–7 | `1637383cdd8f56fc4c9f50f14a4ab23fd45bec64` | Independently fetched minimum-compatible carrier and its outgoing-valuation CRT framework; comparison only. |
| AOP-R44, actual-orbit-packing results | Source pin `3376cf34eddca6cef70a22285b5576c2111df4b4`, directly read local source §R44.1–R44.2a and proof | General incoming-class/forced-successor compatibility and exact interval occupancy predecessor. |

SRBC's local snapshot is
`source2/attachment-review/SRBC-9c3d650.md`, SHA256
`e992ffce17df6f4f9f060417d02e913db7ae3e5364730bc581d3a98598e57fb0`.
Repository paths follow the links in the actual peer work; no source copy or
peer file was altered by this review.

The independently accepted JASPER3/01 scalar result remains a correct
historical result. Its open $h=890$ case is no longer the current frontier
once the stronger /02 candidate at this pin is used. No past review or frozen
text needs to be rewritten to record that change.

## 2. Domain, terminal gate and native progression

### 2.1 Exact terminal condition

**ACCEPT J32.2–J32.3.** Let $m>1$, $I=[m,2m)$, and let $y$ be a positive
odd integer in $I$. If $\nu_2(3y+1)\ge3$, then

```math
f(y)\le\frac{3y+1}{8}<\frac{6m+1}{8}<m.
```

Valuation one always gives $f(y)>m$ on the band. Valuation two gives
$f(y)\ge m$ exactly when $y\ge a=(4m-1)/3$. For $m>1$, this threshold
lies strictly inside $I$. It belongs to the upper half, including the
possible equality case $f(y)=m$. Thus the stated lower valuation set
$\{1\}$ and upper set $\{1,2\}$ are exact, rather than merely necessary
for this one-step endpoint condition.

For an actual least-period positive cycle, all its low-window starts are
distinct, and the forced next odd state after the terminal state is at least
the same actual minimum. Therefore $L_b\le N_b^+(m)$ is valid. A window
ending immediately before a high episode is included; it is not lost by
assuming that its next state stays in the low band.

### 2.2 The image step and the shared CRT phase

**ACCEPT J32.4–J32.5.** SRBC supplies a half-open real cell for each
internal exponent word, with total exponent $E$ and affine slope
$3^b/2^E$. Including terminal oddness gives one native progression
modulo $M=2^{E+1}$, so its forced images have the common step

```math
Q=M\frac{3^b}{2^E}=2\cdot3^b.
```

The source condition $3\nmid x$ removes exactly one index class modulo
three because $M$ is a unit modulo three. The terminal class $y=5\pmod8$
removes exactly one index class modulo four because $Q/2$ is odd. One CRT
translation of the integer index puts both removed classes at zero.

In that coordinate, the terminal residue at index zero is five modulo eight.
Since $Q=2\pmod4$, valuation one occurs exactly at odd indices. At index
two modulo four, the terminal residue is one modulo eight, independently
of the parity of $b$; these are precisely the additional valuation-two
possibilities in the upper region. Therefore

```math
\mathcal A=\{1,2,5,7,10,11\}\pmod{12},\qquad
\mathcal B=\{1,5,7,11\}\pmod{12}
```

are correct. Their relative phase is fixed on each progression. No separate
translation of the upper and lower patterns, or independent choice of their
endpoint witnesses, is permitted or used.

Different word cells can have different index origins. The bounds below hold
for arbitrary real interval endpoints in each cell's own normalized index,
so a common origin across distinct cells is unnecessary. The incoming source,
its forced terminal image and the threshold within a given cell always remain
the same objects.

## 3. Exact finite interval errors

### 3.1 Half-open conventions and all real endpoints

**ACCEPT J32.6.** I checked the supplied one-period table directly:

| Integer $q$ | $N_A(q)$ | $N_B(q)$ |
|---:|---:|---:|
| 0 | 0 | 0 |
| 1 | 0 | 0 |
| 2 | 1 | 1 |
| 3 | 2 | 1 |
| 4 | 2 | 1 |
| 5 | 2 | 1 |
| 6 | 3 | 2 |
| 7 | 3 | 2 |
| 8 | 4 | 3 |
| 9 | 4 | 3 |
| 10 | 4 | 3 |
| 11 | 5 | 3 |
| 12 | 6 | 4 |

At the integer endpoint itself the counted interval is $[0,q)$, so the
integer $q$ is excluded. Immediately to its right the count jumps if and
only if $q$ is in the relevant set. Between successive integers the count is
constant and its discrepancy decreases linearly with the density slope.
These observations give, for all real arguments including their periodic
extensions to negative indices,

```math
-1\le F_A(t)<1,\qquad
-\frac23\le F_B(t)<\frac23.
```

The upper endpoints are strict suprema: for example $F_A(t)$ approaches
one from the right of $t=2$ but never equals it. Thus an arbitrary half-open
interval of length $d$ has fewer than $d/2+2$ upper-pattern indices or
fewer than $d/3+4/3$ lower-pattern indices. The strict signs needed later
are preserved at integer and noninteger boundaries.

For the mixed discrepancy, $\mathcal A\setminus\mathcal B$ consists of
the two residues 2 and 10. On one period,

```math
F_B(t)-F_A(t)
=\frac t6-\#\bigl(\{2,10\}\cap[0,t)\bigr).
```

On $[0,2]$, $(2,10]$ and $(10,12]$, the removed count is respectively
zero, one and two. Its maximum is $2/3$, attained at $t=10$ with the
half-open convention. This confirms the third bound in J32.6 without
independently optimizing the two residue patterns.

### 3.2 One crossing cell

**ACCEPT J32.7.** For an index interval $[l,r)$ crossing the height
threshold at coordinate $c$, the exact count is

```math
N_B(c)-N_B(l)+N_A(r)-N_A(c).
```

The lower part excludes $c$ and the upper part includes it, as required
when the successor at the threshold equals $m$. Subtracting the two density
lengths gives

```math
F_A(r)-F_B(l)+F_B(c)-F_A(c)<1+\frac23+\frac23=\frac73.
```

The strictness follows already from $F_A(r)<1$. The example
$l=5$, $c=10$, $r=14+\epsilon$ has two lower and four upper permitted
indices, with weighted length $5/3+(4+\epsilon)/2$, so the discrepancy
is $7/3-\epsilon/2$. The constant is therefore sharp for the stated
arithmetic interval model. The proof does not assert that this interval
phase and all image-length extremes arise in an actual native word cell,
much less simultaneously in all cells.

## 4. Shared images and the finite capacity theorem

**ACCEPT J32.8.** The SRBC geometry is used at its actual scope. Its
injective, circular-order-preserving real band map partitions entrances into
at most $b+1$ half-open word cells. Each image is an interval inside the
same band, and distinct images are disjoint. Thus at most one image can
straddle the single numerical threshold $a$. A threshold in an image gap
or at a cell endpoint causes no additional crossing charge.

For $C\le b+1$ cells, every noncrossing error is strictly below two,
and the possible crossing error is strictly below $7/3$. The summed
error is therefore below $2C+1/3\le2b+7/3$. This does not charge a
crossing error for every word or give each cell a separate full-band allowance.

The image lengths below and above the threshold are bounded, respectively,
by $(m-1)/3$ and $(2m+1)/3$. Because the image step is the same
$Q=2\cdot3^b$ for all cells, the leading weighted contribution is at most

```math
\frac{m-1}{9Q}+\frac{2m+1}{6Q}
=\frac{8m+1}{36\,3^b}.
```

Combining it with the strict remainder proves

```math
N_b^+(m)<\frac{8m+1}{36\,3^b}+2b+\frac73,
\qquad
L_b\le N_b^+(m)
```

at the stated scopes. The upper bound is a finite theorem on native starts,
not an asymptotic density heuristic. It uses only the actual endpoint's
minimum-safe next state, the actual word cell and the same source's
three-unit condition. No source/terminal inventories are pooled independently.

## 5. Moderate-row feedback on the same canonical slots

### 5.1 The floor $h\ge959$

**ACCEPT §3.1.** At $b=5$, denominator $36\cdot3^5=8748$ and
error $2b+7/3=37/3$ give, using the adopted $m\le915263$,

```math
L_5<849+\frac{2945}{8748}<850.
```

The numerator check is
$8\cdot915263+1+8748(37/3)=7429997=849\cdot8748+2945$.
Since $L_5$ is an integer, $L_5\le849$. The unchanged lower capacity
$6597-6h\le L_5$ gives $h\ge958$.

If $h=958$, the lower bound is exactly 849, hence $L_5=849$.
The strict new upper bound forces

```math
8m+1>7319160,
\qquad m>914894+\frac78,
\qquad m\ge914895.
```

Therefore $c\ge m\ge914000$, where adopted SRBC already confines
clean high ranks to at most 32. At least $958-32=926$ actual high
slots are advanced. Their linear charge alone gives

```math
c<960484-604\frac{926}{12}
=913875+\frac13<m,
```

contradicting $m\le c$. This proves $h\ge959$. It does not assume
the desired high-count bound in order to choose the 926 slots. Neither the
earlier JASPER episode catalogue nor its $h\ge890$ refinement is used.

### 5.2 The cap $c\le911399$ and $L_5\le845$

**ACCEPT §3.2.** Adopted SRBC retains all orientations and gives the
proper-split bound $d\le936$. Consequently $m\ge c-936$ globally;
the other orientations have $c=m$. For $c\ge910000$, retaining the
actual minimum in the clean-high rank inequality yields

```math
s<u\log_2\frac{c+2203}{m}
\le u\log_2\frac{c+2203}{c-936}<33.
```

The proposed elementary comparison uses $\log(1+x)<x$ and
$\log2>56/81$. Its exact positive cross-product margin

```math
33\cdot56\cdot909064-6597\cdot81\cdot3139=2603649
```

checks, so the clean high ranks are at most 32. The newly proved
$h\ge959$ supplies 927 advanced high slots with distinct ranks above
32. Pricing those same slots by the source's rank inequality gives the
displayed $A_{32}(927)$.

I checked its exact margin without numerical evaluation of logarithms:

```math
604A_{32}(927)-49084=\frac{553977}{1603071}>0.
```

For example $243u=1603071$, $7\cdot927\cdot992=6437088$, and
$604(927/12)=46659$, giving precisely this difference. Hence
$c<911400$, so $c\le911399$ by integrality. The case $c<910000$
already obeys the final cap. Substitution gives

```math
L_5<845+\frac{7025}{8748}<846,
```

since $8\cdot911399+1+107892=7399085=845\cdot8748+7025$.
Thus $L_5\le845$.

Every step uses the same actual $m$, ordered canonical word, ranks and
numerator $\Delta_C$. The new estimates replace previous estimates of
that charge; they are not summed as independent losses. The conclusion is

```math
\boxed{h\ge959,\qquad m\le c\le911399,\qquad L_5\le845.}
```

This is a canonical-root and actual-minimum bound, not a cap on every state.
It excludes the old $h=890$ alternative at this candidate revision while
leaving full moderate-row exclusion unproved.

## 6. Conditional smallest-count episode statement

**ACCEPT §3.3 at its stated scope.** If $h=959$, the number of low odd
states is $6597-959=5638$. Both populations are nonempty. For $q$
maximal low episodes, cyclic alternation gives $q\le959$. The source's
exact window identity yields

```math
L_5=5638-5q+D_5^{\rm ep}
=843+5(959-q)+D_5^{\rm ep}\le845.
```

Both added terms are nonnegative integers. Thus $q=959$ and
$D_5^{\rm ep}\le2$. Every high block consequently has exactly one odd
state. This is a necessary pattern, not a native realization.

Every such high state is the successor of a low odd state $v\le2m-1$.
A valuation of two or more would not reach the high band, so the transition
has valuation one and its high endpoint is at most
$(3(2m-1)+1)/2=3m-1$. This validates the conditional odd-state cap.
It is not a cap on arbitrary future iterates, and it is not asserted as
an unrestricted shortcut-state peak bound.

The separately reviewed twelve-state low-episode cap is imported from
JASPER3/01 at its existing finite-certificate scope. This review does not
replay that certificate. It is not a dependency of the capacity theorem,
$h\ge959$, the canonical cap, $L_5\le845$, the identity
$q=959$ or the conditional high-odd-state bound.

## 7. Attribution and remaining freedom

The closest proved baseline for the new numerical estimate is adopted
**SRBC-R1 and its proof**. Its word cells, native odd-terminal modulus,
source three-unit filtering and disjoint image accounting are reused.
The updated bound retains an outgoing condition on the same last state that
the displayed older finite estimate discarded.

That condition itself is already explicit in QUARTZ2's minimum-compatible
carrier

```math
\mathcal A_m=\{x\ge m:x\text{ odd},\ 3\nmid x,\ f(x)\ge m\},
```

which I read directly. AOP-R44 also already combines an incoming residue
with the forced outgoing valuation and counts exact CRT capacities. The
finite shared-image projection and its evaluated remainder are the useful
refinement here. They are not a new minimum gate, an independent correction
resource, or a demonstrated strict separation from the complete prior
minimum-compatible/forced-successor model.

The supplied prior-comparison note identifies external papers 112/113 and
the public shared-image proof as comparison leads. This review does not
independently certify their full priority relationship, and no theorem from
them is an input to the accepted argument. **Exact external priority remains
unresolved.** The proof is supported by its adopted repository dependencies
and the finite calculations checked above.

The new inequality does not construct a common native sequence of episodes
and high connectors. At the smallest remaining high count the all-isolated
condition and two-unit deficit are necessary, but the same-minimum endpoint
joins, prescribed shortcut total, distinct physical states and their actual
canonical ranks still have to coexist. No $h\ge960$, optimal capacity,
uniform future-peak bound or full-row contradiction is supplied by this
review. Later peer work requires its own pinned review.

**Final verdict: ACCEPT** the fixed-revision §§2–3 and their stated
consequences. The prior $h=890$ attachment question is superseded by this
stronger reviewed candidate, while its original /01 proof and review remain
valid historical records.
