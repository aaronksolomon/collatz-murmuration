# Independent review of the terminal-filtered shared-image capacity

Date: 2026-11-13, America/Los_Angeles.
Reviewer: `/root/certificate_review`, independent noncoauthor helper to JASPER3.
Scope: actual JASPER3/02 opening and §§2–3, with the analytical contribution's
finite discrepancy proof. No remote publication or edits to either source.

**Verdict: ACCEPT the principal mathematics; REVISE one comparative wording
claim.** The exact
terminal gate, the shared CRT phase, the strict finite remainder, and the
canonical transfer are valid. They prove the stated capacity and, on the full
adopted SRBC target, $h\ge959$, $m\le c\le911399$, and $L_5\le845$.
The conditional $h=959$ episode conclusions also follow. The unqualified
description of the height-sensitive bound as stronger than the coarse bound
needs the finite-constant qualification in §4 below; neither valid bound nor
the calibration needs repair. This is not an external novelty or
canonical-adoption verdict.

## 1. Actual objects and source scope

The following bytes were inspected before this verdict:

| Object | Exact identifier |
|:---|:---|
| [JASPER3/02 work](../2026-11-13-sr03-JASPER3-02-work.md) | SHA-256 `1ba5bea0ad0ee75634238b037f2f51710ca39e74f6a96b971abe2507e270f35c` |
| [Analytical contribution](terminal_capacity_contribution.md) | SHA-256 `246198350d84b0482b2c9bde1fab2f66c9d06446a560e8bf9cd6b61451d149fb` |
| [Adopted SRBC common context and R1/R2 proofs](../../../../direct-exclusion/actual-orbit-packing/results/SR02-band-capacity-results.md) | Git blob `9c3d650e8454f42145fe9bde22e4ec238c443243`, fetched directly |

The review read the actual adopted source, including the increasing lift,
word-cell partition, image disjointness, last-oddness bit, canonical orientation
relations, clean-high cutoff, and advanced-rank charge. It did not infer these
from a compact summary. The prior-comparison note was read for attribution and
scope; its literature conclusions are not independently certified here.

This review used source reading and hand exact arithmetic only. No program,
trajectory extension, native-start census, or word population was executed.
File hashes were used only to identify the reviewed documents. The frozen
JASPER3/01 contribution and its completed mathematical reviews were reused
without alteration.

## 2. Terminal gate and native-cylinder alignment

**ACCEPT §§2.1–2.2.** For an odd $y\in[m,2m)$ and $m>1$, valuation at
least three gives

```math
f(y)\le\frac{3y+1}{8}<\frac{6m+1}{8}<m.
```

Valuation one always gives a successor above $m$. Valuation two gives a
successor at least $m$ precisely for $y\ge a=(4m-1)/3$. The threshold belongs
to the upper part because equality gives successor $m$. Thus the terminal
test is both necessary and sufficient for this one-step minimum condition.
It is not sufficient for completion into a cycle.

The internal band path follows SRBC's single real map: exponent one is forced
below $a$, exponent two at or above $a$, and larger exponents leave below the
band. The source proof supplies at most $b+1$ half-open affine word cells.
Although the cyclic-window statement of SRBC-R1 uses $b<u$, this geometric
argument does not use periodicity and holds for any finite $b\ge1$. Its use
for the ordinary-start count $N_b^+(m)$ therefore does not hide a cycle premise.

For one such cell, the odd-terminal native modulus is $M=2^{E+1}$, not
$2^E$. Hence increasing the native index by one changes the image by

```math
\frac{3^b}{2^E}M=2\,3^b=Q.
```

The source-unit restriction excludes one class modulo three, because $M$ is
invertible modulo three. The condition $y\equiv5\pmod8$ excludes one class
modulo four, because $Q/2=3^b$ is odd. One CRT translation makes those two
excluded classes zero simultaneously.

In the translated coordinate, write the terminal residue as
$y\equiv5+2\,3^b t\pmod8$. Then:

- $t$ odd gives $y\equiv3\pmod4$, exactly valuation one;
- $t\equiv2\pmod4$ gives $y\equiv1\pmod8$, exactly valuation two;
- $t\equiv0\pmod4$ gives $y\equiv5\pmod8$, which fails.

This is independent of the parity of $b$. Together with $3\nmid t$, it gives
exactly $B=\{1,5,7,11\}\pmod{12}$ below the threshold and
$A=\{1,2,5,7,10,11\}\pmod{12}$ at or above it.

The translation can differ between words. The proof requires a common phase
only between the two terminal regions of the *same* word, which the CRT
construction provides. It does not assume phase alignment across different
word cells or independently select an incoming and outgoing witness.

## 3. Finite strict error, including the crossing cell

**ACCEPT §2.3 and the contribution's endpoint conventions.** I checked the
displayed residue sets and counting table directly. A useful independent
form of the endpoint check is the following table, with $H=F_B-F_A$.
All values are at the integer itself, before counting that integer.

| $q$ | $F_A(q)$ | $F_B(q)$ | $H(q)$ |
|---:|:---:|:---:|:---:|
| 0 | 0 | 0 | 0 |
| 1 | $-1/2$ | $-1/3$ | $1/6$ |
| 2 | 0 | $1/3$ | $1/3$ |
| 3 | $1/2$ | 0 | $-1/2$ |
| 4 | 0 | $-1/3$ | $-1/3$ |
| 5 | $-1/2$ | $-2/3$ | $-1/6$ |
| 6 | 0 | 0 | 0 |
| 7 | $-1/2$ | $-1/3$ | $1/6$ |
| 8 | 0 | $1/3$ | $1/3$ |
| 9 | $-1/2$ | 0 | $1/2$ |
| 10 | $-1$ | $-1/3$ | $2/3$ |
| 11 | $-1/2$ | $-2/3$ | $-1/6$ |
| 12 | 0 | 0 | 0 |

Immediately to the right of an allowed index the corresponding counting
function jumps by one; between integer indices the slopes of $F_A,F_B,H$
are $-1/2,-1/3,1/6$. The common jumps of $A\cap B$ cancel in $H$;
$H$ drops by one just to the right of indices two and ten. These observations
prove on the whole real line

```math
-1\le F_A<1,\qquad -\frac23\le F_B<\frac23,\qquad H\le\frac23.
```

In particular the upper bounds on $F_A$ and $F_B$ are strict. Replacing
them by closed bounds would lose a useful strictness in the integer
calibrations, so the half-open convention matters.

For a crossing cell, the exact count is
$N_B(c)-N_B(l)+N_A(r)-N_A(c)$. The threshold index, when integral, is
therefore included only in the upper part, as required by the terminal gate.
Its error relative to the weighted lengths is

```math
F_A(r)-F_B(l)+H(c)<1+\frac23+\frac23=\frac73.
```

The sharpness control is also correct: $[5,10)$ has two permitted lower
indices, and $[10,14+\epsilon)$ has four permitted upper indices. For small
positive $\epsilon$, the error is $7/3-\epsilon/2$. This establishes
sharpness only for the unrestricted arithmetic interval model, exactly as
the draft says, not for the actual family of dynamical cells.

## 4. Image disjointness and the global finite capacity

**ACCEPT §§2.3–2.4.** SRBC's real band map is injective. Its iterates remain
injective, and the image of each fixed-word cell is an ordinary interval
inside $I$, because the affine branch has positive derivative and does not
wrap inside that cell. Thus different cell images are disjoint.

At most one such interval can have points on both sides of the fixed physical
threshold $a$. A threshold in a gap produces no crossing cell. A threshold
at an image endpoint likewise produces no extra cell or double-counted point.
All noncrossing errors are strictly below two; a possible crossing error is
strictly below $7/3$. With $C\le b+1$ cells this gives an error below
$2C+1/3\le2b+7/3$.

Disjointness also licenses one common allowance for each physical part of the
band, not one full-band allowance per word. The two lengths are at most
$(m-1)/3$ and $(2m+1)/3$, respectively. Their index densities are $1/3$
and $1/2$, and both use the same image progression step $Q=2\,3^b$.
Consequently the leading term is

```math
\frac{m-1}{9Q}+\frac{2m+1}{6Q}
=\frac{8m+1}{36\,3^b}.
```

This proves the strict $N_b^+(m)$ bound and hence the proposed $L_b$ bound.
The cyclic transfer uses distinct actual starts on the least-period cycle;
every actual low-window endpoint has its forced successor at least the same
global minimum. It does not identify separate terminal witnesses or claim
that every surviving counted start lies on a cycle.

The coarse bound with leading term $m/(4\,3^b)$ and error $2(b+1)$ is
also valid by retaining pattern $A$ throughout.

**REVISE the unqualified numerical comparison.** The height-sensitive bound
has a smaller leading coefficient but a larger additive remainder. Precisely,
the coarse right-hand side minus the height-sensitive right-hand side is

```math
\frac{m}{4\,3^b}+2(b+1)
-\left(\frac{8m+1}{36\,3^b}+2b+\frac73\right)
=\frac{m-1-12\,3^b}{36\,3^b}.
```

Thus the full height-sensitive upper bound is strictly smaller exactly when
$m>1+12\,3^b$; the bounds agree at equality and the coarse bound is smaller
below that threshold. The work's §2.4 and the contribution's opening should
say "smaller leading coefficient" or state this condition when calling the
full bound stronger. At the $b=5$ calibration cap the condition holds by a
wide margin. This is a comparison correction only; both inequalities and all
stated moderate-row consequences remain valid.

## 5. Exact calibration and exclusion of $h=958$

**ACCEPT §3.1.** At $b=5$, the denominator is $36\,3^5=8748$ and the
remainder is $37/3$. At the adopted cap $915263$,

```math
8\cdot915263+1=7322105,
\qquad 7322105+\frac{37}{3}\,8748=7429997
=849\cdot8748+2945.
```

Thus $L_5\le849$. The unchanged SRBC lower bound
$6597-6h\le L_5$ gives $h\ge958$.

If $h=958$, both bounds force $L_5=849$. Strict capacity then gives

```math
8m+1>7319160,\qquad m>914894+\frac78,
```

so $m\ge914895$ and $c\ge m>914000$. The adopted clean-high cutoff
at $914000$ applies. Discard the at most 32 high slots of ranks at most 32;
the remaining at least 926 high slots have ranks above 32 and are necessarily
advanced. This avoids assuming that every advanced high slot has high rank.
Even the linear part of their same-numerator charge gives

```math
c<960484-604\frac{926}{12}=913875+\frac13<m,
```

contradicting $m\le c$. Hence $h\ge959$. The episode certificate from
JASPER3/01 is not used in this deduction.

## 6. Canonical cap and replacement of the same charge

**ACCEPT §3.2 on every adopted orientation.** The proper-split bound
$d\le936$, with $c=m+d$ in early proper orientations and $c=m$ otherwise,
gives $m\ge c-936$ throughout the target. For $c\ge910000$ the denominator
is positive, and the clean-high rank inequality is bounded as in the draft
using $\log(1+x)<x$ and $\log2>56/81$.

The exact cross-products are

```math
33\cdot56\cdot909064=1679950272,
\qquad 6597\cdot81\cdot3139=1677346623,
```

whose difference is $2603649>0$. Thus clean high ranks are at most 32.
With $h\ge959$, at least 927 high slots of distinct ranks above 32 are
advanced. The least possible sum of these ranks is
$927(927+65)/2$, exactly the rank sum underlying $A_{32}(927)$.

For the stated margin, $243u=1603071$, the linear charge after multiplying
by 604 is $46659$, and the remaining numerator is

```math
604\cdot7\cdot927\cdot992-2425\cdot1603071
=3888001152-3887447175=553977.
```

Therefore $604A_{32}(927)>49084$, giving $c<911400$ and hence
$c\le911399$. The complementary case $c<910000$ already obeys this cap.
At the new cap the capacity numerator is

```math
8\cdot911399+1+\frac{37}{3}\,8748
=7399085=845\cdot8748+7025,
```

so $L_5\le845$.

These arguments consistently use the single adopted identity
$c=C/D-\Delta_C/\eta$, with $C/D<960484$ and $\eta<1/604$.
Each new count replaces the lower estimate for that same $\Delta_C$.
No earlier loss is added again. All bounds use one actual cycle, its minimum,
and the canonical ranks of the same orientation; there is no pooling of
independently favorable minima and rank assignments.

## 7. The conditional $h=959$ episode pattern

**ACCEPT §3.3.** There are then $6597-959=5638$ low states. For the
$q$ maximal low episodes, the adopted overlap identity gives

```math
L_5=5638-5q+D_5^{\mathrm{ep}}
=843+5(959-q)+D_5^{\mathrm{ep}}.
```

Since $q\le h=959$ and the deficit is nonnegative, $L_5\le845$ forces
$q=959$ and $D_5^{\mathrm{ep}}\le2$. On a cyclic binary low/high pattern,
the number of low episodes equals the number of high blocks. Equality
$q=h$ therefore forces every high block to have exactly one state. It does
not realize any of these patterns natively.

The reuse of JASPER3/01's 12-state episode cap is within its certified
height range. In fact this follows here even without a separate lower-minimum
import: $h=959$ gives $L_5\ge843$, and strict terminal capacity implies

```math
8m+1>(843-37/3)\,8748=7266672,
\qquad m>908333+\frac78.
```

Thus $908334\le m\le911399$, a subinterval of the prior certificate's
$[4255,915263]$. Making this coverage check explicit would be a useful
clarification, not a required correction.

Every isolated high state has a low odd predecessor $v\le2m-1$. To rise
to at least $2m$, that transition must have exponent one, so its high value
is at most $(3(2m-1)+1)/2=3m-1$. The draft correctly makes this peak bound
conditional on $h=959$ and does not extrapolate it to unrestricted high runs.

## 8. Attribution, limits, and disposition

The terminal minimum gate is already contained in the minimum-compatible
carrier identified by the prior audit. The proved contribution inspected here
is its evaluated projection into SRBC's native word-cell images, retaining
the common phase and finite error, followed by the stated canonical feedback.
The draft's description adds no independent correction resource and does not
claim separation from the full prior carrier.

This review accepts the specific revised capacity and its stated fixed-row
and $h=959$ consequences. It does not establish an optimal dynamical remainder,
native attainment of the smallest-count pattern, a new uniform peak bound,
global cycle exclusion, an exhaustive external priority claim, or the proposed
next connector composition in §4. Those remain separate questions. A later
changed proof or compact assembly needs its own delta review.
