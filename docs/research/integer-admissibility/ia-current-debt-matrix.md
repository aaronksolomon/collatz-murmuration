# Integer Admissibility — Current Debt Matrix

Date: 2026-07-17

Status: canonical interim debt register; not a proof claim

This matrix is the compact status companion to
[`integer-admissibility-directions.md`](./integer-admissibility-directions.md).
It distinguishes global IA closure debts from optional module debts and from
the narrower AB parent-anchor proof.  Results and formal proof files remain
authoritative for theorem statements.

## 1. Global Closure Chain

| ID | Required statement | Current status | Governing source / next evidence |
|---|---|---|---|
| IA-G1 | A hypothetical least-period nontrivial cycle has a primitive word, $D>0$, $u>1.375\times10^{11}$, every coordinate at least $2^{71}$, a near-critical row, and satisfies the torus closure identity. | **Imported/proved package.** The odd-count bound is conditional on Barina's verification through $2^{71}$. | Hercher, Barina, Layer 0, F6, and the torus closure theorem. |
| IA-G2 | One canonical maximum-walk AB-floor root retains the complete integer-admissibility test. | **Proved.** Divisibility at one root propagates to all rotations. | Constrained-$\rho$ F1–F4 and R4. |
| IA-G3 | Canonical rooted candidates admit an exact legal bridge and weighted-loss representation. | **Proved.** | Constrained-$\rho$ R1, R6, and R8. |
| IA-G4a | The zero bridge cannot encode a least-period nontrivial positive integer cycle. | **Proved.** Knight excludes the coprime upper-Christoffel word; the non-coprime word is imprimitive. | Constrained-$\rho$ F7. |
| IA-G4b | The full AB minimum-coordinate loss splits into canonical rooted loss plus root-competition loss and obeys the cycle-facing basin inequality. | **Proved exact identity and necessary inequality.** | Constrained-$\rho$ R14–R15. |
| IA-G4c | Every nonzero legal bridge has exact first-defect valuation, arithmetic-band pinning, and first-loss-cylinder pinning; an early-return contact cut has an exact pinned prefix-completion residual and support reduction. | **Proved.** The modulus does not by itself force a large least representative. | Constrained-$\rho$ R16–R19. |
| IA-G4d | Exclude every legal singleton bridge. | **Closed conditional on Barina.** R42 excludes noncoprime rows exactly; R43–R44 exclude coprime rows using dual resultants, explicit onset $n=3423$, and CB-R8 finite coverage; R45 combines them. | Constrained-$\rho$ R42–R45 and cycle-bounds CC-R11/CB-R8. |
| IA-G4e | Propagate the closed singleton mechanism to one interval and two laminar tokens. | **Open; now the primary sparse AB gate.** R35 gives exact source superposition, but inverse-gauge minima and arithmetic interaction may be rank-specific. | Seek a geometric cofactor, two-source resultant/elimination, or finite interaction classification. |
| IA-G4f | On a proved rank-two family, the generalized algebraic/clearance gate and quarter/modular integer-supply set have empty intersection. | **Open higher-rank interface.** No such interface is needed for singleton closure. | Use clearance, quarter, ABC, or RLL only after a proved rank-two import. |
| IA-G4g | At the F8-pinned quarter suffix, split an integral candidate into terminal lift overflow or a carry-free suffix. | **Proved for $n\ge505$.** WU-R10--WU-R11 turn overflow into a macroscopic bridge rise and explicit rooted-loss fraction; WU-R12 confines every above-threshold survivor's carries to the closing prefix. WU-R13--WU-R14 separately compress first-loss depth $e\ge B$ to an address zero run and at most one forced word per row. | The high-floor premise is not supplied uniformly by Barina's $2^{71}$ basin: $2^{71}/m_A\to0$. Remaining debts are the forced-row audit, control of $\tau_B-B$, and arithmetic classification of the early-depth/prefix lift language. |
| IA-G5 | The combined obstruction holds on the imported cycle-facing domain $u>1.375\times10^{11}$. | **Open.** No smaller speculative onset is required. Introduce a separate onset only if the algebra naturally demands one. | Uniform theorem, preferably along continued-fraction or determinant rays. |
| IA-G6 | The total loss forces some cycle coordinate below a uniform finite cutoff $X$. | **Open symbolic interface.** The available final instantiation is $X=X_{\mathrm{known}}=2^{71}$, but the response theorem should not depend on that numerical value. | Total rooted-plus-rotation response followed by a finite closure certificate. |
| IA-G7 | Discharge any domain below the onset of the eventual uniform theorem. | **Conditionally closed by imported results** whenever the theorem begins at or below $u=1.375\times10^{11}$. | A new finite certificate is needed only for an onset above the Hercher odd-count threshold. |

The intended closure is now

```math
\begin{aligned}
u>1.375\times10^{11}
&\Longrightarrow
\text{uniform algebraic obstruction or some coordinate below }2^{71},
\\
u\le1.375\times10^{11}
&\Longrightarrow
\text{imported cycle exclusion}.
\end{aligned}
```

If a theorem requires a larger onset, only the intervening finite domain needs
a new certificate. No genuine Layer 0 survivor row is a default compute target.

## 2. Sparse Canonical-Loss Debts

| ID | Statement or family | Current status | Role |
|---|---|---|---|
| IA-S1 | Universal nonzero-bridge and support walls. | **Proved** (R7, R10). | Bounds the family complexity at each arithmetic band. |
| IA-S2 | Exact one-interval and two-token syndromes. | **Proved** (R11); compressed exact/modular evaluator implemented. | First sparse residue families. |
| IA-S3 | Singleton primitivity and canonical rerooting. | **Proved** (R12–R13). | Removes two formal rank-one filters. |
| IA-S4 | The least positive canonical bridge is always singleton. | **Open, permanently optional under the present route.** | R32 supplies exact row-level singleton/rank-two exhaustiveness when needed. |
| IA-S5 | R16–R17 extract the universal power of two; singleton, interval, and rank-two syndromes constrain the remaining odd cofactor and pinned band representative. | **Universal valuation proved; odd-part and representative analysis open.** | Continued-fraction/determinant-ray recurrence and small-representative exceptions. |
| IA-S6 | Prefix pinning, suffix pinning, rooted loss, root competition, and residual carry/contact constraints combine to span the surviving width. | **Open; central mechanism question.** | Route from IA-G4d–e to the total wall. |

## 3. AB Parent-Anchor Channel Reconciliation

The canonical merged proof
[`ab-obstruction-proof-full.md`](./ab-mechanical-obstruction-proof/ab-obstruction-proof-full.md)
controls theorem citation.  Its AB no-cycle conclusion remains conditional.

| Debt | Later-document claim | Canonical merged-proof status | Reconciled repository status |
|---|---|---|---|
| Lemma N / N.a–N.b | `abc-layer2-results.md` and `abc-layer2-proof-sequence.md` present a row upper-approximant proof. | Listed open in L2-D10 and the final debt table. | **Claimed proved in later extraction; canonical integration and hypothesis audit pending.** Do not treat as closed in the merged theorem. |
| Lemma P / P.a | Later results and proof sequence present the parent-anchor top-cut congruence. | Listed open in L2-D13 and the final debt table. | **Claimed proved in later extraction; canonical convention/integration audit pending.** Do not treat as closed in the merged theorem. |
| LB | Partial upper-sign and exact-contact sub-branches are proved. | Lower transport/source-mass, drift-spike, and small-row closure remain required. | **Open.** |
| B0 | Later panels strongly support the determinant-one baseline inequality. | $\Psi_0\le0$ remains a named closure hypothesis. | **Open; data-supported.** |
| TC | Source dominance is available non-strictly in parts of the chain. | Primitive strictness or harmless imprimitive equality classification remains required if used. | **Open/conditional.** |
| I01 | General cycle-to-parent-anchor coverage is not supplied by Layer 0. | Required for the formal global corollary, but not for the narrow hypothesis that the AB word itself is a cycle word. | **Open globally; out of scope for the narrow AB-channel theorem.** |

Consequently:

- AB Layer 0 and Layer 1 results may be cited under their proved hypotheses.
- Individual proved Layer 2 identities and sub-branches may be cited directly.
- The AB mechanical necklace, equivalently the zero bridge, **is excluded**
  for least-period nontrivial cycles by F7 using Knight plus primitivity.
- The canonical ABC parent-anchor proof remains conditional and must not be
  cited as the proof of that exclusion.
- The AB parent-anchor channel is a reusable obstruction module, not the IA
  program architecture.

## 4. Optional Closure Modules

| Module | Proved input | Missing interface or closure | Program role |
|---|---|---|---|
| ABC parent-anchor | Exact parent, clearance, Green-response, and several contact/transport identities. | Canonical debts above; no arbitrary-word coverage and no theorem yet maps the R31 cap factor into these coordinates. | Candidate structured sign module only after an explicit interface places a constrained family in its proved scope. |
| Carry / closure gap | Exact parity-cylinder residues, bounded carry sources, periodic closure-gap recurrence, and WU-R10--WU-R12 terminal overflow/carry-free-suffix split. | Classify the prefix lift excursions and connect their phase-carry polynomial to a resultant or R24--R26 cross-determinant obstruction. | Arithmetic coordinate for IA-G4; WU-R7 is a syzygy that transfers R47 only after R47 admissibility is imposed. |
| Low-entry / selector | F8 gives explicit low entry at the canonical bridge root: $m_A<0.211n^{14.3}$, with canonical lift-zero onset $n=91$ and quarter-cap onset $n=505$; R20–R25 turn cap validity into a ternary zero block and exact no-lift cylinder match; R26 expresses downstream prefix completion by $\Xi(U,V)$; WU-R11 converts later lift overflow into quantitative loss; WU-R13--WU-R14 force the depth-$e\ge B$ branch. | Quantify mechanical address continuation and exclude or classify the unique forced completion. The basin lower bound alone does not supply WU-R12's high relative floor. | Established aligned interface with an exact deterministic late-depth candidate. |
| RLL | Exact local transfer, monodromy, plateau, and selected repayment results. | An import theorem placing an unresolved original word into a proved RLL family. | Optional rigidity/comparison module; full RLL is unnecessary. |
| Finite computation | Exact canonical censuses, width panels, compressed Christoffel and interval evaluators. | The $n\le256$ R32/quarter/R33 round is complete: all rows are below the basin ceiling and no standard-pair node had $b=0$. A hot-row-scale computation still lacks a scalable exact predicate. | Neutral evidence only; no survivor-scale search before the quarter interface or a compressed hot-row evaluator is proved. |

## 5. Current Proposed Work Order

1. Use R35's exact superposition to study the inverse gauge, cyclic minimum,
   and arithmetic gate for one interval and two laminar tokens.
2. Seek a rank-two geometric cofactor or two-source resultant/elimination.
3. Apply quarter, R33, carry, clearance, ABC, or RLL only under a proved
   rank-two interface.
4. Use R32 only as a finite-front family router under its hypotheses.
5. State the basin cutoff symbolically in new obstructions and instantiate a
   numerical certificate only at final closure.

Theory status changes belong here, in the governing results/proof file, and in
the theory-result index.  Computation summaries must report outcomes without
choosing the program architecture.
