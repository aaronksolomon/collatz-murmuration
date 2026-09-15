# Integer-Admissibility Explainer Evidence Audit

Date: 2026-07-17
Status: active support map

This file maps every empirical claim family in
[`integer-admissibility-explainer.md`](./integer-admissibility-explainer.md)
to its canonical evidence. A figure or archived work note is provenance, not
by itself a promoted empirical result.

| Explainer scope | Claim family | Canonical support | Audit status |
|---|---|---|---|
| §1, Figures 2–4 | Fixed-row $\rho\bmod D$ null diagnostics and high-epoch gcd panel | [ER1](../research/empirical-result-index.md#er1--fixed-row-rho-mod-d-random-residue-null-model) and its three tracked tables | Compliant |
| §2, Figure 6 | Supplied and uniform fixed-row floor scaling | [ER2–ER4](../research/empirical-result-index.md) and [ER9](../research/empirical-result-index.md#er9--ab-floor-obstruction-boundary-and-two-interval-mahler-screen) | Compliant |
| §5, Figure 8 | Entry–precision separation for AB-local and exact low-entry cohorts | Archived Gate-1 records under `working_data/closure_entry/` and the archived Step-3 ledger | **Promotion debt:** figure still reads untracked raw records; compact summary and independent field audit required |
| §8, Figure 12 | Exact shadow–AB cyclic displacement profile | `docs/research/integer-admissibility/direct-exclusion/selector-phase/selector-phase-emp-results.md`, ER10, and `data/ia_shadow_ab_displacement_profile_20260717.csv` | Compliant after the 2026-07-17 direct census |
| §9, Figure 13 | Large centered defect in the $(233,147)$ low-entry panels | Raw exact-start records under `working_data/integer_itinerary/` | **Promotion debt:** accepted-start census overlaps §8, but $nG_A^-$ must be independently recomputed and promoted; figure still reads untracked raw records |
| §11 | One-exchange near-null shell | Archived exploratory ledgers only | Removed as a quantitative explainer result pending a canonical empirical promotion |

## Phase-transfer audit disposition

The old §8 claim failed at the interpretation layer:

```math
\text{plotted field}
=
\frac{\text{cyclic minimum index}}n
\neq
\operatorname{frac}(\log_2P_t).
```

The selected $(233,147),B=24$ medians are reproducible, but the claimed
$0.37/0.83$ phase law, AB-well half-width comparison, cross-row replication,
and transfer to the cyclic-profile minimum are unsupported. The corrected
result is the exact finite cyclic-position census in §8 and ER10.

## Remaining empirical promotion order

1. Recompute and promote the §5 entry–precision cohorts; make Figure 8 read a
   tracked reviewed table.
2. Independently recompute and promote the §9 centered-defect fields; make
   Figure 13 read the tracked summary.
3. Re-audit any future quantitative claim added to §11 before publication.
