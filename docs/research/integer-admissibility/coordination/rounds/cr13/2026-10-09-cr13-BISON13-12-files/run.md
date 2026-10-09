# BISON13/12 — preregistered small-row algebraic seam falsification

Owner BISON13, date 2026-10-09 America/Los_Angeles. Status:
**preregistered before execution**. Mathematical source:
[BISON13/10 GS1](../2026-10-09-cr13-BISON13-10-work.md)
and [BISON13/12 GS2](../2026-10-09-cr13-BISON13-12-work.md).
User/maintainer authorized bounded, theory-facing checks.

**Question:** Independently falsify the novel two-prime
seam divisibility step in GS1/GS2, *not* enumerate
actual positive integer Collatz cycles. In a
fixed tiny legal positive row $(u,n,z)=(13,21,8)$
with $D>0$, take the exact-weight binary
word b=(1,1,0,1,0,1,1,0,1,0,1,1,0)
and rotate at a maximum of its centered prefix
walk; e=1+b. Partition one cyclic vector
into 3-vertex blocks, each block has
all outgoing valuations exact including its
seam, and r=2 backward actual odd
integer predecessors plus one extra guard
(r+1=3). Use the exact CRT residue
mod $2^{E_m+1}3^3$ for each block start.

For each block select the smallest candidate
in the fixed integer interval [10^6,10^7]
that avoids already used selected phase
states and incoming seam closure.
Check all forward valuations and internal
equalities, positive odd selected states,
all 3 predecessor steps, their 3-unit
guards at retained depths 0..2,
nonzero selected seam defects,
the novel divisibility
$2^{e_t+1}3^3\mid d_t$ at every seam,
and the separate 2/3 unique residue
argument on both sides.
Abort on a mismatch; preserve complete
failure and first compatible specimen.

Environment: stdlib Python 3, deterministic
fixed word/no randomness, exact arbitrary
precision integer modular arithmetic,
no network/installation/paid calls, one
row and five blocks, <1 second expected.
Command: \`python probe_guarded_seam.py\`.
This does **not** test the genuine
asymptotic height-two factor-rich
construction, root interval/caps, or
physical basin; the toy row is below
the large-basin threshold. It tests
only the new modular algebra and guards
and cannot independently review or prove
GS2's large-row root counting.

Outcome: pending before execution.
