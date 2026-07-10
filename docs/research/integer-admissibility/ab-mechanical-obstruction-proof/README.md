# AB Mechanical Word Obstruction — Narrow Proof

**Date:** 2026-07-09  
**Status:** Proof complete within stated scope; does not constitute a Collatz cycle exclusion.

---

## What this proves

For any Layer 0 survivor row $(n,u)$, the AB mechanical necklace $A(n,u)$ and all
of its rooted rotations cannot be the parity word of a nontrivial positive Collatz
cycle.

This is a narrow but complete demonstration of the Layer 0 → Layer 1 → Layer 2
obstruction chain in the Integer Admissibility Program.  The proof establishes
that the obstruction mechanics work: given the exact mechanical AB word as input,
the IA obstruction sequence runs to a contradiction.  Nothing about the proof is
heuristic or numerical.

---

## What this does not prove

The mechanical AB word $A(n,u)$ is one specific cyclic binary word per row —
the extremal floor-maximizing arrangement.  The proof does not cover:

- other cyclic words $w$ with $|w|_1 = u$ in the same row;
- a generic integer-cycle candidate word, which may be non-AB;
- the Collatz cycle subproblem in general.

The missing bridge — showing that a hypothetical integer cycle word falls inside
an obstructed channel — is an open problem.  See
[`../cycle-bridge-work.md`](../cycle-bridge-work.md) for the current framing
and planned research directions.

---

## Why this is worth recording

**As obstruction mechanics:** The Layer 1 → Layer 2 mechanism is not merely
heuristic.  Parent-anchor coordinates, the determinant parent $P/Q$, the
$H_p$ admissibility interval, reflected-minimizer transport, and two-arc kernel
clearance are all exact algebraic objects.  The proof shows that these objects
create a genuine obstruction when the mechanical AB word is the input.  This is
a worked model of exactly the kind of machinery any future atlas-based proof
must generalize.

**As a precision tool:** The proof isolates the exact data that must be extended
to non-AB words: a word-dependent active phase, a canonical parent replacing
$P/Q$, a word-dependent admissibility interval replacing $H_p$, and a coverage
theorem placing arbitrary integer-cycle words into one of these objects.

**As a precedent:** It establishes that the mechanical AB necklace in each
survivor row cannot contribute to a cycle.  This rules out one specific
extremal candidate per row, and the proof technique sets the template.

---

## Proof chain

### Layer 0 — Survivor row restrictions

The off-critical / cold-row exclusion stage.  Uses the canonical cycle-length
bound and Barina's verified basin ($< 2^{71}$) to restrict a hypothetical cycle
to the near-critical survivor strip

```math
0 < \varepsilon(n,u) \le \frac{z(n,u)}{2^{71}},
\qquad z = n - u, \qquad \varepsilon = n - u\log_2 3.
```

**Status:** Proved and certified.  Unaffected by scope correction.

Key files:
- [abc-layer0-formal-proof-v2.md](./abc-layer0-formal-proof-v2.md) — canonical formal proof (IAP-L0-FP)
- [abc-layer0-proof-sequence.md](./abc-layer0-proof-sequence.md) — proof sequence
- [abc-layer0-results.md](./abc-layer0-results.md) — results summary

---

### Layer 1 — AB mechanical word geometry

Given a Layer 0 survivor row $(n,u)$, this layer establishes the structure of
the mechanical AB necklace $A(n,u)$: its rooted rotations, support-gap / Beatty
positions, local Sturmian factors and cylinders, determinant-parent address
$P/Q$, and positive-defect ray algebra leading to the parent-anchor
admissibility object.

**Scope:** Layer 1 studies one specific necklace per row — the mechanical AB
word.  It does not define a corridor of distinct parity arrangements.

**Status:** Support-gap geometry, Sturmian factors, rotation-cylinder,
determinant-parent results, and parent-anchor construction: proved.  In the
narrow framing the parent $P/Q$ is exhibited directly from $A(n,u)$'s Beatty
structure (L1.3 + L1.5), so no general cycle-import handoff is needed.
I01.b and I01.c from the earlier general framing do not apply here.

Key files:
- [abc-layer1-formal-proof-v2.md](./abc-layer1-formal-proof-v2.md) — canonical formal proof (IAP-L1-FP)
- [abc-layer1-proof-sequence.md](./abc-layer1-proof-sequence.md) — proof sequence
- [abc-layer1-results.md](./abc-layer1-results.md) — results summary
- [abc-layer1-work.md](./abc-layer1-work.md) — source ledger

---

### Layer 2 — Parent-anchor obstruction

Given the AB-derived parent-anchor data from Layer 1, this layer constructs the
admissibility interval

```math
H_p = [\alpha_p, \beta_p] \cap (r_Q + \Pi_p \mathbb{Z})
```

and proves that no integer satisfying the cycle witness conditions can lie in
$H_p$.  The obstruction uses reflected-minimizer transport, two-arc kernel
algebra, cap endpoint bounds, and lower-profile clearance.

**Scope:** Conditional on the Layer 1 handoff (I01); applies to selected
near-critical row families derived from the AB mechanical word.  Does not
extend to non-AB words in the same row.

**Status:** Internal Layer 2 algebra substantially completed; formal debts D1
(floor-phase selector) and D3 (harmful-middle branch) addressed in supporting
ledgers.  In the narrow framing, Layer 2 is conditional only on its own
internal debts: Lemma N (L2-D10), Lemma P (L2-D13), LB, B0, and TC.
I01.b/I01.c are not required.

Key files:
- [abc-layer2-formal-proof.md](./abc-layer2-formal-proof.md) — canonical formal proof (IAP-L2-FP)
- [abc-layer2-proof-sequence.md](./abc-layer2-proof-sequence.md) — proof sequence
- [abc-layer2-results.md](./abc-layer2-results.md) — results summary

---

## Supporting files

### Layer 2 debt ledgers

| File | Contents |
|---|---|
| [abc-layer2-debt-ledger-01.md](./abc-layer2-debt-ledger-01.md) | Debt register 01 |
| [abc-layer2-debt-ledger-02.md](./abc-layer2-debt-ledger-02.md) | Debt register 02 |
| [abc-layer2-debt2-contact-branch-proof.md](./abc-layer2-debt2-contact-branch-proof.md) | D2 contact-branch proof |
| [abc-layer2-lower-scalar-ledger.md](./abc-layer2-lower-scalar-ledger.md) | Lower-scalar surplus ledger |
| [abc-layer2-work.md](./abc-layer2-work.md) | Layer 2 source ledger |
| [abc-layer2-work-02.md](./abc-layer2-work-02.md) | Layer 2 ledger 02 |
| [abc-layer2-work-03.md](./abc-layer2-work-03.md) | Layer 2 ledger 03 |

### Proof work subfolders

| Subfolder | Contents |
|---|---|
| [floor-phase-work/](./floor-phase-work/) | Floor-phase selector, terminal-carry rigidity, Lemma F proof ledgers |
| [d1-d3-work/](./d1-d3-work/) | D1 and D3 branch proofs and pivot notes |
| [lemma5-work/](./lemma5-work/) | Lemma 5 cap-residue and contact-phase working notes |

### Merged proof sequence

| File | Contents |
|---|---|
| [ab-obstruction-proof-v2.md](./ab-obstruction-proof-v2.md) | **Start here.** Clean standalone proof: all three layers in one document, open debts listed. |
| [ab-obstruction-proof-sequence.md](./ab-obstruction-proof-sequence.md) | Working draft (v1); retained as a reference ledger. |

### Historical proof outline

| File | Contents |
|---|---|
| [proof-outline-v4.md](./proof-outline-v4.md) | Original v4 proof outline (2026-06-25), written before scope correction.  Read as a proof of the AB mechanical word obstruction result, not as a Collatz proof draft. |

---

## Relation to broader IA program

The path from here to a full cycle exclusion requires the bridge theorem:

```math
\text{arbitrary integer-cycle word}
\;\Longrightarrow\;
\text{a word class covered by an obstruction atlas}.
```

This proof supplies one cell of a potential atlas — the AB-derived
parent-anchor channel.  The bridge analysis and open research directions live
in [`../cycle-bridge-work.md`](../cycle-bridge-work.md).
