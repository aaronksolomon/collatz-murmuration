# LR01 — Integer entrances, low states and return

Status: published prelaunch specification, revised at the maintainer's request.
The [board](lr01-role-status.md) governs review and activation. [CPR1/01](2026-11-20-lr01-CPR1-01-prop.md) records the initial setup and its fixed arithmetic checks.

## Shared question

**What makes an actual positive integer entrance approach or miss the rational
closing root of its own itinerary? What can that mechanism tell us about
the possibility of exact integer return?** Follow one entrance into its low
states and through its own recovery. Seek a relation between what the path
has already done and what it can still do. The discovery could be a connection
to an existing theorem, an intrinsically Collatz structure, or a construction
showing why an apparent dependence breaks down.

[CSA1](../../2026-11-20-CSA1-01-rev.md) suggests that states carrying the
return correction may be forced to repeat histories or pay for keeping them
distinct. Treat this as a leading explanation to test against a genuinely
different one. All four constructors may replace their starting model, explore
other rows and revisit the closed problem when it clarifies the open one.
Use the [structural heuristics](../../../reference/ia-structural-heuristics.md)
and [prior map](lr01-prior-map.md) to seek the strongest applicable internal
result and external mathematics. A newly invented object earns its place if
it predicts a dependence, identifies an obstruction, or explains an attainable
family better than the strongest prior. A proof that an effect is absent on a
well-specified class can do the same.

## Primary discriminator and broader controls

Use the authoritative [SRRA common context and R1–R5](../../../direct-exclusion/actual-orbit-packing/results/SR04-native-root-alignment-results.md)
on one actual shortcut trajectory: $x>2$, every state through step 485 above
two, exactly 306 odd sources, endpoint $y$, and nonzero miss $E=x-y$.
Write $\theta=3^{306}/2^{485}$, $g=1-\theta$, rational closing root $\xi$,
and $\delta=|1-\xi/x|=|E|/(gx)$. The concrete hard sector is
$0<\delta\le1/4$, not an improved $Q_{\rm end}$ caused only by smaller $x$.
Its existence is not assumed; a conditional analysis need not first produce it.

Under the explicitly imported finite recovery premises, SRRA-R4 gives for the
same canonical/actual minimum $m=x_k$, arrival odd count $a$ and remaining
suffix length $\ell$ / odd count $R$:

```math
266\le k\le477,\quad 8\le\ell\le219,\quad a\ge160,\quad R\le146,
\qquad \tfrac45\,977<m<96079,\quad m\equiv7,11\pmod{12},
```
```math
2256663\le x<8601188876/\theta<2^{34}.
```

These are necessary carrier conditions, not attainment. The actual future from
that same $m$ reaches two by 240 steps. Retain that future, entrance, counts,
minimum, native seam, and all correction factors on one object. Basin-free
arguments are welcome, but do not silently use these finite-premise bounds in
a basin-free claim. No new enumeration of the carrier is requested.

Explore other rows or hypothetical least cycles when they isolate the mechanism;
state exactly what transfers back. Closed cycles, native open paths, rational
profiles and separately native/unjoined pieces are distinct populations.
A rational closing profile of an open integer path is not an integer cycle.
Repeated-state claims require distinctness or a separate periodic branch;
for this finite-recovery carrier, a repeated state above two would contradict
its actual eventual arrival at two. Outside it, supply the needed premise.

## What an argument must add

CSA1 §§4–5 put distinct low centers with identical supplied past/future in a
mixed-prime lattice and bound their correction contribution. Singleton context
classes receive no improvement. It is not enough to find repetitions high in
the path, multiply pair savings using the same factors, or choose unattached
low sources. Every uncovered odd source still contributes. Compare any claimed
new estimate with SRRA-R5 and ordinary distinct-odd-state packing first.

CSA1's proposed mechanism requires **enough correction to be carried by states
whose placement on the same path also restricts their contexts**. Ask whether the available arrival
and recovery force that event, force an alternative restriction when it fails,
or can keep the contexts diverse at negligible cost. Structural information
about that alternative is valuable even without exclusion. Do not define a
cost only by rewriting the endpoint equation and then call it compulsory loss.

Paper 22's ordinary upper-parent window on 485/306 has 253 odd transitions and
401 shortcut steps. This is longer than the entire available post-minimum
suffix (at most 146 odd sources / 219 steps). Its minimum theorem uses closed
cyclic products and actual paired odd states. No periodic wrap, complementary
cycle product, or second entrance is free on an open path. A shorter-context
argument needs its own proof; replacing 253/401 by 146/219 is not a theorem
specialization. Paid extension through SRRA-R2 retains the same miss and finite
future, not arbitrary cyclic history.

The scout's 12-past/12-future test is optional: spacing exceeds the low band
when the past has at least three odd sources. It detects an impossible collision
if that collision is independently forced. It neither proves collisions occur
nor says every center has that history. An absence of collisions is expected
on native paths; measuring it alone supplies no new restriction.

## Two places to look for a connection

**Record recovery and numerical order.** Paper 22/v4, Corollary 12, equation
(60), applies to a finite sequence of distinct consecutive odd states whose
last state is a strict record. There is such a segment on the conditional
485 carrier. Start at its odd minimum $m<96079$. The selected endpoint
satisfies $y>\theta\,2256663>2^{21}$. The last odd source $z$ before $y$
satisfies $y\le(3z+1)/2$, hence $z>2^{20}$. Stop at the first odd state
above $2^{20}$. It is a strict record on this prefix from $m$. Eventual
arrival at two supplies distinctness. For this segment the corollary relates
length, minimum and how often the next-odd map disrupts adjacency in the
numerical ordering. SRRA-R1 also identifies the order of source states on
the aligned row from the chronological parity counts. Do the disruptions
have to occur at low ranks where correction is earned, or can the recovery
put them all high? Which property of the incoming path could decide?
The pure ascent from $2^d-1$ following Corollary 12 attains its bound with
one rank interval. It supplies a sharp challenge with the incoming attachment
still to be paid.

**A larger-sieve question across many low centers.** For $r\ge2$ distinct
actual odd centers $s_i$ in a band of width $B$, consider the ordinary integer
$V=\prod_{i<j}|s_i-s_j|$. On each pair, let $\ell_{ij}$ be a supplied common
future length in shortcut steps and $a_{ij}$ the odd count in a supplied
common past. Either can be zero. CSA1's elementary divisibility gives

```math
2^{\sum_{i<j}\ell_{ij}}3^{\sum_{i<j}a_{ij}}\mid V,\qquad
V\le B^{\binom r2}.
```

This connects short matches of different lengths even when all full context
labels are distinct. Gallagher's larger sieve, Theorem 1 and its proof,
explains how occupied prime-power classes control pair differences. Its
numerical bound has a positivity hypothesis. Applying that theorem would
require independently justified occupancy bounds for the selected centers.
Even arbitrary odd sets have forced congruences. Hold fixed the band, count,
parity and other proved residue restrictions when testing for extra structure.
Can the arrival and recovery predict **excess concentration at the states
carrying correction** before the numerical states themselves are supplied?
If complete state differences are needed to obtain the excess, identify what
this method observes and which information about the path it loses. The product
display alone is an elementary consequence. Any contribution lies in the
mechanism controlling its inputs or in a precise obstruction to controlling them.

## Working together on one object

At the start, independently propose what could explain alignment. Share a
partial claim, a concrete counterexample, or the first implication you cannot
justify as soon as another researcher could use it. The lead keeps one map in
owned work with links to contributions, their strongest prior and the precise
constraint each needs from a peer. Start from the [board](lr01-role-status.md)
and follow the mathematics across roles.

A first exchange can use the same conditional 485 arrival and its
first-crossing segment. The rank researcher marks which low states can sit
in transported gaps. The sieve researcher asks whether those same indices
force congruences beyond ordinary odd packing. The lead checks how much
correction those indices actually carry, retaining all uncovered factors.
The independent scout can challenge the whole account with a rival prediction.
For an explicit comparison, Paper 147/v1 §6 supplies a native descent and
recovery on other rows with relative return and vanishing normalized precision.
Preserve the changed row and precision notion. Researchers may choose a better
common object and explain what it holds fixed.

At the first substantive disagreement, apply the competing explanations to the
same marked trajectory, construction, or conditional class. Name the prediction
on which they differ, the first missing premise, and the conclusion that would
change with it. If the approaches yield one identity in different coordinates,
choose a new question from the surviving freedom. If a peer finds a better
representation, the other researchers can change roles to refute, extend or
generalize it. Share named results through existing owned work and board rows
as evidence arrives. Continue independent work while a peer is unavailable.

## Outcome branches

| Discriminator | Preserve | Next mathematical action / terminal disposition |
|---|---|---|
| A different structure predicts alignment or explains cheap avoidance | A falsifiable implication, same-path comparison and scope | Test where its prediction separates from recurrence and whether the cause survives a change of row |
| Rank or sieve data add only generic packing | A matched control or identity showing exactly what the statistic forgets | Try the first discarded transition or arrival attachment on the same indices, or close the scoped approach |
| A low collision is forced in a specified class | Same-path theorem, available windows, numerical band and coverage proof | Apply spacing only there; identify which arrival/recovery premise forced localization and test removing it |
| Context avoidance entails an independently proved loss | Joint inequality and exact nonduplicated factors/height budget | Compare loss with the same path's required correction; characterize equality or the surviving free parameter |
| A native family avoids the proposed event cheaply | Exact paths, scale, contexts and all paid/omitted target predicates | Identify how it preserves diversity while recovering; test that construction against the strongest remaining attachment predicate |
| All classes can be singleton or the capacity bound never fires in the chosen relaxation | Exact relaxation, witness/free mode and projection showing why | Record a scoped method limit; ask which realized transition/low-state placement that relaxation forgot, with a precise restoration test |
| A proposed cost telescopes to the seam, or the prior already covers it | Algebraic equivalence or exact coverage dictionary | Prune it as a new obstruction; continue only on an identified multi-state or localization implication absent from the prior |
| Only rational/unjoined controls survive | Explicit missing integer joining or recovery condition | Analyze that attachment on the same control, or close the claim as a limited counterexample; no target-survivor claim |
| Imported theorem/translation is unresolved | First unsupported implication and unaffected elementary scope | Hold only dependent claims; finish direct same-path analysis or export the precise repair task |

Do not automatically launch a larger search after an adverse outcome. A finite
sample may expose a mechanism or falsify a quantified assertion, not certify
uniform recurrence or generic cycle exclusion. Before a bounded probe, name
which branch its outcomes distinguish and what remains meaningful if the
statistic is always zero or reconstruction of the original word is required.

## Explicit exclusions

Do not reopen RD01's covered two-interval denominator-growth family; prove a new
hypothesis map before using its bounds elsewhere. A large closing denominator
and a small nonzero miss are compatible, not opposing budgets (CSA1 §3.2).
Do not sell the CRT/seam identity as a new charge. Arrival depth alone is not
bounded by valley size, and unions of different native histories can have
adjacent entrances (CSA1 §7). Those controls omit target recovery and do not
settle the joined question. Paper 22's minimum-is-a-defect conclusion does not
exclude defect-minimum cycles or this open-path target. No novelty claim is
licensed by changing notation, no full paper adoption is assigned, and no
canonical result promotion, external publication or global IA reset is selected.
