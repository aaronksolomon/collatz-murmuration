# IA Terminology And Symbol Audit

Date: 2026-07-15
Status: closed terminology audit; superseded by the canonical glossaries and retained as a Phase E archive candidate

The current IA explainer and
[`../symbol-glossary.md`](../symbol-glossary.md) are the first clean baseline.
This file records canonical terminology, newly discovered collisions, source
documents, and propagation status.  Archived documents, immutable snapshots,
and append-only ledger entries retain their historical notation; current
results, directions, indexes, and future explainers use the canonical forms.

## Threshold And Closure Vocabulary

Threshold roles must not be conflated.

| Object | Canonical term and symbol | Status |
|---|---|---|
| Available verified starting-value basin | available verified-basin ceiling $X_{\mathrm{known}}$ | Imported theorem; currently $2^{71}$ from Barina |
| Starting-value cutoff sufficient for IA | IA-required basin interface $X_{\mathrm{IA}}$ | Primary target now $X_{\mathrm{IA}}=X_{\mathrm{known}}=2^{71}$; a smaller cutoff is optional strengthening |
| Imported cycle-domain threshold | Hercher odd-count threshold | Every hypothetical nontrivial cycle has $u>1.375\times10^{11}$, conditional on Barina's verification |
| Optional theorem onset | uniform-obstruction onset $N_0$ | Introduce only if the algebra naturally requires a domain narrower than the imported cycle domain |
| Domain between imported bound and theorem onset | conditional finite certificate | Needed only when an eventual onset exceeds the imported threshold |

The intended closure is

```math
u>1.375\times10^{11}
\Longrightarrow
\text{uniform algebraic obstruction or entry below }2^{71},
```

with the complementary domain already discharged by imported cycle bounds. A
new finite certificate is conditional on a theorem beginning above that
domain. A genuine Layer 0 survivor row is not a default computational target.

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
| $g=(g_t)_t$ for an odd-step zero-gap word | $\boldsymbol\gamma=(\gamma_t)_t$ | $g_j$ is reserved for closure gap in integer-supply work | Canonical repair adopted 2026-07-17; propagate through current results, indexes, prompts, proofs, directions, and summaries while preserving archives and earlier ledger entries |
| $R(g)$ or $R(\boldsymbol\gamma)$ for minimum rooted numerator | $\rho_{\min}([\boldsymbol\gamma])$ | Capital $R_j$ and $R(W)$ are reserved for cylinder residues | Canonical repair adopted 2026-07-17; current results, indexes, proofs, directions, and prompts use $\rho_{\min}$ while archives and earlier ledger entries retain historical $R$ |
| $g_j$ for the Layer 1/2 mechanical support gap | $\mathfrak g_j$ | Plain $g_j$ is reserved for the closure gap | Canonical repair adopted 2026-07-17; propagate through current Layer 1/2 results, proofs, directions, and summaries while preserving archives and earlier ledger entries |
| $g_s^0=x_s^0-m_A^0$ for Layer 2 baseline clearance | $h_A^0(s)$ | This is a centered baseline height, parallel to $h_A(t)$, rather than a gap-word or closure-gap variable | Canonical repair adopted 2026-07-17; propagate through current Layer 2 results and proofs while preserving ledgers and archives |
| $h_t=x_t-(1+\epsilon)m_A$ for the parent-anchor comparison height | $h_A^{\mathrm{cmp}}(t)$ | Places the shifted threshold in the canonical AB height family and separates it from unrelated local $h_t$ sequences | Canonical repair adopted 2026-07-17 in current Layer 1/2 results and proofs; preserve ledgers and archives |
| $h_t=H_{i_h+t}$ for the reindexed Layer 2 run source | $\widehat H_t=H_{i_h+t}$ | The quantity is an additive source, not a profile height; uppercase $H$ already names the source family | Canonical repair adopted 2026-07-17 in current results; preserve ledgers and archives |
| $A_i=F_i-3^{u-1}$ for local-ladder slack | $\widetilde F_i=F_i-3^{u-1}$ | $A_i$ is the canonical mechanical rooted numerator in R34--R36, while $\mathcal A_p$ is the parent-anchor interval | Canonical repair adopted 2026-07-17; propagate through current RLL results, directions, index, prompts, and summaries while preserving work ledgers, archives, and snapshots |
| R17 band residue $a_e$ | $\eta_e^{\mathrm{band}}$ | $a_e$ already denotes the $e$-th mechanical increment | Canonical repair adopted 2026-07-17 in current constrained-$\rho$ results, directions, prompts, and theorem index; preserve ledgers, archives, and snapshots |

## Term Audit

| Canonical term | Meaning | Avoid |
|---|---|---|
| canonical rooted AB loss | $M_{u,z}-F_r$ at the selected maximum-walk root | unqualified “floor loss” when the rotation minimum is intended |
| AB minimum-coordinate loss | $m_A-m(w)$ or its numerator form | identifying it with rooted loss without the root-competition term |
| legal maximum-rooted bridge | Endpoint-zero nonnegative bridge satisfying the exact step inequalities | “canonical bridge” when no plateau tie-break is imposed |
| arithmetic band | One level $r_{u,z}+2jD$ in the required residue progression | diffuse “loss spectrum” when only congruent targets matter |
| conditional finite certificate | Certified discharge between the imported cycle bound and a larger proved onset | treating a certificate as a default stage before the theorem fixes a remainder |
| available verified-basin ceiling | Imported starting-value bound $X_{\mathrm{known}}$ | confusing what is known with what IA needs |
| IA-required basin interface | Starting-value cutoff $X_{\mathrm{IA}}$ sufficient for the obstruction; current primary target $2^{71}$ | calling it a new verification result or a row-length cutoff |
| structural amplification | Additional loss/nonattainment forced by primitive and arithmetic structure | treating equivalent residue and carry coordinates as independent filters |
| token rank | Number of connected interval components across all positive bridge level sets | support size, maximum height, or matrix rank |
| integral return | $D\mid\rho_j$, equivalently $X_j=R_j+2^nk_j$ with $k_j\ge0$ or $\mathfrak d_j=0$ | identifying it with return of the least cylinder representative |
| lift-zero at root $j$ | $k_j=0$, equivalently $E_j=0$ and $X_j=R_j$ | calling lift-zero rotation invariant or using it as the unrestricted integer-cycle criterion |
| integral-return quality | $Q_j^{\mathrm{int}}$, normalized closeness to the lift lattice $D\mathbb Z_{\ge0}$ | the older $Q_j$, which measures only least-representative/lift-zero return |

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

## Phase D Closure — 2026-07-27

Every still-valid collision and terminology decision above is represented in
the project-wide [`symbol-glossary.md`](../symbol-glossary.md), the completed
IA [`ia-canonical-symbol-glossary.md`](./ia-canonical-symbol-glossary.md), or
the typed
[`canonical-historical-symbol-translation.md`](./canonical-results-consolidation/canonical-historical-symbol-translation.md)
audit.

The propagation order was a construction plan rather than a continuing
research obligation. Current theorem, provenance, and glossary files now
govern new prose; source results, archives, snapshots, and append-only work
entries retain their original notation. No unresolved item in this ledger
requires a new canonical glyph.

This file is therefore closed as process provenance. The workspace cleanup
may move it to a documented archive during Phase E, after the link and
approval gates are applied. Phase D does not move it because the cleanup TODO
does not authorize file moves.
