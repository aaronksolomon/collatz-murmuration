# Integer-Admissibility State Provenance 02

Date: 2026-07-19

Status: provenance companion to
`ia-state-packet-02.md`; not part of the standalone theory state

This file records source lineage, historical vocabulary, and finite-population
genealogy intentionally excluded from the live state packet. Mathematical
claims remain governed by their canonical results and empirical-results files.

## Packet Lineage

[`ia-state-packet-02.md`](./ia-state-packet-02.md) succeeds
[`ia-result-state-packet.md`](./ia-result-state-packet.md), the last
canonical state packet before packet 02. Its initial text was seeded from the
legacy [`ia-state-prompt-template.md`](../prompts/ia-state-prompt-template.md),
then reconciled against the predecessor, normalized against
[`symbol-glossary.md`](../../symbol-glossary.md), advanced to IA Directions
03 and the Resonant Extension framework, and extended through RBN-R12 and
CBR-R8. The predecessor remains frozen; the legacy template remains prompt
provenance.

## Canonical Source Map

| Packet content | Canonical source |
|---|---|
| finite front and imported cycle bounds | CB-R8 and the imported Barina/Hercher bounds stated in the packet |
| AB minimax, bridge, loss, and support | AB-R1--AB-R8; R14--R17; R32 |
| Green response and local ladder | R35--R36; W8--W9 |
| cylinder, shadow, and low entry | SP-R1--SP-R5; F8 |
| arithmetic compression | F6--F7; R24--R26; R42; R44--R45; R47--R54 |
| lift, carry, and address consequences | [WU-R1--WU-R20](../wall-unification/wall-unification-results.md) |
| Resonant Extension module | [RE-R1--RE-R6](../resonant-extension/resonant-extension-results.md) |
| reciprocal-band and norm consequences | [RBN-R1--RBN-R12](../reciprocal-band-norm/reciprocal-band-norm-results.md) |
| canonical boundary response | [CBR-R1--CBR-R8](../central-bridge/central-bridge-results.md) |
| selector phase | [SP-R1--SP-R12](../selector-phase/selector-phase-results.md); [SP-R13--SP-R37 and SP-N1](../selector-phase/selector-phase-arithmetic-results.md) |
| current empirical results | [CBR-E1--CBR-E2](../central-bridge/central-bridge-emp-results.md); [WU-E3--WU-E4](../wall-unification/wall-unification-emp-results.md); [PLC-E1](../prime-local-coordination/prime-local-coordination-emp-results.md) |

## Historical Selector-Phase Vocabulary

These terms describe frozen selector-phase v4 probes, not current theorem
hypotheses.

- **Low entry:** the selected cylinder residue satisfies $R<2^B$.
- **Floor gate:** $m(w)/m_A\ge f$; the recorded core panels use $f=0.15$.
- **Centered defect gate:** $G_A^-$ is the largest normalized shortfall from
  the centered AB profile. “Formal hard” applies the formal floor and centered
  constraints before exact singleton, row-weight, or interval-residue
  compatibility. The recorded stability gate is $nG_A^-\le10$.
- **HSE:** a historical stable-branch class with low entry, a zero-address
  suffix, and all suffix shadow values above the chosen upper hard-band gate
  $Mm_A$.
- **Terminal-deficit-1:** exactly one terminal block remains uncertified or
  non-strict. A **terminal absorber** exits upward through $q_j>m_A$; a
  **positive ridge** gives direct positive centered damage; **shield + no
  ridge** is the residual class.
- **Active interval:** $I_{p_{\mathrm{sel}}}$ contains entrance values
  transported into the harmful $O(m_A/n)$ window. Historical notes call
  $I_{p_{\mathrm{sel}}}\cap
  (r_Q+3^{o_{\mathrm{sel}}}\mathbb Z)$ the harmful middle and sometimes
  overload $p$ and $H_p$.

## Historical Population Genealogy

Every row computation below used exact integer arithmetic with
$D=2^n-3^u$. Counts from opposite generators are not stages of one funnel.

| Population | Exact finite domain | Outcome | Relation |
|---|---|---|---|
| cap-first low-entry census | cap starts 22, 20, 24 on rows $(89,56)$, $(145,91)$, $(233,147)$ | 22,020,093 starts; 15,148 low-entry matches; 12,966 floor passes; no centered-gate pass | nested within the cap-first census only |
| word-first H2 front | H2 one-swap generation on the same three rows | 730 formal-hard records; no singleton low-prefix hit | opposite search direction |
| historical active fronts | frozen H2/formal-hard fronts on rows $(89,56)$ and $(145,91)$ | 4,900 nonempty intervals; no progression hit | no proved R17, legal-bridge, canonical-root, or exact-cycle coverage |
| WU-R14 completions | 26 positive-$D$ catalog rows, $505\le n\le10^6$ | all 26 have deficient one-bit count | finite catalog check |
| WU-R16 Hensel panel | 9,548 row/cut records | maximum $C_B=12$ | valuation records, not cycle candidates |
| HSE L32 residual panel | the three rows above | 172 records: 160 absorbers, 12 positive ridges, no shield + no ridge | suffix length 32 only |
| HSE L90 block panel | 8,916 records on the same rows | 8,916 cut-dependent block-positive certificates | no uniform length-90 or finite-state theorem |

If $\mathcal E$ is the exact connector-valid population and $\mathcal H$ is
a historical tested front, a zero-hit result transfers only after proving

```math
\mathcal E\subseteq\mathcal H
```

or constructing and testing $\mathcal E$ directly.

For the HSE L90 panel, all 8,916 records lie outside the coefficient window
used by the historical tool; the largest rowwise witness lengths are 33, 54,
and 79; witnesses depend on the cyclic cut; and 7,338 records lack the
stronger naive component certificate.

## State-Packet-02 Reconciliation

The 2026-07-19 reconciliation:

- made **Resonant Extension** the framework name;
- separated class-level identification from representative-level structure;
- replaced v4 narrative with the SP-R1--SP-R37 result register;
- retained only current direction-shaping empirical results in the packet;
- moved source paths, historical terms, and population genealogy here;
- required a standalone italicized `By` line after every significant proved,
  imported-proved, or computer-assisted-proved result listed in a current
  state packet.
