# TRA Budget 01 — Arithmetic And Disclosure

Date: 2026-09-10. Status: preregistered, user-authorized bounded continuation
of work 02 Entry 22. Local calibration only; no new strategy epoch.

## Question And Exact Model

Use all 70 G1-surviving answers of the complete row $(n,u)=(22,13)$
first query $(b,c)=(1,4)$: 71940 rooted members. There are 68 singleton
candidate lists and two lists of size two, not 70 unique pins. The original
604-answer partition is all-proper. Preserve each answer's entire physical
carrier, even after an arithmetic candidate is rejected.

For a positive candidate $x$, write $v_t=T^t(x)$, $a_t$ for its first $t$
odd steps, $L=22-t$, $U=13-a_t$. The scalar baseline checks every depth
$0\le t\le h$: $1\le v_t\le312$, $0\le U\le L$, no repeated state
before a primitive closure, and

```math
3^U-2^U\le 2^Lx-3^Uv_t
\le 2^{L-U}(3^U-2^U).
```

This is TRA-S14's numerator argument applied separately to each hypothetical
closing integer, not an assumption that a coarse physical answer decodes
its full prefix. For any remaining word $S$, closure forces
$\rho(S)=2^Lx-3^Uv_t$; its ordered one-positions give these extrema.
Coprimality of $(22,13)$ makes premature repetition a necessary failure.
At $t=22$ the envelope is exact closure; label that endpoint separately.

The original G1 has already generated each pin through the disclosed first
critical length $k$. Use $h=k,\ldots,22$; report scalar failures before $k$
but do not present those shorter horizons as a costed reconstruction of G1.
Let $\tau$ be the first depth at least $k$ by which every pin fails.
This counts maximum forward depth per pin, not total work, bit complexity,
or the cost of forming the initial observation.

Only if some pin survives at $h=k$, construct its complete physical carrier
from the original rooted inventory. At each $k\le h<\tau$, an extra query
may disclose only $w_j$, $0\le j<h$. It retains precisely those surviving
pins predicting that bit. Candidate predictions beyond $h$ are unavailable
to the policy. Every attained physical answer, including a rejecting one,
must retain at least two necklaces and two canonical phases. No filtering
of physical membership by hypothetical candidate evolution is permitted.

The exact game state is the accumulated physical membership and candidate
subset. Empty candidate subsets are terminal wins. An allowed informative
query has cost $1+\max$ of its attained child costs; minimize over positions.
A branch identical in both membership and candidates is a no-op. A physical
member matching a candidate's entire available prefix certifies failure of
this alphabet. Otherwise preserve the decision DAG, including all blocked
queries, for any loss. The two-pin cases require both live answers; do not
reuse the one-live-branch recursion without this generalization.

## Branches, Payloads And Successors

- **B0, immediate absorption:** all 70 answers lose every pin by $k$.
  Preserve each earliest failed inequality, states and initial candidate
  lists. Do not generate a new physical census or run policies. Terminal:
  the earlier finite observation experiment is absorbed at its existing
  forward budget by this stronger declared baseline.
- **B1, strict advantage:** a proper policy wins at some $h<\tau$.
  Preserve the first winning horizon, minimum depth at each tested horizon,
  full physical branches and independent replay. Export the exact scalar
  survivor inequalities and distinguishing positions as the finite input
  to a uniform budgeted-certificate question. No unbounded advantage follows.
- **B2, no strict advantage:** scalar survivors exist but no policy wins
  before $\tau$. Preserve matching-prefix witnesses or complete losing
  decision DAGs at every tested horizon. Terminal: no advantage for this
  alphabet, baseline and finite panel; other predicates and alphabets are
  not ruled out. Do not enlarge row size merely to seek survivors.
- **B3, mixed:** classify each answer by B0/B1/B2; preserve the full table.
  The same scoped certificate or obstruction interfaces apply casewise.
- **B4, full-lap survivor:** preserve its complete trajectory, candidate and
  physical membership and stop for independent arithmetic/closure audit.
- **B5, cap or mismatch:** retain source cursor, accepted rows, discovered
  states and all finished decisions. A cap leaves an explicit unfinished
  finite domain; a mismatch stops for repair. Neither certifies a loss.

Forecast: substantial immediate scalar absorption; no claim in advance that
any strict observation advantage remains. The discriminators are the number
of answers alive at $k$ and the number admitting a policy before $\tau$.
Both complete absorption and persistent scalar/policy survivors are covered.
The prior larger-row horizon pilot is not repeated; no renewal/segment
connector, physical zero population, or asymptotic scaling is inferred.

## Operations And Controls

Tool `tools/probe_tra_budget.py`; runner `tools/run_tra_budget.zsh`.
Launch `screen -dmS tra-budget-01 /bin/zsh tools/run_tra_budget.zsh`.
Prefix `working_data/tractable-row-atlas/TRA-budget-01`: candidate/depth
JSONL, answer CSV, conditional carriers JSONL, horizon CSV, events/decision
JSONL, checkpoint JSON, log. Shared manifest `TRA-c01-01-summary.md`.
Check `tail -n 2 working_data/tractable-row-atlas/TRA-budget-01.log`.

Deterministic, no seed. Caps: 180 seconds, one million game states, 256 MiB
streamed output, 3 GiB RSS. Flush/fsync/checkpoint/heartbeat at most every
1.5 seconds. Hash all inputs; replay G1 lists, the complete answer counts,
and conditional physical keys and counts. Compare the scalar failures
with the existing independent horizon scanner. Focused tests cover the
numerator extrema, positive-cycle control, premature repetition, horizon
restriction, two live candidate branches, rejecting-answer properness and
independent member-list policy replay. No full test suite.
