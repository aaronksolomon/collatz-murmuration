# Integer-Admissibility State Provenance 03

Date: 2026-07-20

Status: provenance companion to
`ia-state-packet-03.md`; not part of the standalone theory state

This file records source lineage and update rationale intentionally excluded
from the live state packet.  Mathematical claims remain governed by their
canonical results and empirical-results files.

## Packet Lineage

[`ia-state-packet-03.md`](./ia-state-packet-03.md) succeeds the frozen
[`ia-state-packet-02.md`](./ia-state-packet-02.md).  Packet 03 preserves the
structure, normalized symbols, status key, and derivation-visible `By` policy
of packet 02.  It advances the central-boundary module from CBR-R1--CBR-R8 to
CBR-R1--CBR-R19 and adds the exact finite certificate CBR-C2.

The 2026-07-20 source audit also clarified proofs in the Resonant Extension
and reciprocal-band/norm result files without changing the packet-level
statements of RE-R1--RE-R6 or RBN-R1--RBN-R12.  No new result family outside
CBR required mathematical expansion in packet 03.

## Canonical Source Map

| Packet content | Canonical source |
|---|---|
| finite front and imported cycle bounds | CB-R8 and the imported Barina/Hercher bounds stated in the packet |
| AB minimax, bridge, loss, and support | AB-R1--AB-R8; CRF-R14--CRF-R17; CRF-R32 |
| Green response and local ladder | CRF-R35--CRF-R36; WFE-W8--WFE-W9; [RLL-R1, RLL-R3, and RLL-R5](../../rho-local-ladder/rho-local-ladder-results-v3.md) |
| cylinder, shadow, and low entry | SP-R1--SP-R5; CRF-F8 |
| arithmetic compression | CRF-F6--CRF-F7; CRF-R24--CRF-R26; CRF-R42; CRF-R44--CRF-R45; CRF-R47--CRF-R54 |
| lift, carry, and address consequences | [WU-R1--WU-R20](../wall-unification/wall-unification-results.md) |
| Resonant Extension module | [RE-R1--RE-R6](../resonant-extension/resonant-extension-results.md) |
| reciprocal-band and norm consequences | [RBN-R1--RBN-R12](../reciprocal-band-norm/reciprocal-band-norm-results.md) |
| canonical boundary response | [CBR-R1--CBR-R19 and CBR-C1--CBR-C2](../central-bridge/central-bridge-results.md) |
| selector phase | [SP-R1--SP-R12](../selector-phase/selector-phase-results.md); [SP-R13--SP-R37 and SP-N1](../selector-phase/selector-phase-arithmetic-results.md) |
| current empirical results | [CBR-E1--CBR-E2](../central-bridge/central-bridge-emp-results.md); [WU-E3--WU-E4](../wall-unification/wall-unification-emp-results.md); [PLC-E1](../prime-local-coordination/prime-local-coordination-emp-results.md) |

Historical selector vocabulary and finite-population genealogy remain in
[`ia-state-provenance-02.md`](./ia-state-provenance-02.md); packet 03 does not
duplicate them because their status and scope did not change.

## State-Packet-03 Reconciliation

The 2026-07-20 reconciliation:

- retained packet 02's mathematical text outside the header, program-context
  update, expanded CBR module, and the directly affected survivor,
  non-mechanism, and open-fact summaries;
- added the exact low-height normal forms, contracted span circuit, chord and
  prime-local restrictions, span-area identity, CRT pins, pin--lift system,
  defect-block propagation, closest-row theorem, and span-locality bounds;
- recorded CBR-C2 as a computer-assisted negative result with its full
  declared deterministic sample and explicit non-admissibility boundary;
- removed the superseded low-height live-interface list from program context
  and replaced it with request-neutral proved/open status;
- preserved CBR-E2 in the empirical section rather than treating its sampled
  residuals as cycle candidates;
- refactored equation tags document-wide so every remaining tag is one full
  canonical result code, while definitions and synthesis displays are
  untagged; and
- completed a display-level derivation audit: split the Resonant Extension
  master module into tagged RE-R1--RE-R6 statements, restored the canonical
  WU-R1/WU-R2 and WU-R8/WU-R9 theorem displays, moved WFE-W1 from its
  definition to its actual ceiling, and attached a compact `By` outline to
  each standalone result or coherent tagged result group; and
- found no additional promoted non-CBR theorem family requiring expansion.
