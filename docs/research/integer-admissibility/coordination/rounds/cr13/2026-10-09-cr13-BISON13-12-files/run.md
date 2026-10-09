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

Outcome: completed as recorded below.


## Completed exact finite run — 2026-10-09

Executed \`python probe_guarded_seam.py\` from the byte-exact
published source [probe_guarded_seam.py](probe_guarded_seam.py).
Source Git blob SHA: \`607b3f6522f8695895767738ce8adf98c4c9988c\`.
The local executed copy has the **same** Git blob hash;
the 3,645-byte code was not changed after the prerecord.
Python 3 standard library, deterministic one-row panel, no
network, installation, paid service or long search.

The canonical maximum-centered-prefix rotation has cut 2,
$\{e_t\}_{t<13}$ in order \`1212212122122\`.
$D=2^{21}-3^{13}=502829>0$.

Block start, length, selected integer root and CRT modulus:

| Start | Vertices | Root $x_a$ | CRT period |
|---:|---:|---:|---:|
| 0 | 3 | 1000603 | 864 |
| 3 | 3 | 1000289 | 1728 |
| 6 | 3 | 1001081 | 1728 |
| 9 | 3 | 1001209 | 1728 |
| 12 | 1 | 1000129 | 216 |

Only **5** candidate block roots needed checking; every chosen
root realizes its declared forward valuations and three
genuine odd-integer backward predecessor steps, with
retained three-adic unit guards. All 13 globally indexed
selected states are positive, odd, prime to three and
pairwise distinct. The 8 internal edges are exact;
the 5 cyclic seam edges have nonzero residuals:

| Seam source $t$ | $e_t$ | $d_t$ | $2^{e_t+1}3^3$ | Divisible? |
|---:|---:|---:|---:|---|
| 2 | 1 | -1376460 | 108 | yes |
| 5 | 1 | 314172 | 108 | yes |
| 8 | 2 | 626184 | 216 | yes |
| 11 | 2 | 621432 | 216 | yes |
| 12 | 2 | 1002024 | 216 | yes |

The verifier separately checked the equal mod-$27$
backward-cylinder residue of each seam's prescribed
outgoing successor and next globally selected integer
state. No assertions failed. The residuals are
genuinely nonzero, and all cyclic seams were checked.

**Status / transfer:** This is an exact small-row
algebraic falsification control for the two-prime
divisibility and guard compatibility *alone*.
This legal toy exponent word is not the large-row
reviewed H2 word, and the code makes no claim
that the selected integers satisfy canonical
state caps, $2^{71}$ basin, all-R4 factor
diversity, absolute return or full endpoint.
It is not a sample of real cycles and says
nothing about generic zero-fiber emptiness.
The large-row asymptotic count/root-window
and KITE-K1 cap transfer remain *analytic*
and require independent semantic audit.
