# Finite recovery envelope on 485/306

2026-11-15. Maintainer explicitly authorized local careful probing of the
compulsory low-state recovery question after the full-row return experiment.
Question: can any forced small odd visit recover enough to support a precise
large entrance? This is not another word search or cycle-minimum exclusion.

## Exact analytic interface

The target is a native shortcut path with n=485,u=306, all486states>2. With
lambda=3^306/2^485 and odd source states x_i,
y/x=lambda*product(1+1/(3*x_i)). For relative miss<=1/d, every such path must
visit an odd state<M whenever the following strict integer inequality holds:

3^306*(3*M+1)^306*d < 2^485*(3*M)^306*(d-1).

Phase A: d=2048,M=191069. In particular Q_end>=1/10 and x>=2^110 imply this
relative gate. No distinctness, minimum locking, imported basin or exact
closure is assumed. Replay every odd a with3<=a<M for at most485steps, stopping
at first1or2: a target required to stay>2 cannot use a continuation after that
point. Include the initial state and all preceding nontrivial states in the
recovery envelope. Exact counts/timing of each recovery are recorded but not
required for the envelope upper bound, so it is conservative.

If the complete maximum is F, every target satisfying the relative gate obeys
x<=floor(d*F/(d-1)). If that is<2^110, the entire large-entrance Q>=0.1 branch
is discharged. This is a finite forward-trajectory certificate, not a generic
scale theorem. Actual cyclic candidates are already excluded independently.

## Conditional extension and bounds

If A completes within30seconds and its bound is<2^110, extend the same scan to
M=2256663 with d=1024. This gives the analogous test of Q>=0.1 at x>=2^100,
using the same exact inequality. Preserve A's complete prefix certificate and
envelope before extending. This extension changes only the threshold of the
same question and is capped in advance; it is not open-ended basin expansion.

Deterministic exhaustive odd seeds; no random seed. Max485steps per seed,
250million transitions,180seconds,512MiB RSS. Detached screen from launch.
Stream one summary record per seed (seed, terminal horizon/state, peak and its
first time, parity-count at peak), flushing every256seeds or2seconds. Preserve
envelope F(t,s) and F(t), record-breaking recoveries and terminal counters at
each phase boundary. Persist status and partial data on interruption. A single
implementation repair/restart is allowed without changing scope; retain failed
artifacts. One manifest under working_data/sr-recovery-envelope/ owns provenance.

Independent checker replays all saved seeds without importing the producer,
checks complete coverage, maxima and stopping convention, then evaluates the
analytic inequalities and final endpoint/start bounds exactly. Selected actual
record-recovery paths are illustrated in the existing notebook alongside the
required large endpoint scale. Their labels are small-state recovery segments,
not485/306near-returns. Record the full path to its observed stop and mark the
peak; never present an endpoint envelope as an attained full-row attachment.

## Outcomes

- Small complete envelope: preserve certificate/checker and exact restricted
  precision bound; export the remaining small-entrance search region and the
  difference between absolute endpoint precision and normalized Q.
- Sufficiently large recovery: preserve actual seed, step/odd count, path and
  endpoint. Next question is same-object predecessor attachment with remaining
  counts and a close entrance; no automatic inverse search is authorized here.
- Unfinished seed population or time cap: preserve partial maxima and coverage;
  do not claim a global envelope or a discharged target class.
- A fails its analytic gate or timing/scope assumptions: stop before B, preserve
  the failing exact check and correct the target formulation before new work.

No1539-row expansion, canonical theorem promotion or research round launch is
implied. A finite precision-class certificate, if obtained, remains a locally
verified compute finding until independently semantically reviewed for reuse.
