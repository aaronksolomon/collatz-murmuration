# IA Terminology And Symbol Audit

Date: 2026-07-14  
Status: active repo-wide audit and propagation ledger

The current IA explainer and
[`../symbol-glossary.md`](../symbol-glossary.md) are the first clean baseline.
This file records canonical terminology, newly discovered collisions, source
documents, and propagation status.  Archived documents, immutable snapshots,
and append-only ledger entries retain their historical notation; current
results, directions, indexes, and future explainers use the canonical forms.

## Threshold And Closure Vocabulary

Four threshold roles must not be conflated.

| Object | Canonical term and symbol | Status |
|---|---|---|
| Available verified starting-value basin | available verified-basin ceiling $X_{\mathrm{known}}$ | Imported theorem; currently $2^{71}$ from Barina |
| Starting-value cutoff sufficient for IA | IA-required basin interface $X_{\mathrm{IA}}$ | Open; working hypothesis approximately $10^4$ |
| Large-row theorem onset | uniform-obstruction onset $N_0$ | Open; expected practical scale may be $10^3$–$10^4$ |
| Rows below the theorem onset | finite base-case certificate, $n<N_0$ | Future certified computation |

The intended closure is

```math
n\ge N_0
\Longrightarrow
\text{uniform algebraic obstruction or entry below }X_{\mathrm{IA}},
```

together with a certified discharge of $n<N_0$.  A genuine Layer 0 survivor
row is not a default computational target.

The strategic hypothesis is that the obstruction may be sharp enough that
$X_{\mathrm{IA}}\approx10^4$ suffices.  This is a requirement on the IA
interface, not a proposed replacement for Barina's imported
$X_{\mathrm{known}}=2^{71}$ result.

## New AB-Isolation Symbol Audit

| Historical or colliding form | Canonical form | Reason | Propagation status |
|---|---|---|---|
| $\lambda=\log_2 3$ | $\lambda_3$ | Distinguish the critical slope | New canonical rule; old cycle-bound proofs remain historical |
| $\lambda=2^n/3^u$ | $\Lambda_{n,u}$ | Distinguish the row expansion ratio | Propagate through current constrained-$\rho$ results/directions/index |
| $c_t$ for mechanical weights | $\omega_t$ | $c_j$ is reserved for precision bits | Propagate through current constrained-$\rho$ results/directions/index |
| $\mathcal D_{\mathrm{AB}}$ for rooted loss | $\Delta_{\mathrm{AB}}^{\mathrm{root}}$ | The former already names a selector-phase defect set | Propagate through current constrained-$\rho$ results/directions/index |
| $X_{\mathrm{ver}}$ for both an imported ceiling and an IA requirement | $X_{\mathrm{known}}$ and $X_{\mathrm{IA}}$ | Separate theorem input from required interface | Propagate through current strategy documents; retain early ledger notation |
| $M_{u,z}$ | $M_{u,z}$ | No collision after explicit definition | Canonical and reserved |
| $r_{u,z}$, $\alpha_{u,z}$ | local symbols only | No need for project-wide reservation yet | Retain locally |
| $L_t$ for bridge height | scoped constrained-$\rho$ notation | Several historical local uses exist, but no current central collision has been promoted | Revisit if bridge theory moves into general IA prose |
| $g_t$ for a zero-gap word | scoped gap-word notation | $g_j$ is reserved for closure gap in integer-supply work | Prefer bold $\mathbf g$ plus an explicit scope; reconsider before general propagation |
| $R(g)$ for minimum rooted numerator | $\rho_{\min}([g])$ in general IA prose | Capital $R_j$ is reserved for cylinder residues | Current constrained module may retain local $R$ only with an explicit definition |

## Term Audit

| Canonical term | Meaning | Avoid |
|---|---|---|
| canonical rooted AB loss | $M_{u,z}-F_r$ at the selected maximum-walk root | unqualified “floor loss” when the rotation minimum is intended |
| AB minimum-coordinate loss | $m_A-m(w)$ or its numerator form | identifying it with rooted loss without the root-competition term |
| legal maximum-rooted bridge | Endpoint-zero nonnegative bridge satisfying the exact step inequalities | “canonical bridge” when no plateau tie-break is imposed |
| arithmetic band | One level $r_{u,z}+2jD$ in the required residue progression | diffuse “loss spectrum” when only congruent targets matter |
| finite base-case certificate | Certified discharge of rows below a proved onset $N_0$ | calling a row-length census a Barina bound |
| available verified-basin ceiling | Imported starting-value bound $X_{\mathrm{known}}$ | confusing what is known with what IA needs |
| IA-required basin interface | Starting-value cutoff $X_{\mathrm{IA}}$ sufficient for the obstruction | calling it a new verification result or a row-length cutoff |
| structural amplification | Additional loss/nonattainment forced by primitive and arithmetic structure | treating equivalent residue and carry coordinates as independent filters |
| token rank | Number of connected interval components across all positive bridge level sets | support size, maximum height, or matrix rank |

## Canonical Sources

| Topic | Current source |
|---|---|
| General symbol definitions | [`../symbol-glossary.md`](../symbol-glossary.md) |
| Canonical rooted loss algebra | [`constrained-rho-families/constrained-rho-families-results.md`](./constrained-rho-families/constrained-rho-families-results.md) |
| IA scope and interface debts | [`ia-current-debt-matrix.md`](./ia-current-debt-matrix.md) |
| Current IA routing | [`integer-admissibility-directions.md`](./integer-admissibility-directions.md) |
| Result status | [`../theory-result-index.md`](../theory-result-index.md) |
| Public-facing clean baseline | [`../../explanations/integer-admissibility-explainer.md`](../../explanations/integer-admissibility-explainer.md) |

## Propagation Order

1. Current constrained-$\rho$ results and directions.
2. Theory-result index entries for the promoted AB-isolation results.
3. Canonical IA directions after the program reset.
4. Non-archived IA READMEs and proof summaries.
5. Public explainers and user-facing tool output.

Append-only work ledgers and the dated synthesis snapshot retain the original
symbols for provenance.  Later ledger entries should state the canonical
mapping once and then use the new notation.
