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
