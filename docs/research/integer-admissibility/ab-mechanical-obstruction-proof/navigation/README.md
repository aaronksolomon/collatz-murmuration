# AB Mechanical Word Obstruction — Narrow Proof

**Date:** 2026-07-09; status reconciled 2026-07-15

**Status:** Conditional narrow proof program; Layer 2 retains named open debts.

**Notation repair (2026-07-17):** The AB parent-anchor admissibility interval
is $\mathcal A_p$. Earlier proofs and work ledgers use $H_p$; that historical
symbol is also used for a different selector harmful-middle interval, now
written $\mathcal M_p$.

**Independent closure note (2026-07-15):** The exact AB mechanical necklace,
equivalently the zero bridge, is already excluded for a least-period
nontrivial cycle by constrained-$\rho$ result F7: Knight excludes the coprime
upper-Christoffel case, and the non-coprime word is imprimitive.  The program
below remains conditional as an independent parent-anchor proof and a library
of obstruction mechanics; completing it is not required for IA rank-zero
closure.

---

## Conditional theorem target

If the named Layer 2 debts in
[`ab-obstruction-proof-v2.md`](../proofs/ab-obstruction-proof-v2.md) are closed, then
for any Layer 0 survivor row $(n,u)$, the AB mechanical necklace $A(n,u)$ and
all of its rooted rotations cannot be the parity word of a nontrivial positive
Collatz cycle.

Layer 0 and Layer 1 are proved in their stated scope.  Layer 2 contains exact
algebra and several closed sub-branches, but the canonical merged proof lists
open debts N.a, N.b, P.a, LB, B0, and TC.  The final contradiction is
conditional on those debts and must not be cited as a completed theorem.

Later Layer 2 results and the proof-sequence extraction present proofs of
Lemma N and Lemma P.  Until those arguments are imported into the canonical
merged proof and their row, convention, and dependency hypotheses are audited,
N.a, N.b, and P.a have the reconciled status **claimed proved in later
extraction; canonical integration audit pending**.  This does not change the
conditional theorem status.

---

## What this does not prove

The mechanical AB word $A(n,u)$ is one specific cyclic binary word per row —
the extremal floor-maximizing arrangement.  The proof does not cover:

- other cyclic words $w$ with $|w|_1 = u$ in the same row;
- a generic integer-cycle candidate word, which may be non-AB;
- the Collatz cycle subproblem in general.

The missing bridge — showing that a hypothetical integer cycle word falls
inside an obstructed channel — is an open program-level problem. This
workspace does not maintain its current framing or planned directions.

---

## Why this is worth recording

**As obstruction mechanics:** Much of the Layer 1 → Layer 2 mechanism is exact
rather than heuristic.  Parent-anchor coordinates, the determinant parent,
the admissibility interval, reflected-minimizer transport, and two-arc kernel
identities form a worked obstruction model.  Completing the named inequalities
and strictness debts is still required before the model excludes AB.

**As a precision tool:** The proof isolates the exact data that must be extended
to non-AB words: a word-dependent active phase, a canonical parent replacing
$P/Q$, a word-dependent admissibility interval replacing $\mathcal A_p$, and a coverage
theorem placing arbitrary integer-cycle words into one of these objects.

**As a precedent:** Conditional on its remaining debts, the chain would rule
out one extremal candidate per survivor row.  Its exact components remain
potential templates for other word classes.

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
- [abc-layer0-formal-proof-v2.md](../proofs/abc-layer0-formal-proof-v2.md) — canonical formal proof (IAP-L0-FP)
- [abc-layer0-formal-proof.md](../proofs/abc-layer0-formal-proof.md) — v1 draft
- [abc-layer0-proof-sequence.md](../proofs/abc-layer0-proof-sequence.md) — proof sequence
- Results and work ledger: [`../abc/layer0/`](../../abc/layer0/navigation/README.md)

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
- [abc-layer1-formal-proof-v2.md](../proofs/abc-layer1-formal-proof-v2.md) — canonical formal proof (IAP-L1-FP)
- [abc-layer1-formal-proof.md](../proofs/abc-layer1-formal-proof.md) — v1 draft
- [abc-layer1-proof-sequence.md](../proofs/abc-layer1-proof-sequence.md) — proof sequence
- Results and work ledger: [`../abc/layer1/`](../../abc/layer1/navigation/README.md)

---

### Layer 2 — Parent-anchor obstruction

Given the AB-derived parent-anchor data from Layer 1, this layer constructs the
admissibility interval

```math
\mathcal A_p = [\alpha_p, \beta_p] \cap (r_Q + \Pi_p \mathbb{Z})
```

and proves that no integer satisfying the cycle witness conditions can lie in
$\mathcal A_p$.  The obstruction uses reflected-minimizer transport, two-arc kernel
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
- [abc-layer2-formal-proof.md](../proofs/abc-layer2-formal-proof.md) — canonical formal proof (IAP-L2-FP)
- [abc-layer2-proof-sequence.md](../proofs/abc-layer2-proof-sequence.md) — proof sequence
- Results, work ledgers, and debt ledgers: [`../abc/layer2/`](../../abc/layer2/navigation/README.md)

---

## Merged standalone proofs

| File | Contents |
|---|---|
| [ab-obstruction-proof-v2.md](../proofs/ab-obstruction-proof-v2.md) | **Start here.** Clean standalone proof: all three layers in one document, open debts listed. |
| [ab-obstruction-proof-full.md](../proofs/ab-obstruction-proof-full.md) | Full draft version. |
| [ab-obstruction-proof-sequence.md](../proofs/ab-obstruction-proof-sequence.md) | Working draft (v1); retained as a reference ledger. |

## Supporting docs

Results summaries, work ledgers, debt ledgers, and supporting subfolders
have moved to [`../abc/`](../../abc/navigation/README.md) organised by layer.

The v4 proof outline and its lemma working notes (selector-phase program) are
in [`../selector-phase/`](../../selector-phase/navigation/README.md).

---

## Relation to broader IA program

The path from here to a full cycle exclusion requires the bridge theorem:

```math
\text{arbitrary integer-cycle word}
\;\Longrightarrow\;
\text{a word class covered by an obstruction atlas}.
```

This proof supplies one cell of a potential atlas — the AB-derived
parent-anchor channel. The bridge from arbitrary integer-cycle words remains
open at program level; this workspace records only its own theorem boundary.
