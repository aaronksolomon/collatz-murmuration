# Independent review: count plateaux and native lifts

2026-11-18 (America/Los_Angeles). Reviewer: `/root/witness_verifier`.
Scope: independent semantic review and fixed-witness arithmetic; no search,
producer import, external publication, or material coauthorship of the draft.

Reviewed internal `plateau-draft.md` SHA-256:
`2849282c02188eb9f6e1b58e8796929ae0973341fb4f512a683c96659c27bd48`.
Reviewed existing AGATE4/01 work SHA-256:
`faf2d15001b5d702b7e09426f2153feec43211085a1930e4e6119a5d67443380`.
Independent `verify_plateau.py` SHA-256:
`0b71f851d397f9884eaab0d2f7deca6e7b90bbb8e07ec9895f5f2e96189dc793`.
Receipt: `plateau-verification.json`, **PASS, 25 checks**.

## Disposition

**ACCEPT the mathematical statements PL.1–PL.14 in their declared domains.**
The original W1 work has no material overclaim. Before assembling the plateau
text for publication, make the explicit proof clarification below concerning
the quality maximum among the five variants, and replace the pending finite
prefix-reproduction status with the completed independent check. Bibliographic
attribution or changed mathematical assembly is outside this exact-byte review
until its delta is inspected.

## Semantic checks

### Forward plateau

PL.1–PL.2 are correct for a nonzero endpoint difference. A forward count stays
unchanged precisely when the two connected endpoints have the same parity.
Every such step multiplies their difference by $1/2$ or $3/2$, consuming exactly
one factor of two. Thus there are exactly $v_2(E)$ preserving shifts and
$v_2(E)+1$ initial windows. Exact return is excluded from this finite-valuation
statement and would require a separate formulation.

### Attached suffix rotation and the entire backward chain

PL.3 is an iff for the uniquely specified joining condition $T_V(p)=x$ and
final endpoint $m$. It is not an iff for arbitrary native realization of the
symbolic word $VU$, whose native cylinder always has positive representatives.
The draft retains this distinction explicitly.

The equation $3^s(p-m)=2^kE$ proves necessity. Under $3^s\mid E$, the difference
$p-m$ is a positive multiple of $2^k$, so native-cylinder equivalence gives
the actual suffix at $p$, with exactly the required endpoint $x$. This proves
sufficiency, uniqueness, attachment and positivity on one object. Intermediate
states in that suffix increase by positive affine differences; the original
prefix and the original suffix already survive.

The one-step backward form is correct. A preserving predecessor must have the
same source parity as the present word's last source. The even predecessor
always exists. The required odd predecessor exists iff the current miss is
divisible by three. Each successful odd backward step consumes exactly one
factor of three; even steps consume none. The descending property persists.

The repeated-word induction in PL.5–PL.6 is legitimate: each admitted step
cyclically rotates the current actual word, and after one complete rotation
the bit order recurs. It therefore supplies more than a formal suffix when
$k>n$. The finiteness proviso $A(W)>0$ is necessary and present. The first
unavailable odd predecessor terminates this preserving chain; its even
alternative lowers the count by one. Combining with the forward result gives
exactly $B(v_3(E))+v_2(E)+1$ windows in the joined plateau.

### Quality transport

PL.7–PL.9 are correct with the stated positive logarithmic denominators.
For a common odd step, comparison reduces exactly to
$\delta(1-Q)>\beta Q$. The finite sufficient condition $x\ge8$ and
$Q\ge1/10$ gives strict decrease because
$2\cdot25^9<3\cdot24^9$; the independent checker confirms this integer
inequality. This does not assert unrestricted quality monotonicity.

**Proof clarification for the table maximum.** The qualitative assertions
“odd lowers quality” and “even raises quality” alone do not compare the
leftmost variant with W1. To justify the stated global maximum explicitly,
put $p=(8x-1)/3$. Then $p>x$ and
```math
\frac{E_p}{p}=\frac{8E}{8x-1}>\frac E x.
```
Consequently $P_p<P$ and, because both precisions are positive and
$\log_2p>\log_2x$, also $Q_p<Q$. Together with the even-step comparisons for
$4x,2x$ and the odd-step comparison for $T(x)$, W1 is strictly best within
this five-window chain. This is a clarification of an accepted true claim,
not a broader optimum assertion.

### Native lifts and CRT

PL.10–PL.12 are correct. The native word is fixed, the miss stays positive,
and its relative magnitude increases strictly because $\rho_W>0$.
Precision therefore decreases while the positive entrance height increases,
so normalized quality decreases. The saved inequality $1024E>x$ gives
$P(q)<10$; for every $q\ge1$, $x_q>2^{485}$ yields $Q(q)<10/485$.
No recovery certificate is used.

PL.13 has now been independently reproduced: all 484 proper prefix slopes
are strictly expanding, and the full slope is contracting. Therefore every
nonnegative native lift has first numerical descent exactly at step 485.
This finite word property is stronger than, and must not be inferred merely
from, W1's observed first descent.

PL.14 is correct because $D$ is coprime to six. Each exact valuation condition
defines one congruence class for $q$ at its stated prime-power modulus; CRT
joins them and has arbitrarily large positive representatives. The resulting
center lift can have arbitrarily long prescribed finite left and right
count persistence while retaining the strict center-quality bound. The draft
correctly distinguishes allowed exact backward lengths $B(s)$ from arbitrary
integers. This argument bounds quality at the selected center lift; it does
not by itself bound the quality of every shifted window in its plateau.

## Independent finite evidence

The checker reconstructs the five proposed windows and both immediate boundary
controls from their prescribed entrances using only the shortcut recurrence.
All five have 306 odd sources, positive miss, survival and exact
$E_j^{10}<x_j^9$. Their first descents, in increasing relative window index,
are exactly $2,1,1,485,484$. The two immediate outside windows both have 305
odd sources. The leftmost window has no odd predecessor, so its tested even
predecessor is the only positive native predecessor. The five-window
maximality assertion is therefore verified in both directions.

The check also replays the single fixed $q=1$ lift, verifies the unchanged
word and affine endpoint/miss, reproduces all 485 prefix coefficient tests,
and confirms first descent at 485. These are fixed derived controls, not a
new search or finite approximation to the universal analytic statements.

## Scientific consequence

The primary new fact remains attained ordinary-scale W1 and the resulting
refutation. The plateau work explains two different prime-adic controls of
the same connected endpoint miss and separates those controls from ordinary
height normalization. The infinite lift family is a valid scoped separation
of long count persistence from high center quality. These are elementary
joined consequences of native cylinders and affine composition; external
novelty, density, minimum entrance, arbitrary word editing, and cycle exclusion
are not established.

## Assembly delta review — 2026-11-18

Reviewer: `/root/witness_verifier`. **Disposition: ACCEPT** the final assembled
AGATE4/01 mathematical text and the stated finite literature comparisons at
SHA-256
`9f5a333438c864c165dd83f97895df7570ea434f450adec9053eadf016695bba`.
The previously reviewed work, hash
`faf2d15001b5d702b7e09426f2153feec43211085a1930e4e6119a5d67443380`,
is an unchanged byte prefix of this assembly. This is a delta review, reusing
the unchanged semantic arguments and 25-check receipt above; no new numerical
search or external-theorem certification was performed.

### Changed mathematical assembly

Section 6 includes the required exact comparison for the leftmost variant,
closing the only proof-exposition issue in the earlier draft. It explicitly
retains the middle-state/endpoint attachment in the suffix-rotation iff,
distinguishes contiguous maximality from later returns to the same count,
and identifies the completed independent proper-prefix reproduction.
The two valuation budgets, repeated-word induction, and CRT statements retain
their reviewed domains and proofs.

The infinite-lift quality bound remains a bound at each selected center lift.
The updated consequence map expressly says it does not bound quality at every
shifted entrance. The assembly therefore makes no universal low-quality claim
along an entire long plateau. The five-window maximum is restricted to its
specific verified contiguous chain, not to all windows or all target paths.

### Peer comparison and status

The ONYX4 overlap is appropriately absorbed as an elementary shared lift
corollary. I inspected the pinned independent-review blob
`4fca337cda03331991d91352c45f703f956100f6`, including its section 5.
That source contains exactly the accepted monotone same-cylinder quality
argument and high-minimum correction estimate attributed to it. Its separate
entrance, quality and first-descent value agree with the assembled comparison.
No first-descent-at-485 property is transferred from ONYX4's distinct witness.

I inspected TOPAZ4's exact work blob
`a09f932b0e071f002bab252ab474e7c453686801`. The summary faithfully reports
its declared isolated-odd relocation class, finite endpoint/late-odd-position
invariant, adjacent-swap separation, and the limitation of its large-source
merger control. The assembly retains independent peer review as pending at
that cutoff and does not promote this summary into independently accepted
canonical mathematics. Working peer status rows are not treated as results.

### Paper 163 finite comparison

Inspected source: `163_paper.md`, SHA-256
`c007241b6e38fab0ba0ff60bfb1fdbe609cdf4ef0317f762eb3b804f5fc31ed3`,
especially the common context and Lemma 5, equation (14).
For a full sample of 306 distinct consecutive odd sources, its division
budget is at least 305. The first odd source is no larger than the original
entrance, including when initial even steps occur, so the sample minimum
$H<2^{100}$ under the stated source guard.

The displayed height antecedent implies $(16k+1)h<100$. Its only allowed
integer pairs are exactly those listed in the assembly. To compare the
displayed right side with the trivial $a^3$ at $a=306$, it suffices to compare
```math
k(1+305/h)\quad\text{with}\quad306^{1-1/k}.
```
For $k=2$, one has $h\le3$, so the left side is at least $616/3>18$
while $\sqrt{306}<18$. For $k\ge3$, one has $h\le2$, so the left side is
at least $921/2>306>306^{1-1/k}$. Therefore all allowable displayed bounds
strictly exceed the trivial bound. The non-saving claim is exact.

This review accepts that finite comparison of the stated bound. It does not
certify every argument or imported ingredient of paper 163. The assembly
correctly leaves selected higher samples, shorter subsegments, sharper
estimates, and the separate common-denominator mechanism available.

### Paper 165 finite comparison

Inspected source: `165_paper.md`, SHA-256
`3f044bd141345e279474c9aa98cf08fa11c8a7e626386be604f9767deb53faf1`,
Theorem 1, equation (1), and its following energy consequence.
For its allowed parameters the antecedent's right side is at least
$2^{10}\ln2$, whereas an SR04 window has at most 486 states and
$\ln486<10\ln2$. Thus that displayed antecedent cannot hold here.
The separate energy consequence is stated only for sufficiently large
sample size, with no usable onset supplied in this comparison.

This is a finite non-firing check of a stated theorem, not full external
theorem certification. Both literature summaries retain their respective
distinctness requirements and are explicitly comparison-only. No external
claim is needed for W1, its five variants, or the plateau/lift proofs.

### Final consequence disposition

The assembled contribution preserves the distinction among attained native
existence, exact elementary mechanisms, peer review status, and population-wide
explanation. It refutes the finite 0.1 hypothesis and explains a concrete
separation of prime-adic count persistence from center quality, while leaving
prevalence, minimum entrance, and general shape/recovery interactions open.
No material mathematical overclaim remains in this reviewed assembly.

## Third-checkpoint assembly delta — 2026-11-18

Reviewer: `/root/witness_verifier`. **Final mathematical disposition: ACCEPT**
AGATE4/01 sections 10–11 and their assembly with the unchanged earlier work,
at exact SHA-256
`6d0b9e69b2413bb143ea7d5011182bdabd2d8c3b3aa2ed82a63da6c29ea1ecbb`.
The earlier reviewed assembly at
`9f5a333438c864c165dd83f97895df7570ea434f450adec9053eadf016695bba`
remains an unchanged byte prefix. This review inspected proof scope and source
uptake; it did not run a new computation or search.

### Merger, phase transport and even-prefix completion

I inspected and reuse the separate independent review by
`/root/finite_height_literature`:
`merger-review.md`, SHA-256
`169fd62a2bde0f4e90550f83fc5dc22db3807b997f35ba96dddd13a18fd94e04`,
and its 35-check passing receipt `merger-verification.json`, SHA-256
`a288237a8c61a5db11dbace805429991271f48100cfb1faa350d98535af19469`.
The receipt pins the unchanged W1 source and independently authored checker.
Its exact values and scope agree with the assembled section 10.

The new joining argument is valid directly. W1's actual suffix is $100$,
and its prefix $U$ has length 482 and 305 odd inputs. The existing admitted
reverse-three entrance $p=(8x-1)/3$ therefore realizes $100U$. With
$z=(2x-1)/3$ and $p'=p-1=4z$, the second actual path realizes $001U$ and
reaches $x$ at the same step three. The common continuation is the actual
prefix $U$, not a freely selected suffix. Their common endpoint is the
actual $m=T^{482}(x)$.

The added identification with even-prefix completion is exact: the seed
$z$ first takes one odd step to $x$ and then follows the 482-step $U$.
This is an actual 483-step segment with 306 odd sources and endpoint $m$;
the two leading even steps from $4z$ complete it to 485 steps. Thus both
earlier completion routes meet on the same preserved native object.

For the unit-gap edit, $e=p-m>1$ and $0<m<p-1<p$ justify the strict
relative-miss improvement and the strict normalized-quality improvement.
The comparison is only between $p$ and $p-1$, as stated. No improved W1
quality, optimum, or first-descent-at-485 property is attributed to this pair.
The independent receipt gives first descents two and one respectively.

The fixed-cut isolation claim remains explicitly conditional on T4-A.
With at least five initial ones, none of the first four odd inputs adjoins
a nonempty zero block within that fixed linear cut; T4-A permits no later
odd relocation in the source interval. W1 is therefore isolated in that
declared graph. Its actual reverse-three phase changes the cut and selected
endpoint, after which the initial $100$ permits the unit-gap edit. This
does not violate the fixed-cut endpoint invariant or prove a global normal
form, confluence, or universal rival availability.

### Shared canonical cut

The first four states of both paths are far below their REC2 thresholds.
They merge at step three, before either cut, and all later states and
clocks coincide. The identical cut data in the assembly agree with the
independent receipt: $k=409$, remaining length 76, remaining odd count 45,
cut state $262043727992937387432935$, and lift three. The displayed suffix
residue and endpoint quotient/rank checks also agree.

The two paths thus provide an actual qualifying nonuniqueness example for
the prefix under a shared endpoint, canonical cut state, cut time, remaining
counts and lift. The argument does not assume that JASPER4's general
interface has already been canonically adopted, nor infer a general
multiplicity law from the pair.

### QUARTZ4 uptake and sharpness correction

Inspected the supplied source corresponding to Git blob
`25b14acb98ebbeefb9ddc8b10dd9d4d7adb3df8a`.
The assembled finite-fiber formulas retain the uniform-fiber hypothesis;
the final version explicitly requires $p>0$ for the posterior law. The
total-variation conclusion is not asserted for conditioning on a null event.
W1 and ONYX4 are least native addresses in the stated interval $(B,X_0]$,
so they supply the nonemptiness premise for the conditional fixed-row
consumer. This does not create an integer-uniform law from a word-uniform
one or certify the peer's broader unfinished claims.

The sharpness repair is now exact. In the stated example,
```math
\ell-\mathcal D_I=\ell(2N\ell-1),\qquad \ell=M/q.
```
It is negative when $M<q/(2N)$, zero at equality, and positive for larger
$M$ within the original $M<q/N$ domain. The assembly distinguishes entry
to the stated strict theorem regime from the also non-certifying boundary.
It neither repeats the overbroad initial claim nor invents a corrected
published successor. Source correctness, the scope repair, and independent
review status remain distinct.

### JASPER4 uptake and final scope

Inspected the supplied source corresponding to Git blob
`5300e0a8c32af18b4ad76a192653d55cfe6d48e2`.
Its quotient identity concerns one actual suffix and follows from the
nonnegative/negative-neighbor native cylinder argument. The assembled
summary correctly retains the exceptional endpoint boundary for odd-rank
selection, the attained boundary family, and absorption of the numerical
$q\le62$ consequence into the earlier TOPAZ3 bound. Its source-reported
core check and 14 fixed-control passes are not relabeled as a completed
durable review or as a finished recovery consumer.

The final map keeps later board reports separate from unread proof artifacts.
The constructive refutation, joined merger, local phase dependence, candidate
peer mechanisms, and unresolved population questions are correctly separated.
No universal quality bound over shifted lifts, compulsory low-state recovery,
large-row transfer, cycle exclusion, or record claim has been introduced.
No material mathematical overclaim remains in the final reviewed mathematical
assembly.
