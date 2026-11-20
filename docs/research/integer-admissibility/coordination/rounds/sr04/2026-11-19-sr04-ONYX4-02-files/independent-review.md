# ONYX4/02 independent semantic review

Reviewer: `/root/onyx4_witness_audit`, continuing independent nonauthor
review lineage. No reserved researcher identity is claimed.
Object: the initial wave-2 work file dated 2026-11-19 and its preregistration.
Status: **ACCEPT within the explicitly conditional and scoped claims below**.
No new search, producer run, finite-envelope replay or external model call was
performed for this review. Future mathematical entries and attained witnesses
require their own delta review.

## 1. Exact source pins

The local initial work was read at SHA-256
`69fc0592a0413254f5ff3069e84752bed7d80db66d3527c38ac69d0131882349`:
[2026-11-19-sr04-ONYX4-02-work.md](../2026-11-19-sr04-ONYX4-02-work.md).

The initial preregistration was read at SHA-256
`c4cb0c510c19ce752d83f8d565731c60960e9657914e41d2f6ac1b62582265c8`:
[run.md](run.md).

The following authoritative sources were fetched at repository commit
`73e42b5b5324d7bb384f6ec27537bd578e046572`, and their returned Git blobs
match the work file's pins:

- Wave-2 supplement:
  `f2c9ee36fcd5a3c9f2fc64954f8526781035b515`.
- Recovery receipt, `data/sr-recovery-envelope/verification.json`:
  `4a65bdc6fbe353b873cb1269c5d6439dd09633cc`.
- Recovery checker, `tools/verify_recovery_envelope.py`:
  `8fedb998ca087adb64ad950edf41483613990da6`.
- JASPER4/01, inspected Entries 2, 5 and 6:
  `812ac8aa597cf08d7986135458eed2d417dfd5f4`.

The large recovery certificate remains an inherited computer-assisted fact.
Reading its complete checker and receipt is not a claim of rerunning its
1,128,330-seed phase-B coverage.

## 2. O2-L1 correctness

**ACCEPT, conditional on the explicitly inherited finite certificate.**

The checker carries its seed counter, maximum and longest survivor across
phases. The phase-B report therefore covers every odd seed
$3\le m<2256663$, not merely the new seeds beyond phase A.
A trajectory still above two at the checker's time limit would have
`alive_last=485`; the recorded global maximum is instead 347.
Thus every covered seed terminates by time 348, and every state before
that termination is at most $F=78457189112$.

For an actually visited odd $m<M$ at time $j$, the same remaining target
suffix stays above two through time $485-j$. Hence
$485-j\le347$ and $j\ge138$. Its endpoint satisfies $y\le F$.
The full row has a strictly positive affine offset, so $y>\theta x$,
and therefore $x<F/\theta$ strictly. The adopted exact inequality
$\theta>500/501$ supplies the stated $x<2^{37}$ bound.

The three-unit conclusion uses the correct chronological implication.
Every odd step has output $2$ modulo three; every subsequent even step
preserves nondivisibility by three, and every subsequent odd step resets
the output to residue two. Thus $3\mid m$ would force the entire prefix
before time $j$ to contain no odd step. It would then satisfy
$x=2^jm\ge3\cdot2^{138}$, contradicting $x<2^{37}$.

Finally, $0<x<2^{37}<2^j$ and the actual native prefix congruence show
$x=r_U$, the least nonnegative representative. Its positivity is supplied
by the actual entrance. No independent modular-uniformity or random-address
premise is being used.

There is no off-by-one error: the target includes the state at time 485,
whereas the certificate's latest state above two is at time 347 from its
seed. The same argument remains valid if the visited odd state is the
selected endpoint itself; if only odd source visits are intended, restricting
to $j<485$ merely narrows the already valid statement.

## 3. The displayed recovery extremizer

**ACCEPT for the particular seed and suffix specified.**

The pinned receipt gives the peak $F$ from seed 1988859 at time 83 with
62 preceding odd inputs. Its proposed attachment to the full target would
indeed require 402 preceding steps and 244 odd sources. Since
$1988859=3\cdot662953$, a native prefix reaching it can contain no odd
step. That contradicts the required count 244.

This rejects that exact seed/suffix attachment. The work correctly declines
to infer a lower global envelope from it: other seeds or paths merging into
the same peak have not been classified.

The pinned longest-lived seed 1723519 is a three-unit, with the stated
peak time 121 and preceding odd count 85. The remaining full-row prefix
requirements are therefore 364 steps and 221 odd sources. Passing the
three-unit test does not supply that prefix. The work correctly labels
this an unresolved attachment question, not an attained full-row witness.

## 4. Scientific consequence and strongest-prior comparison

**ACCEPT at the stated modest scope.** The finite timing bound and recovery
height are already encoded in the receipt, and JASPER4/01 already uses the
same correction/recovery resource with a split odd inventory.
O2-L1 combines that information with the preceding native prefix and
three-divisibility to locate the surviving attachment problem.

The useful retained consequence is a conditional restriction to late
three-unit low visits, with an entrance already equal to a very small
representative of its long prefix cylinder. The seed-specific peak example
demonstrates why the existence of a large native recovery elsewhere does
not establish its preceding full-row attachment.

This does not improve the supplement's global alignment bound, exclude
the remaining three-unit attachments, prove every target has a low visit,
or give a positive occupancy estimate. The prefix-length/entrance-height
disparity is not a second independent loss or a probability. The work
explicitly preserves these limits and the canonical-phase alternative.

The metric setup respects wave 2: no quality threshold, entrance-height
cap, endpoint direction or first-descent hypothesis is imposed on the
target population. The inherited wave-1 witnesses are correctly treated
as weak-alignment controls, not alignment solutions merely because their
normalized quality exceeds 0.1.

## 5. Preregistration scope and implementation obligations

**ACCEPT as a bounded construction discriminator within the active remit.**
The 392 forced-rise seeds form a fixed family; the four additional named
controls give at most 396 trajectories. Odd multipliers make the stated
initial odd-run length exact. Inspecting consecutive windows of those
actual trajectories keeps source, word, counts and endpoint attached.

The plan does not filter by quality, direction or height. Optional
first-descent and below/above-$B$ reporting are clearly strata, not
population restrictions. The exact alignment ratio and cross-product
comparison are appropriate; diagnostic decimal values must not decide
the ranking of tiny bonuses.

The stated limits, streaming outputs, partial-stop treatment and no-expansion
rule are adequate at this design stage. A null result is scoped to the
chosen family, and the successor is an analytic attachment or located-phase
question rather than an automatic larger seed search.

Implementation still needs ordinary verification against this design.
In particular:

- Count any additional trajectory replay toward its applicable declared
  resource account; the four controls are already included in the 396.
- Retain a putative zero endpoint miss separately for contradiction audit
  against SRSM-R6; do not drop it or pass it through a logarithmic formula
  that assumes positive error.
- Preserve partial evidence and state the actual completed domain if a
  resource cap fires.
- Treat subsequent witness replay and semantic uptake as separate evidence
  from this prospective plan review.

These are implementation obligations inherited from the existing contract,
not a new permission gate or a request to enlarge the run.


## 6. Canonical-phase candidate: CT.1–CT.6

Reviewed object: the private analytic note
`/workspace/scratch/61ac24ce0a52/onyx4-resume-canonical.md`,
materially authored by `/root/onyx4_alternative`, at SHA-256
`42cb023b1edd3d093a2c7e6a148ff8186df00024e1042d79dd3dc8f661ff65bf`.
This review is independent of that authorship. It covers CT.1–CT.6 and
their conditional combination with O2-L1, not yet an assembled successor
work entry. No new computation or envelope replay was performed.

**Correctness disposition: ACCEPT.** The whole-path minimum sentence
remains within CT.6's $r<c$ scope, with its endpoint exception.

### 6.1 Transport and canonical rational bounds

The comparison profile is the positive rational cyclic branch profile
of the same word. Its positivity follows from $D>0$, $\rho_W>0$ and
the positive branch maps. It is not claimed native.

The even-step ratio is unchanged. At an odd step,

```math
1-\theta_{j+1}
=\frac{1-\theta_j}{1+1/(3x_j)}.
```

Multiplication proves CT.1. The original side of one is preserved,
with monotone movement toward one and no native rotation assumption.

Coprimality of 485 and 306 makes the parity canonical phase unique.
At that cut, the rotated rational word has the SRSM-R1/R2 odd-position
caps. Thus CT.2–CT.3 correctly reuse the canonical numerator extrema
on the rational profile. They do not apply a cyclic minimum bound
directly to an arbitrary open-path entrance.

For $d_0\le\varepsilon<1$, CT.1 gives
$1-\varepsilon\le\theta_k\le1+\varepsilon$, with positive lower
bound. The identity $z=\xi_k/\theta_k$ then proves CT.4 with the
stated inequality directions. The source at $k<n$ is actually odd:
a zero branch there would increase the centered walk at the next
boundary, contradicting maximality.

Both one-sided CT.5 statements follow. In descent,
$\theta_k\ge\theta_0\ge\alpha$ yields $z\le R_+/\alpha$.
In ascent, $\theta_k>1$ yields $z<\xi_k\le R_+$.
Nondivisibility by three is not automatic for an open path and is
correctly withheld until a separate attachment argument establishes it.

The exact rational definitions govern the carrier. The illustrative
rounded odd endpoints should remain illustrative until their direct
integer comparisons enter the planned fixed checker, as the note
already requires. The analytic carrier proof does not depend on
those decimal or rounded displays.

### 6.2 CT.6 and the formal wrapping comparison

Every nonempty proper canonical prefix has coefficient at least
$c=3^{53}/2^{84}$ and positive offset, by SRSM-R1 and the
quantitative determinant argument already reviewed in ONYX4/01.

For $j>k$, the observed segment from $z$ to $x_j$ is such a prefix,
so $x_j>cz$. For $j<k$, let $F_j$ be the original prefix affine map.
Following the actual suffix from $z$ to $y$, then the prefix formally,
gives $F_j(y)>cz$. The actual original state is $F_j(x)=x_j$.
This compares two evaluations of the same affine map; it does not
claim that the branch sequence followed from $y$ is native.

If $r=y/x\le1$, monotonicity gives $x_j\ge F_j(y)>cz$.
If $r\ge1$, the nonnegative offset gives
$F_j(y)\le rF_j(x)$, hence $x_j>(c/r)z$.
Under $r<c$, all other source states are strictly greater than $z$.
Thus CT.6's unique **source** minimum is proved.

For an aligned ascending path with $d_0\le\varepsilon<1$,
$r=1+gd_0<1+g<c$ by the previously verified row gap.
The stated specialization is therefore valid.

**Endpoint qualification.** Under the same $r<c$ guard, if $k>0$,
the endpoint is a proper canonical-prefix value and satisfies $y>cz$,
so $z$ is the whole-path minimum. If $k=0$ and $y<x$, the endpoint
is instead the whole-path minimum and $z=x$ remains the source
minimum. The whole-path sentence should retain that guard explicitly
when transferred into the work file. An exact return at $k=0$ would
tie the two endpoints; the source-minimum conclusion itself is
unaffected.

### 6.3 Finite combination with O2-L1

The sound combined implication is

```math
d_0\le\varepsilon<1,\qquad
\frac{R_+}{1-\varepsilon}<M
\quad\Longrightarrow\quad
z=x_k<M.
```

Since $z$ is an actually visited odd source, O2-L1 applies at this
same canonical time:

```math
k\ge138,\qquad3\nmid z,\qquad
x<F/\theta<2^{37},\qquad x=r_{W[0:k]}.
```

CT.6 applies on this aligned population, and $k>0$ then identifies
the whole-path minimum. A selected numerical $\varepsilon$ must
pay the exact carrier comparison; the planned fixed checker can
record it without rerunning the large envelope.

This does not identify the parity canonical phase with REC2's
different height-defined cut, or supply an incoming native prefix
merely because a forward tail is feasible.

### 6.4 Scientific consequence and comparison to the old gap law

**ACCEPT as a located finite corollary/application, not an independent
arithmetic obstruction.** CT.1 is affine/correction transport;
CT.2–CT.3 are inherited canonical rational bounds; CT.6 reuses
the determinant/coefficient argument. Their new use locates a
particular actual source, bounds it under alignment, and identifies
when it is the numerical source minimum.

The ONYX4/01 gap law compared states with the original endpoints.
The new combination supplies a specified phase using the canonical
rational profile. That is useful attachment information, but it
does not establish attainment, prevalence, a new full-row exclusion
or an additional correction charge.

The existing large-entrance alignment guard remains the strongest
global comparison. The combined $x<F/\theta$ estimate is not a
replacement improvement of that guard; the gain is the phase,
three-unit source and preceding-prefix information.

## 7. R2 preregistration delta

Reviewed run record SHA-256:
`4efadd5872ff8c0a9c57688e4eb486a5446f6e9dfd13c5caeda41cb6a72bff3c`.

**Prospective scope: ACCEPT.** No R2 execution or outcome is certified
here. The intervening R1 outcome remains producer-reported pending
the separately requested fixed-evidence review.

An eligible full attachment to the selected endpoint above $F_A$
cannot visit an odd source below $M_A$, by the inherited phase-A
envelope. The unknown-prefix correction product therefore lies
between one and $L^P$, yielding the stated rational entrance interval.
Its intersection with the exact alignment interval gives a sound
necessary-condition rejection.

The inverse formula $a=(2^ez-1)/3$, with $a$ odd and positive,
represents one odd step followed by $e-1$ even steps. The remaining
count and three-unit guards are valid; completion by initial even
padding retains even entrances.

The limited exponent grammar and beam may omit valid prefixes.
The record correctly forbids interpreting their failure as unrestricted
absence. Identical states at equal remaining length and odd count
have the same deterministic continuation/inverse problem, so merging
them is harmless for this existence discriminator.

The endpoint, full counts, actual entrance and exact alignment test
remain joined. The selected seed is not presumed to be the canonical
phase. No quality filter or global population cap has been introduced.

## 8. V1 independent execution and exact assembled-source pins

This section and the following sections are the requested delta review of
the assembled work through Entry 4 and the now completed bounded evidence.
The historical prospective reviews above are preserved unchanged.
Reviewer remains `/root/onyx4_witness_audit`, an independent nonauthor of
the mathematical work and producer programs.

The directly reviewed work snapshot is
[2026-11-19-sr04-ONYX4-02-work.md](../2026-11-19-sr04-ONYX4-02-work.md),
SHA-256
`8007902dc0fab11b5e412a309bf09775ea27909592e037e6f0e720e29a82fca2`.
This is the assembled Entries 1–4 snapshot identified by its author with
Git blob `c3946c4553710b8b76c487bc0889d7931935a508` at commit
`83c5aba01d826b310b4d67a99d49779fcf157013`.
The reviewer independently computed the local SHA-256; the Git publication
identifiers in this sentence are author-supplied provenance.

The preregistration and run record at V1 execution had SHA-256
`bcaa7f4c6aa0b6d93aa22dd572557b881e796c4c4abc753894ee49074afc272d`.
The independent artifacts are:

| Object | SHA-256 |
| --- | --- |
| [independent_verify.py](independent_verify.py) | `4fd3e8c64681e374c7664b4655c543f5847a42c6346d01cbe3b71f1bfddd401b` |
| [independent-verification.json](independent-verification.json) | `ae89e4ec93274877197438fc14f2c32b4dee701a81ca607c98c15302af5008f5` |

The receipt also records SHA-256 pins for all three producers, all supplied
data/checkpoint files, the run record, and the assembled work. Those source
bytes were checked again after execution and had not changed.

**Execution disposition: PASS, within V1.** The checker ran once, used only
the standard library, and imported no producer. It performed exactly
145603 forward shortcut transitions: 142804 for R1, 2678 for R3, and 121
for the fixed R2 tail. This is exactly the 400 declared complete input
trajectories plus that fixed tail, without extra selected-path replays.
Detailed selected paths were slices of the already replayed trajectories.
Checking the 163 saved inverse representatives used 13366 inverse block
operations, not a beam rerun. Both counts are below V1's respective ceilings
819321 and 48841. Recorded CPU and wall times were approximately 0.283
seconds; there were 376107 passing assertions.

Eligibility, exact rankings, numerator identities, root transport, correction
products, and fixed predicates used integers or rational fractions. The
120-digit decimal computations checked displays only. Their tolerances account
for cancellation in the producers' 100-digit logarithms, including division
of two very small correction logarithms. No rounded decimal decided a
population test or selected a best window.

All 400 per-input checkpoints, every eligible saved row, and the R1/R3
summary counts and exact selections agree. All five detailed witness paths
agree in their 486 states and 485 source-parity bits. The affine numerator
was independently computed from the odd-position polynomial, not merely
from the endpoint identity. Canonical numerators were computed by rotating
the formal word, then checked against rational prefix transport. This did
not presume the rotated word native. The product corrections were computed
from the actual odd sources and separately checked against endpoint ratios.
An additional read-only metadata comparison checked each detailed witness's
origin, seed, offset, source, endpoint, signed error, row counts and numerator
against its already verified eligible row; it performed no native transitions.

The fixed comparisons all pass, including the inherited row gap and
$1+g<3^{53}/2^{84}$, $R_+<72059$, $2R_+<144118<191069$,
$10R_+<720590$, $F_A/\theta<2^{34}$, $F/\theta<2^{37}$,
and $3^{221}>2^{349}$. The rational bounds themselves, rather than rounded
surrogates, are stored in the receipt.

**Restriction.** The R2 checking certifies its saved representative routes,
native inverse block equations, remaining inventories, floor/unit/interval
guards, cumulative counter conservation, and empty final recorded layer.
It does not independently regenerate every retained/discarded beam choice
or certify every rejected branch. Thus the 334160-attempt construction
failure remains a scoped producer outcome with independently checked route
and count evidence. It is never a full inverse exclusion. Producer timing
measurements, external seed-selection provenance, and the large inherited
recovery enumeration were not independently rerun.

## 9. Assembled Entries 2–3: correctness and consequence

**Correctness disposition: ACCEPT with the inherited-certificate scope
explicitly retained.** The direct review of the assembled work is now the
reviewed promotion object for these proofs. The private canonical note in
Section 6 remains historical provenance, not an essential unpublished
dependency: its needed transport, rational-root, wrapping comparison, and
finite-carrier arguments are present in the assembled work.

Entry 2's R1 assertions match the replay: 396 trajectories, 5732 fully
surviving windows, and exactly three full target occurrences at three
distinct starts. Only the two original AGATE/ONYX control trajectories
supplied them. The best root ratio is the AGATE offset-one phase, and its
tiny improvement is not a new forced-rise construction. The absence of
other hits is confined to the prescribed panel.

The R2 inequalities (O2-I1) and (O2-I2) are necessary conditions on the
same unfinished attachment. An eligible endpoint above $F_A$ rules out
any odd source below $M_A$ by the inherited phase-A envelope. This bounds
the unknown prefix correction by $(1+1/(3M_A))^P$, with the displayed
inequality directions. The interval intersection is exact and nonempty
at the initial state. The beam/exponent restrictions can discard genuine
solutions and are correctly excluded from any unrestricted nonexistence
conclusion. No complete R2 attachment is claimed.

For Entry 3, common-branch transport establishes (O2-C1) on the positive
rational comparison profile. The canonical root cap is applied to that
profile, not to an assumed native cyclic rotation. The resulting actual
state carrier (O2-C3) has the correct directions and requires
$\varepsilon<1$. Its denominator is positive. The unique-source-minimum
claim uses $y/x<c$, with the endpoint exception at canonical index zero;
the formal wrapping argument is sufficient and does not assert a wrapped
native orbit. The stronger QUARTZ result is credited, rather than counted
as a separate new resource.

For the one-bit sector, $\delta\le1/2$ gives the strict integer-state cap
$m<2R_+<144118<191069$. Phase A's last state above two is at time 239.
Since the target endpoint remains above two, $485-k\le239$, hence
$k\ge246$. The same actual suffix has endpoint at most $F_A$, while
full-row affine positivity gives $y>\theta x$. Thus
$x<F_A/\theta<2^{34}$. The three-unit and least-prefix-representative
conclusions follow exactly as in O2-L1. This is a conditional carrier,
not evidence that the one-bit sector is attained or empty.

For every ascending target, transported root ratio remains above one,
so $m<\xi_k\le R_+<191069$ without an alignment assumption. The same
phase-A clock, entrance, three-unit, and actual-prefix conclusions therefore
hold. The work correctly limits the **numerical minimum** description to
where its separate ratio guard is established; no unconditional ascending
minimum claim is required.

Entry 3.3's strengthened odd-inventory argument is sound. A positive
shortcut trajectory starting at an odd $m\ge3$ first reaches the set
$\{1,2\}$ at 2: a step to 1 could only come from 2 or 1. With complete
termination time $t\le348$ and total odd-source count $v\ge1$, its strictly
positive affine numerator gives

```math
3^{v+1}\le3^v m<2^{t+1}\le2^{349}<3^{221}.
```

Therefore $v\le219$. An odd source in positions 0 through 86 of the
target's odd-source inventory would still have at least
$306-86=220$ odd inputs to supply, counting that source itself. A low
source there would contradict the complete-tail bound. Hence the first
87 **odd sources**, not the first 87 time steps, are all at least
$M=2256663$. This uses the completed endpoint in the inherited certificate
and has no off-by-one error.

**Scientific-consequence disposition: ACCEPT as finite corollaries and
located attachment restrictions.** The 219-odd allowance strengthens the
quoted 240-odd allowance by retaining the termination endpoint, rather
than treating time and height separately. It requires no new enumeration.
The canonical finite carrier is a useful location/attachment consequence
of existing resources, not an independent correction charge, a global
alignment optimum, or a solution of the incoming prefix problem.

## 10. Assembled Entry 4: attained evidence and native lifts

**Correctness disposition: ACCEPT.** R3 has exactly 24 eligible occurrences
at 18 distinct source values and 11 separated plateaus. All four trajectories
terminate, with transition counts 591, 615, 706, and 766. All 738 surviving
windows were considered. The two selected detailed witnesses have:

| Quantity | Small-source representative | Second representative |
| --- | ---: | ---: |
| Entrance | 11750041759 | 92735124206 |
| Endpoint | 11738036600 | 92640375611 |
| Positive endpoint error | 12005159 | 94748595 |
| First descent time | 121 | 1 |
| Unique whole-path minimum | 445753855 | 445753855 |
| Canonical/minimum time | 439 | 461 |
| Odd sources before that time | 274 | 286 |
| Remaining steps / odd sources | 46 / 32 | 24 / 20 |
| Unique closest-return time through 485 | 485 | 485 |

Each full row has exactly 306 odd **source** states and all 486 states
above two. For both, the canonical source is also the unique minimum over
the endpoint-inclusive path. The exact saved fractions and the selected
decimal displays agree with independent computation. In particular,
$11750041759<B$ establishes nonemptiness of the small-entrance target
population without changing the population definition or using a quality
or first-descent filter.

The lift-family proof is valid for every integer $h\ge0$. At a source
boundary $j<485$, the added amount
$h3^{a_j}2^{485-j}$ is even, preserving the native source parity; the same
branch recurrence carries this difference to the next state. All increments
are nonnegative, so survival above two is retained. At the endpoint the
increment is $h3^{306}$. The numerator $Ay_h-Cx_h$ is unchanged.
Because $0<x<2^{485}$, the base is the least native representative and
these are all positive starts in its residue cylinder. Since $0<\xi_W<x$,
the precise monotonic directions are

```math
\delta_h\uparrow1,\qquad P_{{\rm align},h}\downarrow0.
```

Thus the base has the best alignment in this same-word native family.
Entry 4.2's wording that precision decreases is read in this sense;
the gap itself increases. This is the already retained native-lift law
applied to a new attained word, not a new optimality theorem across words.

The correction split (O2-W3) is exact. For the small representative,
independent computation gives

```math
\log_2 C_{\rm pre}\approx3.29199500729617926\cdot10^{-9},\qquad
\log_2 C_{\rm tail}\approx3.63283835817798514\cdot10^{-9}.
```

For the second representative the corresponding values are approximately
$3.49046637935667961\cdot10^{-9}$ and
$3.38548919163300778\cdot10^{-9}$. The canonical rational roots are
approximately 2092.98688058712536 and 2078.28237907822392, respectively;
their exact reduced fractions are in the receipt. They are different
formal closing roots at the same actual source because the full selected
words, endpoints, and suffix inventories differ.

Both minima begin the same nine-step all-odd block, ending at the even
state 17136275678. Its exact correction factor is

```math
\frac{8773773147136}{8773773127965},
\qquad
\log_2 C_{\rm block}\approx3.15233893050076876\cdot10^{-9}.
```

That block supplies about 45.52223518% and 45.84583042% of the respective
whole-word logarithmic corrections, and about 86.77344323% and 93.11324751%
of their respective suffix corrections. These are decompositions of the
same exact product, not independent budget charges. The common minimum
and common block do not make the two remaining paths a controlled match.

The pointwise bound (O2-W4) follows from descending transport:
$\xi_W/x\le\xi_k/m\le R_+/m$. For a descending target the canonical
source is the source minimum; the conditional statement is therefore valid
for the specified source minimum. It does not cap arbitrary entrances by
the rational cyclic bound or establish a global alignment optimum.

**Scientific-consequence disposition: ACCEPT at the stated small scale.**
The new path pays its actual source/word attachment and attains root ratio
approximately $4.69310522888659538\cdot10^{-6}$, a real increase over the
wave-1 controls. Its alignment precision is still only approximately
$6.77073552798433687\cdot10^{-6}$ bits. The absolute root is not being
mistaken for relative alignment, and the precision is not improved merely
by changing its entrance normalization. The same-word lifts extend this
attainment to an explicit native family while decreasing alignment.

The observed separated plateaus establish count re-entry on these actual
paths. They do not authorize summing a within-plateau bound across gaps,
prove violation of any claimed numerical constant, demonstrate strong
alignment, or give prevalence. Strong-alignment small-source attainment
and unrestricted gap minimization remain unresolved.

## 11. Fixed-tail continuation guard from the same V1 replay

The author requested one additional diagnostic from the already authorized
121-step R2 tail. Its minimum over all 122 states, over its 121 source
states, and over its odd source states is 1723519, attained initially.
In particular every supplied-tail state exceeds 720590. This required no
additional seed or trajectory replay.

**Correctness disposition: ACCEPT for the following necessary-condition
continuation, without an existence or exclusion inference.** A hypothetical
eligible full attachment to that selected tail with $\delta\le9/10$ has
canonical odd state $m\le10R_+<720590$. Its selected endpoint is above
$F_A$, so every odd source on the full attachment is at least 191069.
The canonical state must therefore lie in the still missing 364-step
prefix, not in the verified tail, with

```math
191069\le m\le720589,\qquad m\text{ odd},\qquad 3\nmid m,
\qquad138\le k\le363.
```

The late-time and three-unit restrictions follow from O2-L1 because this
carrier lies below the phase-B floor $M$; the actual entrance is also the
least native representative of its prefix to that state. This is a tighter
description of the missing attachment location. It does not exclude that
location, classify all possible prefixes, or repair the lost beam branches.

## 12. Final assembled Entries 1–6 delta review

Reviewed final mathematical snapshot:
[2026-11-19-sr04-ONYX4-02-work.md](../2026-11-19-sr04-ONYX4-02-work.md),
SHA-256
`797ee54d40f624df1c0ebb291e3945f0651143a4e3806095b48d25594c19281c`.
The author identifies this publication with commit
`d51e410c1adca3bdaf714c40f2d2a5be3e597759` and Git blob
`b38398c203b3833cfd298f9571af5f1b1214edac`.
The corresponding updated run record has SHA-256
`89a6268b07df733ab6a771d48f9bc8758d9ac88ee625979cdb49afbde51ca945`.
The independent code and output hashes remain those in Section 8.
Their older work/run input hashes correctly describe the snapshots read
during V1; subsequent append-only work and receipt entries do not alter
the data that was replayed.

**Correctness disposition: ACCEPT the assembled owned mathematics through
Entry 6, with the explicit clarifications in Entry 6.1 and the inherited
finite-certificate dependencies.** This is a direct assembled-work review.
No unpublished private note is needed as a promotion dependency. No new
trajectory, inverse search, certificate enumeration, or numerical probe was
run for this final delta. Fixed arithmetic on the already verified rows and
the displayed three-step identity was checked separately from V1's unchanged
transition accounting.

### 12.1 Entry 5 and its explicit corrections

The root, canonical root, block factor, logarithmic correction split, and
reported shares in Entry 5 agree with the independently verified data.
The nine-odd formula uses the actual valuation
$445753855+1=2^9\cdot870613$, with odd cofactor 870613. Its ninth output
17136275678 is even, so the initial odd-run length is exactly nine.

Entry 6.1 correctly replaces the earlier blanket description of all
376107 assertions as exact: eligibility, affine identities, and alignment
rankings use exact arithmetic, while some assertions concern rounded
display agreement, metadata, or resource accounting. It also gives the
direct carrier implication with the correct weak first inequality,
$m\le10R_+<720590$. Neither clarification changes any result or calls
for another run.

The displayed O2-A1 necessary carrier is valid by the argument in Section 11.
It includes the floor endpoint 191069, since the phase-A certificate excludes
strictly smaller odd sources; the integer upper endpoint is 720589.
The known tail starts at full-path time 364 and every one of its states is
above 720590, so the canonical source has $k\le363$. Its being below
$M=2256663$ yields O2-L1 and $k\ge138$, three-unit status, and the least
native prefix representative. Since the canonical state is below $M$,
the first-87-high-odd result implies $a_k\ge87$; the count excludes the
canonical odd source itself. There is no inventory off-by-one error.

The $\delta\le9/10$ condition supplies the separate numerical ordering
guard on both endpoint directions, so this interior canonical state is
indeed an actual source minimum. The work claims only a necessary located
attachment, not existence in the carrier or a fixed-tail exclusion.

### 12.2 Two native full-row count-return controls

The four tuples in Entry 6.2 match the unchanged, V1-verified
`delay-windows.jsonl` rows for seed 9780657630 at offsets 12, 14, 5, and 7.
Each is a descending, fully surviving 485/306 target below $B$.
The source and endpoint residues modulo four establish the stated native
two-step prefixes directly.

For offsets 12 to 14 the prefixes are $10$ and $01$. Thus

```math
X'=\frac{3X+1}{4},\qquad
Y'=\frac{3Y+2}{4},\qquad
E'=\frac{3E-1}{4}.
```

With the same row factor $g$ at the two eligible boundaries,

```math
\frac{E}{gX}-\frac{3E-1}{g(3X+1)}
=\frac{X+E}{gX(3X+1)}>0.
```

Removing the first odd source and adding the first even endpoint gives
intermediate count 305; the next shift restores 306. All displayed
integer source, endpoint, and error identities agree exactly.

For offsets 5 to 7 the prefixes are $01$ and $10$, yielding

```math
X'=\frac{3X+2}{4},\qquad
Y'=\frac{3Y+1}{4},\qquad
E'=\frac{3E+1}{4},
```

and

```math
\frac{3E+1}{g(3X+2)}-\frac{E}{gX}
=\frac{X-2E}{gX(3X+2)}>0.
```

Here the intermediate count is 307. Positivity is true for the supplied
integers and also follows from $X-2E=2Y-X>0$, since affine positivity
gives $Y/X>\theta>1/2$. The two-step outputs and errors remain positive
and descending as recorded.

These calculations compare the common target-row alignment factor only at
the two eligible boundaries; they do not assign that factor to the
intermediate 305- or 307-odd window. The first return improves alignment
and the second worsens it. This is actual full-row realization of two
special mechanisms, not a proof of an unrestricted re-entry theorem or
an arbitrarily repeatable sequence of favorable returns. No broader TOPAZ
auxiliary-trajectory theorem is needed for these displayed identities.

### 12.3 Trimmed peak and scoped peer comparison

The displayed JASPER-attributed native chain is arithmetically correct:
its source bits are $110$, its last state is 2237467, and that state is
odd, not divisible by three, and less than 2256663. Removing these three
steps and two odd inputs from the inherited 83/62 peak path leaves a
native 80/60 suffix to the same $F$. Its proposed full-row prefix must
have 405 steps and 246 odd inputs. Nothing in this trimming supplies that
prefix. Thus it correctly makes the earlier caution concrete: the original
nonunit-anchor obstruction does not lower the envelope after restricting
anchors to three-units. The attributed separate inverse test is not a
premise of the owned conclusion and is not independently certified here.

Entry 6.4 explicitly keeps QUARTZ's finer quarter-aligned carrier and
certificate-history test as peer comparison. The detailed $266\le k\le477$
and 146-odd claims are not independently proved by this review and are
not premises of the owned attainment, one-bit carrier, or O2-A1.
The reviewed exact alignment fraction places O2-W1 outside that quarter
sector, so the stated distinction of domains is sound. No peer result is
silently promoted into an additional ONYX premise or discovery.

**Scientific-consequence disposition: ACCEPT the stated attained and
conditional conclusions, with no global claim added.** The final work has
native small-source nonemptiness, a reproducible but very small alignment
gain, an explicit same-word family, two full-row count-return controls with
opposite signs, and certificate-dependent restrictions on stronger-alignment
attachments. It does not establish strong-alignment attainment, unrestricted
fixed-tail absence, a global gap optimum, or prevalence. No mathematical
objection remains to those owned conclusions as explicitly clarified.


