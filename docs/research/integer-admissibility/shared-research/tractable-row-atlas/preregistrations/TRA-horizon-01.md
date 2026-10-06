# TRA Horizon 01 — Conditioned Envelope And Availability

Date: 2026-09-07

Status: preregistered before new evaluation. User-authorized continuation of
local TRA-04 T1/S2; no confirmatory scaling fit or new full-row census.

## Known Inputs And Fixed Questions

TRA-hidden-01 has completed: only the proper $x_*=47$ case remains inside
the original formula envelope; TRA-S14 symbolically rejects it after two
forward bits. Those facts are replay controls, not predictions. Replay all
42 original retained carriers and record first conditioned-envelope failure,
window/weight/repeat failures separately. No claim about proper physical
refinement is made.

The new phase is a cost/availability preflight. For each integer $n$ in
$[29,50],[51,100],[101,200],[201,500],[501,1000]$, retain the largest $u$
with $0<n-u<u$, $\gcd(n,u)=1$ and $2^n-3^u>1$. In each band select the three
rows with smallest exact $D/2^n$ (ties by $n$). Selection uses arithmetic only.
No primality-dependent selection: determinant type is recorded as unknown.
Root-hull candidate bounds are exact; actual-cycle-window membership is
unassessed, not assumed. These remain discovery rows, not a cycle verification.

At each of the 15 rows form the exact canonical candidate ceiling
$\lfloor\rho_{\mathrm{mech}}/D\rfloor$. Exhaust integers from 1 through
the smaller of that ceiling and 2500; label truncated pools explicitly.
Stop each trajectory at the first necessary window, row-count, repeated-state
or conditioned-numerator failure, or upon reaching its first-critical prefix.
Check all failure predicates at that prefix before crediting survival. At
length zero and subsequently use the same fixed-weight residual bound with
the original initial integer as the target terminal.

Output first-critical survivors as putative observations, with full trajectory,
prefix, counts and unsearched inverse depth/weight. They are not physical
carrier certificates. Do not run an exponential inverse search in this phase.
No survivor on an exhausted canonical pool supplies only the stated finite
necessary-condition rejection; sampled absence supplies no such conclusion.

## Limits, Controls And Dispositions

Independent tests compare the bound against actual fixed-length returning
trajectories on a small domain; a trivial cycle is outside the primary
coprime positive-row domain. Invalid remaining weights reject separately.
Verify exact integer critical thresholds without floating logarithms.

Maximum 120 seconds, 64 MiB streamed output, 3 GiB RSS; at most 37,500
canonical candidates. No randomness. Flush at least every 1.5 seconds and
after each row; accepted/hard candidates, progress and unfinished candidate
index stream during execution.

Tool `tools/probe_tra_horizon.py`; wrapper `tools/run_tra_horizon.zsh`;
session `tra-horizon-01`; launch `screen -dmS tra-horizon-01 /bin/zsh
tools/run_tra_horizon.zsh`. Output prefix
`working_data/tractable-row-atlas/TRA-horizon-01`: `-controls.csv`,
`-candidates.jsonl`, `-rows.csv`, `-events.jsonl`, `-checkpoint.json`, `.log`.
Pin the tool, preregistration and original source SHA-256 values at launch;
reuse the source pins of TRA-hidden-01. Shared manifest: TRA-c01-01-summary.md.

- Replay discrepancy: preserve first witness; S0 repair before scale inference.
- Short complete-panel rejection: preserve exact pool, bounds and first-failure
  taxonomy; T1 asks for a uniform horizon/coverage law, finite scope only.
- First-critical survivors: preserve trajectories and exact inverse tasks;
  S2 physical-realization/pinning gate under a new preregistration.
- No properness certification: explicitly unknown, never a reconstruction or
  empty-physical-carrier claim.
- Truncated pools/caps: lower-bound maxima and exact missing domain; T1 cost
  or availability debt. No fitted rate from this preflight.

No new numerical scaling forecast is scored: this phase constructs the
feasible frame. Forecast 01 remains unchanged and already assessed.
