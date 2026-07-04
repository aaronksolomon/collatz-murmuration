

# Integer Admissibility Program Directions

Date: 2026-06-26
Status: working program plan, now read alongside the ABC layer-result stack

## Status Update (2026-07-04)

Since this directions note was written, the IAP has acquired a clearer
ABC-layer decomposition and three result-facing summaries:

- `abc-layer0-results.md` — Layer 0 is effectively closed as an imported result:
  off-critical rows are excluded by the canonical cycle-bound proof plus the
  verified basin below $2^{71}$.
- `abc-layer1-results.md` — Layer 1 / 1.5 now has a theorem-grade parent-ray
  and Beatty/Sturmian handoff package: gap-word coding, determinant-one
  forcing, positive-defect perturbation algebra, survivor-band sign identities,
  and the wide-window / CF-small split.
- `abc-layer2-results.md` — Layer 2 now has a theorem-grade parent-anchor
  clearance package: gate-gap/slack equivalence, exact clearance decomposition,
  Green-response formulas, tropical new-minimum response, and the unified
  word-perturbation obstruction functional.

Accordingly, this document should now be read as the broader IAP framing and
certificate-strategy note, while `abc-program-directions.md` is the sharper
proof-facing synthesis of the current active route.

## Purpose

This document organizes the next phase of the Integer Admissibility Program (IAP). The current v4 proof outline should be frozen as a status document. The hoped for proof is clearly stalled at very difficult points. However, there is much that can still be explored and formalized for potential publication. New work should proceed from this directions document.

The program is no longer framed as an immediate attempt to close the Collatz cycle problem. The near-term goal is to extract rigorous, publishable structure from the reductions already obtained, identify the exact remaining hard interfaces, and build reproducible tools and certificates that make the obstruction visible and checkable.

The long-term mathematical target is a deterministic selector/carry obstruction plus routing considerations. The hard residual domain appears to lie at the intersection of:

- 2-adic suffix alignment,
- Sturmian / AB word structure,
- Archimedean cap and minimax constraints,
- routing into the stable and unstable branches, especially L1B and L5-main.

The current evidence suggests that L1B routing and L5-main are both part of the genuinely hard Collatz domain. The immediate task is to avoid trying to solve this whole interface at once and instead isolate smaller, finishable results.

## High-Level Goal

The overarching goal is to prepare a publishable paper, together with a clearly organized open repository containing open-source verification tools, generated data, and machine-checkable or independently reproducible certificates.

A realistic paper should not claim a proof of Collatz. It should aim to establish a rigorous structural reduction of integer cycle admissibility to a narrow deterministic selector/carry obstruction with routing considerations, and prove several nontrivial subcases.

A possible framing:

> Positive integer cycle admissibility can be reduced to a small mixed arithmetic interface: a 2-adic singleton suffix must align with a Sturmian / AB Archimedean cap window. Away from Diophantine near-miss rows, AB minimax plus known verification already excludes cycles. The remaining hot rows expose a deterministic selector/carry obstruction and routing problem.

## Current Strategic Assessment

The most important strategic update is that the program has moved from a
general "certificate infrastructure first" posture to a more specific
layered posture:

```text
Layer 0: imported cold-row exclusion is in hand.
Layer 1 / 1.5: Beatty/Sturmian parent-ray mechanics are in hand.
Layer 2: parent-anchor clearance and positive-defect response mechanics are in hand.
Open front: convert the Layer 2 obstruction identities and the Layer 1.5 terminal
language into a genuine selector/carry exclusion, then reconnect that to the
remaining IAP routing branches (Lemma F, D3/L5B, L1B complement, survivor funnel).
```

The existing work appears valuable as a reduction and reframing, even though the full proof is stalled. The stalled portions are not cosmetic; they likely represent the true hard interface.

The most important distinction is between cold rows and hot rows.

Cold rows are rows where the AB minimax envelope gives

```math
m_A < 2^{71}.
```

These rows are excluded by:

```text
AB minimax + Barina starting-value verification.
```

The unfinished AB-damage, selector, and routing machinery is not needed for cold rows.

Hot rows are rows where the simple AB envelope no longer forces the cycle minimum below the known verification range. These rows require new integer-admissibility structure.

The first envelope-dangerous row appears at

```text
(n, u) = (114,208,327,604, 72,057,431,991),
```

but this lies below the current Hercher cycle-length exclusion range. The first post-Hercher hot row appears to be

```text
(n, u) = (217,976,794,617, 137,528,045,312).
```

A certificate for this row would be useful mainly as proof-of-method. It would not directly improve the absolute Barina starting-value bound, and by itself would only modestly affect cycle-length exclusion. Its main value would be demonstrating that the IAP machinery can operate beyond the AB+Barina cold-row regime.

## What This Work Is Likely To Contribute

Near-term contributions are likely to be structural, not headline numerical bounds.

Likely useful results include:

1. A rigorous AB minimax / envelope theorem.
2. A clean explanation of why only near-convergent rows are dangerous.
3. A dangerous-row enumeration up to relevant thresholds.
4. A proof-facing formulation of the 2-adic singleton suffix and cap-selector obstruction.
5. Exact finite-row and finite-branch certificate infrastructure.
6. Nontrivial subcase theorems such as floor-phase selector avoidance or v-step absorption.
7. A reproducible experimental framework for exploring carry, routing, ridge, and absorber phenomena.
8. A rho-local ladder rigidity program for L1B routing and complement-branch control.

This is a meaningful research direction even if it does not immediately improve known verification or cycle-length bounds.

## Primary Research Tracks

The track names below still apply, but the active interpretation has shifted:
the ABC layer-result notes now supply the main proof-facing decomposition, and
the IAP tracks should be read as the publication and branch-closure agenda
around that decomposition.

### Track 1: Publishable Core

Extract the strongest clean results already present or close to present.

Candidate components:

- AB minimax theorem and its integer-cycle interpretation.
- Cold-row exclusion by AB envelope plus Barina.
- Dangerous-row enumeration using Diophantine approximation of `log_2 3`.
- Divisibility-is-not-the-obstruction analysis.
- Low-entry and singleton-suffix formulation.
- Stable-cell and active-cap reduction.
- Identification of the residual selector/carry/routing obstruction.

This track should produce a paper-level mathematical narrative independent of closing L5-main.

### Track 2: Low-Hanging Theorems

Focus proof energy on narrow theorem candidates that are small enough to finish or falsify.

Priority candidates:

0. **Layer 2 theorem upgrade**

   Promote the current parent-anchor clearance identities into an actual
   exclusion theorem.  The immediate target is to show that the Layer 2
   closure functional forces $\Psi_\Delta < 0$ or equivalent gate closure in
   the theorem-scope positive-defect/wide-window regime, rather than remaining
   a descriptive decomposition.

1. **Floor-phase selector theorem**

   Reduce the floor-phase selector condition to exact top-interval avoidance. Prove or classify exceptions.

2. **v-step absorber theorem**

   For terminal-deficit-1 HSE records, prove that after `v = n - u` steps from hard-band entry the shadow exits the hard band unless positive ridge damage has already appeared.

3. **Terminal-deficit-1 normal form**

   Isolate the exact normal form of records that survive to terminal deficit one, including the phase, suffix, and cap data required for absorber analysis.

4. **First-contact carry classification**

   Classify the carry behavior at first active contact and determine whether the harmful interval is skipped by a deterministic carry jump.

5. **L5B theorem lift / D3 cleanup**

   Turn the remaining L5B bridge steps into exact lemmas, especially where current arguments rely on “by construction” statements.

6. **Limited L1B routing subcases**

   Do not attempt full L1B closure immediately. Instead classify low-entry routing in the easiest or most frequent branches, and identify precise escape modes.

### Track 2b: Rho-Local Ladder Rigidity

The rho-local ladder direction should be included in the current program as a routing and rigidity track. It is not the central selector/carry obstruction, but it may supply the missing structure needed for L1B routing and complement-branch closure.

Main target:

```math
G := A_q - 2A_r > 0
```

for every nonbalanced gap necklace in a positive-multiplier row, with `q = argmin S` and `r = argmax S` chosen using the plateau-optimized extremal-root convention.

Intended role:

```text
nonbalanced word / gap necklace
→ positive local ladder gap
→ forced AB-relative damage or rigidity
→ routing into stable/cap contradiction, absorber, ridge, or known exclusion
```

This track should remain separate from L5-main selector/carry work. The selector/carry problem concerns 2-adic singleton residues avoiding harmful Archimedean cap intervals. The rho-local ladder problem concerns geometric rigidity and damage for nonbalanced necklaces.

Priority subtargets:

1. **All-inner-ones coboundary suffix dominance**

   Prove the all-inner-ones case by reducing local ladder positivity to a suffix dominance or coboundary inequality.

2. **Orbit infeasibility lemma**

   Identify local configurations whose assumed nonpositive ladder gap would force an impossible orbit pattern.

3. **Zero-return repayment-chain lemma**

   Show that negative local blocks are repaid by bounded forward chains, or else force a rigid repeated structure.

4. **Phase-rigidity lemma**

   Show that unrepaid chains imply repeated quotient-block alignment and hence balanced or periodic structure.

5. **Plateau-optimized extremal-root discipline**

   Maintain the convention that `r` is chosen among the max plateau to minimize `A_r`; otherwise the local inequality may be falsely stated.

6. **Integration into L1B / complement routing**

   Determine exactly how local ladder positivity feeds into L1B, large-defect exclusion, or stable-branch routing.

Status:

```text
promising, proof-facing, and relevant to the current program;
not yet integrated into the main certificate path;
should be treated as routing/complement support rather than L5-main support.
```

### Track 3: Certificate Infrastructure

Build durable tools that emit reproducible artifacts rather than exploratory logs.

Required tools:

- dangerous-row enumerator,
- survivor funnel ledger,
- floor-phase selector probe,
- terminal-deficit / v-step absorber table,
- carry-classification table,
- active-phase / cap-cell enumerator,
- row-certificate contract,
- independent verifier for generated certificates.

The tools should be designed so that every empirical claim in the paper can be regenerated from the repository.

## Row Discharge and Certificate Levels

The row-certificate language should distinguish present capabilities from future targets. At the current stage, only cold-row discharges are theorem-backed in a direct way. Hot-row certificates are a program goal, not an existing capability.

There are three different objects that should not be conflated:

```text
cold-row discharge
hot-row probe
full hot-row exclusion certificate
```

### Level 0: Row Metadata

Purpose:

```text
compute and record row invariants only
```

Typical output:

```text
n
u
v = n - u
D sign
epsilon = n - u log_2 3
delta = n/u - log_2 3
AB block counts
continued-fraction / semiconvergent label
rough envelope scale
```

This level is useful for enumeration, ranking, and sanity checks, but it does not exclude a row.

### Level 1: Cold-Row Discharge

Purpose:

```text
prove that a row is excluded by AB minimax plus Barina
```

Required ingredients:

```text
R0 row validity
R1 AB minimax applicability
R2 certified cold-row inequality: m_A < 2^71, or a rigorous envelope implying it
R3 Barina starting-value verification applies below 2^71
```

Conclusion:

```text
PASS means the row is excluded.
```

This is the only fully meaningful row-discharge level currently available in a direct theorem-backed sense. It does not require L1B, L5-main, rho-local ladder rigidity, selector/carry analysis, absorber analysis, or complement-branch routing.

### Level 2: Hot-Row Probe

Purpose:

```text
run diagnostic machinery on a hot row without claiming exclusion
```

A hot row is one where the AB envelope no longer forces the cycle minimum below the Barina verification range.

Typical output:

```text
survivor funnel counts
active-phase / cap-cell summaries
floor-phase selector diagnostics
terminal-deficit / absorber tables
carry-classification tables
rho-local ladder tables
ridge and damage summaries
explicit proof-debt labels
```

Conclusion:

```text
INCONCLUSIVE unless every surviving branch is backed by a proved or exactly verified subcertificate.
```

This is the correct current framing for high rows such as:

```text
(n, u) = (217,976,794,617, 137,528,045,312).
```

For such rows, scalar row metadata and some compressed diagnostics may be computable, but full-row explicit enumeration is not. Any meaningful high-row probe must use compressed Sturmian / Christoffel / Ostrowski representation, certified interval arithmetic, and exact modular arithmetic.

### Level 3: Partial Hot-Row Certificate

Purpose:

```text
certify some hot-row branches while clearly marking remaining open branches
```

Example status:

```text
stable selector branch: certified
floor-phase branch: certified
terminal-deficit absorber branch: certified
large-defect branch: open
L1B routing completeness: open
```

Conclusion:

```text
PARTIAL only. The row is not excluded unless all branches are closed.
```

This level is useful for research because it identifies exactly which proof debts block a full certificate.

### Level 4: Full Hot-Row Exclusion Certificate

Purpose:

```text
prove that no positive integer Collatz cycle exists in a specific hot row
```

Required subcertificates:

```text
R0 row validity
R1 AB minimax applicability
R2 hot/cold classification and known-bound compatibility
R3 low-entry supply
R4 L1B / branch routing, including rho-local ladder support where applicable
R5 stable selector exclusion
R6 upper-contact / L5B exclusion
R7 v-step absorber / ridge exclusion
R8 complement branch exclusion
R9 finite-front / known-bound compatibility
R10 exact arithmetic audit
```

Conclusion:

```text
PASS means no positive integer Collatz cycle exists in row (n, u).
```

No Level 4 hot-row certificate should be claimed unless every branch is theorem-backed, exactly checked by a verified finite procedure, or explicitly discharged by a known external bound.

### Current Capability Summary

```text
Level 0 row metadata: available / buildable now
Level 1 cold-row discharge: theorem-backed and conceptually available now via Layer 0
Level 2 hot-row probe: already partially realized by the ABC layer-result stack
Level 3 partial hot-row certificate: future research target
Level 4 full hot-row certificate: long-term target
```

At present, the row-certificate framework should be treated primarily as a way to organize proof debt and computation. It should not be used to imply that hot rows are presently certifiable.

## Survivor Funnel Ledger

The survivor funnel should be the main diagnostic artifact. For each tested row and parameter regime, record:

```text
row
B
L
# low-entry singleton records
# floor pass
# stability pass
# HSE
# terminal-deficit-1
# terminal absorber
# positive ridge
# shield + no ridge
# selector active cells
# harmful-middle hits
min nG_A^-
min tau/W
min tau-W
```

The purpose is to answer:

> Does any actual tested row reach the full L5-main hard case, or do all candidates collapse earlier through absorber, ridge, or floor-phase mechanisms?

## Dangerous-Row Enumeration

The cold-row exclusion should be separated from the hard admissibility work.

A row is cold if the AB envelope certifies

```math
m_A < 2^{71}.
```

Cold rows are excluded by AB minimax plus Barina.

A row is hot if the envelope does not certify this. Hot rows are sparse and governed by Diophantine near-misses of `log_2 3`.

The repository should include a script that enumerates hot rows up to a target length and emits:

```text
n
u
epsilon = n - u log_2 3
delta = n/u - log_2 3
log2(m_env)
continued-fraction / semiconvergent label
Hercher-covered? yes/no
certificate status
```

## Deterministic Selector/Carry Obstruction

The central residual problem is to understand why a deterministic 2-adic singleton fiber should avoid a harmful Archimedean cap interval organized by the Sturmian / AB word.

Important quantities include:

```math
\tau_p = [\beta_p - r_Q]_{\Pi_p},
\qquad
W_p,
\qquad
\Lambda_p - W_p,
\qquad
r_2(s),
\qquad
h_A(p),
\qquad
m_A.
```

The desired invariant is a one-sided avoidance principle, not merely a randomness or equidistribution heuristic.

### Selector Lift Gap Conjecture

The floor-phase work suggests a broader invariant for the full 2-adic / Sturmian / Archimedean interface. See `floor-phase-selector-work.md` for the detailed `p^*` model problem.

For each active phase `p`, the Archimedean / AB structure gives a harmful window of width `W_p`, while 2-adic admissibility gives a required modulus depth `m_p`. Low-depth Hensel reduction should produce at most a small number of selector candidates `s_p` at depth

```math
h_p \simeq \lceil \log_2 W_p \rceil.
```

The central quantity to track is the selector lift gap:

```math
\Delta_p := m_p - v_2(R_p + s_p D),
```

where `R_p` is the phase-specific AB remainder and `D = 2^n - 3^u`.

Conjectural obstruction:

```math
\Delta_p > 0
```

for every harmful selector candidate in every theorem-scope row. More strongly, the lift depth should be controlled by local AB / Ostrowski complexity rather than by the full modulus depth:

```math
v_2(R_p + s_p D) \leq h_p + B_p,
\qquad
B_p \ll m_p - h_p
```

outside a finite front.

In the floor-phase model `p = p^*`, this specializes to:

```math
s_h < L,
\qquad
s_h = [-r D^{-1}]_{2^{h_0}},
\qquad
\Delta_{p^*} = m - v_2(r + s_h D) > 0.
```

The emerging principle is:

> candidate existence is cheap;
> long Hensel lift is the obstruction.

Thus the survivor funnel should record not only candidate counts, but also lift depth, valuation excess `v_2 - h_p`, and slack `Delta_p`. Tight-slack and high-lift cases are the key objects for further theory.

### Phase Mismatch Principle

Older cycle-bound experiments already suggested that the obstruction is a phase mismatch between the AB/Sturmian extremal structure and integer-admissible trajectory structure.

In the real / Archimedean shadow model:

```text
AB/Sturmian phase:
  balanced, compensated, minimax; lower envelope lives near the AB well

integer-itinerary phase:
  generated by actual 2-adic parity/address constraints; shadow minima appear displaced from the AB well
```

The floor-phase selector work gives a local algebraic model of the same phenomenon. Even at the AB-favored phase `p = p^*`, where the Archimedean obstruction is weakest, the 2-adic selector candidate does not lift to the required depth:

```math
\Delta_{p^*} = m - v_2(r + s_h D) > 0.
```

Thus the emerging principle is:

```text
AB/Sturmian structure supplies the best real phase;
integer admissibility supplies a deep 2-adic phase requirement;
the two phases may align shallowly, but not to the required depth.
```

Use **phase mismatch** as the broad term. Use **selector lift gap** for the quantitative 2-adic/Hensel version. Use **near-opposition** only when an actual phase-circle coordinate shows displacement close to half a turn.

Candidate invariants:

1. **Carry invariant**

   `Lambda_p - W_p` remains positive in theorem-scope active cells.

2. **Top-interval avoidance invariant**

   The floor-phase selector quantity never enters the harmful wrap interval.

3. **v-step absorber invariant**

   Terminal-deficit-1 HSE shadows exit the hard band after `v = n - u` steps unless positive ridge damage occurs.

4. **Transducer invariant**

   The map `s -> r_2(s) mod 3^o` avoids harmful residue classes on AB-like suffixes.

5. **Ridge/defect monotonicity invariant**

   Departures from AB force centered damage before selector alignment becomes dangerous.

## Repository Goals

The open repository should be organized for external review and independent reproduction.

Suggested structure:

```text
docs/
  research/
    integer-admissability-program-directions.md
    integer-admissibility-proof-outline-v4-frozen.md
    high-row-certificate-contract.md
    dangerous-row-enumeration.md
    floor-phase-selector.md
    v-step-absorber.md
    carry-classification.md
    rho-local-ladder-rigidity.md

src/
  iap/
    rows/
    ab/
    sturmian/
    certificates/
    probes/
    arithmetic/
    reports/

data/
  generated/
  certificates/
  row_tables/
  survivor_ledgers/

tests/
  unit/
  regression/
  certificate_verifier/
```

Every computational claim should have:

- source code,
- input parameters,
- generated CSV/JSON output,
- a short markdown report,
- tests or independent verifier support.

## Near-Term Work Plan

### Phase 1: Stabilize the Program

- Freeze the v4 proof document as a status snapshot.
- Move future planning and open work into this document.
- Create a theorem/debt table listing each lemma as proved, computable, empirical, open, or abandoned.
- Separate paper-facing results from speculative proof attempts.

### Phase 2: Build Core Tools

- Implement dangerous-row enumeration.
- Implement the survivor funnel ledger.
- Implement floor-phase selector tables.
- Implement terminal-deficit / absorber tables.
- Implement limited carry-classification output.
- Implement rho-local ladder tables and repayment-chain diagnostics.

### Phase 3: Prove or Falsify Narrow Theorems

- Floor-phase selector theorem.
- v-step absorber theorem.
- terminal-deficit-1 normal form.
- first-contact carry jump.
- L5B bridge cleanup.
- limited L1B routing branches.
- rho-local ladder positivity and repayment-chain rigidity.

### Phase 4: Paper Assembly

Draft the paper around:

1. AB minimax and row envelope.
2. Cold-row exclusion and dangerous-row localization.
3. Integer-admissibility reformulation.
4. Singleton suffix and cap-selector obstruction.
5. Empirical survivor funnel and certificate architecture.
6. Proven subcases.
7. Open hard interface.

### Phase 5: First Hot Row Experiment

Only after the certificate contract and funnel are stable, attempt a structured analysis of the first post-Hercher hot row:

```text
(n, u) = (217,976,794,617, 137,528,045,312).
```

The initial goal is not to prove row exclusion. The initial goal is to determine where the row enters the funnel and whether it reaches the L5-main hard case.

## Working Principles

1. Do not work directly toward general Collatz cycle exclusion proof, but instead toward sharpening obstructions and narrowing cycle regions.
2. Do not hide open routing assumptions inside computations.
3. Prefer narrow theorem statements that can be proved or falsified.
4. Treat row certificates as proof objects, not exploratory output.
5. Keep high-row work compressed and exact.
6. Make all generated data reproducible.
7. Separate empirical evidence from theorem-backed conclusions.
8. Prioritize the smallest nontrivial invariant at the mixed interface.

## Immediate Next Documents

Create or update:

```text
integer-admissibility-proof-outline-v4-frozen.md
high-row-certificate-contract.md
dangerous-row-enumeration.md
floor-phase-selector.md
v-step-absorber.md
carry-classification.md
survivor-funnel-ledger.md
rho-local-ladder-rigidity.md
```

These documents should become the entry points for future work by humans, Codex, Claude, and other agents.
