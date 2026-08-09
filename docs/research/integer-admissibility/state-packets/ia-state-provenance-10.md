# IA State Packet 10 — Provenance Companion

Date: 2026-08-05; use boundary recorded 2026-08-08

Status: frozen theory-handoff baseline used for the 2026-08-05 through
2026-08-08 adversarial-pseudocycle query round

## Construction Boundary

Packet 10 began as an exact copy of Packet 09 revision v4. Step one changed
the header and added Section 6A through the promoted 2026-08-04 boundary.
Later reduction passes integrated the new spine into Sections 1--2 and
rewrote Sections 7--10; Packet 09's closing synthesis is no longer retained
verbatim.

The planned second predecessor audit was not completed before external use.
Packet 10 was nevertheless the actual self-contained baseline supplied to the
next GPT theory round. Its text is therefore frozen as a used handoff artifact;
remaining condensation, notation normalization, and post-2026-08-04 theorem
integration belong to Packet 11 rather than retroactive Packet 10 edits.

## Recorded Use In The APS Theory Round

Packet 10 governed the adversarial-pseudocycle theory round preserved under
[`adversarial-pseudocycle/snapshots/`](../adversarial-pseudocycle/snapshots/).
The initial
[`canonical-pseudocycle` return](../adversarial-pseudocycle/snapshots/canonical-pseudocycle-theory-return-2026-08-05.txt)
explicitly identifies Packet 10's integrated closing synthesis as its
baseline. The later APS returns dated 2026-08-05 through 2026-08-08 descend
from that query context, either directly or through follow-up handoffs that
state the post-packet definitions and corrections in full.

The corrected unit-seam compute handoff makes the boundary explicit: Packet
10 supplies the broader context through 2026-08-04, while the handoff itself
supplies all later APS facts needed for that focused question. Thus Packet 10
does not contain `APS-R1`--`APS-R23` or `APS-E1`--`APS-E2`, but it is the
historical foundation on which those returns were obtained. The immutable
return inventory and hashes are maintained in the
[`APS snapshot index`](../adversarial-pseudocycle/snapshots/README.md).

## Section 6A Reduction

The 2026-08-05 reduction pass replaced the additive chronology with the
mathematical spine

```math
\text{loss ladders}
\longrightarrow
\text{Order-Apéry carry}
\longrightarrow
\text{Green envelope}
\longrightarrow
\text{charged first crossings}.
```

Stable result codes remain visible, but related follow-on results are grouped.
Hypotheses and conclusions are stated primarily by quantified formulas,
implications, and nonimplications. Construction narrative, artifact paths,
finite census counts, alternative proof history, and repeated definitions
already present above Section 6A were removed from the packet body.

The 2026-08-05 tag pass added equation-level source labels to every reusable
displayed conclusion in Section 6A. Local notation and setup displays remain
untagged, matching the convention in the predecessor sections.

The first predecessor audit folded `SDN-R3a`--`SDN-R3c` and
`SDN-R7a`--`SDN-R7i` into Section 6.7 under its shared torsion-sheet context.
Section 6A.1 now contains only the coprime loss ladder.

Two earlier presentations were removed as superseded:

- `SDP-R8` is strictly implied by the row-uniform `SDN-R8` under the same
  imported positive-branch hypotheses; and
- the standalone `SDP-R14` finite panel is supporting computation absorbed
  by the complete `SDP-R15`--`SDP-R16` rank-three closure.

The closure-shaping bounds $u\le63$ and $n\le100$ remain as `SDP-R15.1`;
the panel census and intermediate determinant estimates are omitted.

## Orientation, Dictionary, And Closing Reduction

The orientation now separates the endpoint-zero ladder
$S_+(I_j)=G_0+jD$ from the lifted-charge ladder
$S_c(I_j)=G_e+jD$ and places OAC/GES/COI/UT in the common closure picture.

Section 2 now owns the shared definitions of $I(L)$, $M_{u,z}$,
$\operatorname{wt}_+$, $\kappa$, $S_+$, $S_c$, $b(I)$,
$\operatorname{NoWrap}$, $\operatorname{Exposed}$, the common-clock state,
and $G_e$. Their repeated setup blocks were removed from Sections 6A.1,
6A.3, and 6A.4. SDP-R18 retains the substantive identification
$I(L)=\mathbb Z_{\ge0}\setminus\Delta_L$.

Sections 7--10 were rebuilt around the integrated closure boundary:

- Section 7 states ER/MCC, exact-carry, envelope, sheet-path, cap-flux, and
  residual arithmetic debts;
- Section 8 records compact false/nonimplication boundaries, including the
  new OAC/GES/charged-sheet distinctions;
- Section 9 retains only NDC-R10c, CTF-E16, and SDN-E1; and
- Section 10 states the current interpretation boundary.

The older historical-result restatements and non-direction-shaping finite
panels were removed from the packet, not from their source results files.

## CTF Reduction

The CTF pass reduced Section 4 to the positive-cone statements still needed
by the integrated packet:

```math
\text{cap closure}
\longrightarrow
\text{first-return CRT}
\longrightarrow
\text{coarea/rank bounds}
\longrightarrow
\text{endpoint cap flux and CTF-CF41}.
```

Retained result groups are `CTF-R1`--`CTF-R1a`, `CTF-R2`--`CTF-R3b`,
`CTF-R15a`, `CTF-R16`, `CTF-R18`, `CTF-R18a`, `CTF-R18c`,
`CTF-R19b`--`CTF-R19c`, and `CTF-CF41`.

The following material is no longer restated in the packet:

- `CTF-R1b`--`CTF-R1d` and `CTF-R5`--`CTF-R7`: digit, half-class, and debt
  bookkeeping superseded here by the direct cap-response formulation
  `CTF-R19c`;
- `CTF-R9`, `CTF-R13`--`CTF-R14`: deletion/lattice structure now represented
  canonically by `SDP-R18`--`SDP-R18c`;
- `CTF-R3c`: a conditional five-arc corollary below the packet's current
  closure threshold;
- `CTF-R4`: the older cofactor-oscillation presentation, replaced in the
  state packet by the fuller SDN sheet spine;
- `CTF-R15b`, `CTF-R17`--`CTF-R17a`, and `CTF-R18b`: proof-supporting run,
  source-pin, and corridor machinery, referenced only where it proves a
  retained bound; and
- `CTF-R19`--`CTF-R19a`: the descent recurrence is canonical in SDP, its
  slack/rank estimate is not closure-shaping after CTF-R18c, and the positive
  rank-two branch is subsumed by the all-row `SDN-R8` floor.

`CTF-R19b` remains because it blocks improper promotion of projected
minimality into full-modulus rank control. No source results file was edited.

## Inclusion Rule

The candidate set is limited to promoted statements in standard results
files. Ordinary computations and work-ledger observations are excluded.
A computer-assisted component is included only when it completes a promoted
closure theorem. Promoted empirical panels are retained only when they state
a theory constraint not already absorbed by a promoted theorem.

No post-09 promoted theorem was removed as fully superseded in step one.
Later OAC and GES results explicitly retain the SDP/SDN results they import:
they synthesize or refine those source theorems rather than replace their
typed coprime, sheet, carry, or Green conclusions. Likewise, the later UT
results refine the charged first-crossing chain without replacing its
distinct loss, phase, ballot, seam, resultant, and carry statements.

The strengthened `CRF-R44`--`CRF-R45` status replaces only the former
verified-basin dependency, not the singleton exclusion itself; Packet 10
states the unconditional closure theorem and does not reproduce the older
alternative proof route.

## Promoted Sources Added

- [`constrained-rho-families-results.md`](../constrained-rho-families/constrained-rho-families-results.md) — unconditional
  `CRF-R44`--`CRF-R45` singleton closure;
- [`signed-descent-polygon-results.md`](../signed-descent-polygon/signed-descent-polygon-results.md) — `SDP-R18g`--`SDP-R18l`;
- [`signed-descent-noncoprime-results.md`](../signed-descent-noncoprime/signed-descent-noncoprime-results.md) — `SDN-R3a`--`SDN-R3c` and
  `SDN-R7a`--`SDN-R7i`;
- [`order-apery-carry-results.md`](../order-apery-carry/order-apery-carry-results.md) — `OAC-R1`--`OAC-R16`, including
  `OAC-R7a`--`OAC-R7b`;
- [`green-envelope-shadowing-results.md`](../green-envelope-shadowing/green-envelope-shadowing-results.md) — `GES-R1`--`GES-R6`;
- [`charged-order-ideal-results.md`](../../unbounded-trajectories/charged-order-ideal/charged-order-ideal-results.md) — `COI-R1`--`COI-R5`;
- [`unbounded-trajectories-results.md`](../../unbounded-trajectories/unbounded-trajectories-results.md) — `UT-R13`--`UT-R30`; and
- [`unbounded-trajectories-emp-results.md`](../../unbounded-trajectories/unbounded-trajectories-emp-results.md) — `UT-E1`--`UT-E2` considered during
  reduction but not retained in the theory packet.

## Computation Boundary

The included computer-assisted theorem components are:

- the exact finite front completing `CRF-R44`--`CRF-R45`;
- the exact three-cell front inside `SDP-R18i`; and
- the exact sparse charged certificate completing `UT-R23`, inherited by
  the all-row closure theorem `UT-R26`.

`UT-E1` is finite trajectory calibration rather than a row-exclusion
constraint. `UT-E2` supplies the finite certificate used by `UT-R23`, whose
uniform conclusion is already retained together with `UT-R26`. Neither panel
is repeated in the packet. No probe inventory, raw count, or reproduction
command is copied into the packet.

The compact finite-retention section additionally preserves CTF-E16 because
it falsifies proper-divisor cap descent, SDN-E1 because it exhibits the
reduced/full sheet separation, and NDC-R10c as the signed calibration
boundary. All domains remain explicit.

## Remaining Audit Boundary

The remaining item-by-item audit must compare other pre-6A statements against
the compressed spine and assign keep, remove, merge, or condense dispositions.
Distinct hypotheses, exact negative boundaries, and nonimplication results
remain protected unless a later result strictly subsumes them.
