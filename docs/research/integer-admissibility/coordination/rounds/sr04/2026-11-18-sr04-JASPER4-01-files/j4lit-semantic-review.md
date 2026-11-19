# J4LIT — Independent review of JASPER4/01 Entries 1–2

Date: 2026-11-18, America/Los_Angeles. Reviewer: **J4LIT**, analytical helper
for JASPER4; not a material coauthor of the quotient, cut, ambiguity family,
or split-count envelope. No remote or canonical edits made.

Reviewed object: `2026-11-18-sr04-JASPER4-01-work.md`, Entries 1–2, SHA-256
`7d454b675a8f957e8502eb5b406ae13d8a68bc750a8dee8b0b1643022a69cabf`.
The two wording repairs requested during review are present in this version.
Later mathematical changes require delta review.

**Overall disposition: ACCEPT the analytic statements and their stated scope.
ACCEPT the finite 1005^10 cutoff conditional on the already published finite
recovery-envelope certificate.** The independent fixed calculations and peer
witness replays below passed. This is not canonical promotion, external novelty
certification, a new source search, or another million-seed envelope replay.

## 1. Proof correctness — quotient and cut development

The integer quotient lemma J4.1–2 is correct. For the least parity residue
r in [0,2^N), its actual endpoint s is nonnegative. The negative neighbor
r−2^N shares the same first N parities and has endpoint s−3^q. Strictly
negative integers remain negative under the shortcut map, so 0≤s<3^q.
The lift formula then transports the Euclidean quotient exactly. The
N=q=0, zero-residue and all-even cases are covered.

At the REC2 cut, an even crossing forces w=2^(N+1)−1 and the all-odd tail.
For an odd crossing, w≡2 mod3 excludes that quotient-one boundary. The
endpoint interval and exact rank q=floor(log_3(y/2)) follow. The exceptional
endpoint y=2*3^a−1 genuinely allows the two stated ranks. The paired family
is native for a≥2, has the same full counts and endpoint, and realizes both
cuts. Its 177-even-step transfer is correctly labeled a large-start
sharpness control, not a qualifying quality witness.

The unshifted companion cut K is also correct. The initial guard makes K>0.
Quotient transport makes its threshold equivalent to y≥2*3^(q_t), so K
occurs immediately after odd ordinal u−q_0(y). Since y≥6 gives q_0(y)≥1,
K<n. It equals k in the odd-crossing branch and k+1 in the even branch.

The finite numerical q≤62/p≥244 consequence is correctly absorbed by
TOPAZ3 K4. The stated mod-9 and even-exponent consequences follow after
retaining that prefix count: a predecessor divisible by three has only
even predecessors, contradicting the claimed large pre-cut odd inventory.

## 2. Proof correctness — split-count envelope and optimizer

J4.14 is valid without a terminal-height guard. Split immediately after
the first u−R odd inputs. Their multiplicative correction is at most
A^(u−R), where A=1+1/(3M). The remaining suffix's affine offset starts at
zero; even steps can only decrease it, and R odd updates can increase it
to at most (3/2)^R−1. The two linear coefficients multiply to theta.
This proves y≤theta*A^(u−R)*x+(3/2)^R−1. Only the actual prefix's odd
sources need the M floor. Initial/final even runs, R=0, R=u and either
endpoint parity are covered.

The difference formula and J4.15 are algebraically correct. Since cA>1,
the comparison changes sign at most once. The reviewed text now explicitly
retains endpoint minimizers and two adjacent minimizers at equality.

J4.16–17 are correct under their displayed guard. If t=y+1 and c=3/2,
the r-th odd source backward satisfies z_r+1≥t/c^r. Therefore its
correction factor is at most (t−c^(r−1))/(t−c^r). For r=1,...,R these
factors telescope to y/(y+1−c^R). The guard c^R(M+1)≤y+1 makes all
denominators positive and ensures these lower state bounds dominate M.
The remaining u−R factors are bounded by A. Substitution into the single
exact correction identity gives the affine envelope again.

The comparison with REC1 is precise: h(z_r)≥J−beta*r gives
P_tail≤J/(J−beta*R), and REC1's Gamma at this upper bound is exactly the
last logarithmic term in J4.17. This is a finite consumer of the existing
correction resource, not a second independent budget or a proved uniform
improvement over all uses of REC1's actual-minimum refinement.

The stated nonattainment observation is sound. With R>0, attaining the
maximal affine offset requires all suffix even steps before all suffix odd
steps. A native final run of R odd steps has y+1≥3^R. Thus at R=134 it
cannot attain the continuous affine extreme while y<2^100. The work
correctly does not claim a quantified additional gain from this fact alone.

## 3. Certificate-dependent numerical cutoff

The published envelope at M=2256663 and F=78457189112 is an explicit
dependency, not independently replayed by this reviewer. With that fact,
theta*X>F at X=1005^10 means a target path from x≥X cannot visit an odd
source below M: its remaining eligible continuation would end at most F.
The selected remaining endpoint is on the same actual path and within
the certificate's 485-step horizon.

The exact rational J4.19 comparison holds. Consequently J4.14 gives
y/x<1004/1005 for every x≥X, since its additive contribution divided by x
decreases with x. Hence E=x−y>x/1005 and E^10>x^9, including x=X.
J4.20 is therefore correct conditional on that finite certificate.

J4.21 and its displayed integer guards also pass exact comparison. The
reviewed text now restricts this weaker cut consumer to 2^99≤x<2^100,
so REC2's initial-margin guard is available; the endpoint guard follows
from y>theta*x>2^98. Integrality correctly converts the shifted tail floor
to x_t≥2^61. This numerically weaker consumer is appropriately retained
as a comparison and not an independent charge.

## 4. Independent bounded computation

The independent script `j4lit-independent-check.py` was written without
importing any author checker, producer, or witness module. Its portable replay preregistration
is in the existing `run.md`, within the parent's fixed follow-up domain
and 20-second/100000-transition budget.

Portable reproduction outcome: **PASS, 41 named numerical/case checks,
970 native transitions**, Python 3.12.14. The original implementation had
42 named checks: the omitted item was equality with a mutable work-file
hash, now retained only as immutable reviewed-source provenance.
The two 485-step paths were reconstructed directly from the displayed starts.
The run checked 972 all-cut quotient comparisons, 12 split-envelope cases
at the six fixed R values, and the guarded correction envelope in the two
cases where its guard held. J4.19/J4.21 and their integer guards used exact
Fraction/integer arithmetic. No logarithm or decimal approximation decided
a predicate. No threshold or source-domain expansion occurred.

| Object | k | K | N | q | p | lift | Cut state |
|---|---:|---:|---:|---:|---:|---:|---:|
| AGATE4 W1 | 408 | 408 | 77 | 44 | 262 | 3 | 589598387984109121724105 |
| ONYX4 W1 | 376 | 376 | 109 | 61 | 245 | 3 | 2322610928040844327323793332297392 |

Both supplied witnesses independently pass the complete 485/306 target,
survival and E^10<x^9. The replay observes AGATE4's first descent at 485
and ONYX4's at 479. Starts, endpoints, words, minima, cut data, and state
hashes are retained in `j4lit-independent-receipt.json`; exact rational
margins and individual pass records are in `j4lit-independent-checks.jsonl`.

Artifact hashes:

- Script SHA-256: `65f226db1ea9fce247fc6326c53fba490efa573eb218fa9c1f076dcf3ba3e452`.
- Receipt SHA-256: `26c98a2435da35c2901db82011d058769979f9c883153800e0eca9ce3878eab2`.
- Check log SHA-256: `57fa211dd2f08f4a023bfbbc6d8d72cb31ef0ae24b2af7456e46402e6d32d9fd`.

## 5. Scientific consequence — separate assessment

The qualifying peer witnesses settle the original full-population 0.1
hypothesis negatively. Nothing in this review restores it or makes a low
state necessary for qualifying quality.

The retained contribution is an exact endpoint-conditioned suffix rank/lift
description, its attained boundary ambiguity, and an explicit finite allocation
of odd inputs between low-floor correction and reaching the selected endpoint.
The modest improved cutoff is a concrete consumer of the latter relation and
the existing finite certificate. It is not a new census, a minimum-entrance
theorem, an occupancy theorem, or an optimal cutoff.

The comparison appropriately absorbs the q≤62 number and rigid even phase
into prior work, retains the same correction budget, and gives adverse native
controls. Remaining mathematical freedom is the native attainability and exact
endpoint divisibility of the suffix offset after the scalar relaxation. A
useful successor would quantify that dependence; repeated optimization of an
unattainable scalar extreme alone would not establish additional scientific
progress. External novelty and canonical promotion remain unassessed.

## 6. Portable retained-checker reproduction

The first independent script assumed a temporary workspace layout when reading
its reviewed work file. That operational dependency is removed from the
retained script. All mathematical predicates use only the fixed displayed
integers and standard-library arithmetic; no source, producer or author checker
is imported. The immutable source SHA above and source commit
`0c30b0f02e965ec830ecd845f2645cd3a5d72987` remain in the receipt as provenance.
Later append-only additions to the work file therefore do not invalidate this
fixed numerical reproduction.

The portable script was executed once from `/tmp`, outside the repository and
artifact directory. It writes fresh receipts beside itself, so an arbitrary
working directory and a clean clone do not require the former scratch layout.
All 41 unchanged numerical/case checks passed, with 970 native transitions,
within the same preregistered ceilings. The change removes only the live-file
hash gate; it changes no mathematics, fixed input, threshold or comparison.
The original analysis script, preregistration, check log, receipt and review
remain unchanged in the original scratch evidence location.

This portability correction does not rerun the finite recovery-envelope census,
create a new independent source for that premise, or review forthcoming new
mathematics. Entries 1–2 retain the acceptance and scientific disposition above.

## 7. Independent Entry 3 delta review

Additional reviewed object: JASPER4/01 Entry 3, full work SHA-256
`8b7b6535eeb62ae776065f2a4eeeeaeee846420194271b04314b59ec3a624378`.
This pin precedes the separately planned literature disposition. The reviewer
did not coauthor the candidate bound or its equality construction. No additional
numerical run or threshold optimization was performed for this semantic delta.

**Disposition: ACCEPT J4.22–25, the stated native equality family, the matched
rational failure, and the h≤63/R134 structural consumer.** For the empty
terminal odd run in §3.1, use v=y (or observe r=0≤h immediately); this is a
harmless convention clarification, not an additional hypothesis.

### Correctness

For the final observed run of r odd sources, shifted-state multiplication
gives y+1=(3/2)^r(v+1). With integer v, divisibility by 3 forces r≤h,
where h=v3(y+1). If R>h, there must therefore be an even step after at
least one odd input. Splitting at the last such even step gives the same
actual word P,0,1^r. Its affine offset obeys

```math
b=\frac{(3/2)^r b_P}{2}+(3/2)^r-1
\le\frac{(3/2)^R+(3/2)^r}{2}-1
\le\frac{(3/2)^R+(3/2)^h}{2}-1.
```

The argument handles an even terminal input (r=0), truncated final odd runs,
initial even inputs and arbitrary earlier ordering. Substitution in the actual
prefix/suffix split proves J4.23 without introducing a second correction
budget. The M-floor remains a hypothesis only on the first u−R odd sources.

The general sharp family is native, not just a symbolic arrangement. With
q=R−h≥1 and positive odd m satisfying 3^q m≡−1 mod2^(h+1), the source
2^e(2^q m−1) has exactly the prescribed initial e even steps, then q odd
steps ending at the even state 3^q m−1. One even step produces a shifted
state divisible by 2^h, so the following h odd inputs are lawful. The
endpoint equation in J4.24 follows. Since 3^q m+1 is prime to three,
the endpoint valuation v3(y+1) is exactly h. The affine offset attains the bound.
The congruence has an odd residue class and arbitrarily large positive
solutions, so all states can be kept above two as asserted.

The two short controls agree exactly in n=4,u=3,y=20. The ordinary integer
path from 11 has word 1101 and affine offset 23/16. The rational path from
94/9 has word 0111, is parity legal in the odd-denominator localization,
and has affine offset 19/8. Its shifted state before the final three-odd
run has a factor 3 in the denominator, precisely invalidating the native
proof's nonnegative 3-adic valuation. It is correctly not called an
ordinary-integer target witness.

For J4.25, a suffix with exactly one even step after its first odd input
must be 0^e1^(R−r)01^r. The first maximal odd run has source
2^(R−r)m−1 with positive odd m. The displayed endpoint equation forces
r=h and y+1≥(3^R+3^h)/2^(h+1). Its strict violation therefore forces at
least two even steps after the first odd input. The statement correctly
does not infer two distinct valleys, a frequency estimate or sufficiency.

The finite scale application is valid. Qualifying paths have the inherited
x<2^100 bound and y+1<2^101. The exact comparison 3^64>2^101 gives h≤63.
At R=134, 3^134>2^201 follows already from 9>8, so the claimed threshold
exceeds 2^137 and hence exceeds y+1. This consumer uses no unevaluated
asymptotic onset and no new source census.

### Scientific consequence

Entry 3 quantifies an actual integer restriction on the affine-offset
relaxation: insufficient endpoint valuation forbids a terminal run containing
the entire odd inventory and forces a halving after some odd contribution
has accumulated. This produces a strict uniform reduction of the scalar
offset ceiling, with a native equality family and a matched rational violation
showing the precise integrality boundary.

At the small endpoint scale relevant to the qualifying population, even the
one-even-step equality pattern is unavailable; J4.25 identifies the additional
native placement needed. The paper appropriately stops short of assigning an
extra independent charge, forcing a growing number of valleys, claiming a new
cutoff, or asserting that the actual SR04 row is excluded. The known witnesses
remain valid. The finite outcome is a quantitative endpoint/order dependence,
not a restoration of the refuted 0.1 hypothesis.

The author's six-control experiment was not independently rerun in this delta.
The examples and universal statements above were checked analytically; the
portable independent numerical receipt remains scoped to Entries 1–2. The
existing certificate dependency of the earlier 1005^10 cutoff is unchanged.
No external novelty certification or canonical promotion is made here.

## 8. Entry 3 clarification and final source pin

The reviewer reread **Entry 3 only** in the work version with full-file SHA-256
`12d6b2fb5e1abad29a35e02f597d28e727c64ae81d008f66e4e5fed548c57de2`.
Its only substantive-text delta from the Entry 3 reviewed in §7 is the
requested explicit convention, “with v=y for the empty run.” This makes the
r=0 case unambiguous and changes no hypothesis, formula or proof argument.

**Entry 3 remains ACCEPTED**, with the correctness and scientific-consequence
dispositions in §7 unchanged. The extracted text from the Entry 3 heading up
to, but excluding, the Entry 4 heading has SHA-256
`01ece4bc66c17462a658b5003e0e3d9f884b0a6ce59530038e1bfd43877bdc0d`.

The full-file pin also contains an appended Entry 4. **Entry 4 is explicitly
outside this delta review and is not accepted by this receipt.** Its separate
literature/finite-transfer review must supply its own disposition. No checker
was rerun, no new calculation or mathematics was introduced, and all earlier
pinned review text remains preserved above.

## 9. Entry 5 independent analytic review

**Scope and source pin.** J4LIT independently reviewed Entry 5, including
J4.28–J4.33 and §§5.1–5.6, in the full work file with SHA-256
`e3b63a432f429f2f0bdca5c2b87767817bbb8aa829144a7c714ca8d0d143e6a8`.
This disposition is confined to Entry 5. It does not reopen the earlier
pinned reviews or accept Entry 4. The reviewer did not coauthor the new
development, import the author's checker, or execute another numerical run.
The proof, short controls, and displayed substitutions were checked by hand.

**Correctness disposition: ACCEPTED.** No blocking mathematical issue was
found in the pinned text. The explicit fixed-length condition and the
endpoint-varying scope of the CRT family are necessary qualifications and
are present.

### Native bounds and equality conditions

For the actual terminal odd run, native integrality gives r≤h. Reversing
its preceding even step gives the shifted integer E_r. Its valuation is
zero when r<h and is j when r=h, so the preceding run has t=0 in the
first case and t≤j in the second. Because R>h+j, there is still at least
one odd input before the preceding two even steps. Thus the decomposition
P 0 1^t 0 1^r has q=R−r−t>0. The affine composition displayed in §5.1
is exact, and substituting b_P≤c^q−1 proves J4.29. Empty runs r=0 and
t=0 cause no exception.

The comparison with the two-even count relaxation is also correct. Its
difference from J4.29 is c^R/6−c^(h+j)/4, nonnegative for the integer
p=R−h−j≥1, zero at p=1, and positive for p≥2. The second valuation
therefore supplies information beyond simply requiring two even steps.
J4.30 correctly uses the actual prefix floor and replaces the suffix
offset in the existing affine decomposition; it introduces no second
correction budget.

Equality requires r=h, t=j, and b_P=c^p−1. Since p>0, the latter
equality holds exactly when every even step of P precedes its first odd
step. The remaining native run exists precisely when 3^p divides the
positive odd integer D_2, equivalent to p≤k. The explicit reconstruction
in J4.31 has the required parity word: after its initial p odd inputs,
the state is D_2−1; following the two indicated even steps gives the
shifted quantities 2^j D_1/3^j and 2^h Y/3^h in the required order.
The fixed-N version correctly requires N≥R+2 and takes e=N−R−2.
For y>2, avoidance of the closed pair {1,2} establishes the stated
above-two property, without supplying an earlier-prefix attachment.

The stronger nonattainment assertion follows as stated. In an exactly
two-even word, r<h forces t=0. The shifted integer before both even
steps has valuation 1 if r≤h−2 and 1+j if r=h−1; either case gives
R≤h+j. If r=h but t<j, the preceding shifted integer has valuation
zero and cannot end the required nonempty odd run. The remaining case
r=h,t=j needs p≤k. Thus p>k really forces at least three even steps
after the first odd input, rather than only forbidding equality.

For that case, P contains an even step after an odd input. Deleting other
even steps and placing the retained one immediately after the first odd
input increases or preserves the scalar offset, giving
b_P≤(5/6)c^q−1. This is a comparison of affine constants and does not
claim that the rearranged word is native. Substitution proves J4.32
with the stated guard R>h+j+k. It is quantitatively stronger than J4.29.

### Exact controls, scale, and the CRT family

The two native examples end at 56 with Y=57, (h,j,k)=(1,1,2).
For 43, the six-step word 110101 has slope 81/64 and offset 101/64,
attaining J4.29; the count-only bound is 119/64. For 57, the eight-step
word 10110101 has slope 243/256 and offset 485/256, attaining J4.32;
J4.29 gives 283/128. These values follow directly from y−az and the
displayed formulas.

The rational control from 382/9 is parity legal over the localization
with odd denominators, has n=6,R=4,y=56, and offset 73/32. It attains
the first-valuation bound while exceeding J4.29. Its preceding odd run
starts at 191/9, whose shifted value 200/9 has 3-adic valuation −2;
three odd inputs can consequently end at shifted value 75 with valuation
1. This identifies exactly why the second native run-length argument
fails. The example is correctly excluded from the ordinary-integer class.

The scale inequalities are valid. From Y<2^101 and h≤63, the displayed
strict comparison gives 3^(h+j)<2^165 and hence h+j≤104. Similarly,
3^(h+j+k)<2^207 gives h+j+k≤130. The supplied proof of
3^131>2^207 is sound: 3^12>2^19 implies 3^132>2^209, and division
by 3<4 leaves a number greater than 2^207. Therefore R=134 satisfies
both guards, and monotonicity in h and h+j proves J4.33. This uses the
already bounded candidate scale and does not constitute another cutoff
calculation or remove the earlier finite-certificate dependency.

The §5.6 family is valid in its declared range h≥0,j≥1,p≥1.
Both congruence coefficients are invertible for their respective moduli,
and the moduli 3^p and 2^(h+1) are coprime. Their common residue class
has arbitrarily large positive representatives v. These are odd and
prime to three; m=(2^(j+1)v−1)/3^p is a positive odd integer. The
resulting Y is an integer with exact valuation h because j≥1 makes
3^j v+1 prime to three. Its reconstructed D_1 has exact valuation j,
while D_2=3^p m has valuation k≥p. J4.31 therefore proves native
attainment of J4.29 for every such prescribed triple (R,h,j).
Taking large representatives keeps all states above two. The family
varies Y and is correctly not claimed to fit the bounded target scale;
the proof does not extend its exact-j assertion to an unqualified j=0
family.

### Scientific-consequence disposition

Entry 5 retains a finite native endpoint/order restriction beyond Entry 3:
the transformed endpoint valuation j bounds the preceding odd run, while
k decides whether the selected endpoint admits the exact two-even
extremizer. Failure of that attachment forces a third even step and
improves the affine-offset coefficient from 1/4 to 5/24. The matched
rational control isolates the second valuation's integer premise, and
the native controls establish sharpness of the stated bounds in their
respective classes.

The CRT family rules out a positive uniform improvement to J4.29 over
the declared endpoint-varying class. It does not rule out stronger bounds
after restricting the endpoint scale, imposing an earlier prefix, or
specifying a recovery family. At the bounded target scale the equality
branch is already excluded for R=134. Three required even steps remain
compatible with the full target's available even inventory and with both
known qualifying witnesses. No frequency, minimum-entrance, low-state
necessity, global exclusion, or restoration of the refuted 0.1 statement
follows. The bounds use the same affine/correction resource as the earlier
entries; they are refinements, not additive independent charges.

The five-case, 988-transition run and the listed peer suffix counts are
author-supplied validation, not a new independent replay by this reviewer.
The distinction in §5.5 between that run's predicates and the later
analytical J4.32/rational-control checks is appropriate. The portable
independent numerical receipt remains scoped to Entries 1–2. No external
novelty certification or canonical promotion is made by this review.

## 10. Entry 6 merger-consumer delta review

**Scope and source pin.** J4LIT reviewed the new merger lemma, its two
attained consumers, and their scientific consequence in Entry 6 at full
work SHA-256
`1f6767b2e03d15d81b322f44ad4c74165e1f828b93f0957efed821208ab66d60`.
The specific TOPAZ4 source was read in its materialized form, and its
Git blob hash was independently confirmed as
`375bb12cb0c73aac7666970f51df83b8812fd6d8`. The relevant locators are
TOPAZ4/01 §§7.1–7.3: the phase table and target verification, the two
explicit unit-gap pairs and their merger states, and the owner's bounded
replay receipt. This delta does not independently review TOPAZ4's entire
component-classification theorem, the lead's later source map, or the
separate Entry 4 literature disposition.

**Correctness disposition: ACCEPTED.** The lemma follows from deterministic
continuation, using Entry 2's established convention of splitting immediately
after the prescribed odd input. Equal states at the same time d give an
identical future state sequence. Equal earlier odd count a makes the split
after u−R>a inputs occur at the same future odd ordinal u−R−a, hence at
the same time and state. The remaining length, word, endpoint, odd count,
and affine offset then coincide. The same-time and same-prefix-count
hypotheses are material; neither is silently dropped.

TOPAZ4 §§7.1–7.2 supply exactly the pairs reproduced in Entry 6. The
three-step mergers can also be checked directly. For p=(8x−1)/3,
the source p follows 100 to x, while p−1 follows 001 to x. The
sources 4x and 4x+1 follow 001 and 100 respectively to T(x).
Each prefix has exactly one odd input. The source records both
fixed endpoints, actual 485/306 signatures, above-two survival, and
strict quality inequalities. These full-row verification facts are
imported from the pinned owner receipt, not independently replayed here.

The count split u−R=172 therefore lies after either merger and selects
the identical R=134 suffix within each pair. Its endpoint valuations,
actual affine offset, and tail-offset bounds agree. The explicit repaired
wording correctly excludes the full-path right sides from this invariance:
their entrance x and prefix correction terms still differ or may differ.
For the Entry 1 cut, the previously established pre-cut odd inventory
of at least 244 prevents a cut before the merger. Thereafter both paths
have the same state at each common time and the same remaining length,
so the same cut rule selects the same state, rank, and lift. This is an
application of the existing count bound, not a new attribution for it.

**Scientific-consequence disposition.** The attained pairs give a concrete
failure of entrance uniqueness even when the selected endpoint, full row,
and the complete tested suffix agree. Their different earlier prefixes
and sources retain information relevant to normalized quality. This is
a valid adverse control for interpreting the new endpoint valuations as
an entrance selector. The argument applies within each fixed pair; it
does not assert invariance when a phase change alters the endpoint.

The primitive 100/001 merger and the qualifying pairs belong to the
cited prior work. The retained delta is their application to the actual
count split and valuation bounds, and the resulting limit on what those
suffix data identify. No multiplicity bound, prevalence estimate, global
attachment theorem, or uniqueness theorem follows. The proposed next
step involving a jointly specified native prefix and suffix is a scoped
continuation of this route, not a theorem excluding all other approaches.
The certificate-dependent cutoff and the separate literature review
retain their previous dependencies and scope. No numerical experiment,
new source replay, or research-domain expansion was performed in this delta.
