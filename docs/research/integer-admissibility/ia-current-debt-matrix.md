# Integer Admissibility — Current Debt Matrix

Date: 2026-07-15

Status: canonical interim debt register; not a proof claim

This matrix is the compact status companion to
[`integer-admissibility-directions.md`](./integer-admissibility-directions.md).
It distinguishes global IA closure debts from optional module debts and from
the narrower AB parent-anchor proof.  Results and formal proof files remain
authoritative for theorem statements.

## 1. Global Closure Chain

| ID | Required statement | Current status | Governing source / next evidence |
|---|---|---|---|
| IA-G1 | A hypothetical nontrivial cycle lies in the positive-$D$, near-critical row domain. | **Imported proved**, under the hypotheses of the cycle-bound and verification results. | Cycle-bound results and Layer 0 formal proof. |
| IA-G2 | One canonical maximum-walk AB-floor root retains the complete integer-admissibility test. | **Proved.** Divisibility at one root propagates to all rotations. | Constrained-$\rho$ F1–F4 and R4. |
| IA-G3 | Canonical rooted candidates admit an exact legal bridge and weighted-loss representation. | **Proved.** | Constrained-$\rho$ R1, R6, and R8. |
| IA-G4 | Every nonzero primitive residue-compatible legal bridge suffers enough loss, or belongs to an explicitly obstructed family. | **Open; principal structural debt.** The unrestricted wall is insufficient across the full Archimedean width. | Structural-amplification theorem target. |
| IA-G5 | The obstruction in IA-G4 holds uniformly for every row $n\ge N_0$. | **Open.** The onset $N_0$ is not established; $10^3$–$10^4$ is a working scale hypothesis only. | Uniform large-row theorem. |
| IA-G6 | The theorem forces entry below a sufficient starting-value cutoff $X_{\mathrm{IA}}$. | **Open interface.** Working hypothesis: $X_{\mathrm{IA}}\approx10^4$. | Algebraic width comparison; Barina supplies the available $X_{\mathrm{known}}=2^{71}$. |
| IA-G7 | Every row below $N_0$ satisfies the same obstruction conclusion. | **Pending theorem specification.** | Finite base-case certificate with a standalone checker. |

The intended closure is

```math
\begin{aligned}
n\ge N_0
&\Longrightarrow
\text{uniform algebraic obstruction or entry below }X_{\mathrm{IA}},
\\
n<N_0
&\Longrightarrow
\text{finite certified discharge},
\\
X_{\mathrm{known}}\ge X_{\mathrm{IA}}
&\Longrightarrow
\text{the imported verified basin completes the interface}.
\end{aligned}
```

No genuine Layer 0 survivor row is required by this architecture.

## 2. Sparse Canonical-Loss Debts

| ID | Statement or family | Current status | Role |
|---|---|---|---|
| IA-S1 | Universal nonzero-bridge and support walls. | **Proved** (R7, R10). | Bounds the family complexity at each arithmetic band. |
| IA-S2 | Exact one-interval and two-token syndromes. | **Proved** (R11); compressed exact/modular evaluator implemented. | First sparse residue families. |
| IA-S3 | Singleton primitivity and canonical rerooting. | **Proved** (R12–R13). | Removes two formal rank-one filters. |
| IA-S4 | The least positive canonical bridge is always singleton. | **Open, optional.** | Pursue only if a family-exhaustion theorem needs it. |
| IA-S5 | Singleton, one-interval, or two-token syndromes cannot attain the required residue in bands where support bounds make them exhaustive. | **Open.** | Immediate familywise nonattainment target. |
| IA-S6 | Primitive, residue, cyclic-closure, or carry constraints amplify the unrestricted wall to the complete surviving width. | **Open; central mechanism question.** | Candidate route to IA-G4. |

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
- The AB mechanical necklace is **not** currently excluded by an unconditional
  repository theorem.
- The AB parent-anchor channel is a reusable obstruction module, not the IA
  program architecture.

## 4. Optional Closure Modules

| Module | Proved input | Missing interface or closure | Program role |
|---|---|---|---|
| ABC parent-anchor | Exact parent, clearance, Green-response, and several contact/transport identities. | Canonical debts above; no arbitrary-word coverage. | Reusable cell if a constrained family enters its proved scope. |
| Carry / closure gap | Exact parity-cylinder residues, bounded carry sources, and periodic closure-gap recurrence. | A theorem forcing sparse canonical-loss families into an impossible carry profile. | Arithmetic coordinate for IA-G4, not an independent lattice obstruction. |
| Low-entry / selector | Zero-tail equivalence and singleton suffix pinning under low entry. | Supply of a usable low-entry root for the original candidate family. | Conditional closure tool. |
| RLL | Exact local transfer, monodromy, plateau, and selected repayment results. | An import theorem placing an unresolved original word into a proved RLL family. | Optional rigidity/comparison module; full RLL is unnecessary. |
| Finite computation | Exact canonical censuses, width panels, compressed Christoffel and interval evaluators. | A theorem-defined finite domain and obstruction predicate. | Base-case certificate and neutral evidence generation. |

## 5. Current Proposed Work Order

1. Formulate IA-G4 as an explicit admissibility-conditioned wall or
   nonattainment theorem.
2. Determine the minimum structural state needed to test IA-S5 without an
   undirected word census.
3. Derive a row-uniform mechanism and an explicit onset $N_0$.
4. Quantify the required $X_{\mathrm{IA}}$ and verify
   $X_{\mathrm{known}}\ge X_{\mathrm{IA}}$.
5. Only then specify and run the finite certificate for $n<N_0$.
6. Audit and integrate Lemma N/P into the canonical AB proof only if that
   module remains useful to the global obstruction.

Theory status changes belong here, in the governing results/proof file, and in
the theory-result index.  Computation summaries must report outcomes without
choosing the program architecture.
