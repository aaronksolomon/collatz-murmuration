# GC adjacent-legality audit 03

Date: 2026-09-14. Preregistered; user authorized testing whether legality
inequalities close the preserved support gaps.
Governing question: [work Entry 6](../work/GC-work-01.md), local G1.

## Model and exact comparison

Use all 2022 histogram/prefix classes from the previous calibration:
99 legal bridges on $(13,8)$ and 1768 on $(18,11)$, prefix lengths
$2,4,6,8$. No larger-row claims. Begin with the preserved
$(18,11)$, histogram $(4,4,3)$, prefix $11111000$ countercandidate;
then census the full declared class panel.

Write the scaled temporal dyadic value as $2^{H-L_t}$, $H=\max L$.
Fixed prefix odd positions give exact height anchors. On unanchored positions
use nonnegative assignment variables $p_{t,h}$ with row sums 1 and column
sums equal to the residual height multiplicities. Their expected dyadic
values are $\sum_h2^{H-h}p_{t,h}$.

Impose all cyclic adjacent inequalities
$2^{a_t}2^{H-L_{t+1}}\ge2^{H-L_t}$ on these expected values.
If the prefix contains $q<u$ odd starts, also enforce that the next odd
position lies at or beyond the prefix length: $L_q\le m_q-\ell$.
The fixed earlier starts plus this condition and legality recover the
declared prefix on a discrete assignment.

Two models: unrestricted residual assignment; and assignment restricted by
GC-R5's anchor-induced height caps. The second contains every legal
completion and lies inside the previous capped relaxation. Maximize the
root Green response. Record the exact legal maximum from the census,
the earlier capped maximum, the proposed LP optimum, rational assignment
and projected profile, primal/dual verification status and exact gap.

The assignment model without adjacency is the convex hull of allowed
discrete assignments: a fractional support cycle admits a two-sided
perturbation; at a support forest, integral row/column sums force integer
entries by leaf elimination. Adding adjacent inequalities may create new
fractional vertices. This is the question tested, not an integrality premise.

## Branches and verification

Expected adverse branch: a certified fractional response exceeds the exact
legal maximum even with all adjacent inequalities.

| Discriminator | Preserved payload | Successor / conclusion |
|---|---|---|
| Exact fractional gap | Rational primal witness, dual optimum if certified, exact legal maximizer and carrier | Finish panel to measure scope; export discrete-placement inequality violated by the witness, not another scalar ceiling. |
| Root maximum exact on all classes | Exact primal/dual certificates; singleton flags | Equality only for this objective/panel; next question is signed support separation of the legal hull. |
| Caps close some but not all gaps | Paired rational certificates | Distinguish missing support restrictions from residual fractional mixing. |
| Singleton carrier still has a gap | Unique legal bridge and fractional witness | Reconstruction of this carrier does not make this relaxation exact. No universal reconstruction theorem. |
| Numerical optimum cannot be certified | Numerical proposal, exact residual diagnostics | Mark uncertified, retain valid exact lower/upper certificates separately; exclude it from exact optimum counts. |
| Infeasibility, reversed exact bounds or discrete assignment beating census | Input/model/certificate | Model audit; stop dependent claims. |
| Time ceiling | Flushed records and counters | Partial finite panel only; exact completed witnesses remain valid. |

Floating-point optimization proposes solutions only. Rational reconstruction
must pass exact primal feasibility and dual feasibility; equality of exact
objectives certifies optimality. A feasible rational point above the legal
maximum already certifies a gap even without an optimality certificate.
No inference from a numerical tolerance alone.

## Execution

Input: `working_data/geometric_complexity/GC-envelope-02/carriers.csv`.
Outputs: `working_data/geometric_complexity/GC-legality-03/rows.csv` and
`events.jsonl`; each accepted class/mode and certificate flushed.
Three-second stdout/disk heartbeat, 600-second ceiling, no random sampling.
Session `gc-legality-03` via `tools/run_gc_legality.zsh`.
Command: `.venv/bin/python -m tools.probe_gc_legality --input working_data/geometric_complexity/GC-envelope-02/carriers.csv --output working_data/geometric_complexity/GC-legality-03 --seconds 600`.
Record terminal status in the existing `working_data/geometric_complexity/notes/GC-summary.md`.
