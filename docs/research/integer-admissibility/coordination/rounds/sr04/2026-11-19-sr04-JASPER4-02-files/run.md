# JASPER4/02 — fixed correction and attachment discriminators

Date2026-11-19, America/Los_Angeles. OwnerJASPER4. Authorized wave2 resume;
claim token unchanged. One operational record for the matching successor.

## Preregistration A — analytical interfaces and saved recovery anchor

Status: not run at this addition. Purpose: verify the proposed native first-reset
correction floor and the exact arithmetic connecting the saved peak tail to its
remaining prefix inventory. This does not replay either finite recovery census.

Fixed inputs:

- Saved phase-B seed1988859 for83steps, expected peak/endF78457189112 and62odds;
  separately trim2237467 for80steps, same endpoint and60odds. Check the explicit
  first3steps, divisibility statuses, the actual tail minimum and correction.
- The prescribed family m=64t+27 for t in[0,1,2,10], sixsteps, word110111,
  fiveodds, endpoint243t+107. Check actualminimum, a2/b1, correction
  1+287/(243m), sharp first-reset floor, and one-unit gap above the integer
  ceiling of the formal all-odd-first endpoint243t+105+13/16.
  Also record the adverse comparison: rounding to the actual endpoint parity
  already reaches the actual endpoint. This uses the same four fixed paths.
- Named exact rational comparisons with theta=3**306/2**485, g=1−theta,
  M_A191069,M_B2256663,B78533882356,A_A=1+1/(3M_A),A_B=1+1/(3M_B):
  (3A_B)**75*B<2**138*M_A;3**153>2**241;
  kappa=theta/g*(C_tail*A_B**76*A_A**170−1)<1/3;
  kappa>1−1/(1024g), to retain a nonempty scalar permission interval.
  Preserve exact margins. No threshold scan or replacement threshold if failure.

Command from repository root:
`python -u docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-19-sr04-JASPER4-02-files/verify_interfaces.py`.
Python standard library; exact integers/Fractions;20seconds,10000transitions,
1MiB output. One process. Flush per-case records to interfaces.jsonl; write
interfaces-summary.json with hashes and counters. Preserve failures and stop;
correct only affected claims. Author validation is not independent review.
Use the connected platform's persistent process API, with unbuffered per-case
stdout and flushed JSONL evidence; the job is not extended beyond the declared
limit. Capture stdout/stderr in interfaces-console.log. Evidence files must not
already exist; an implementation guard refuses automatic reruns.

## Preregistration B — one fixed recovery anchor and incoming signature

Status: not run at this addition. Question: can a specific maximum-recovery tail
join an actual prefix that contributes meaningful root alignment? Fixed anchor
m2237467, required prefix405steps/246odds, supplied tail80steps/60odds to
F78457189112, entrance interval[F,B78533882356]. Finding a candidate would
establish one joined object; failure tests only this specified heuristic.

Domain and algorithm: inverse accelerated odd steps
v'=(2**e*v−1)/3 with e in the FIXED set{1,...,8}, at most246 odd levels and
total division budget405. Use a deterministic beam of width64 at each level.
Reject nonintegral/nonpositive/nonodd predecessors, insufficient remaining
time for remaining odd inputs, and nonterminal multiples of3. Preserve the
final multiple-of3 ancestor option and leading even padding.

Safe bounds: a path endingF>F_A cannot contain a state<M_A. For a partial
prefix obligation(a remaining shortcut steps,b remaining odds,v endpoint),
its original source lies in
[2**a*v/(3**b*A_A**b),2**a*v/3**b]. Reject only if this interval misses[F,B].
This uses the already published PhaseA certificate and one uniform prefix
floor. Do not use the unverified new chronological76 comparison as a search
prune. Remaining exponents outside1..8 and discarded beam states remain
explicitly unsearched.

Beam selection: order by the used extra-even budget sum(e)−depth ascending,
then distance of the projected entrance2**remaining_steps*v/3**remaining_odds
from the midpoint(F+B)/2 ascending, then predecessor value and exponent tuple.
Retain64 after exact duplicate-state/signature elimination. These are heuristic
preferences, not a mathematical ordering of all possible alignments.

Limits:150000 attempted edges,30seconds,depth246,1MiB retained outputs; stop
at the first fully replayed qualifying attachment, exhausted beam, or first
resource limit. No extension, second seed, alternate beam, or automatic rerun.
Report termination reason and deepest completed layer. A candidate must be
replayed from its displayed x for all485steps, with exact count, survival,
endpoint, affine numerator/root, correction, and alignment inequalities.
Independent verification is separate and required before an attainment claim.

Command:
`python -u docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-19-sr04-JASPER4-02-files/probe_anchor.py`.
Python standard library; one process, no installation/network/paid job. Emit
progress at each16completed levels and flush anchor-progress.jsonl; terminal
anchor-result.json preserves counters, parameters, final beam, hashes, and
an exact full witness if found. A timeout or edge cap preserves the partial
frontier. Research interpretation belongs in the matching work file.
Use the same platform process API, with flushed progress and preserved frontier;
capture stdout/stderr in anchor-console.log. Existing output evidence blocks an
automatic rerun. The final code and its static source review precede invocation.
