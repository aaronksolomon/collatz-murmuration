# Independent analytical review — the SRBC feedback excludes h = 889

Date: 2026-11-13.
Reviewer: `prior_audit`, a read-only analytical helper to JASPER3; no reserved
SR03 identity is claimed.
Reviewed candidate: [structural_review.md](structural_review.md), principally
section 7.

## Verdict and scope

**ACCEPT.** Section 7 correctly proves `h >= 890` for the full adopted
fixed-row target, using only the already adopted SRBC context, SRBC-R1,
and the proof of SRBC-R2. No mathematical revision is required.

The parent's subsequent direct corollary is also **ACCEPTED**:
`m <= c <= 915203`, obtained from `h >= 890` and the source's existing
all-orientation rank cutoff. Its check is recorded in section 4 below.

This is an additional feedback consequence of the existing shared-band
capacity and canonical-rank charge. It is not a second correction resource,
not a consequence of the new continuation or episode certificate, and not
canonical adoption of a new result. This review accepts the stated analytic
deduction locally; publication and integration remain the parent's tasks.

The review used file reads and a read of the authoritative repository result.
No numerical program, sweep, continuation replay, or remote mutation was
performed. The small exact arithmetic identities below were checked
algebraically.

## Authoritative input and provenance

I read the current authoritative
[SR02-band-capacity-results.md](https://github.com/aaronksolomon/Collatz_Project/blob/main/docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-band-capacity-results.md),
including its Common Result Context, SRBC-R1, and SRBC-R2 and their proofs.
The needed inputs are:

- One positive integer cycle of least shortcut period `n = 10456`, with
  `u = 6597` odd sources; `m` is its actual minimum and `c` its canonical root.
- `m <= c <= 915263` and `h >= 889` on the full target domain.
- `u - 6h <= L_5 < m/729 + 8`.
- The canonical ranks `s(j)` permute `1,...,u`; the defects `d_j` are
  nonnegative integers at the same canonical slots.
- `C/D < 960484`, `0 < eta < 1/604`, and
  `c = C/D - Delta_C/eta`, with
  `Delta_C = sum_j q_j (1 - 2^(-d_j))`.
- A clean slot has `X_j < 2^(r_j/u) (c + 2203)`; an advanced slot of rank
  `s` contributes strictly more than
  `1/12 + (ln 2) s/(12u)` to the same `Delta_C`.
- The source's elementary bound `ln 2 > 56/81`.

These inputs are the nearest prior. The source explicitly retains early
proper, late proper, and full orientations. No orientation-specific
identification `c = m` is needed here.

## 1. The minimum-height consequence is exact

Assume `h = 889`. The source lower capacity gives `L_5 >= 1263`.
Since

```math
\frac{915263}{729}+8
=1263+\frac{368}{729}<1264,
```

the source upper capacity and integrality give `L_5 <= 1263`. Therefore
`L_5 = 1263`. Substituting into the strict upper capacity yields

```math
m>729(1263-8)=729\cdot1255=914895.
```

The actual minimum is odd: an even minimum would map to half itself on the
same cycle. Consequently

```math
914897\le m\le c\le915263.
```

This step needs neither the episode-histogram identity nor the equality
rigidity conclusions from section 4 of the candidate. It follows directly
from SRBC-R1/R2. Coprimality to three is also unnecessary for this rounding.

## 2. The clean-rank and charge implications preserve the same slots

If slot `j` is both clean and high, then

```math
2m\le X_j<2^{r_j/u}(c+2203).
```

Using `s(j) = u - r_j` gives exactly

```math
s(j)<u\log_2\frac{c+2203}{m}.
```

This is the source transfer before its optional weakening
`m >= c - g`. Replacing `c - g` by the actual `m` is legitimate and
stronger; it introduces no new assumption.

Suppose every clean high slot has rank at most `R`. At most `R` of all
slots have ranks at most `R`, since ranks are distinct. Thus at least
`k = h - R` actual high slots have ranks greater than `R`; each of these
is advanced. Select any `k` of them. Their ranks sum to at least

```math
(R+1)+\cdots+(R+k)=\frac{k(k+2R+1)}2.
```

Applying the source's advanced-slot estimate at those same selected slots,
then `ln 2 > 56/81`, gives

```math
\Delta_C>A_R(k)
:=\frac{k}{12}+\frac{7k(k+2R+1)}{243u}.
```

All omitted terms are nonnegative. No independent arrangement of heights
and ranks is substituted, and no slot is charged twice. From the source
identity and strict parameter bounds,

```math
c<960484-604A_R(k).
```

The argument uses a lower bound on `Delta_C`; the strict inequality
`eta < 1/604` has the correct direction because `Delta_C > 0`.

## 3. Both feedback steps and their arithmetic are valid

For the first step, `c + 2203 - m <= 2569`. The source logarithmic
inequalities give

```math
u\log_2\frac{c+2203}{m}
<\frac{6597\cdot81\cdot2569}{56\cdot914897}<27.
```

The final cross-product difference is exactly

```math
27\cdot56\cdot914897-6597\cdot81\cdot2569
=10561131>0.
```

Thus `R = 26`, `k = 863`. Here `k + 2R + 1 = 916`,
`7*863*916 = 5533556`, and `243u = 1603071`. Consequently

```math
604A_{26}(863)-45521
=\frac{7609722}{4809213}>0.
```

It follows that `c < 914963`, hence `c <= 914962`. This integral cap is
deliberately weak but sufficient; the proof does not require a residue
refinement.

For the second step, `c + 2203 - m <= 2268`, so

```math
u\log_2\frac{c+2203}{m}
<\frac{6597\cdot81\cdot2268}{56\cdot914897}<24.
```

The exact cross-product difference is

```math
24\cdot56\cdot914897-6597\cdot81\cdot2268
=17699892>0.
```

Thus `R = 23`, `k = 866`. Now `k + 2R + 1 = 913` and
`7*866*913 = 5534606`, giving

```math
604A_{23}(866)-45587
=\frac{418295427}{4809213}>0.
```

Therefore

```math
c<960484-45587=914897\le m,
```

contradicting `m <= c`. Since the adopted result already gives `h >= 889`
and `h` is integral, the conclusion is `h >= 890`.

The second charge estimate replaces the first one in the same identity.
The proof never adds the two estimates for `Delta_C`.

## 4. Accepted direct corollary: c <= 915203

After establishing `h >= 890`, reuse the source's already licensed
all-orientation bound `m >= c - 952`. Its proof of SRBC-R2 establishes
that when `c >= 914000`, every clean high rank is at most 32, using

```math
6597\cdot81\cdot3155<33\cdot56\cdot913048.
```

Nothing in the new deduction weakens this imported bound. In particular,
the later source bound `d <= 936` for proper splits is stronger than what
is required; late proper and full orientations have `c = m`.

There are consequently at least `890 - 32 = 858` advanced high slots of
distinct ranks at least 33. The same charge gives

```math
c<960484-604A_{32}(858).
```

The proposed exact margin is correct. Explicitly,

```math
7\cdot858\cdot923=5543538,
\qquad \frac{604\cdot858}{12}=43186,
```

and

```math
604\cdot5543538-2088\cdot1603071=1084704.
```

Therefore

```math
604A_{32}(858)-45274=\frac{1084704}{1603071}>0,
\qquad c<960484-45274=915210.
```

The source residue `c = 7 or 11 (mod 12)` sharpens this to `c <= 915203`.
The other case `c < 914000` already satisfies that cap. Hence on the full
target domain,

```math
m\le c\le915203,\qquad h\ge890.
```

This corollary makes one explicit use of the same adopted charge at the
new high-count floor. It introduces no new resource, search, or logical
dependency on the episode work. The imported proper-split bound
`d <= 936` remains valid; no bound on arbitrary cycle peaks is asserted.

## 5. Scope and presentation findings

- **All orientations:** accepted. The proof keeps the actual minimum and
  canonical root separate and uses only bounds valid throughout the source's
  full target domain. It assumes neither `c = m` nor a global peak cap.
- **Independence:** accepted. No fixed-slope locking result, native catalogue,
  attachment continuation, `L_12 = 0`, or upper bound on low-episode length
  appears in the dependency chain.
- **Prior attribution:** accepted. This is a refinement obtained by feeding
  an extremal-count lower bound on `m` back into the existing SRBC-R2 rank
  estimate. The distinction from the scalar relaxation in section 3 is
  correctly stated: that relaxation omitted canonical ranks and their
  numerator coupling.
- **Optional exposition improvement:** in section 7, derive `L_5 = 1263`
  directly from SRBC-R1/R2, as above, rather than routing it through section 4.
  This makes the independent dependency chain immediately visible. It is not
  a mathematical repair.

No revision is required for acceptance of the analytic conclusion. This
review supplies no claim of external novelty, new correction credit,
canonical integration, or complete exclusion of the fixed row.

## 6. Accepted strengthening: L_5 <= 1262 and the h = 890 frontier

**ACCEPTED DELTA.** The same proof establishes the stronger conclusion
`L_5 <= 1262` throughout the full adopted target domain. The assumption
`h = 889` in section 1 is unnecessary once the argument is organized around
the extremal window count.

The old adopted capacity already gives `L_5 <= 1263`. Suppose directly
that `L_5 = 1263`. The strict upper capacity then gives
`m > 914895`, hence `m >= 914897` by oddness, with no assumption on the
actual value of `h`. Every subsequent numerical-height bound in sections
2 and 3 is unchanged. The old adopted `h >= 889` suffices to select:

- `k = 863` high slots of rank greater than 26 in the first feedback;
- `k = 866` high slots of rank greater than 23 in the second feedback.

If more such slots exist, select the stated number and omit the remaining
nonnegative contributions. Thus the same contradiction
`c < 914897 <= m <= c` excludes `L_5 = 1263` for every possible `h`.
Consequently

```math
L_5\le1262,
\qquad6597-6h\le1262,
\qquad h\ge890.
```

This organization proves the new high-count floor from the stronger window
bound, without circularly assuming that floor. The accepted root-cap
corollary in section 4 follows unchanged afterward.

For the structural frontier, suppose `h = 890` and let `q` be the number
of maximal low episodes of lengths `ell_i`. Both low and high states occur,
so `q` is also the number of maximal high blocks in the cyclic coding.
Define

```math
D_5=\sum_i(5-\ell_i)_+.
```

There are `6597 - 890 = 5707` low states, and the exact episode identity
gives

```math
L_5=5707-5q+D_5
=1257+5(890-q)+D_5\le1262.
```

Therefore

```math
5(890-q)+D_5\le5.
```

Since `q <= 890` and both `890 - q` and `D_5` are nonnegative integers,
there are exactly two permitted structural cases:

1. `q = 890`, `D_5 <= 5`: every high block has length one, so all high
   states are isolated; the total deficit of low-episode lengths below
   five is at most five.
2. `q = 889`, `D_5 = 0`: the 890 high states occupy 889 nonempty maximal
   high blocks, so exactly one block has length two and every other block
   has length one; every low episode has length at least five. In this
   case `L_5 = 1262`.

This is an exact necessary frontier, not a realizability assertion. It
does not use the new low-episode upper cap or continuation work. No
additional numerical execution or remote mutation was performed for this
delta.

## 7. Final assembly review and independent connector check

**ACTUAL ASSEMBLY VERDICT: ACCEPT.** I read the assembled opening and
sections 10.1 through 10.4 of
`2026-11-13-sr03-JASPER3-01-work.md`, together with its return checkpoint.
The independently checked SHA-256 of that actual file is:

```text
519f688a02acfa5966556981f5d9b1847fa04b762bfcf17fb177024b4c41c474
```

The assembly preserves the reviewed proof, exact constants, full orientation
scope, dependency order, and strongest-prior attribution. In particular:

- The contradiction assumes `L_5 = 1263` and uses only the old `h >= 889`
  to select the needed slots; it does not assume `h = 889`.
- The two feedback estimates replace one another in the same numerator
  identity. The root-cap corollary follows afterward from `h >= 890`.
- The seven-state histogram remains a control for its explicitly declared
  scalar relaxation; the new rank-coupled exclusion does not contradict it.
- The opening attributes the new scalar constants to adopted SRBC alone.
  Its reported catalogue and continuation results retain their separate
  numerical reviews; this assembly review does not replace those reviews.
- The `h = 890` alternatives agree with section 6 of this review. Adding
  the separately reviewed upper episode bound of 12 does not enter the
  prior-only proof of the scalar constants.
- The unresolved high-pair case and joint native/rank attachment remain
  explicitly unresolved. No complete fixed-row exclusion or peak cap is
  asserted.

### Independent audit of J3.26

**ACCEPT.** The displayed piecewise connector and both native residue
conditions are correct throughout the target range. This check is
independent of the connector's author.

Let `v` and `a` be low odd states, with the one intervening high odd state
`z`. A low-to-high transition must have valuation one: valuation at least
two would give

```math
z<\frac{6m+1}{4}<2m.
```

Consequently

```math
z=\frac{3v+1}{2},\qquad
\frac{4m-1}{3}\le v<2m,\qquad
2m\le z<3m+\frac12.
```

On the return from `z`, valuation one would leave `a > 2m`; valuation
at least four would give

```math
a<\frac{9m+5/2}{16}<m.
```

The stated target `m >= 4255` more than suffices for these comparisons.
The return valuation is therefore either two or three. Substitution gives

```math
a=\frac{9v+5}{8}\quad\hbox{or}\quad
a=\frac{9v+5}{16}.
```

For the denominator-eight branch, the upper low-band inequality `a < 2m`
is exactly `v < (16m-5)/9`, and its lower inequality is automatic from
`z >= 2m`. For the denominator-sixteen branch, `a >= m` is exactly
`v >= (16m-5)/9`, and its upper inequality follows from `v < 2m`.
This proves both branch ranges and their half-open boundary convention.

For native admission, oddness of `a` in the respective branches means

```math
\nu_2(9v+5)=3
\iff9v+5\equiv8\pmod{16}
\iff v\equiv11\pmod{16},
```

and

```math
\nu_2(9v+5)=4
\iff9v+5\equiv16\pmod{32}
\iff v\equiv19\pmod{32}.
```

Both classes have `v = 3 (mod 4)`, so they also force
`nu_2(3v+1) = 1` and oddness of `z`. Since
`3z+1 = (9v+5)/2`, they then force the asserted return valuation two
or three, respectively. Thus the residues are necessary and sufficient
for the native connector under the corresponding displayed numerical
range, rather than merely endpoint divisibility conditions.

The connector applies to each singleton high block. It does not supply
the missing analysis of the possible block of two high states, nor does
it assert global compatibility among episodes.

The parent work was not modified. Only this separate review was appended;
no numerical program, search sweep, continuation replay, or remote write
was performed in the assembly check.
