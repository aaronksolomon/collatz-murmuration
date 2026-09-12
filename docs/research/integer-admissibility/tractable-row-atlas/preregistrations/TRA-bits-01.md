# Proper Bit Policies 01

Date: 2026-09-10. Preregistered; authorized by the user's request for the
remaining useful local computes. Activates work 02 Entry 16's sidetrack
on a declared physical-bit alphabet.

## Exact Model And Reduction

Start from all 40 surviving children of admissible parents in the row-22
connected-query audit. Retain every physical rooted member, its necklace
and canonical phase, and its unique hypothetical integer candidate $x$.
Recompute original physical observations and the two G1 candidate gates;
do not use descendants of the inadmissible parent.

An extra query discloses $w_j$ for a chosen position $0\le j<22$.
It rejects the pinned candidate exactly when $w_j\ne[T^j(x)]_2$.
No additional state-window, composition-of-candidate, cycle-basin or
closing-equality rejection is used. The candidate trajectory is arithmetic
evaluation of the disclosed pin; it supplies no physical observation.
This primitive is a scalar parity test, with no claim of new root transport.
All physical answers remain in the prior until the query supplies them.

For current physical carrier $F$, define the matching/rejecting subsets
$F_j^+,F_j^-$ by that candidate bit. An allowed query requires each
nonempty subset to contain at least two necklaces and two canonical phases,
including the rejecting subset. A winning policy rejects every attainable
answer while maintaining this transcript-level properness.

Since the pin is unique, only $F_j^+$ continues. Thus the exact Bellman
recursion has one live branch: depth one if some allowed query has
$F_j^+=\varnothing$; otherwise minimum of $1+d(F_j^+)$ over allowed
strict refinements, or infinity when none wins. The physical carrier
plus the unchanged pin suffices to merge states for this alphabet; no
query-history cost or permission condition is dropped. No-op queries
cannot improve a policy. A word exactly matching all 22 candidate bits
is an immediate adversarial witness. The finite search covers arbitrary
query order, to at most 22 distinct positions; it is not the full coarse
root/factor game.

Separately measure the union of proper single-answer rejecting sets from
the original carrier. This is existential certificate coverage and may
use a query with a nonproper complementary answer. Do not treat it as an
executable policy. Baseline controls include constant bits and all
one-query rejections; policy depth measures only added bit disclosures.

## Branches And Forecast

- All carriers close: preserve minimum depths, every rejected physical
  branch and independent policy replay. This closes the declared finite
  survivor family; export exact distinguishing bits and scalar predicate
  for a uniform coverage theorem or broader carrier test.
- Some lose despite existential coverage: preserve all reachable carrier
  decisions, nonproper answer witnesses and exact covers. This is a
  certificate/policy separation for this alphabet, followed by the precise
  coarsening or independent-predicate debt.
- A matching physical word survives: preserve it, its pin and complete
  original transcript. Extra bits cannot decide it; any next rejection
  must use an explicitly stronger arithmetic predicate.
- Useful rejection but no proper closure: retain optimal finite outcomes
  and all unsuccessful query decisions. A larger alphabet requires a
  separately specified physical observation and sound candidate update.
- Resource cap: streamed carriers/states/decisions and incomplete frontier;
  no loss claim for unfinished carriers. A second run is justified only
  for the preserved finite remainder.
- Join, properness, pin or independent policy replay discrepancy: preserve
  the first failed equality and stop for repair.

Forecast: extra proper rejection, with at least one persistent or
disclosure-blocked carrier. Complete closure falsifies that expectation.
No zero-selectivity or universal intractability claim follows either way.

## Controls And Operations

Focused tests include an independent set-based replay, a two-query win,
a rejected singleton that invalidates its query, distinct necklace/phase
properness, a matching-word adversary and positive shortcut parity.
Input records are pinned before evaluation; original G1 and physical keys
are rechecked. Stream full initial carriers, each discovered carrier mask,
all evaluated decisions and every winning policy certificate.

Tool `tools/probe_tra_bits.py`; runner `tools/run_tra_bits.zsh`.
Launch `screen -dmS tra-bits-01 /bin/zsh tools/run_tra_bits.zsh`.
Output prefix `working_data/tractable-row-atlas/TRA-bits-01`:
cases CSV, carriers JSONL, events JSONL, checkpoint JSON, log.
Caps: 180 seconds, 1000000 discovered states, 256 MiB, 3 GiB RSS.
Deterministic, no seed. Checkpoint/fsync/log at most every 1.5 seconds,
checked at each state/decision and initial carrier. Failed/interrupted
searches retain discovered masks and completed decisions.
Check `tail -n 2 working_data/tractable-row-atlas/TRA-bits-01.log`.
Use the shared `TRA-c01-01-summary.md` operational manifest.
