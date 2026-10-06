# Cap-Tower First-Return Work 03

Date opened: 2026-07-29

Status: closed after Entry 14; continued by
[`cap-tower-first-return-work-04.md`](./cap-tower-first-return-work-04.md)

Predecessor:
[`cap-tower-first-return-work-02.md`](./cap-tower-first-return-work-02.md)

## Seed Context

This ledger begins after Entry 20 of the predecessor. Section 13 Steps 1--5
of the
[`CTF Geometry and Mechanics Research Proposal`](./ctf-geometry-mechanics-proposal-2026-07-28.md)
are complete. The focused Step 6 structural-review prompt has been prepared
and audited but has not yet received a theory return. The user has separately
authorized a simple, controlled first pass on larger-row genealogy; this is
an exploratory measurement, not an automatic Step 7 strategy adoption.

The exact imported interfaces are:

1. CTF-R6--CTF-R6a, the reconstructive modular debt rule, bounded
   post-height alphabet, class rotation, Archimedean carry, and exact
   synchronization wall;
2. CTF-R8--CTF-R8a, indexed phase conjugacy and fixed-clock physical
   rerooting with its nonconstant clock coboundary;
3. CTF-R9--CTF-R10, exact cap-layer face algebra and weighted
   common-refinement return calculus; and
4. CTF-R11, the exact two-leaf rooted edit and associative prefix-extrema
   decoder.

The completed Step 5 pilot found exact row-global flat cap and normalized
rewrites, an exact hierarchical rooted decoder, substantial within-row block
reuse, and almost no frozen exact-digest transfer to the next pilot row. It
did not prove a finite grammar, intrinsic unbounded memory, or a universal
causal lower bound.

No empirical $\sqrt u$ information law has been established. A two-level
block implementation with block length near $\sqrt u$ gives the ordinary
$O(\sqrt u)$ recompute/scan tradeoff, while CTF-R11's balanced tree gives
$O(\log u)$ root updates after $O(u)$ preprocessing. Both are
data-structure consequences; explicit rooted levels or a full top mask still
cost $O(u)$ to emit.

The first larger-row targets are:

```math
(65,41)=(19,12)+(46,29)
```

and

```math
(100,63)=(73,46)+(27,17).
```

The first row is a close continued-fraction boundary row whose ordered
parents have opposite determinant signs. The second is a comparable-size
positive-determinant control whose ordered parents are both
positive-determinant. Since cokernels change with $D$, no residues are
identified across rows.

## Entry 1: Larger-Row Genealogy First-Pass Preregistration

**Status: frozen 2026-07-29 before implementation or probe execution.**

### Question

Can the exact lower-mechanical word, determinant defect, fixed-clock root,
and a controlled height-one legal family be transported through the
continued-fraction parent decomposition at $u=41$ and $u=63$ without
enumerating the legal-profile population or closing a modular vector cycle?

This first pass tests exact interfaces and records residuals. It is not a
search for a fitted motif dictionary.

### Frozen rows and parent order

For each child, derive its determinant-one Farey parents arithmetically and
order them by increasing slope:

| child | lower parent | upper parent | intended role |
|---|---|---|---|
| $(65,41)$ | $(19,12)$ | $(46,29)$ | close mixed-sign-parent target |
| $(100,63)$ | $(73,46)$ | $(27,17)$ | positive-parent size control |

Writing $z=n-u$, the lower-mechanical increment word is

```math
a_t(n,u)
=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor.
```

The frozen word prediction is literal lower-then-upper concatenation, with
no fitted rotation:

```math
a^{\mathrm{child}}
=
a^{\mathrm{lower}}a^{\mathrm{upper}}.
```

The frozen determinant composition is

```math
D_{\mathrm{child}}
=
2^{n_{\mathrm{upper}}}D_{\mathrm{lower}}
+
3^{u_{\mathrm{lower}}}D_{\mathrm{upper}}.
```

Failure of either identity is fatal for this first-pass genealogy
interface.

### Controlled profile family

On each of the six displayed rows, include the height-zero profile and every
height-one singleton

```math
L^{(j)}=\mathbf1_{\{j\}}
```

that is legal on its fixed lower-mechanical clock. There must be exactly
$z$ legal singleton profiles, at the phases satisfying
$a_{j-1}=1$.

For each child parent block, zero-pad every parent singleton into the child
row at the declared concatenation offset. Record whether it remains child
legal. A failed lift is data, not a probe failure; store the first failed
cyclic legality phase and whether that phase crosses the parent seam.

For every accepted child singleton, record:

1. the exact gap word, root shift, inverse phase, rooted gap, rooted levels,
   height, and top mask;
2. the direct CTF-R11 centered prefix-extrema summary and the exact
   lower/upper block composition of that summary;
3. the dyadic source, character residue modulo the child's $D$, and additive
   class order;
4. modular debt states through the fixed depth $B=8$, including emitted
   bits, exact source reconstruction, bounded-state entry information, and
   the class-shadow identity
   $\operatorname{cl}_A(Q_B)=2^{-B}\operatorname{cl}_A(v)$; and
5. parent-block location, seam distance, and whether the singleton is the
   zero-padded image of a legal parent singleton.

The fixed depth is a bounded causal diagnostic, not a cycle-closure claim.
No factorization of the class order or literal multiplicative-order search
is required.

### Durable artifacts and gates

The probe must stream accepted row, profile, and lift records to JSONL,
`fsync` each completed unit, checkpoint counters and hashes before the next
unit, emit progress at least every few seconds, and be launchable detached
under `screen` with combined stdout/stderr in a durable log. It must write a
generated summary and metadata under `working_data/cap_tower_first_return/`;
the completed round receives one factual multi-run summary in the same
folder.

Fatal gates are:

1. wrong Farey determinant or parent sum;
2. failed literal word concatenation;
3. failed determinant or relative-defect composition;
4. a singleton count other than $z$;
5. failed CTF-R8a inverse reconstruction;
6. disagreement between direct and block-composed prefix-extrema summaries;
7. failed debt reconstruction or class-shadow transport; or
8. a nonempty validation-failure stream.

Interpretive outcomes such as failed parent-profile lifts, new root phases,
large class orders, seam sensitivity, or lack of cross-row summary equality
are recorded without fitting a repair.

### Stop boundary

This first pass stops before height-two profile families, fixed-height
two-top edits, first-return common-refinement comparison, full modular cycle
materialization, empirical grammar scoring, M6 validation, a universal M7
claim, or reverse zero-basin analysis. Any extension requires a result-driven
new ledger entry with its own prospective predicate.

## Entry 2: Pre-Execution Seam And Carry Transport Completion

**Status: frozen 2026-07-29 before implementation or probe execution.**

Independent design review confirmed the two literal child-word
concatenations and identified the first pass's nontrivial row interface.
Parent prefix summaries cannot be tensor-composed in their native
coordinates because their leaves use different $(u,z)$. Each parent block
must first be rescored in the child centered coordinates

```math
x_t^{\mathrm{child}}
=
u_{\mathrm{child}}\gamma_t-z_{\mathrm{child}}.
```

For ordered determinant-one parents, the two baseline block totals are
then exactly

```math
\operatorname{Tot}_{\mathrm{lower}}=-1,
\qquad
\operatorname{Tot}_{\mathrm{upper}}=+1.
```

This unit seam imbalance is the Farey determinant in the rooted
prefix-extrema geometry. The first pass will record both rebased block
summaries and require their exact composition to equal the direct child
summary. It will not compare or pool native parent summaries as though they
belonged to one alphabet.

The probe will also compare carry mechanics directly. For each legal parent
singleton, use the fixed-indexed height-one source and its zero-padded child
lift. Run the parent and child modular debt recurrences through the frozen
depth $B=8$. At every depth, compare:

1. the standalone parent state with the corresponding child-block
   restriction; and
2. the emitted parent bits with the corresponding child-block restriction.

The recurrence at phase $t$ reads only phases $t$ and $t+1$. Therefore a
parent/child disagreement introduced by replacing the parent's cyclic wrap
with the child seam can propagate backward by at most one phase per scale.
At depth $B$, every mismatch must lie among the last
$\min(B,u_{\mathrm{parent}})$ phases of that parent block. A mismatch outside
this exact seam cone is a fatal falsification. Mismatch cardinality and
distance from the seam inside the permitted cone are factual outputs.

These comparisons use indexed sources so the parent and child block
coordinates align. Physical rooted geometry is reported separately.
Rerooting can change height; in particular, an indexed height-one singleton
at a block boundary may have a height-zero physical root. Rooted and indexed
debt states must not be mixed.

The negative-$D$ parent $(19,12)$ participates only in exact word, gap,
root, and odd-determinant debt-recurrence checks. No positive Green-response,
positive-basin, or positive first-return conclusion is assigned to it.

The determinant composition is an algebraic row-sum identity. The
evidence-bearing outcomes are instead:

1. literal phase-zero Christoffel word concatenation;
2. the child-rebased $(-1,+1)$ seam geometry;
3. exact block-composed rooted summaries;
4. profile-lift behavior; and
5. bounded debt residuals confined to the proved seam cone.

## Entry 3: Larger-Row Genealogy First-Pass Result

**Status: completed and independently audited 2026-07-29.**

The preregistered pass completed on both child rows with 195 durable records,
569 exact validations, and an empty failure stream. The record census was two
row genealogies, 128 profiles, and 65 parent-to-child lifts. The declared
family was exhausted exactly: six height-zero controls, all 122 legal
singletons on the six rows, four height-zero block lifts, and all 61 parent
singleton lifts.

The authoritative run is v3. The first prefix bound pre-format source; v2
bound the formatter-clean source but serialized the child-rebased block
composition only for the baseline profiles. An artifact audit identified
that contract omission. V3 records and independently validates the split,
lower, upper, direct, and composed summaries for all 63 child profiles.
After removal of that new field and its schema label, the v3 scientific core
is identical to the earlier streams.

### Exact row and seam interfaces

Both ordered Christoffel genealogies hold literally at phase zero:

```math
(65,41)=(19,12)+(46,29),
\qquad
(100,63)=(73,46)+(27,17).
```

The parent sums, determinant-one order, mechanical-word concatenations,
determinant compositions, and relative-defect compositions all recompute
exactly. The child determinants are

```math
D_{65,41}=420491770248316829
```

and

```math
D_{100,63}=123089326797391906610753508949.
```

For $(65,41)$ the parent determinant signs are $(-,+)$ and the sum of the
absolute determinant-composition terms is
$3.3940902662878951\,|D_{65,41}|$. For the positive-parent control
$(100,63)$ the same condition is exactly $1$. Thus the first genealogy
contains substantial exact cancellation while the second does not.

After both parent blocks are rescored with the child leaf, the baseline
block totals are exactly $(-1,+1)$ for both rows. Direct and composed
prefix-extrema summaries agree for all child profiles. Among the 61 child
singletons:

1. the 57 profiles away from phase zero and the internal seam retain
   $(-1,+1)$;
2. phase zero changes the totals to $(u-1,-(u-1))$, namely
   $(40,-40)$ and $(62,-62)$, moves the physical root to the internal seam
   at phase $12$ or $46$, and reduces rooted height to zero; and
3. the internal-seam singleton changes the totals to
   $(-(u+1),u+1)$, namely $(-42,42)$ and $(-64,64)$, while the root stays at
   phase zero.

This is an exact finite geometry/genealogy boundary law for the declared
profiles. It is not a fitted grammar or a $\sqrt u$ information law.

### Profiles and $D$-arithmetic

Every parent singleton lift remains child legal. The four parent singleton
sets zero-pad to a disjoint partition of the 24 and 37 child singleton
families. Apart from the phase-zero root collapse just described, rooted
height remains one.

The obstruction classes distinguish the children even though their local
seam geometry agrees:

1. on $(65,41)$, 22 singleton classes have full additive order
   $D_{65,41}$, phase $26$ has order $D_{65,41}/29$, and phase $28$ has
   order $D_{65,41}/19$;
2. on $(100,63)$, all 37 singleton classes have full additive order
   $D_{100,63}$; and
3. neither child has a zero-class singleton.

These are row-local cokernel facts. They do not identify residues across
different $D$ or establish that mixed-sign cancellation causes the two
reduced orders.

### Bounded carry transport

All 585 stored state comparisons and 520 stored emitted-bit comparisons
through depth $B=8$ independently recompute. There are no mismatches outside
the preregistered backward seam cone.

The stronger post-run fact is an exact translated residual identity. Of the
65 lifts, 53 have identical parent/child state traces and 57 have identical
emitted-bit traces. The 12 nonzero state residuals are precisely the
parent-relative singleton phases $0$, $2$, and $4$ in each of the four
blocks. After aligning coordinates by distance from the outgoing seam, their
exact integer state-difference and bit-difference vectors are identical
across all four parents, not merely equal in support or cardinality. The
first state disagreements for relative phases $0$, $2$, and $4$ occur at
depths $1$, $4$, and $7$, respectively.

The most informative separation is therefore:

1. a common local, bounded seam response across four blocks with different
   lengths and determinant signs; versus
2. strongly row-dependent determinant cancellation and obstruction-class
   orders.

This makes substantially larger rows meaningful to probe without
enumerating their full legal populations. It does not yet show that the
seam response persists to arbitrary depth, higher height, other Farey
triples, or a finite-state transducer.

### Decision and boundary

The result does not justify a blind expansion to more rows. The smallest
logical next step is a theory-first derivation of the translated seam
recurrence, using the parent/child wrap replacement and the phase-$0,2,4$
onset pattern as exact targets. A later computation should be frozen only
after that derivation states a depth, profile family, and falsification
witness. No height-two family, population enumeration, long cycle,
first-return comparison, M6 validation, universal M7 transport claim, or
reverse zero-basin run is authorized here.

Section 13 Step 6 also remains outstanding: its prepared structural-review
prompt has not received a theory return. This user-directed row pilot does
not replace that return or reconcile the canonical IA strategy stack.

Artifacts:

- [factual round summary](../../../../working_data/cap_tower_first_return/ctf_row_genealogy_first_pass_round_20260729.md)
- [generated v3 summary](../../../../working_data/cap_tower_first_return/ctf_row_genealogy_first_pass_v3_20260729_summary.md)
- [v3 record stream](../../../../working_data/cap_tower_first_return/ctf_row_genealogy_first_pass_v3_20260729_records.jsonl)
- [v3 failure stream](../../../../working_data/cap_tower_first_return/ctf_row_genealogy_first_pass_v3_20260729_failures.jsonl)
- [v3 checkpoint](../../../../working_data/cap_tower_first_return/ctf_row_genealogy_first_pass_v3_20260729_checkpoint.json)
- [v3 metadata](../../../../working_data/cap_tower_first_return/ctf_row_genealogy_first_pass_v3_20260729_metadata.json)
- [v3 run log](../../../../working_data/cap_tower_first_return/ctf_row_genealogy_first_pass_v3_20260729.log)
- [v3 detached launcher](../../../../working_data/cap_tower_first_return/run_ctf_row_genealogy_first_pass_v3_20260729.zsh)
- [probe](../../../../tools/probe_ctf_row_genealogy.py)
- [focused tests](../../../../tests/test_probe_ctf_row_genealogy.py)

The record-stream SHA-256 is
`306edd9fc56a0380f4c57c76d2946a6e50f7ad963e63221524374af7f5cd059e`;
the empty failure-stream SHA-256 is
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`;
the dependency-manifest SHA-256 is
`3f71a640df8780fec685a36f762d6116444e29082483b95802b50e1a305eb03f`;
and the frozen protocol SHA-256 is
`8b7cb5d076e279d3c7ed4f6a6e0b8395fc1f9c38ca1045c8b2a3cb9e0dd45bc5`.
The independent artifact audit returned PASS with no material discrepancy.

## Entry 4: Post-Pilot Data-Review Handoff

**Status: prepared and independently audited 2026-07-29; awaiting direct
user submission.**

The compact GPT handoff
[`prompts/ctf-post-pilot-data-review-2026-07-29.md`](prompts/ctf-post-pilot-data-review-2026-07-29.md)
is designed to accompany State Packet 06 and the prior GPT-authored CTF-R5
rigidity/decorated-exchange response. It does not restate those materials.

The prompt supplies:

1. the exact promoted scopes of CTF-R6--CTF-R11 and the mapping of the finite
   rounds to CTF-E7--CTF-E14;
2. the M3 exchange census and three-row M1--M2 shared-orbit reference data;
3. all seven subsequent authoritative computation rounds from M4a through
   the larger-row genealogy v3 pass;
4. explicit finite-domain, integrality, cokernel, compression/transfer, and
   debt-depth boundaries; and
5. links to the promoted result files and every governing factual run
   summary.

The digest reports computation definitions and minimal exact results without
a Codex interpretation or proposed program direction. It asks GPT to
separate finite consequences from conjectural statements and does not
authorize a new search. The larger-row genealogy remains unpromoted and is
identified as work-ledger/factual-summary evidence only.

An independent line-by-line audit returned PASS. It checked the promoted
theorem hypotheses, empirical labels, all numerical tables and counts,
run chronology, authoritative-prefix boundaries, relative links, and
coverage of the complete post-pilot Section 13 sequence. A separate
neutrality audit found no Codex-originated interpretation in the data digest.

The prompt SHA-256 is
`0f7fd0c6e8748251a75db799869228fb9ca79338fe89201a19804299a1917203`.
Codex has not submitted the prompt, invoked an external model, created a
runner, or altered State Packet 06 or the canonical IA directions.

## Entry 5: Post-Pilot Prompt Repair

**Status: repaired and audited 2026-07-29; awaiting direct user
submission.**

The opening repaired by the user was preserved. Beginning with the promoted
results section, the handoff now gives CTF-R6--CTF-R11 as compact conditions
and exact statements only. A theorem-source audit restored the required
legal-profile, layer, fixed-row, deletion-path, common-refinement, and
decoder-storage hypotheses.

The empirical digest retains the CTF-E7--CTF-E14 results and the unpromoted
larger-row comparison in `Computed` / `Summary` / `Cases` form. A separate
artifact audit corrected four labels or scopes: class-shadow period,
source-arc refinement anatomy, the empty rooted flat dictionary, and the
12 translated seam comparisons. The larger-row height-zero/singleton and
$B\le8$ boundaries are explicit.

Formatting, math notation, and all local artifact links pass validation.
The repaired prompt SHA-256 is
`c2ab92172b994efefd37183c5ca14b2bc18c6a5be6d9c58cbd0ce334985ff13f`.
Codex has not submitted the prompt or invoked an external model.

## Entry 6: Explicit Result Boundaries in Post-Pilot Prompt

**Status: completed 2026-07-29.**

For readable reference boundaries, the post-pilot handoff now gives each
promoted theorem its own full heading from CTF-R6 through CTF-R11, including
the lettered results CTF-R6a, CTF-R7a--CTF-R7c, and CTF-R8a. The computation
snapshot likewise identifies CTF-E7 through CTF-E14 individually. The
larger-row genealogy and bounded-carry pass remains explicitly unpromoted;
no result code was assigned.

No mathematical statement, empirical count, or interpretation was changed.
The revised prompt SHA-256 is
`bf5d91e765d5eb7909378c5208639b7d3436bebae845514223e472e7303cbbc0`.

## Entry 7: CTF-R6 Hypothesis-Scope Clarification

**Status: completed 2026-07-29.**

The CTF-R6 digest previously used sequential “additional conditions” labels
whose reach was visually ambiguous. It now separates five subresults into
explicit condition/statement pairs: recurrence and class rotation,
post-height bounds, causal support, zero-class termination, and the lattice
terminating basin. No hypothesis is inherited implicitly across those
boundaries.

The mathematics is unchanged. The revised prompt SHA-256 is
`72a5d71d7eb5d369ecfb22b5b1d6c18080fbc61beb555711d7e59f998066087b`.

## Entry 8: Promoted-Result Condition Reading Convention

**Status: completed 2026-07-29.**

The prompt now states the condition-scope convention for all promoted
results. Within one result, an unqualified conditions block remains active
until the next conditions block or result heading. A conditions block
qualified by a named claim governs only the immediately following named
claim/formula block. CTF-R10's integral-response condition is correspondingly
labeled as specific to its adjacent congruences.

This resolves both possible ambiguities: CTF-R6's first conditions govern
only its recurrence/reconstruction/class-rotation block, while a single
unqualified block in results such as CTF-R9 can govern all displayed claims
in that result. The mathematics is unchanged. The revised prompt SHA-256 is
`2c99c9bc6e98feedb2ae44e0c064cdea7f16bc9419843dfe766337d76dae9d5e`.

## Entry 9: Visual Separation of Independent Result Groups

**Status: completed 2026-07-29.**

Explicit rendered line breaks now separate the five independently scoped
condition/statement groups in CTF-R6. The separately conditioned adjacent
congruences in CTF-R10 receive the same visual boundary. Results whose
independent parts already have their own full result-code headings require
no additional separator.

No mathematical or empirical content changed. The revised prompt SHA-256 is
`a270a2da04e50c99577ed95cc8be987d13688cc1f588b02551b9955075a3ab75`.

## Entry 10: Post-Pilot Theory Return And Vertical Closure Reorganization

**Status: received, preserved, and audited 2026-07-29.**

The theory-agent response to the
[`CTF Post-Pilot Computation Review`](./prompts/ctf-post-pilot-data-review-2026-07-29.md)
is preserved byte-for-byte as
[`ctf-post-pilot-review-theory-return-2026-07-29.txt`](./snapshots/ctf-post-pilot-review-theory-return-2026-07-29.txt).
It has 21,143 bytes, 1,022 lines, and SHA-256
`1a984e929b409a91bff195ac141f2b7b28764d5a21c18c8cf66bad894bcc84ca`.
The snapshot intentionally retains received formatting damage and
pre-audit notation.

The return's central diagnosis is that the eventual modular-debt dynamics
contains no further descent: after a finite transient it is the canonical
bounded realization of multiplication by $2^{-1}$ on
$\operatorname{coker}\mathsf A_a^{\mathrm{br}}$. It consequently moves the
closure burden to the finite legal transient and to the vertical path of cap
classes from zero back to zero.

The following exact claims survived local hypothesis and derivation audit:

1. **Proved and promoted as CTF-R12:** the half-open negative
   $A^{-1}$-coordinate domain contains one representative of each cokernel
   class; the debt step is conjugate there to multiplication by $2^{-1}$;
   every positive rational-response orbit eventually enters that domain;
   the eventual bridge alphabet excludes $+3$; and the cyclic bridge
   cokernel has the exact order-by-order cycle decomposition.
2. **Proved and promoted as CTF-R12a:** every CTF-R7 same-class exchange has
   an exact finite signed-bit expansion and a finite backward space--scale
   causal cone before coalescence.
3. **Proved and promoted as CTF-R14:** normalized cap classes obey an exact
   scale-free recurrence. Coordinate ceilings of the monotone cap responses
   give nonnegative integral transfers, bounded ceiling debts, exact
   telescoping, and source-free interval equations with the two displayed
   congruences.
4. **Proved and promoted as CTF-R14a:** equality of two *raw* proper-cap
   classes gives two legal height-$(H-1)$ deletion siblings in the same
   obstruction class with strictly ordered responses differing by a
   positive integral vector.

The return also correctly reuses two existing proved interfaces:
CTF-R8--CTF-R8a make rooting unit-equivariant for zero status and class
order, and CTF-R10's weighted concatenation plus CTF-R7a's boundary update
make standard-word debt evolution depend on contracted block data and
boundary bit streams. These restatements receive no new result code.

The proposed **vertical gap-or-exchange theorem** remains conjectural. Its
collision branch asks for a legality-preserving decomposition of the finite
sibling exchange cone; its injective branch asks the positive source-free
gap equations and complementary intervals to contradict cap-primitivity.
Neither branch is closed by the response. Likewise the proposed exchange
rank, seam-impulse induction, and parent-factor interpretation of the
exceptional $(65,41)$ class orders remain proposals.

The return recommends five focused reorganizations of existing evidence:

1. recode the 13 row-minimum-support CTF-E7 exchanges as finite transient
   cones and test standard-seam splitting;
2. classify raw cap-class collisions in the CTF-E10 deletion graphs and
   compare them with neutral sibling edges;
3. build source-free vertical gap records using only the two endpoint
   transfers and consecutive bounded debts;
4. resolve the larger-row mismatches at depths $1,4,7$ as seam impulse
   kernels only until their causal cones interact; and
5. test whether the exceptional factors $19$ and $29$ on row $(65,41)$
   divide a local seam character or parent cross-determinant.

These are theory recommendations, not authorized runs. No probe, directions
edit, or strategy-stack reconciliation was performed from this return.

## Entry 11: Structural-Phase Follow-Up

**Status: received, preserved, and audited 2026-07-29.**

The follow-up asked whether the program should inspect the general structure
of the constrained state space or keep immediate closure as its organizing
principle. The response is preserved byte-for-byte as
[`ctf-structural-phase-followup-theory-return-2026-07-29.txt`](./snapshots/ctf-structural-phase-followup-theory-return-2026-07-29.txt).
It has 17,884 bytes, 554 lines, and SHA-256
`75d19c20fe495a8e27388f42ce19e325dcce24d86e1aa2bcc4809e31383c2dd0`.

The recommendation is to broaden the intrinsic mathematical object while
narrowing the questions asked of it. The coupled object comprises legal
profile geometry, its cyclic cokernel valuation, the cap filtration,
positive response transfer, and standard-word recursion. The ambient debt
atlas, unrestricted relation-lattice decomposition, and flat rooted motif
language should receive little further investment; rooting should be treated
as an exactly implemented gauge. The noncoprime branch should retain its
separate focused scalar program.

One new exact structural package survives audit:

- **Proved and promoted as CTF-R13:** endpoint-displayed normalized legal
  profiles on a fixed clock form a finite distributive lattice under
  coordinatewise meet and join and are exactly the ideals of an explicit
  legality poset. After fixed-height homogenization, the source class is a
  group-valued lattice valuation. Its cell expansion turns full obstruction
  zero into an exact weighted order-ideal equation in the cyclic cokernel.

The proposed fiber topology, legal atom classification, minimal-zero-ideal
framework, bounded seam state, primitive seam-kernel family, and
legality-preserving exchange decomposition remain open. In particular,
CTF-R13 does not imply that same-class fibers are connected or convex, and
the finite E7 observations do not prove an unbounded legal inverse theorem.

The response proposes a two-structural-packets-to-one-closure-synthesis
cadence:

1. formalize ideal/valuation structure, cover charges, cap deletion, and
   phase transport;
2. examine fiber topology and legal exchange atoms, including prime-power
   quotient-zero fibers where the small full cokernel has no zero profiles;
3. derive standard-word gluing for legality, valuation, cap state, positive
   debt, and exchange-cone support; then
4. return to the repeated-cap / injective-cap / residual-seam-atom closure
   split.

This sequence and the suggested approximate two-thirds structural,
one-third closure emphasis are recorded as theory-agent recommendations.
They have not been adopted into the canonical directions file, and none of
the suggested computations has been launched.

## Entry 12: Promotion Boundary And Canonical Symbol Reconciliation

**Status: completed 2026-07-29.**

The two returns were checked against CTF-R6--CTF-R11, the canonical bridge
and cokernel imports, the current computation summaries, the project-wide
symbol glossary, and the IA canonical symbol registry. The verified theorem
content is now stated with complete derivations as CTF-R12--CTF-R14a in
[`cap-tower-first-return-results.md`](./cap-tower-first-return-results.md)
and indexed in
[`docs/research/theory-result-index.md`](../../theory-result-index.md).

Received aliases remain untouched in the byte-exact snapshots but were not
promoted mechanically:

| Received notation | Canonicalized local treatment |
|---|---|
| $G_A$ for the cokernel | $\operatorname{coker}A$ and the existing $\operatorname{cl}_A$ |
| $\mathcal F_A^\pm,\sigma_A$ | descriptive $\operatorname{FD}_A^\pm$ and $\operatorname{rep}_A^-$ |
| $d_k,q_k,s_k$ for normalized cap states | $\operatorname{NCap}_k$, $\operatorname{RepCap}_k$, and $\operatorname{LayerRep}_k$ |
| $E_k,\ell_k,V_k$ | family-local $e^{[k]}$, $2^ke^{[k]}$, and the existing $\operatorname{Cap}_k(L)$ |
| $Y_k,W_k,C_k,R_k$ | $\operatorname{RespCap}_k$, $\operatorname{CeilCap}_k$, $\operatorname{Flow}_k$, and $\operatorname{Debt}_k^+$ |
| $\varepsilon_k$ for the fundamental-domain wall carry | $\operatorname{WallCarry}_k(L)$ |
| $\mathcal H_{k,I}$ | $\operatorname{GapDebt}_{k,I}$ |
| $\mathcal L_a,I(L),\Phi_H$ | $\operatorname{Legal}(a)$, $\operatorname{Ideal}(L)$, and $\operatorname{Obs}_H$ |
| $v_H(L)$ | the existing temporal source family, $v^{\mathrm{temp},[H]}(L)$ |

This avoids collisions with the canonical Green and defect families, the
physical cylinder residue $R_j$, selector entrance $Y_b$, active width
$W_p$, singleton contrast $C_i^{(p)}$, established local $q_k/\ell_k$
families, and the canonical $\mathcal L$ row-separation usage. The new names
are CTF-family-local descriptive operators; no new project-wide base glyph
has been reserved.

The audit deliberately did **not** promote the computation interpretations
as theorems. Exact cycle counts from CTF-E8 are explained by CTF-R12 but
remain finite evidence provenance; E7 legal indecomposability does not prove
a legal atom theorem; the larger-row seam residuals do not prove a bounded
kernel family; and the $19/29$ observation does not prove a parent-factor
law. CTF-C1 and CTF-C2 remain open exactly as stated. Directions and compute
sequencing await the separate review requested by the user.

## Entry 13: Closure-Structure Proposal Draft

**Status: drafted for review 2026-07-29; not adopted.**

The two preserved theory returns and the completed geometry/mechanics round
now have a detailed local successor proposal:
[`research-proposals/closure-structure-2026-07-29.md`](./research-proposals/closure-structure-2026-07-29.md).
The new
[`research-proposals/README.md`](./research-proposals/README.md)
indexes dated CTF proposals and distinguishes Draft, Accepted, Completed,
and Superseded states.

The draft organizes fixed-height legal fibers, legal exchange atoms, raw
cap-class collisions, source-free vertical gaps, child-clock standard-word
seams, and recurring closure synthesis. It imports CTF-R12--CTF-R14a and
the frozen E1, E7, E10--E14, and genealogy-v3/M7 artifacts under their exact
boundaries. In particular, it does not infer a CTF-R13 fiber from
mixed-height native classes, identify a normalized cap collision or neutral
deletion edge with the raw collision required by CTF-R14a, or identify
native cokernel classes across rows.

The proposal is noncanonical and launches nothing. IA Directions 05,
CTF-C1--CTF-C2, the TODO/state/navigation stack, and all theorem and
empirical statuses remain unchanged pending explicit review.

## Entry 14: Acceptance And Handoff To The Closure-Structure Ledger

**Status: accepted and closed 2026-07-29; continued in
[`cap-tower-first-return-work-04.md`](./cap-tower-first-return-work-04.md).**

The user accepted
[`research-proposals/closure-structure-2026-07-29.md`](./research-proposals/closure-structure-2026-07-29.md)
as the next local CTF work unit and authorized beginning its specified work.
The proposal lifecycle therefore moves from Draft to Accepted. No theorem,
conjecture, empirical-result, or canonical IA direction changes merely from
that decision.

The first active horizon is WP-A legal-ideal proof and schema preparation.
Under the accepted proposal's gates, acceptance does not itself launch
CS-1 or CS-2: their execution remains downstream of the Gate A audit,
frozen schemas, focused tests, and a direct run decision.

This ledger closes after preserving the larger-row genealogy round, the two
theory returns, CTF-R12--CTF-R14a promotion, symbol reconciliation, and the
proposal decision. All further CTF closure-structure work belongs in the
successor. IA Directions 05 and the state, TODO, debt, and navigation stack
remain unchanged.
