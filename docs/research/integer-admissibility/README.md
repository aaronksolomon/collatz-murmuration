# Integer Admissibility Program

This folder contains all working documents for the Integer Admissibility Program (IAP):
the proof outlines, exact lemmas, program directions, branch-specific working notes,
and step-by-step proof ledgers.

## Program Overview

The IAP aims to establish a rigorous structural reduction of integer cycle admissibility
to a narrow deterministic selector/carry obstruction with routing considerations.

**Entry point**: `integer-admissability-program-directions.md` — program framing,
hot/cold row distinction, certificate levels (0–4), survivor funnel schema, near-term
proof tracks.

**Current proof outline**: `integer-admissibility-proof-outline-v4-frozen.md` — frozen
v4 status snapshot; use `iap-directions` for ongoing work.

## Proof Outlines and Exact Lemmas

| File | Contents |
|---|---|
| `integer-admissibility-proof-outline.md` | Lemma ledger v1 — proof chain, evidence anchors, lemma statuses |
| `integer-admissibility-proof-outline-v2.md` | v2 — cleaner L1/L5 branch architecture |
| `integer-admissibility-proof-outline-v3.md` | v3 — global pullback spine and shifted-margin Step 4 |
| `integer-admissibility-proof-outline-v4-frozen.md` | v4 frozen — L1B map, D1/D3/L5B/L5-main status |
| `integer-admissibility-exact-lemmas.md` | Exact lemmas E1-E7: triangular address, zero-tail, affine suffix, global shadow, pullback fence |
| `integer-admissability-program-directions.md` | IAP directions (2026-06-26): program framing, certificate levels, near-term tracks |

## L1B Branch Work

| File | Contents |
|---|---|
| `l1b-work.md` | L1B branch working note: branch map (low-floor/large-defect/HSE A/B), terminal-deficit-1 data, v-step absorber, floor-phase reduction |
| `lemma1b-low-entry-damage-spike.md` | L1B low-entry damage structure, Case A/B classification |
| `lemma1b-asymptotic-collapse-summary.md` | Terminal-deficit-1 normal form and asymptotic collapse |
| `lemma1b-cycle-to-centered-cell-spike.md` | Cycle-to-centered-cell import for Lemma 1 |

## Floor-Phase Selector Work

| File | Contents |
|---|---|
| `floor-phase-selector-work.md` | Full floor-phase proof ledger: normal form, Beatty formula (corrected), Christoffel recursion, Hensel one-candidate, backward deficit ray, discrete-log forbidden set, sweep n≤10000, defect-Hensel probe, tight-lift survey, AB Beatty defect path (§§1–19) |
| `floor-phase-selector-work-2.md` | Defect-Hensel probe implementation and aggregate n≤10000 results |
| `terminal-carry-rigidity-proof-work.md` | Terminal-carry rigidity proof ledger: Lemmas A–F, boundary-lock reformulation, boundary-branch repulsion conjecture, difference cocycles, automaton closure, Lemma F via symbolic finite-state descent (§§0–18+) |
| `terminal-boundary-proof-draft.md` | Boundary-proof draft stub |

## D1/D3/L5 Work

| File | Contents |
|---|---|
| `d1-work.md` | D1 transport-collapse proof (proved) |
| `d1-d3-pivot-and-selector-crux.md` | D1/D3 pivot and selector-crux pivot |
| `d3-bridge-harmful-middle.md` | D3 bridge to harmful-middle condition |
| `l5-selector-separation-equivalence.md` | L5 selector separation equivalence |
| `l5_main_ab_rigidity_agent_memo.md` | L5-main AB-rigidity agent memo |
| `gpt55-crux-review.md` | GPT-5.5 crux review for L1B/L5 interface |

## Lemma 5 Working Notes

| File | Contents |
|---|---|
| `lemma5-crux-ledger.md` | Standalone external-review snapshot of L5 hard-band crux |
| `lemma5-cap-residue-sublemmas.md` | Cap-residue route split: fiber normalization, cap endpoint dominance, dyadic gap |
| `lemma5-cap-residue-core-spike.md` | Live blackboard note for dyadic phase comparison |
| `lemma5-cap3-followon-spike.md` | Cap-3 active follow-on launchpad |
| `lemma5b-final-scale-proof.md` | Step 4/L5B upper-contact endpoint no-shield proof, Cap-3 bridge target |
| `lemma5-global-pullback-positivity.md` | Working note for $\Theta_{\mathrm{all}}(f,C/n)>0$ in lift-zero branch |
| `lemma5-two-contact-phase-program.md` | Two-contact program: generate active contacts, test $\Xi_{i,j}$ obstruction |
| `lemma5-interval-residue-proof-attempt.md` | Interval residue proof attempt |
| `lemma5-pinned-moving-envelope-spike.md` | Pinned moving envelope spike |
| `lemma5-positive-reset-bridge.md` | Positive reset bridge |

## Step 3 / Step 4 Proof Notes

| File | Contents |
|---|---|
| `step3-closure-cocycle-proof-sequence.md` | Theorem-facing successor: fixed-coordinate orbit, cylinder-residue orbit, carry cocycle, $K_j$, foundational lemma sequence |
| `step3-closure-cocycle-probe-log.md` | Empirical log: falsification gates, entry-barrier probes, triangular-address certificates |
| `step3-centered-envelope-working-log.md` | Step 3.2 centered-envelope phase log: $X_{B+t}=P_tX_B+H_t$, direct centered damage, shifted-margin formulation |
| `step3-low-entry-barrier-hypothesis.md` | Lemma 2B spike: low-entry barrier hypothesis and residue-lift identity |
| `step3-integer-itinerary-ab-mismatch-spike.md` | Hard bridge in Step 3: integer itinerary incompatibility with AB lower envelope |
| `step3-integer-supply-spike.md` | Integer-contact spike: supplied-floor hypotheses, word-preserved probes |
| `step3-integer-supply-summary.md` | Integer supply summary for Step 3 |
| `step3-algebraic-formulation-spike.md` | Algebraic formulation spike |
| `step3-algebraic-literature-scan.md` | Algebraic literature scan for Step 3 tools |
| `step4-shifted-margin-proof-attempt.md` | Lemma 5 direct contrapositive derivation; current hard target: endpoint coupled-gap barrier |
| `step4-shifted-margin-falsification-spike.md` | Algebraic hypothesis layers behind Lemma 5; falsification strategy and endpoint-height split |
| `step4-weighted-debt-barrier.md` | Step 4 exact reductions: threshold-forces-band-exit, no-indefinite-shielding |
| `step4-lemma5b-endpoint-separation-spike.md` | L5B endpoint separation spike |

## Supporting Directions

| File | Contents |
|---|---|
| `arch-s-adic-sturmian-directions.md` | S-adic/Sturmian/2-adic research directions for bounded-excursion and terminal-carry; Ostrowski/Christoffel literature pointers |
| `hard-band-trajectory-scale-experiments.md` | Hard-band trajectory scale experiments supporting the scale/cap obstruction |
