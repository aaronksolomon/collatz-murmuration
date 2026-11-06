# Seeing integer closure — notebook drafting plan

Date: 2026-11-05. Baseline: `cbca63903` (remote and local agree).
Status: explanatory artifact proposal, not an IA direction change, theorem
promotion, research-round launch or new numerical-search authorization.
Requested by the maintainer: an SR-centered conceptual picture, connected to
recent CR, FR and RP, through mathematical plots rather than progress charts,
flowcharts or numerical dashboards.

## 1. The question the notebook should make visible

**How can many locally compatible pieces still fail to form one integer cycle,
and which parts of that failure do we actually understand?**

The strongest honest synthesis is asymmetric. We understand many exact
conditions imposed by closure, several meaningful restricted exclusions, and
specific constructions that defeat weaker descriptions. We lack a general
condition that every remaining integer candidate must violate. No global
nonjoining theorem is established. A hypothetical cycle would pay all native
joins; a control that leaves some joins unpaid cannot prove the cycle exists,
and a failed control cannot exclude other cycles.

Organize the notebook by one object's successive coordinates, not by agent or
round chronology. Every figure should answer: what is the object, what is held
fixed, what varies, what is exact, and what remains free? Lead with geometry;
put proof/source and status immediately below it, with detailed derivations in
an appendix. The intended reader should be able to pause at a picture and explain
both the constraint and the uneliminated alternative in plain language.

## 2. Current landscape and authoritative reading spine

Paths below are relative to this planning folder. Read only the source clauses
needed by a selected figure; a board's state is not mathematical evidence.

| Front | What the document can safely say | What it must leave open | Governing sources |
|---|---|---|---|
| SR01/SR02 | The small (65,41) row was excluded under its basin-free hypothetical. The moderate (10456,6597) row now has canonical native placement, 31-fragment/seven-exchange exclusion, shared-band capacity, rank charging and a stronger minimum floor. | The moderate row is not excluded. Root caps are not peak caps. Many-fragment words and compatible high excursions remain. | [SR01 small rows](../direct-exclusion/actual-orbit-packing/results/SR01-small-row-results.md), [native placement](../direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md), [SR02 disposition](../coordination/rounds/sr02/2026-11-04-sr02-CPR1-06-int.md), SRPF/SRBC/SRNA result files linked there. |
| CR17 | Reviewed research-level results distinguish near-minimum records, canonical roots, order/inversion constraints, and actual local integer histories that survive sharp convex projections. | Discrete completion before convexification; coverage of compulsory inversion endpoints outside the controlled phases; singleton/full-first-hit and gcd complements. Latest returns are not a blanket canonical adoption. | [OTTER17/02 §§11–12](../coordination/rounds/cr17/2026-10-25-cr17-OTTER17-02-work.md), exact peer/review pins there. CR17 is paused. |
| FR07 | On the large fixed row (217976794617,137528045312), the work forces a large weighted selected population, close pairs, reset images and more literal native history. Selected lengths41–44 are excluded in the inherited FR05 scope. | A sufficiently small upper capacity for the SAME compulsory population, original weights and actual incoming/outgoing histories; lengths1–40 remain. Pairwise compatibility and one connected packet are insufficient. | [FR07 scope](../coordination/rounds/fr07/fr07-direct.md), [MAPLE7/02 §§17–18](../coordination/rounds/fr07/2026-10-25-fr07-MAPLE7-02-work.md), exact review register. FR07 is paused; avoid treating all scoped returns as adopted canonical theorems. |
| RP03 | Canonical IAIJ constructs full vectors of locally admitted integer pieces with designated seams unpaid; counted families can retain false cuts. A separate restricted matching theorem supplies exact connector criteria. | Paying all designated seams on one integer vector. Ordered pieces and geometric approximation are not a native cycle. Some constructions are eventual/existential, not small executable fixtures. | [IAIJ-R1–R4](../results/IA-integer-joining-results.md), [RP03 adoption](../coordination/rounds/rp03/2026-10-28-rp03-CPR1-01-int.md). RP03 is closed. |
| Return precision / recovery | Source-reviewed clauses give precise finite-horizon or guarded-family statements and an explanatory detuning/correction/height relation. | Uniform all-time Q* behavior, arbitrary rebound and changing-word/global quantifiers. General assembled package remains deferred, not promoted by this notebook. | [AGATE2/04](../coordination/rounds/sr02/2026-11-01-sr02-AGATE2-04-work.md), [JASPER2/06](../coordination/rounds/sr02/2026-11-01-sr02-JASPER2-06-work.md), exact later review/disposition in CPR1/06 above. |

Use [IA17](../directions/ia-directions-17.md) only for the larger landscape and
inactive/open-route distinctions. In particular generic neutral-source existence
is inactive; the negative-cycle warning is not evidence against every
positive-specific descent argument. Do not revive that route through a caption.

## 3. One coherent visual language

Working title: **Seeing integer closure: height, address, seams and recovery**.
Proposed artifact: `notebooks/nb explainers/ia-closure-geometry.ipynb`.
The notebook is the sole requested deliverable: no web page, standalone HTML
version or separate explanatory export. A short opening gives the current status; six core scenes
carry the main narrative; optional scenes provide depth without an oversized
Run All notebook.

Use the same phase identifiers and witness ID across linked panels. A selection
of one state highlights its temporal position, canonical rank, arithmetic
address and boundary residual. Distinguish three different notions often called
height: numerical state x (usually log-scaled), symbolic bridge depth, and
arithmetic modulus/precision depth. Show their definitions rather than merging
scales. Keep minimum m, canonical root c and peak as different labeled objects.

Use a consistent dark Bokeh theme, accessible colors plus marker/dash encodings,
legends outside plot areas, hover for exact integers/fractions and hypotheses.
Coordinates may be normalized for display, but exact arithmetic owns all
membership, closure and equality decisions. Huge integers must not pass through
floating-point equality tests or JavaScript numeric storage: retain exact strings
and rational/integer calculations in the Python model.

Each scene has an always-visible status: **adopted theorem**, **reviewed source
claim**, **exact illustrative identity**, **specific control**, or **schematic**.
Do not draw missing empirical correlations as though observed. A schematic must
not impersonate a saved trajectory. Avoid a universal family of feasible cycles
as the background of a plot: that family is the object we do not know.

## 4. Core storyboard — mathematical pictures to build first

### Scene A — One word: a rational closure and a sparse integer address

Plot the affine endpoint line $Y=(3^uX+\rho)/2^n$ against the diagonal $Y=X$.
Mark its exact rational intersection $X_*=\rho/D$. In a linked zoom, mark the
native entrance progression $X=r(W)+2^nq$, and show the endpoint residual
$Y-X=(3^u/2^n-1)(X-X_*)$ on that progression. Include source parity admission,
not just integer X ticks. Use a small word for visibility, then the supplied
SR rational control with scale-aware coordinates.

The main picture is a geometric intersection problem: rational affine closure
has a unique point; native integer starts occupy a specific progression. Changing
the word changes BOTH objects. A slider that moves X while holding W fixed
cannot establish a theorem uniform over changing words. Distinguish prescribed
rational branches from ordinary-integer parity. Do not claim rational cycles
are topologically dense without a separately scoped theorem.

**Question answered:** Why is rational closure easy to specify while integer
attachment is an extra condition? **Limit:** one missed intersection does not
rule out all words. This is the opening picture, not an assertion that divisibility
alone explains the obstruction.

### Scene B — A native trajectory and its symbolic bridge are different heights

Linked panels: phase j versus log2(x_j); phase versus cumulative parity
walk/canonical reference; odd-position rank versus canonical advancement.
Mark first coefficient hit, first numerical descent, actual minimum, canonical
cut and actual closest return separately. Reroot only by rotating every object
together. Allow a selected exact finite path, a rational closed control, and a
symbolic legal word; do not silently substitute one for another.

Overlay cumulative correction $S_k=\sum_{j<k,\ w_j=1}\log(1+1/(3x_j))$
and coefficient detuning $\delta_k=k\log2-a_k\log3$; the signed difference
$S_k-\delta_k$ is exactly $\log(x_k/X)$. For native integers $w_j=1$ means
an odd source; for rational controls it is the prescribed odd-branch label,
not ordinary parity of the rational state. Low odd states contribute more correction. This is one
identity in two views, not two independent costs.

**Question answered:** Where does a path acquire the correction required for a
return, and why does a coefficient crossing not force numerical descent?
**Limit:** an observed deep dip does not bound later rebound.

### Scene C — SR's lowest band: cells, images and canonical ranks

Plot the exact two-branch map $F_m$ on $[m,2m)$, with source cells and their
images aligned on two number lines. Use the normalized axes x/m,y/m but keep
the +1 term. Show the image gap with an inset: it can vanish at display scale
without vanishing mathematically. At a small depth b, draw all actual half-open
word cells, the eligible integer residue progression within each, and the
injective images; link each source to its image. The image intervals share ONE
band, rather than each being allowed the whole band independently.

Then connect this geometry to the canonical-rank plot: under the theorem's high-c
guard, high clean slots are confined to the first32 ranks; the remaining forced
high visits advance and contribute to the SAME numerator defect. A diagrammatic
extremal allocation must be labeled an envelope, not an attained target cycle.

Use SRBC-R1–R3 directly. The headline is the source/image conservation of space,
with the889 and915263 consequences in a caption, not bar charts.
**Question answered:** What is the new genuine coupling? **Limit:** capacities
count candidates; they do not place one closed integer orbit in all cells.

### Scene D — SR periodic fragments: forward and backward room must coexist

Plot the curves delimiting joint feasible $(L_A,L_B)$ allocations for fixed
fragment counts, with the row's linked density-demand strip. Use a selector for
(a,b), displaying $U_A(a,b)$ and $U_B(a,b)$ and the actual shared error allowance.
At total30, the demand strip misses the permitted rectangle in every covered
case; the plot should expose the two-case proof rather than enumerate a search.
At31, show the recorded relaxed allocation (19,12;5476,4980) as a hollow point:
it passes these scalar envelopes but has no supplied native joins.

A linked small local trajectory panel shows why cutting at the minimum cannot
create an arbitrary extra piece: the preceding A suffix has length<=2, or the
following B prefix length<=1. A piece-edit interaction illustrates at most four
new cuts per interval exchange. Avoid presenting an arbitrary drawn orbit as a
hypothetical integer cycle.

**Question answered:** Why does this particular class really become impossible?
**Limit:** a lower bound on fragments is not an upper bound on all admissible
words; subdivision does not manufacture a new physical correction budget.

### Scene E — Integer pieces, false seams, and the FR population

Use actual geometric segments (phase versus state) for native pieces, with
open endpoints and exact residuals at designated joins. Pair with a seam plot
of incoming endpoint versus required outgoing entrance: the diagonal means a
paid seam. Locally valid pieces can all be integer while their join points lie
off the diagonal. Preserve the same physical vector when moving between panels.

RP provides the precise language for unpaid seams and restricted connectors.
A small toy is a labeled illustration of the identity; it is NOT advertised
as an effective small witness of an eventual RP theorem. Use a repository exact
witness only if its numerical data and complete hypotheses are available.

For FR, show a small excerpt of the actual common-root/source/image relation,
retaining original weights, common phase labels and reset markers. Overlapping
chronological intervals must remain visibly overlapping; endpoint-disjoint
pairs do not become interval-disjoint. If an adequate fixed fixture is unavailable,
show the exact defining relation and postpone the concrete witness panel rather
than fabricate a successful large-population realization.

**Question answered:** Why don't many forced close pairs yet contradict capacity?
**Limit:** we need a restrictive upper for the same compulsory weighted population,
not a separately optimized set, a different matching, or a count of exits alone.

### Scene F — Return precision, descent and recovery

Use return-error geometry rather than sample-ranking charts. Plot
$\log E$ versus $\log X$ with constant normalized-precision rays, alongside the
same witness's time/height path and cumulative closest-return record. Link selected
endpoints and show signed error as well as its magnitude. For positive integer starts $X>2$ and integer horizons $L>=1$, the source
convention is

```math
E_L(X)=\min_{1\le j\le L}|T^j(X)-X|,\qquad
E_*(X)=\min_{j\ge1}|T^j(X)-X|,
\qquad Q(X;E)=1-\frac{\log E}{\log X}\quad(E>0).
```

Let $Q_L=Q(X;E_L)$ and $Q_*=Q(X;E_*)$ where E is positive. Add unnormalized
precision $P=\log_2(X/E)$ and start size $B=\log_2X$, so Q=P/B.
Do not clip negative Q. For integers E>=1 implies Q<=1; E=1 attains1, while
E=0 is an explicit **exact return** state outside the logarithmic formula,
not a discarded point, a small epsilon, or an ordinary finite Q value.
When $E_*(X)>0$, $Q_L(X)<=Q_*(X)$: finite-horizon quality is a lower bound,
not an upper bound. If $E_*(X)=0$, all-time quality instead uses the explicit
exact-return category.

Use known exact benchmark families only with their reviewed source boundaries.
Show how relative error can tend to zero while Q* tends to zero too, because
start size grows faster than precision. Mark the part of the future actually
proved exhausted. First-descent, fixed-endpoint and all-time measurements must
remain separate. Illustrate harmonic odd-state height and the conditional
necessity of low visits for accurate return; display the still-unbounded
recovery leg as unknown, not as a forbidden region.

### Required focus within Scene F — actual integer paths and the scale conjecture

Maintainer refinement, 2026-11-05: make the actual integer evidence central,
not an optional aside to rational controls. Ask explicitly why normalized
all-time precision **might** tend to zero as the integer start grows. Distinguish
a uniform asymptotic conjecture from a typical-start claim; no sampling measure
or universal limit has been established. Keep exact returns visible and outside
the positive-error formula. An asymptotic statement alone would not exclude
isolated bounded-size cycles.

Build three linked views from source-licensed examples:

- **The actual path and its best return.** Plot phase against log height, with
  the horizontal start level, first descent, every improvement in closest error,
  and the certified all-time minimizer when known. A windowed observation retains
  its unobserved future. Use native integer trajectories, not a rational profile
  relabeled as an integer adversary.
- **Precision bought versus start size.** Link the same examples to P versus
  B=log2(X), with constant-Q rays. Include the changing-word CNR5 family: its
  relative error tends to zero and its unnormalized precision increases, yet
  Q* tends to zero because the required start size grows faster. Its one-odd-run
  terminal grammar forces the height price; the picture must state that this
  explanation is proved for that class, not all trajectories. Use analytic
  expressions for enormous heights rather than constructing unbounded integers.
- **Why the remaining route is descent and recovery.** On the same path overlay
  accumulated positive correction and detuning. Explain how a low visited odd
  state supplies correction and how a near return must subsequently regain
  height. Show conditional time/depth restrictions only with their licensed
  separation bounds and horizons. No established bound rules out all later
  rebounds or all much-longer attaining times.

The evidence supports plausibility in a limited sense: there are analytically
controlled unbounded integer families with Q* tending to zero, and particular
finite observations are consistent with that behavior. The family examples are
stronger than a finite plot, but their special grammar is a selection bias,
not evidence of a uniform law across all integers. Finite basin examples remain
useful illustrations, not a test of the unresolved high-start population.
The strongest visual question is **what forces precision to grow more slowly
than start size, and can a different native family evade that cost?** Preserve
any countervailing evidence rather than designing the display to confirm the
conjecture. Reuse source-reviewed formulas and saved data; this addition does
not commission a new trajectory census.

**Question answered:** Why are spectacularly large integer lifts often poor
normalized-return adversaries, and why is that not a universal theorem?
**Limit:** changing-word, long-time recovery is not controlled by fixed-word or
finite-time asymptotics. No uniform Q*->0 claim is made.

## 5. Optional deeper scenes and the basin comparison

**CR: convex agreement versus discrete attainment.** For one licensed fixed
fiber, plot attainable support points and their convex hull, then the required
same-root/gap slice. A mean inside the hull need not be a discrete support point.
Highlight which actual local histories attain the projection and where their
later native failure is proved. Source selection must preserve the gap4,
gcd/horizon and shared-word guards; a generic convex cartoon is not a theorem
about every completion model. This makes the difference between better linear
inequalities and genuinely new integer information visible.

**Scale: a nearcritical slope is not just a longer path.** Plot integer count
lattice points near $n=u\log_2 3$ with a detuning inset for selected continued-
fraction rows; connect to the height/correction geometry in Scene B. Compare
(65,41), (10456,6597) and the licensed FR row via exact source statements,
not interpolation of difficulty or a purported monotone obstruction law.
Closeness to criticality, number of joins, numerical height and admissible
arithmetic addresses vary differently. The challenge grows through more than
one parameter; cardinality of Q versus Z explains none of this.

**Basins as an additional floor, not a solution to the join.** Use an optional
symbolic threshold B with a clearly conditional assertion: if every positive
integer <=B reaches the trivial cycle, a nontrivial cycle has m>B. Overlay that
excluded numerical region on the same path/height picture. A basin-free cap on
m can then contradict B for specified rows. Keep the SR/FR hypothetical mode
(no basin/external cycle bound) as default. No latest external basin threshold
is needed for this conceptual comparison; importing a concrete one later
requires primary-source verification and exact map/domain conventions.
Known basin membership can close a particular demonstrated trajectory, but
does not turn a finite sampled closest return into an all-time optimum without
accounting for its remaining future.

**What is elegant, mysterious and beautiful.** The final prose should point back
to specific pictures: one order-preserving band map controls both source and
image room; native minimum adjacency strengthens a global circular argument;
ordinary integer pieces can faithfully shadow rational geometry while failing
at explicitly marked seams. The mystery is whether retained joint arithmetic
forces an unavoidable failure in every remaining class, not whether the
individual formulas can be rewritten once again.

## 6. Implementation sequence and conventions

1. **Source/witness selection.** Pin exact result/review versions for each scene.
   Build a small manifest distinguishing adopted math, source-reviewed clauses,
   retained controls and schematic identities. Resolve direct-source wording
   before rendering; do not inherit old notebook proof claims as priors.
2. **First visual draft: A, B and C.** Establish one consistent witness model,
   exact rational/native membership, linked selections and scale handling.
   These should make the distinction between symbolic and numerical objects
   understandable before introducing FR's large population.
3. **Complete D, E and F.** Reuse saved fixtures or explicit analytic formulas;
   no new census, long trajectories, search for novel adversaries or external
   model calls. If a scene requires missing research evidence, keep that panel
   pending and continue the others. Fix an input/size budget before rendering
   any large saved profile; no unbounded slider-triggered calculations.
4. **Optional CR/scale/basin scenes.** Add only if they clarify the central
   narrative rather than repeat it. Finish with precise unknowns and possible
   kinds of new information, not a numerical estimate of percent solved.
5. **Semantic and visual QA.** Independent source-to-caption review is required
   for newly assembled mathematical explanations. Execute only the new notebook
   and focused model tests; inspect every rendered Bokeh scene, linked selection,
   legends, small screens and exact hover strings. Check edge cases: exact return,
   repeated phases, rational nonintegrality and a future not yet exhausted.
6. **Delivery.** Commit the notebook, reusable logic, plot builders and fixture
   provenance. The reader-facing deliverable is the notebook alone. Keep existing notebooks and
   outputs untouched. If static images are needed for notebook QA, use a companion
   `tools/generate_*.py` entry point with fresh Chrome per figure; a separate
   image or web publication is not required. Do not turn the notebook into a
   second theorem registry or a replacement IA strategic direction.

Reference notebooks to reuse for presentation:
`notebooks/nb explainers/ia-v5-boundary-explorer.ipynb` (same-object linked
coordinates), `layer1_sturmian_cylinder_mechanics.ipynb` (geometric primers),
`ppa-window-atlas.ipynb` (exact hover/linked selection), and
`notebooks/nb cycles/integer_cylinder_program_explainer.ipynb` (cylinder narrative).
Their historical mathematical claims need source checking; particularly avoid
carrying forward any promise that a later layer already excludes all integers.

Use short notebook setup cells, absolute imports and repository-root discovery,
matching `ia-v5-boundary-explorer`. Reuse `collatz.explainers.render` styling and
`collatz.v5_boundary_plots` conventions after inspecting their dependencies.
Keep exact math in a small pure `collatz` module and Bokeh construction in its
plot/display companion; notebook cells provide narration and calls. Follow
`docs/notebook-import-modernization.md`, `docs/workflow/artifacts.md` and module
boundaries; no migration of old notebooks is part of this task.

## 7. Completion standard

A reader can distinguish: (a) rational closure, (b) native finite integer path,
(c) integer pieces with unpaid seams, and (d) a hypothetical full integer cycle;
identify minimum/canonical/peak and all-time versus finite return quality;
explain at least one real SR exclusion mechanism; and point to the exact missing
joint condition without mistaking an unknown for an impossibility theorem.

The planning pass creates no new experiments, fixture claims or notebook outputs.
The next deliverable is the first three-scene notebook draft, followed by the
remaining scenes under this plan. Current research rounds remain paused/retired.

## Planning review

Independent read-only semantic review by `/root/consolidation_board_review`
accepted the storyboard/scope at initial blob
`19fb6a856fd7f86094626c3f2b157731b448d7ac`, subject to two clarifications now
applied: the integer-start/horizon and positive-error guard for Q_L<=Q*, and
prescribed branch labels for rational correction sums with the signed identity
S_k-delta_k. No exclusion, canonical-adoption or research-activation inference
is licensed by this planning review. Actual notebook formulas/captions and
implemented witnesses still require their own source-to-destination check.

The 2026-11-05 actual-integer/scale-conjecture refinement and notebook-only
delivery received independent semantic **PASS**, no required fixes, from the
same reviewer at blob `a891f9b213acd8a13660896fa376a96b4470ef48`.
