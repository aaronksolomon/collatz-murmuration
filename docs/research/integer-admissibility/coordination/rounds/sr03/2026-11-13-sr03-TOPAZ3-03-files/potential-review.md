# T3REV1 — Wave-3 finite potential: independent proof and consequence review

Reviewer: **T3REV1**, continuing independent nonauthor lineage.
Status: **frozen review of the actual published object below**.
No repository, board or owned work file was edited. No numerical research,
formal run, new native construction or prospective candidate was performed
or reviewed. The mathematical explanations below audit the submitted
proofs and their consequences; they do not add a coauthored extension.

## 1. Exact object and verdict

| Item | Pin |
|---|---|
| Work | TOPAZ3/03, Entries 2–3, with the intake/orientation visible at that cutoff |
| Repository path | docs/research/integer-admissibility/coordination/rounds/sr03/2026-11-13-sr03-TOPAZ3-03-work.md |
| SHA-256 | 8b318126a6541ee5707b4b715de81033743b163af9e776cd2201e83406788cd4 |
| Git blob | d4862fff831479b6be4d00384b9638b3c71910f3 |
| Publication commit supplied by owner | bffa64e752513c3688f3ad16986e5056494baead |

The local SHA-256 and Git blob were independently checked against the
requested object. The verdict does not extend to later append-only
entries, scratch proposals or canonical adoption.

**Mathematical verdict: ACCEPT.** I found no false stated inequality,
quantifier failure or missing arithmetic premise in Entries 2–3.

**Consequence verdict: ACCEPT with the restrictions in §5.** Retain the
sharp finite endpoint/product correction envelope (P7)/(P8) and the
properly scoped same-suffix interface. The no-time product floor and
weighted burden are correct consequences. Their status as derived
consumers must remain distinct from a new arithmetic obstruction: the
qualitative bounded-product exclusion and the order of the weighted
burden can already be recovered from elementary depth/time accounting
and the adopted correction gate, with weaker constants. No new external
priority, cycle exclusion, unresolved minimum-fraction rate, unrestricted
error lower bound or convergence conclusion is certified here.

No mandatory mathematical correction is needed before retaining this
exact packet. One harmless domain clarification for integration is
identified in §4.3.

| Submitted claim | Verdict and exact limitation |
|---|---|
| (S1)–(S3), arbitrary finite run count with actual duration \(N_0\le H_0\) | ACCEPT; exact, including the full positive-cylinder-lift regime at the declared odd-start/last-peak cut |
| (S4), repeated hypothetical cycles | ACCEPT as a conditional implication of the unrestricted proposed rate; no actual violating cycle family is supplied |
| (P1)–(P9), actual path, endpoint, product and correction | ACCEPT, including partial odd blocks and initial/final even strings |
| (P11)–(P13), finite total and common-suffix gates | ACCEPT with the stated strict precision condition and positive remaining budget |
| (P14)–(P16), fixed positive normalized precision, no time premise | ACCEPT; \(\varepsilon,\nu\) are fixed and all constants retain the adopted separation dependence |
| (P17)–(P18), controlled product classes | ACCEPT; selected or class-restricted time quantifiers only |
| First-descent/minimum-rooted-cycle projection | ACCEPT as an inherited SRRP-R3 consumer, not a new cycle-length result |
| Heterogeneity conditional on the unresolved minimum-fraction rate | ACCEPT as conditional only |

## 2. Reused prior cutoff and source checks

The current prior audit is
```
tmp/topaz-wave3-prior-audit.md
SHA-256 7f3808ea17044c0d775b1d4978ea7d1ce671101127bc7913d963d3fb085adcad
```

This review reuses its exact accepted intake:

| Source | Blob and relevant part |
|---|---|
| Adopted SRRP | f36eecf763d32991081097ee330fc9e7aaafc5e5; common context, logarithmic separation, R1–R4 and applicable dictionary consumers |
| Accepted AGATE/02 | 062ff6ed5eb4b3466217e134bdeaa35f4fb4a3cc; Entries 13–15, narrow fixed-dictionary QH premise and its supplied-time consumer |
| Accepted ONYX/02 | 549638de0a944569da725c28a5a7045908b5e40a; §§12–15, especially the accepted finite §13 gate |
| Adopted OSI-C3 | b92806302e3d9a12473b5c61096dbb8c98073813; balanced occupancy and fixed-depth native limits |
| TOPAZ/02 | Previously frozen mathematical receipts at their exact pins; product-duration identity and positive-lift controls only |

I also inspected the cited primary
[Hercher paper](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf).
Remark 7, printed p. 4, bounds reciprocal odd-run occupancy. Lemma 8,
printed p. 5, gives the native divisibility and exact odd-run expression,
including a run stopped before its maximum. Lemma 20, printed p. 12,
bounds successive cycle minima by a fixed power; its proof uses the
same native run formula and a following halving. The paper explicitly
credits an earlier source for Lemma 20. Thus the submitted baseline
attribution is appropriate. The cycle-specific presentation of that
lemma is not a license to transfer all cycle conclusions to open paths.

This targeted check does not establish external priority for the new
displayed product envelope, and none is claimed in the reviewed text.

## 3. Entry 2: the two rate-scope controls

### 3.1 Exact duration regime

Subtracting the remaining-duration recurrence from the actual
height recurrence gives (S1), with the displayed positive
\(\lambda a_j+\delta_j\) increments. Hence \(N_0\le H_0\) propagates
to every suffix.

In (S2), once all later \(P_{j+1}\le\lambda\), both sums on the right
are nonnegative: \(P_{j+1}\ge1\) and \(0<\delta_j<1\). The final-run
case starts the backward induction. Consequently
\(P_i\le1+\beta N_i/H_i\le\lambda\) at every suffix.
The common-fraction bound follows by multiplying the lower bounds
\(1+\beta\alpha_j\ge1+\beta\min_i\alpha_i\).

The proof is finite and dimension-free. It does not use a growing-r
Evertse estimate, a limiting intermediate-height guard or a uniform
exceptional-set claim. The conclusion concerns the declared actual
odd-start/last-even-peak word. A different supplied endpoint still
requires its actual terminal segment.

### 3.2 Conditional repetition argument

Distinct deterministic positive integer cycles are disjoint. Only
finitely many can meet any fixed finite set, so infinitely many
distinct cycles would have a subsequence of minima tending to infinity.
On each such finite cycle the minimum of its finitely many odd-run
fractions is a positive number \(b_k\).

Repeating that cycle enough times and stopping at the final peak
preserves all selected entrance heights and fractions, while making
\(r_kb_k\to\infty\). Since
\(\sigma_r\sim\ln\lambda/(\beta r)\), (S4) follows.
The repeated word has the required complete internal separators;
only the terminal descent after the last peak is omitted.

This correctly identifies a consequence of a universal relative-rate
law whose domain allows repetitions. It neither assumes that those
cycles exist nor supplies an actual rate counterexample. Removing
repetitions or imposing first return changes the question and removes
this particular argument.

## 4. Entry 3: proof audit

### 4.1 Actual cuts and endpoint accounting

On each odd step, shifted logarithmic height increases by exactly
\(\beta\). Therefore an observed odd block contributes exactly the
ratio of its exit and entrance heights, and the product in (P2)
telescopes within that block. It factors at any chronological cut,
including a cut through an odd block. Such a split changes the block
fractions but not the product of the stepwise ratios.

Native divisibility gives \(a_i\le\log_2(z_i+1)\) even for a truncated
block. Initial and final even steps decrease height and must remain
in the observed endpoint and total time. Dropping those decreases
gives \(J\le Q_iH_i\) in the correct direction. The path minimum occurs
at a listed odd entrance or at its endpoint; this proves (P3),
including the all-even case.

The weighted sum
\(\sum_i(\mu_i-1)H_i\) is bounded by the telescoping prefix product
times \(h(x)\), proving the first part of (P4). Multiplication of
the actual inequalities \(T(v)\le2v\) on odd sources and exact
halving on even sources proves the time inequality. In particular,
a cap on \(P\) gives a time cap without a relative-return assumption.
This is important to both the no-time proof and the restricted-time
quality statement.

### 4.2 Sharp finite potential and affine form

The exact correction of a block is
\(g(H_i)-g(\mu_iH_i)\), as claimed in (P6).
The displayed derivative and
\(2^{\mu s}-1\ge\mu(2^s-1)\) prove that this difference is
nonincreasing in \(s\) for \(\mu\ge1\). Substituting
\(H_i\ge J/Q_i\) thus gives an upper bound, and
\(\mu_iJ/Q_i=J/Q_{i+1}\) makes the sum telescope.

This proves (P7) with no dependence on run count or occupancy
sublinearity. The correction is strictly positive precisely when
an odd step is present. The separate all-even convention correctly
sets both sides to zero.

Using \(e^{-\mathcal C}=\vartheta x/y\), the resulting lower bound on
\(\vartheta x\) is exactly
\[
(y+1)-(y+1)^{1-1/P}.
\]
Subtracting from \(y\) proves (P8), with the stated minus-one term.
There is no missing endpoint factor.

The stated equality example is valid: one observed odd block,
with no later halvings, has \(J=\mu H\). Any initial halvings
change the starting value and linear multiplier together and do
not change this equality. This checks finite native sharpness;
it supplies no prescribed precise-return asymptotic family.

Equation (P9) follows directly from the exact defect identity and
the already proved odd-count bound.

### 4.3 Finite defect and suffix gates

For \(\eta\le1/2\), the logarithmic endpoint discrepancy is at most
\(2\eta\). Thus \(|\mathcal L|\ge d\) and \(\eta<d/4\) imply
\(\mathcal C>d/2\). The bound
\(1-e^{-d/2}\ge d/4\), together with
\(\Gamma(P,y)<g(J/P)\), gives the strict sign in (P11).

At a cut, \(\mathcal C_{\rm pre}\le B_{\rm pre}\) leaves at least
\(D=d-2\eta-B_{\rm pre}>0\) of the same correction on the suffix.
Since \(D\le1\) and \(1-e^{-D}\ge D/2\), (P12) follows.
A positive \(D\) itself rules out a suffix with no odd steps.
This argument does not locate the global minimum, and the text
correctly does not claim that it does.

For the ONYX specialization,
\[
B_{\rm pre}\le \frac{dA_{\rm pre}}{2A},\qquad
D>\frac{dA_{\rm tail}}{2A}.
\]
The accepted finite gate supplies a nonempty odd recovery, so
\(A_{\rm tail}>0\), and the strict bound (P13) follows.
The endpoint, product and correction on a genuinely shared suffix
are the same objects for both paths. There is no double use of
independent defect budgets.

**Nonblocking domain clarification.** The introductory path is
stated with \(x>2\), while an arbitrary cut has a new positive entrance.
The finite proofs (P1)–(P9) in fact use only positivity and remain
valid for entrance 1 or 2. This can be stated explicitly when the
lemma is integrated, reserving \(x>2\) for the global precision
context. There is no failed inequality at such a cut.

### 4.4 No preliminary time hypothesis

Fix \(\varepsilon>0\), \(\nu\), and the adopted separation constant,
and write \(X=\ln x\). On the branch \(P\le X\), (P4) yields
\(n=O(PX)\), hence \(n=O(X^2)\). The power-small endpoint discrepancy
is eventually below one quarter of the logarithmic separation.
Applying (P11) and retaining a single fixed upper-bound constant in
the time estimate proves (P14). The branch \(P>X\) already exceeds
the required product scale and satisfies the necessary inequality.

The subsequence contradiction used for (P15) is valid:
if \(P\le cX/\ln X\) with \(c<1/(2\nu)\), then the denominator
in (P11) is at most \(2\nu\ln X+O(\ln\ln X)\).
This contradicts (P11) for large \(x\).
The liminf is not an assertion that the displayed constant is
attained.

Finally, \(\ln P\le\beta\sum_i\alpha_i\) gives (P16).
Uniform \(\alpha_i=O(1/r)\) means one bound independent of the
family member and index; with that meaning the incompatibility
statement is correct. Mere growth of run count, one small
fraction, or pointwise height growth does not supply this
uniform upper bound.

### 4.5 Product classes and quality

For fixed \(K\), the near-endpoint branch has
\(n=O_K(\ln x)\) and \(\Gamma=O_K(x^{-1/K})\); comparison with the
adopted separation gives (P17). The far branch gives a stronger
elementary error lower bound.

Under (P18), the same time accounting gives
\(n=O((\ln x)^2/\ln\ln x)\) in the near branch, whereas
\(\Gamma=O((\ln x)^{-2\nu/(1-\delta)})\).
The latter is negligible compared with the required separation.
The constant \(c_{\mathrm W}/4\), the fixed-\(\delta\) quantifier
and the stated eventual lower bound are valid. The time cap for
arbitrary endpoints also follows from the last sentence of (P4).

For arbitrary selected endpoints only the quality upper bound
tends to zero; negative qualities are allowed. An actual
relative-return subfamily has eventual positive quality, and
then its quality tends to zero. The full product-capped time set
is prefix closed by (P2), finite by (P4), and contains time one
for each displayed cap at large \(x\). Its restricted closest
quality is therefore positive and tends to zero.

None of this gives an error lower bound at times outside the
product cap, identifies an all-time closest endpoint, or
bounds all-time closest quality from above.

## 5. Consequence and scientific-relevance verdict

### 5.1 What is retained

The main retained finite statement is the sharp relation between
the actual endpoint, the actual chronological product and the
entire correction, namely (P7)/(P8). It removes the separate
odd-count factor present in the crude global-minimum correction
bound and remains valid at arbitrary actual cuts.

Equations (P12)/(P13) are useful consumers of that relation:
they put a necessary product burden on the same supplied suffix
after an explicit correction budget has been retained. They
require neither a replacement entrance nor a newly chosen
recovery. Their locality is more specific than a run-count
lower bound alone, and (P12) may use an actual correction
estimate when the conservative homogeneous prefix floor is
unavailable.

This is an exact finite dependence. Its usefulness on a
particular supplied path still requires that path's product,
endpoint and prefix correction information.

### 5.2 What is absorbed or must remain secondary

A bounded product already gives a logarithmic time envelope
and a polynomial lower floor for the actual minimum through
(P3)/(P4). The adopted correction/recovery gate therefore
already rules out fixed positive normalized precision in that
regime. The exclusion of uniformly \(O(1/r)\) fractions is
not by itself a separate new arithmetic obstruction.

More generally, combining those elementary depth/time bounds
with the crude correction estimate from SRRP-R1 recovers the
same order of necessary product growth with a weaker threshold
constant. After taking a logarithm this yields the same order
of the weighted lower bound (P16), up to its allowed additive
constant. Thus the sharp finite envelope and its improved
constant in (P15) should not be conflated with a newly
independent qualitative weighted-burden mechanism.

The weighted statistic is nevertheless different from a raw
run count: arbitrarily many tiny fractions need not give a
large product. The text's statement that (P16) constrains data
not specified by a run-count lower bound is correct in that
sense. It does not mean that all prior correction, depth and
time information has been surpassed.

The accepted QH consumer is the stronger relevant comparison
for its stated unweighted dictionary-count and supplied-time
domain. The present review does not conclude that its time
premise cannot be removed by another argument. The submitted
text correctly leaves that bootstrap as an unproved next
question at this cutoff.

The first-descent and minimum-rooted-cycle product projections
are direct consumers of SRRP-R3 and (P4). They are not new
cycle-length records or cycle exclusions. Likewise, (S3)
disposes of an already controlled source-scale regime rather
than constructing a new precise native adversary.

### 5.3 What remains unresolved after acceptance

The packet does not establish the relative common-fraction
upper rate on genuinely small native entrances with uniformly
growing heights. A minimum-fraction upper bound alone does not
bound the total product. The claimed mean/minimum
heterogeneity conclusion remains conditional on that
unresolved upper law.

The necessary product and weighted floors do not contradict
the existence of a power-precise recovery with sufficiently
large or uneven fractional growth. No such endpoint is
constructed, no permitted recovery is ruled out in general,
and no external priority or canonical adoption is inferred.

**Final disposition:** retain Entries 2–3 as mathematically
accepted coordination candidates, with the sharp finite
potential as the selected core, the suffix gates as properly
scoped consumers, and the qualitative absorption and
all-time limitations above preserved in any promotion or
handoff.

