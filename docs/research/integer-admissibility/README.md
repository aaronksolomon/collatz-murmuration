# Integer Admissibility Program

This folder contains the current written source of truth for the Integer
Admissibility Program (IAP) and its ABC synthesis:
the proof outlines, program directions, layer-result summaries,
branch-specific working notes, and step-by-step proof ledgers.

## Program Overview

The IAP aims to establish a rigorous structural reduction of integer cycle
admissibility to a narrow deterministic selector/carry obstruction with routing
considerations.  The current active presentation of that reduction is the
**ABC program**:

```text
A = Archimedean survivor-band / cap scale
B = Beatty / Sturmian support geometry
C = Carry / selector / corridor admissibility
```

**Primary entry point**: `abc-program-directions.md` — current ABC synthesis,
layer structure, mixed invariants, and current open targets.

## Formal-Proof Provenance Notes

Formal proof documents in this folder should not depend on probe outputs,
working-data CSVs, or smoke-panel observations.  Those items belong in ledgers,
working notes, or this README as provenance/context.

### `abc-layer2-debt2-contact-branch-proof.md` / D2-C10

The `D2-C10` section originally carried a probe note about terminal selected
rank and support-representative conventions.  That note was removed from the
formal proof document on 2026-07-07 so the proof depends only on selected-rank
and contact-depth geometry.

The research context is still useful:

- The first terminal seam probe on the pinned final-debt panel found six cases
  with `i_h=m-1`, `j_h=U-1`, `r=0`, `theta_{U-1}=tau`,
  `orientation=endpoint_tie`, and `reverse_cross=false`.
- A broader adversarial scan over available `l2r28*_rows.csv` panels with
  Lemma P fields found 27 terminal rows and no `reverse_cross=true` cases.
- That broader scan falsified the stronger endpoint-seam invariant in 12
  nonzero-$h$ smoke rows, concentrated in
  `l2r28_orbit_intersection_nonzero_h_smoke_20260706_rows.csv`, with examples
  at $h=2,3,5,8$ and $h=3$ mapping to `j_h=U-2` / depth `r=1` under the
  support-phase map used in those runs.

Interpretation: selected-rank terminality is stable, but final support-index
identification is convention-sensitive.  The formal proof therefore uses the
stable invariant `i_h=m-1 iff a_{i_h}=L-1` and proves exact-contact clearance
by terminal AB block geometry rather than by identifying a single support
representative.

**Current result stack**:

- `abc-layer0-results.md` — Layer 0 off-critical / cold-row exclusion.
- `abc-layer1-results.md` — Layer 1 Beatty-Sturmian algebra and parent-ray handoff.
- `abc-layer2-results.md` — Layer 2 parent-anchor / clearance / word-perturbation results.

**Longer program framing**: `integer-admissability-program-directions.md` —
broader IAP framing, certificate levels, survivor funnel, and publishable-work
strategy.

**Frozen proof snapshot**: `integer-admissibility-proof-outline-v4-frozen.md` —
historical v4 branch status; useful for provenance, not the main live entry doc.

## Proof Outline and Program Directions

| File | Contents |
|---|---|
| `integer-admissibility-proof-outline-v4-frozen.md` | v4 frozen — L1B map, D1/D3/L5B/L5-main status |
| `integer-admissability-program-directions.md` | IAP directions (2026-06-26): program framing, certificate levels, near-term tracks |
| `abc-program-directions.md` | Current ABC synthesis and layer-by-layer proof-facing decomposition |

## Supporting Directions

| File | Contents |
|---|---|
| `abc-layer0-results.md` | Main Layer 0 result summary: off-critical/cold-row exclusion is supplied by the canonical cycle-bound proof; records the survivor-band handoff used by later ABC layers |
| `abc-layer0-proof-sequence.md` | Formal Layer 0 proof sequence: Direct AB Envelope + Barina threshold -> survivor-strip handoff |
| `abc-layer0-formal-proof.md` | Expanded Layer 0 formal proof draft with numbered derivation steps |
| `abc-layer1-results.md` | Main Layer 1 result summary: Beatty/Sturmian gap-word, determinant, survivor-band, and parent-ray handoff results |
| `abc-layer1-proof-sequence.md` | Formal Layer 1 proof sequence from support-gap rotation coding to the parent-anchor handoff object |
| `abc-layer1-formal-proof.md` | Expanded Layer 1 formal proof draft with numbered derivations and explicit imported facts |
| `abc-layer2-results.md` | Main Layer 2 result summary: parent-anchor clearance, Green-response, transport cocycle, and positive-defect obstruction identities |
| `abc-layer2-proof-sequence.md` | Formal Layer 2 proof sequence: parent-anchor obstruction ladder, reflected endpoint-root reduction, and extracted Lemma N/P closure |
| `abc-layer2-formal-proof.md` | Expanded standalone Layer 2 formal proof draft with numbered derivations |
| `abc-layer2-open-debt-framer.md` | Theory-agent framer for remaining Layer 2 discovery debts: CG-5, Leg B transport/drift closure, and determinant-one baseline opening |
| `abc-layer2-theory-ledger-v2.md` | Clean active theory ledger: stable debt register followed by numbered theory-agent entries tagged by debt |
| `ab-layer0-work.md` | Layer 0 interpretation note: off-critical row exclusion is supplied by the canonical cycle-bound proof; this file records the Layer 0 framing, survivor-band handoff, and notation alignment |
| `abc-program-directions.md` | ABC program synthesis: Archimedean–Beatty–Carry; core objects, layer structure, theorem targets, selector lift gap, forced corridor, Lemma F model, interface contract |
| `abc-layer1-work.md` | Layer 1 source ledger for the algebra promoted into `abc-layer1-results.md` |
| `abc-layer2-work.md` | Layer 2 source ledger and append-only repair/addendum behind `abc-layer2-results.md` |

---

## Subfolder: `floor-phase-work/`

Floor-phase selector, terminal-carry rigidity, and Lemma F proof ledgers.

| File | Contents |
|---|---|
| `floor-phase-selector-work.md` | Full floor-phase proof ledger: normal form, Beatty formula (corrected), Christoffel recursion, Hensel one-candidate, backward deficit ray, discrete-log forbidden set, sweep n≤10000, defect-Hensel probe, tight-lift survey, AB Beatty defect path (§§1–19) |
| `floor-phase-selector-work-2.md` | Defect-Hensel probe implementation and aggregate n≤10000 results |
| `l5-selector-separation-equivalence.md` | L5 selector separation equivalence |
| `terminal-carry-rigidity-proof-work.md` | Terminal-carry rigidity proof ledger: Lemmas A–F, boundary-lock reformulation, boundary-branch repulsion conjecture, difference cocycles, automaton closure, Lemma F via symbolic finite-state descent (§§0–18+) |
| `terminal-boundary-proof-draft.md` | Boundary-proof draft stub |
| `lemma-f-automaton-summary.md` | Lemma F symbolic automaton summary: states, transitions, closure argument |
| `carry-lemma-f-explore.md` | Carry/Lemma-F exploration log |

## Subfolder: `lemma1-work/`

L1B branch working notes.

| File | Contents |
|---|---|
| `l1b-work.md` | L1B branch working note: branch map (low-floor/large-defect/HSE A/B), terminal-deficit-1 data, v-step absorber, floor-phase reduction |
| `lemma1b-low-entry-damage-spike.md` | L1B low-entry damage structure, Case A/B classification |
| `lemma1b-asymptotic-collapse-summary.md` | Terminal-deficit-1 normal form and asymptotic collapse |
| `lemma1b-cycle-to-centered-cell-spike.md` | Cycle-to-centered-cell import for Lemma 1 |

## Subfolder: `d1-d3-work/`

D1/D3 branch proofs and pivot notes.

| File | Contents |
|---|---|
| `d1-work.md` | D1 transport-collapse proof (proved) |
| `d1-d3-pivot-and-selector-crux.md` | D1/D3 pivot and selector-crux pivot |
| `d3-bridge-harmful-middle.md` | D3 bridge to harmful-middle condition |

## Subfolder: `lemma5-work/`

Lemma 5 working notes — mid-era cap/residue/pullback work and L5B scale proof.

| File | Contents |
|---|---|
| `lemma5b-final-scale-proof.md` | Step 4/L5B upper-contact endpoint no-shield proof, Cap-3 bridge target |
| `lemma5-crux-ledger.md` | Standalone external-review snapshot of L5 hard-band crux |
| `lemma5-cap-residue-sublemmas.md` | Cap-residue route split: fiber normalization, cap endpoint dominance, dyadic gap |
| `lemma5-cap-residue-core-spike.md` | Live blackboard note for dyadic phase comparison |
| `lemma5-cap3-followon-spike.md` | Cap-3 active follow-on launchpad |
| `lemma5-global-pullback-positivity.md` | Working note for $\Theta_{\mathrm{all}}(f,C/n)>0$ in lift-zero branch |
| `lemma5-two-contact-phase-program.md` | Two-contact program: generate active contacts, test $\Xi_{i,j}$ obstruction |
| `lemma5-positive-reset-bridge.md` | Positive reset bridge |

## Subfolder: `archive/`

Superseded proof outlines, early step-3/step-4 working logs, and AI-review artifacts
from the closure-cocycle / centered-envelope / shifted-margin era (pre-v4).

| File | Contents |
|---|---|
| `integer-admissibility-proof-outline.md` | Lemma ledger v1 |
| `integer-admissibility-proof-outline-v2.md` | v2 — L1/L5 branch architecture |
| `integer-admissibility-proof-outline-v3.md` | v3 — global pullback spine and shifted-margin Step 4 |
| `integer-admissibility-exact-lemmas.md` | Exact lemmas E1-E7 (superseded) |
| `step3-closure-cocycle-proof-sequence.md` | Closure-cocycle theorem-facing sequence |
| `step3-closure-cocycle-probe-log.md` | Closure-cocycle empirical probe log |
| `step3-centered-envelope-working-log.md` | Centered-envelope phase log |
| `step3-low-entry-barrier-hypothesis.md` | Low-entry barrier hypothesis and residue-lift identity |
| `step3-integer-itinerary-ab-mismatch-spike.md` | Integer itinerary / AB lower envelope mismatch spike |
| `step3-integer-supply-spike.md` | Integer-contact spike |
| `step3-integer-supply-summary.md` | Integer supply summary |
| `step3-algebraic-formulation-spike.md` | Algebraic formulation spike |
| `step3-algebraic-literature-scan.md` | Algebraic literature scan |
| `step4-shifted-margin-proof-attempt.md` | Lemma 5 direct contrapositive derivation |
| `step4-shifted-margin-falsification-spike.md` | Shifted-margin falsification strategy and endpoint-height split |
| `step4-weighted-debt-barrier.md` | Threshold-forces-band-exit, no-indefinite-shielding |
| `step4-lemma5b-endpoint-separation-spike.md` | L5B endpoint separation spike |
| `lemma5-pinned-moving-envelope-spike.md` | Pinned moving envelope spike |
| `lemma5-interval-residue-proof-attempt.md` | Interval residue proof attempt |
| `hard-band-trajectory-scale-experiments.md` | Hard-band trajectory scale experiments |
| `gpt55-crux-review.md` | GPT-5.5 crux review (AI artifact) |
| `l5_main_ab_rigidity_agent_memo.md` | L5-main AB-rigidity agent memo (AI artifact) |
