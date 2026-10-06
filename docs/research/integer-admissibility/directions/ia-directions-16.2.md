# Integer Admissibility Directions 16.2 — Zero-Signature Audit

Date: 2026-09-05

Status: frozen 2026-09-07; superseded by [16.3](./ia-directions-16.3.md).
The population preflight terminated at `TFT-ZS0U` (underpowered); no feature
audit ran and no negative settlement was established. Original design follows.

Frozen predecessor:
[IA Direction 16.1](./ia-directions-16.1.md)

Frozen compute companion:
[IA16.2-CDIR-17](../compute-directions/IA16.2-CDIR-17.md)

Theory baseline:
[State Packet 14](../state-packets/ia-state-packet-14.md) plus the frozen
[Packet-14 Theory Delta 02](../state-packets/ia-state-delta-14-02.md)

Current exact theorem layers:
[Target-Fiber Testing](../target-fiber-testing/target-fiber-testing-results.md),
[Order-Apéry Carry](../order-apery-carry/order-apery-carry-results.md),
[Tractability Boundary](../tractability-boundary/tractability-boundary-results.md),
and [Cross-Row Structure](../cross-row-structure/cross-row-structure-results.md)

Finite baseline:
[IA 16 finite compute report](../compute-returns/IA16-finite-report.md)

Maintained interpretation boundary:
[IA structural principles and heuristics](../ia-structural-heuristics.md)

## 1. Reconciliation Decision

Direction 16.1 tested whether severity, bottom descent, and the first
full-$D$ resultant could meet at a tractable connector. Its compute series
returned the expected adversarial branches:

1. `OAC-R21` gives a smallest legal ambient counterexample to
   exposure-to-bottom descent.
2. The first support-scale panel has empty actual quotient windows; on the
   first basin-surviving strict upper-record row, `OAC-R22` proves ER while
   the generator-window exclusion misses by more than
   $3.4436597244\times10^{22}$ after normalization by $D$.
3. `OAC-R23` gives an exact two-run `TB-R8` transition. Along near-critical
   rows its normalized boundary is

   ```math
   s_*:=\frac{\log_2(9/5)}{2\log_2(3/2)}
   =0.724830143393\ldots,
   \tag{IA-16.2.1}
   ```

   with a positive-density two-run region on which the bound does not fire.

These outcomes preserve severity and a genuine excluding region, but they
supply no evidence that the distinguished zero fiber is transported into
that region. Existing target-fiber computations likewise show many generic
holes, paired zero/control survival through six cell queries, and compact
fixed-pivot certificates for both targets. A new inequality chosen without a
zero-specific signal would therefore be an unguided theorem search.

Direction 16.2 makes that diagnosis testable. Its active question is not
whether finite statistics prove zero exclusion. It is whether any declared,
nonreconstructive, legality-sensitive feature exhibits a stable zero-specific
signal strong enough to justify another connector theorem.

## 2. Exact Scope And Epistemic Boundary

Assume the positive primitive row

```math
n=u+z,\qquad 0<z<u,\qquad \gcd(u,z)=1,\qquad
D:=2^n-3^u>1.
\tag{IA-16.2.2}
```

Let $P=P_{u,z}$ be the canonical gap poset,
$\mathcal J=J(P)$ its legal ideals, $S_+$ the positive mass, and
$E_D:\mathcal J\to\mathbb Z/D\mathbb Z$ the canonical endpoint map. Put

```math
W:=S_+(P),\qquad
t_D(a):=[\kappa_D^{-1}(a-1)]_D,\qquad
r_D(a):=W-t_D(a)
\tag{IA-16.2.3}
```

when $0\le t_D(a)\le W<D$. Define

```math
\begin{aligned}
\mathcal A_{u,z}&:=\{a:0\le t_D(a)\le W\},\\
\mathcal O_{u,z}&:=E_D(\mathcal J),\\
\mathcal H_{u,z}^{\mathrm{res}}
&:=\mathcal A_{u,z}\setminus\mathcal O_{u,z}.
\end{aligned}
\tag{IA-16.2.4}
```

The primary rows satisfy

```math
0\in\mathcal H_{u,z}^{\mathrm{res}},
\tag{IA-16.2.5}
```

so zero is an internal missing endpoint target rather than a root-hull miss.
Rows where zero is root-excluded, occupied, or outside the declared model are
typed controls, not pooled with (IA-16.2.5).

There are no known positive examples from the true population

```math
\{\text{cycle-facing positive full-zero legal objects}\}.
\tag{IA-16.2.6}
```

Accordingly, this program studies target-conditioned certificate and
survivor profiles on exact ambient supersets. It may settle the declared
research direction negatively; it cannot prove that no undiscovered theorem
or positive cycle exists.

The full statement $E_D^{-1}(0)=\varnothing$ over every cycle-admissible row
is the nontrivial-cycle question in canonical coordinates. It is not treated
as a complexity reduction merely because the coordinates are exact.

## 3. Declared Feature Ladder

For $a\in\mathcal A_{u,z}$, a target profile may use only the following
predeclared layers.

### 3.1 Layer $\mathfrak F_0$: hull and gap geometry

This layer contains root status, normalized deficit bands, distances to
attained masses, one-cell gap membership and leaf populations, and other
exact consequences of `TFT-R1`--`TFT-R8`. Occupancy is an outcome and is not
an input feature.

### 3.2 Layer $\mathfrak F_1$: bounded legal response

This layer contains, at preregistered depths and retained bridge floors,

```math
\mathbf1_{\{a\in\mathcal C_q^{(h)}(\varnothing,P)\}},
\qquad
\mathsf A_{r_D(a)}^{(h)}(\varnothing,P),
\tag{IA-16.2.7}
```

the exact two-slack survivor data of `TFT-R12`, and fixed-pivot counts and
boundary ranks from `TFT-R13`. No blind increase beyond an already certified
depth is allowed; a deeper phase requires a separately proved state quotient.

### 3.3 Layer $\mathfrak F_2$: structural survivor geometry

When a target has a nonempty, exactly defined pivot or survivor family, this
layer summarizes its legal objects using OAC quantities: bottom count,
exposure, corner and run data, same-$D$ bottom descent, and the `TB-R8`
margin where its hypotheses hold. The summary must range over the complete
declared pivot family or a preregistered sample; it may not select the most
zero-favorable member after inspection.

### 3.4 Layer $\mathfrak F_3$: reconstructive positive control

This layer admits the exact phase $t_D(a)$, complete endpoint image, exact
bridge or ideal, or another proved decoder. It must distinguish targets when
the pipeline is functioning. A signal first appearing here is classified as
reconstructive, not as a connector.

For $k<3$, raw target labels, exact injective encodings of $t_D(a)$, endpoint
occupancy, and post hoc feature construction are forbidden. Every discrete
profile must report its target-alias class. Every continuous or multivariate
profile must pass a transcript-level decoder and leakage audit.

## 4. Controls And Statistical Meaning

Every primary zero is compared separately with:

1. all residual missing targets when exact compression permits;
2. missing controls fixed by row-local deficit and boundary strata without
   consulting the tested feature;
3. occupied controls fixed by the same rule; and
4. root-excluded targets as a positive analytic control, never as a matched
   internal-hole population.

The row, not each of its potentially millions of targets, is the independent
replication unit. Exact within-row ranks and alias counts are reported before
any cross-row statistic. Cross-row inference must use preregistered row
families, leave-one-row-family-out validation, row-level resampling or exact
permutation, and uncertainty appropriate to the declared sampling design.

Because there is no canonical probability measure on hypothetical cycles,
every sampled state analysis uses at least two declared legal ensembles or
ends in the ensemble-sensitive branch. Exact complete populations are
measure-free and preferred.

A nonsignificant test is not negative evidence. Every negative comparison
must instead use a preregistered equivalence margin for an effect large enough
to motivate a theorem. Multiple testing is controlled across the locked
feature family. Exact thresholds, sample sizes, seeds, row panels, models,
and error rates belong in probe preregistrations.

## 5. Negative-Settlement Standard

Let $\Phi_{<3}$ denote the locked collection of features in
$\mathfrak F_0\cup\mathfrak F_1\cup\mathfrak F_2$. The program receives the
negative research disposition `ZS-N` only if every applicable clause holds:

1. **Exact aliasing.** On every complete primary row, each declared discrete
   zero profile has a nonzero missing-target alias, or its uniqueness is
   proved reconstructive or target-label leakage.
2. **No material stable effect.** Row-stratified equivalence intervals rule
   out every preregistered zero/control effect of theorem-interest within
   $\Phi_{<3}$.
3. **No held-out prediction.** Locked low-capacity predictors do not identify
   zero on held-out row families above the preregistered material threshold.
4. **Generic-extreme control.** Every apparent zero-extreme statistic is
   matched or exceeded by a preregistered nonzero hole family, or fails
   replication.
5. **Reconstruction localization.** Any stable separation first appears in
   $\mathfrak F_3$, or a decoder proves that the nominal earlier feature was
   reconstructive.
6. **Sensitivity and power.** Root-excluded/reconstructive controls fire, and
   the design meets its preregistered equivalence power. Empty populations,
   wide intervals, or failed controls yield `ZS-U`, not `ZS-N`.
7. **Ensemble and scale robustness.** The conclusion survives every declared
   legal ensemble and row stratum. Otherwise it yields `ZS-E`.

The durable conclusion of `ZS-N` is exactly

```math
\boxed{
\text{no material, stable, nonreconstructive zero-specific signal was found
in the declared feature class and domains}.}
\tag{IA-16.2.8}
```

It retires unguided connector search in this architecture. It does not imply
that all legality-sensitive invariants reconstruct, that `BMC` or `MCC` is
false, or that cycle exclusion is formally irreducible.

## 6. Outcome Tree

### `ZS-A` — Exact Target Ecology

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `ZS-AS` | Zero has a predeclared discrete profile not shared by any matched nonzero hole on replicated primary rows | Profile, exact target classes, rows, and nearest aliases | `ZS-T`; seek a symbolic law before adding features |
| `ZS-AG` | The zero profile is exceptional only relative to occupied targets or is shared by a generic hole family | Complete alias family and occupancy split | `ZS-R`; generic hole geometry, not zero uniqueness |
| `ZS-AN` | Zero has nonzero missing aliases at every proper discrete layer | Smallest aliases and complete class sizes | `ZS-R` and `ZS-P`; expected negative branch |
| `ZS-AU` | Too few primary rows or unresolved target classes prevent the declared comparison | Exact missing population and precision/power debt | Theory or exact compression; no negative conclusion |
| `ZS-AA` | Phase, occupancy, feature, matching, or replay audit fails | First typed discrepancy | Correct before downstream work |

### `ZS-R` — Reconstruction And Leakage Frontier

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `ZS-RS` | A stable separation remains after target-label, row-identity, and decoder ablations | Minimal proper feature set and held-out effect | `ZS-T` |
| `ZS-RG` | Separation applies equally to a nonzero hole family | Shared rule and target family | Generic certificate theorem only; continue `ZS-P` |
| `ZS-RR` | Separation begins only with a decoder or reconstructive transcript | Decoder and earliest reconstructing layer | Method-boundary payload for `ZS-N` |
| `ZS-RN` | No material separation occurs through $\mathfrak F_2$ | Equivalence intervals, aliases, and worst survivor | Negative payload for `ZS-N`; continue `ZS-P` |
| `ZS-RU` | Uncertainty, class imbalance, or state cost prevents an equivalence decision | Exact partial frontier and power debt | No depth or sample enlargement without a new compression |
| `ZS-RA` | Leakage or validation audit fails | Minimal leaked feature or split | Rebuild the locked design |

### `ZS-P` — Structural Pivot Test

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `ZS-PS` | Zero-conditioned proper survivor families concentrate in an OAC/resultant region not occupied by matched holes | Full survivor sets, effect, and exact structural discriminator | `ZS-T` |
| `ZS-PG` | The same concentration holds for generic holes | Shared family and structural law | General image geometry; negative for zero uniqueness |
| `ZS-PN` | Zero pivots occupy every relevant nonfiring region or are equivalent to matched-hole pivots | Extremal pivots, margins, and aliases | Strong negative payload for `ZS-N` |
| `ZS-PR` | Defining the structural family requires exact target or endpoint reconstruction | Decoder and first invalid layer | `ZS-RR` |
| `ZS-PU` | Pivot family is empty, sampled too weakly, or outside OAC hypotheses | Typed non-firing or power certificate | No structural conclusion |
| `ZS-PA` | Pivot, mass, descent, or resultant replay fails | First discrepancy | Correct before interpretation |

### `ZS-T` — Theory Extraction

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `ZS-TC` | A stable signal yields a proved zero-necessary, nonreconstructive statement | Exact theorem, hypotheses, and prime/window transfer | Reopen connector theory and only its theorem-defined compute |
| `ZS-TG` | The signal yields only a generic hole theorem | Exact target family and scope | Retain locally; does not reopen zero closure |
| `ZS-TF` | Symbolic extraction fails on an exact counterexample or target alias | Minimal failure and surviving free mode | Return to `ZS-N` audit without feature invention |
| `ZS-TU` | Finite signal has no rigorous rowwise formulation | Exact unproved implication | No scale enlargement; retain as supporting evidence |

### `ZS-X` — Final Disposition

| Branch | Discriminator | Durable payload | Conclusion |
|---|---|---|---|
| `ZS-C` | `ZS-TC` supplies a cycle-necessary connector and passes prime/full-$D$/window/genealogy transfer | Theorem and transfer certificate | New theorem-driven decimal successor |
| `ZS-N` | Every clause of Section 5 is met | Locked features, exact aliases, equivalence/prediction intervals, reconstructive boundary, and worst pivots | Retire the declared statistical connector search as negative |
| `ZS-G` | Only generic hole structure survives | Exact nonzero family and theorem scope | Retain target-spectrum mathematics; no zero program continuation |
| `ZS-E` | Outcome depends materially on ensemble, row stratum, or scale | Split effects and failed invariance | No pooled claim; theory must explain the split before more compute |
| `ZS-U` | Power, completeness, or model validity is insufficient | Exact unresolved domain and smallest missing resource | Inconclusive; not negative settlement |

## 7. Active Debts

| ID | Debt | Exact discharge |
|---|---|---|
| `IA-16.2/A0` | Exact target ecology | Complete proper-profile alias classes for zero and all declared controls |
| `IA-16.2/R0` | Reconstruction localization | Earliest separating layer with a decoder/leakage audit |
| `IA-16.2/P0` | Structural survivor test | Complete or statistically powered OAC profiles of target-conditioned pivots |
| `IA-16.2/S0` | Statistical equivalence | Preregistered material margins, row-level validation, multiplicity control, and adequate power |
| `IA-16.2/E0` | Ensemble and scale stability | Agreement across declared legal ensembles and row strata, or an exact split disposition |
| `IA-16.2/T0` | Theory extraction | Convert any stable signal into a zero-necessary nonreconstructive statement or preserve its exact failure |
| `IA-16.2/N0` | Negative research settlement | Satisfy all seven clauses of Section 5 without extrapolating to an impossibility theorem |

## 8. Work Order And Stop Rule

1. Reuse and independently replay the exact TFT/OAC populations before new
   enumeration.
2. Lock the feature ladder, target matching, row families, material effect
   margins, models, and negative-settlement rule before examining new
   zero/control comparisons.
3. Run exact target ecology first, then the reconstruction ladder.
4. Open the structural-pivot phase only for target-conditioned families
   defined without reconstruction and nonempty on matched populations.
5. Freeze feature construction before held-out replication. A failed feature
   may not be replaced post hoc inside the same confirmatory round.
6. Route a positive signal to theory before any larger census. Route an
   underpowered result to compression or stop, not to automatic sampling.
7. If `ZS-N` fires, stop this research direction. Further IA work requires a
   genuinely new mathematical primitive outside the locked feature class or
   an external theory synthesis explicitly reopening the architecture.

Direction 16.2 claims no positive-cycle exclusion, no proof that the cycle
problem is computationally irreducible, no probability distribution on
hypothetical cycles, and no universal absence of a zero-specific invariant.
