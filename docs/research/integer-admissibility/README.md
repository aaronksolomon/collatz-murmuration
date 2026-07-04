# Integer Admissibility Program

This folder contains all working documents for the Integer Admissibility Program (IAP):
the proof outlines, program directions, branch-specific working notes,
and step-by-step proof ledgers.

## Program Overview

The IAP aims to establish a rigorous structural reduction of integer cycle admissibility
to a narrow deterministic selector/carry obstruction with routing considerations.

**Entry point**: `integer-admissability-program-directions.md` — program framing,
hot/cold row distinction, certificate levels (0–4), survivor funnel schema, near-term
proof tracks.

**Current proof outline**: `integer-admissibility-proof-outline-v4-frozen.md` — frozen
v4 status snapshot; use `iap-directions` for ongoing work.

## Proof Outline and Program Directions

| File | Contents |
|---|---|
| `integer-admissibility-proof-outline-v4-frozen.md` | v4 frozen — L1B map, D1/D3/L5B/L5-main status |
| `integer-admissability-program-directions.md` | IAP directions (2026-06-26): program framing, certificate levels, near-term tracks |

## Supporting Directions

| File | Contents |
|---|---|
| `abc-layer0-results.md` | Main Layer 0 result summary: off-critical/cold-row exclusion is supplied by the canonical cycle-bound proof; records the survivor-band handoff used by later ABC layers |
| `ab-layer0-work.md` | Layer 0 interpretation note: off-critical row exclusion is supplied by the canonical cycle-bound proof; this file records the Layer 0 framing, survivor-band handoff, and notation alignment |
| `abc-program-directions.md` | ABC program synthesis: Archimedean–Beatty–Carry; core objects, layer structure (incl. Layer 1.5 terminal factor exhaustion), theorem targets, selector lift gap, forced corridor, Lemma F model, interface contract |
| `abc-layer2-work.md` | Layer 2 handoff seed: established Layer 1.5 algebra/evidence, active-cell mechanics, parent-anchor endpoint interface, and current coding/theory targets |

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
