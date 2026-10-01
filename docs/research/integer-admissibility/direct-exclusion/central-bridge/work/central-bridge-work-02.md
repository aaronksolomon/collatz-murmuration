# Central Bridge Work 02

Date opened: 2026-07-20

Status: active append-only work ledger

Predecessor:
[`central-bridge-work.md`](./central-bridge-work.md)

## Seed Context

This ledger begins after the audited promotion of CBR-R16--CBR-R19 and the
acceptance of
[`IA Directions 04`](../directions/ia-directions-04.md).  It remains inside
the central-bridge workspace because its governing objects are the exact
CBR-R9 contracted repayment circuit, adjacent CRT amplitudes, pin defects,
zero-defect blocks, determining windows, and closest-row mechanical grammar.

The established coprime low-height entrance is:

1. a least-period integer-admissible bridge with $M(L)\le2$ has positive
   integral repayment and strict octave ordering (CBR-R7);
2. every contracted amplitude has the unique form

   ```math
   y_i=\mu_i+\mathcal N_i^{\mathrm{pin}}t_i,
   \qquad t_i\ge0,
   ```

   and satisfies the exact budget

   ```math
   \mathfrak G_0+\sum_iW_i^{\mathrm{lift}}t_i=0
   ```

   (CBR-R16);
3. signed defects and primitive zero-defect blocks give the rigorous
   sufficient exclusion

   ```math
   \mathfrak G_0+\mathfrak L_1^{\mathrm{pin}}>0
   ```

   while $d_i^{\mathrm{pin}}=0$ for all $i$ is exactly the pin-perfect branch
   (CBR-R17);
4. every such hypothetical cycle lies on
   $n=\lceil u\log_2 3\rceil$ (CBR-R18); and
5. the closest-row branch has fixed short mechanical grammar, logarithmic
   spans, dense boundary rank, and polylogarithmic determining windows
   (CBR-R19).

Two proposed closures are not yet reconciled.  The pin--lift packet asks for
the uniform implication

```math
d^{\mathrm{pin}}\ne0
\Longrightarrow
\mathfrak G_0+\mathfrak L_1^{\mathrm{pin}}>0,
```

whereas the closest-row packet proposes a fixed-Sturmian local-window to
reciprocal-cut theorem with an upper-convergent arithmetic exception.  The
proved CBR-R17 criterion does not by itself justify the stronger statement
that every positive-lift branch has been removed.

The 5,874 CBR-E2 positive rational repayments are deterministic structural
diagnostics below the imported finite cycle front.  They can falsify proposed
all-legal algebraic statements and distinguish residual mechanisms, but they
are neither live cycle candidates nor a population model.

Canonical theorem statements remain in
[`central-bridge-results.md`](./central-bridge-results.md), durable promoted
empirical findings in
[`central-bridge-emp-results.md`](./central-bridge-emp-results.md), and raw
derived artifacts under `working_data/central_bridge/`.  Substantial theory
returns and completed compute rounds append here.  Earlier strategy and
compute provenance remains in the predecessor ledger.

## Entry 1: Exact Pin–Lift And Bounded-Window Diagnostic

**Status: specification accepted and implementation prepared 2026-07-20;
validation and detached launch pending.**

The first work set reuses all 5,874 exact circuit and chord records from
CBR-E2 without generating new bridges.  For each record it will compute:

1. the adjacent CRT minima $\mu_i$ and exact defect digits

   ```math
   d_i^{\mathrm{pin}}
   =\frac{q_i-a_i\mu_i+b_i\mu_{i+1}}{a_ib_i};
   ```
2. every proper maximal zero-defect block, its primitive profile $\tau_v$,
   signed demand $\lambda_B$, and contribution to
   $\mathfrak L_1^{\mathrm{pin}}$;
3. certified signs of $\mathfrak G_0$ and
   $\mathfrak G_0+\mathfrak L_1^{\mathrm{pin}}$ at the exact positive root
   $\alpha=2^{1/u}$;
4. pin-perfect counts and closest-row status; and
5. radius-$2$ through radius-$5$ two-sided CRT refinements and their
   actual-orientation gap signs only for records not excluded by the base or
   signed first-lift criteria.

The exact falsification questions are:

- does the signed first-lift bound exclude every record with nonzero defect;
- if not, are its survivors pin-perfect or nonzero-defect systems requiring
  a stronger bound; and
- do bounded-window refinements exclude the remaining sampled systems?

The pass is diagnostic only.  A surviving or excluded sample does not prove a
uniform closest-row theorem.  The implementation is
`tools/probe_cbr_pin_lift.py`, with focused tests in
`tests/test_probe_cbr_pin_lift.py`.

Planned detached launch:

- session: `ia_cbr_pin_lift_20260720`
- script: `working_data/central_bridge/run_cbr_pin_lift_20260720.zsh`
- source prefix:
  `working_data/central_bridge/cbr_low_height_structure_20260720`
- artifact prefix: `working_data/central_bridge/cbr_pin_lift_20260720`
- log: `working_data/central_bridge/cbr_pin_lift_20260720.log`
- status check: `screen -ls | rg ia_cbr_pin_lift_20260720`

### Validation And Launch

Before launch, the focused test file passed all three tests and Ruff passed
on both the implementation and test:

```text
uv run ruff check tools/probe_cbr_pin_lift.py tests/test_probe_cbr_pin_lift.py
uv run pytest tests/test_probe_cbr_pin_lift.py -v
```

The tests cover exact defect integrality, maximal zero-defect block profiles,
signed first-lift multipliers, multi-window composition and endpoint
congruences, and streamed output/checkpoint creation.

### Completion

The detached exact pass completed all 5,874 bridges in 6.1 seconds with zero
verification failures.  Every record satisfies the exact closest-row
predicate.  The actual-orientation base gap is positive on 5,852 records and
negative on 22; there are no zero or uncertain signs and no pin-perfect
records.

The CBR-R17.3 signed first-lift bound makes 20 of the 22 negative base gaps
positive.  Two height-two records survive, both on $(n,u)=(65,41)$:

- base ordinal 2770 has $K=37$, 30 nonzero defects, and seven zero defects;
- base ordinal 2841 has $K=35$, 27 nonzero defects, and eight zero defects.

Their certified first-lift gap midpoints are respectively
$-0.6274987139\ldots$ and $-0.6762645454\ldots$.  Neither is pin-perfect.
The radius-two refined CRT minima make both gap signs positive, with certified
positive lower endpoints $15.2491546533\ldots$ and
$5.7560054287\ldots$.  Radius three through five also remain positive.

This finite result answers the diagnostic branching question.  The signed
one-lift bound is not uniformly decisive on the sampled legal
positive-rational population, so legality alone cannot prove the proposed
one-lift implication in that generality.  A two-sided radius-two refinement
closes the complete sampled residual.  Because these records are not
integer-admissible bridges, the pass neither refutes a theorem using stronger
admissibility structure nor proves a uniform radius-two theorem on the live
closest-row domain.

Complete artifacts and reproduction data are in
[`cbr_pin_lift_20260720_summary.md`](../../../../working_data/central_bridge/cbr_pin_lift_20260720_summary.md),
with bridge classifications, exact defect/block records, survivor records,
metadata, and the detached log beside it.  This completed round is the
compute input to the pending strategy-reconciliation packet.

## Entry 2: CR06 Retention, Verification And Pruning

Date: 2026-09-28. Maintainer requested verification/promotion of genealogy,
all-source-shift repayment, amplitude cancellation, the universal deficit
bound and the continued-fraction interface, with supporting consolidation
and pruning. Exact baseline, source blobs and review dispositions:
[VINT6/01](../../../coordination/rounds/cr06/2026-09-28-cr06-VINT6-01-int.md).

**Integrated:** [CBR-R20–R27](../results/CBR-zero-results.md) and their
theory-index entries. The packages retain genealogy/root feedback;
unit-free nonvanishing and temporal chord bounds for all source shifts;
rise-mass amplitude cancellation; a corrected finite deficit threshold;
convergent-window discrepancies; physical-gap CRT capacity; conditional
same-root intersections; and legal all-shift resistance at fixed height
histogram. Existing source reviews were reused only at their exact scopes;
the integrator checked the new interfaces and dependencies.

**Corrections:** BEAR-B40 counts cyclic plateaux while canonical CBR-R2/R8
use linear plateaux. A legal one-positive-cell profile has three linear
plateaux. The valid bound is $K\le2N_++1<24\mathcal C+1$.
The original B41/B45 finite threshold is not accepted; CBR-R23 supplies
a monotone corrected threshold (zero on small rows when appropriate),
preserving the asymptotic constant $\sqrt{\log_2 3}/12$.
Any prior scissors instantiation using B45 needs this replacement.
TIGR-C8's initial circular distance must be the minimum of a denominator
and its complement; its congruence and later discrepancy interface survive.

**Pruning adopted:** retire native and deterministic-source-shift
supercritical-shield lanes on the least-period zero carrier; exclude
withdrawn/invalid telescoping from retained dependencies; consolidate
duplicate repayment identities, CRT formulas and scissors. Subordinate
O50/O52 to exact CRT capacity and retain O53/O54 as source-only coarse
certificates. The mechanical-histogram example is calibration and receives
no new result slot. Preserve all frozen source records. The detailed
claim-by-claim disposition is in VINT6/01, not a new global queue.

**Retained boundary and proposed work:** no common integer survivor or
uniform middle/dense-support exclusion has been established. The substantive
open issue is whether the same genealogy signatures, gap order and forced
cancelling discrepancy windows can jointly realize the allowed root/state
capacity. RABT-R8's mismatch/root-floor connector remains a source-level
candidate, unpromoted pending its own detailed review; no theorem currently
forces a shift that makes it decisive. Cheap transform selection alone
does not resolve this, as CBR-R27 shows. These retained questions do not
activate a new round, computation or strategy replacement.

No frozen directions, historical source proofs, previous ledger entries or
existing compact exports were rewritten. No research computation was run.

## Entry 3: RABT Source-Shift Connector Reviewed And Retained

Date: 2026-09-28. Maintainer requested the detailed review left open in
Entry 2. [VINT6/02](../../../coordination/rounds/cr06/2026-09-28-cr06-VINT6-02-rev.md)
pins the source versions and records the independent analytic audit.

**Promoted:** [CBR-R28](../results/CBR-zero-results.md#cbr-r28--source-shift-mismatch-and-actual-root-connector).
RABT-R8's exact cancellation demand $\sum\kappa_j=u+E_p$ and its
actual-root/minimum-state lower bounds are accepted. The same identity
strengthens CBR-R21 to $u+E_p\le s_pT_p$.
The root connector can be intersected with CBR-R20/CBR-R26.

**Pruning/novelty:** without $E_p$, the root floor is already obtained from
the old longest-zero-run argument plus the actual-state envelope.
The continued-fraction support/next-digit formulas are valid corollaries,
but the mismatch-aware Green bound uniformly dominates their support
condition. Keep them as interpretation, not another independent resource.
The R8.5 scissors are an application of CBR-R26.

**Scope:** the floor depends on the same candidate's $M,s_p,E_p$.
Whole-branch exclusion needs uniform bounds or a proved useful-shift
existence statement for every hypothetical zero in that branch.
Neither is supplied by the connector. Positive mismatch increases the
required cancellation and does not provide extra escape capacity.
Its promising retained role is the actual-root interface; it has not
closed the common-witness compatibility question.

This resolves the RABT source-level hold in Entry 2. No frozen source,
earlier ledger entry, existing CBR-R20–R27 statement, direction or compute
authorization is altered.

## Entry 4: CR07 Factor Uniqueness And P15 Class Exclusion

Date: 2026-09-29. Maintainer authorized the next pruned integration after
review of CPLAN1/02–03. [CINT7/01](../../../coordination/rounds/cr07/2026-09-29-cr07-CINT7-01-int.md)
records the source baseline, independent proof audit, disposition table and
additive corrections to the verification boundary.

**Promoted:** [CBR-R29](../results/CBR-zero-results.md#cbr-r29--one-sided-factor-uniqueness-at-the-common-state-scale)
composes CBR-R20/R28 into factor uniqueness and verifies MANT5 O18's
row-only logarithmic radius. [CBR-R30](../results/CBR-zero-results.md#cbr-r30--exclusion-of-the-balanced-reset-rich-critical-comb)
accepts MANT5 O17/O19 on the explicit LYNX5 P15 event grammar: uniformly
critical mountain count, linear total height mass, balanced even heights,
arbitrary mountain order and unary padding. Its proof counts good windows
after discarding the negligible neighborhoods of short cores.

**Boundary:** this excludes an asymptotic class, not all logarithmic-height
or integer-zero bridges. P15's rational/local-method-limit role survives.
No numerical cutoff is supplied. RR-R29.9 remains the stronger prior for
generic sublinear deficit headlines; retained structural claims are separate.
RABT6/COBR5 and the quantitative neutral/failure chain remain unpromoted.
In particular J23's non-survivor count is not an early-prefix-failure bound
without its missing population partition. No research computation was run.


## Entry 5: CR07 Row-Excess Localization And Ordered Surcharge Capacity

Date: 2026-09-29. The maintainer authorized the next RABT, neutral/failure
and COBR review sequence. [CINT7/03](../../../coordination/rounds/cr07/2026-09-29-cr07-CINT7-03-int.md)
records the baseline, independent analytic audit and disposition table.

**Promoted:** CBR-R31 retains RABT M6's fixed-chord count and M7's precise
row-excess-separated $1/24$ floor and fixed-margin localization consequence.
The proof uses ordinary three-free cycle states instead of importing an
unreviewed matched-payer shell. Fixed $q$ precedes the large-row limit;
optimization over $q$ follows it. The literal CP1 whole-sequence disjunction
is not accepted: oscillating subsequences need not obey that inference.

CBR-R32 retains COBR C2–C8's ordered repair and surcharge feasibility test,
with positive cyclic gap distances (distance $u$ when there is one gap).
Its CRT, ordered-tail and disjoint-surcharge counts constrain one witness.
The finite threshold is necessary; no firing histogram or whole-row exclusion
was established. The repaired source copies remain historical candidates
outside the formulas independently derived for these accepted statements.

**Boundary:** row-excess-to-zero families, nonfiring capacity windows and
unreviewed edge/hot-phase transfers remain open. The companion RR-R55/R56
integration supplies typed conditional interfaces, not population existence.
No research computation, new direction or round closure occurred.


## Entry 6: CR07 Clean-Window Consolidation And Portfolio Disposition

Date: 2026-09-29. Maintainer authorized a remaining-source inventory followed
by pruning, consolidation and integration. [CINT7/04](../../../coordination/rounds/cr07/2026-09-29-cr07-CINT7-04-int.md)
records the exact cutoff, independent source review and every lineage's disposition.

**Promoted:** CBR-R33 retains PUMA C12's clean mechanical windows, using
CBR-R28's existing same-source envelope. It gives a finite root/support
constraint and $N_+=\Omega(u/\log u)$ without a maximum-height bound.
It dominates ORCA6 T5 on T5's own parameter domain, so that component-capacity
statement is consolidated rather than separately promoted. LYNX P25's
finite successor-state packing is recorded as an elementary canonical
corollary in the receipt; it supplies no RR-to-landing incidence map.

The generic sublinear weighted-deficit headlines remain pruned by RR-R29.9.
Finite shape information is preserved in the sources; no blanket dominance
or proof acceptance of every finite refinement is asserted. FALC/OTTR's
complementary-depth/plateau applications are explicitly parked pending a
same-witness firing target. CBR-R32 still has no verified strict firing
example, and CBR-R31's excess-to-zero complement remains open.

The companion RR-R57 now rules out asymptotic no-exposure, correcting that
part of Entry 5's broad residual boundary. No numerical cutoff, research
computation, strategy change or whole-row closure is supplied. All original
sources, repair artifacts and prior ledger entries are preserved.


## Entry 7 — CR08 pruning and state-slot consolidation (2026-09-30)

**Status: selectively integrated; CR08 closed.**

Exact outgoing-gap factor multiplicity is retained in AOP-R44, together
with the common-state slot interface; no duplicate CBR theorem is created.
The compact disposition preserves the reviewed entropy/two-sided-factor
asymptotic dominance, finite threshold qualifications, strict-ceiling offset
correction, prior-dominated support bounds and universally nonfiring per-length
capacity test. Singleton root-lattice and first-passage lemmas remain reviewed
supporting material. No canonical direction is revised and no probe repeated.

[CR08 pruning, review reuse and retained boundaries](../../../coordination/rounds/cr08/2026-09-30-cr08-LOP8-31-int.md).
