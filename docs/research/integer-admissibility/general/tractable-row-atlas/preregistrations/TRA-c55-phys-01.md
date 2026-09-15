# Carry-55 Physical Feasibility Panel

Date: 2026-09-09. Status: preregistered; user authorized phase 2 after the
canonical-ceiling audit. Governing branches: Work Entries 44–45,
PA-W/PA-E/PA-G/PA-U, with Entry 46's exact conditional ceiling gaps.

## Fixed Domain

For every integer $5\le n\le2048$, select the two largest eligible
weights $n/2<u<n$, $\gcd(n,u)=1$, $2^n-3^u>1$, or all if fewer exist.
Selection is deterministic and biased toward the determinant boundary;
it is not exhaustive over rows or a uniform sample. Persist the entire
row schedule before context evaluation.
For every selected row use $2\le k\le32$,
$m\in\{5,14,15,146,197\}$ and surplus $\operatorname{Surp}\in\{0,1\}$.

Write $W=H_k^-1^m0^\ell$, $U=2k+m+3$, $N_*=3k+7+m$,
$q=n-N_*-\ell$, $A=u-U-\operatorname{Surp}$, $D=2^n-3^u$,
$V=\lfloor2^{n-u}(3^u-2^u)/D\rfloor$ and
$L=n+u-\lfloor\log_2D\rfloor$.
Require $A\ge1$ and some $q_0\in\{L-A,L+1-A\}$ with
$q_0\ge A$, $q\ge q_0+\operatorname{Surp}$. If this fails even at the minimum allowed
slack, reject the entire base context before selecting individual slacks.

For the four successful tails let $\ell_0=8,12,12,80$ respectively,
and compute the exact phase-1 thresholds $\ell_W(n/u)$ and
$\ell_{\widetilde W}(n/u)$. The selected slacks are the distinct values

```math
\{\ell_0,\ell_W,\ell_{\widetilde W}-1,
\ell_{\widetilde W},\ell_{\widetilde W}+1\}.
```

For $m=197$, carry 55 is excluded at every slack by `TRA-S59`.
Compute the baseline threshold with minimum slack one and select distinct
$\{1,5,12,80,96,128,\ell_W,\ell_W+1,\ell_W+7\}$.
Each selected slack then receives the exact type-length gate above.
These are specified slack panels, not all-slack physical exclusions.

## Exact Integer And Physical Tests

Use all positive integers $b,j$ satisfying

```math
3^{2k+2}j-2^{m+5}b=1,\qquad
x_*=(3^{m+1}b-1)/2^\ell\in\mathbb Z_{>0},\qquad
6\cdot9^k j-10\le V,\qquad3^{m+1}b-1\le V.
```

Save the exact first $b$, step, upper bound and population for every typed
context, including empty ones. Independently sieve in $j$: with
$\operatorname{CorePow}=3^{2k+2}$, $\operatorname{OddPow}=2^{m+5}$ and
$b_{\max}=\lfloor(V+1)/3^{m+1}\rfloor$, use
$\lceil(\operatorname{OddPow}+1)/\operatorname{CorePow}\rceil\le j\le
\min(\lfloor(V+10)/(6\cdot9^k)\rfloor,
\lfloor(\operatorname{OddPow}b_{\max}+1)/\operatorname{CorePow}\rfloor)$ and
$\operatorname{CorePow}j\equiv1+\operatorname{OddPow}3^{-m-1}\pmod{2^{m+5+\ell}}$.
The two progressions must have identical populations and corresponding
first/last points. Preserve the largest ratio of first positive $b$ to
available bound inverted, namely $\max(0,b_{\max}^{\mathrm{joint}})/b_{\mathrm{first}}$,
among empty contexts for each suffix length as a descriptive closeness
statistic, not a probability or theorem threshold.

Replay every accepted hidden history and its forced length-$q$ component
from $x_*$. Record first failure by component weight, first-critical type,
component window and surplus entrance congruence. Assess full baseline
canonicality by the actual prefix condition
$n|w_{[0,t)}|_1-ut\ge0$ at every $t$.
For a component survivor with a known successful tail, reconstruct its
carry-55 bypass, replay from the baseline entrance minus 441, and test its
same terminal, all-state windows and canonicality. Separate baseline
canonical failures, admitted bypasses and canonical bypass failures.
For $m=197$, record the all-slack carry exclusion without a new tail search.
No proper-carrier or full retained-observation-prior certificate is inferred.
A closing equality is preserved and stops the run for independent audit.

## Branches And Controls

- **PH-E, expected empty-progression branch:** save complete typed-context
  progressions, row/type counts and closest cases. PA-U asks whether those
  exact critical/type and integer/peak inequalities admit a uniform exclusion
  beyond the declared finite panel. No component failure rate is estimated
  where there are no histories.
- **PH-R:** histories exist but fail a component condition or baseline
  canonicality. Preserve complete paths and first failed predicates; PA-W
  retains the precisely defined uniform physical-intersection question.
- **PH-B:** canonical component/window baseline survives and its carry-55
  bypass fails canonicality. Preserve both words, paths and the offending
  prefix for PA-E; this concerns the declared relaxed physical domain,
  not an uncertified proper carrier.
- **PH-A:** the bypass passes. Preserve both full histories and canonical
  tests; PA-G asks for uniform transfer, while exact target closure and
  complete observation-prior membership remain separate.
- **PH-F:** a canonical survivor occurs at $m=197$. Preserve its word,
  integer/critical/window data and the imported carry-failure certificate.
  PA-E retains new-carry or different-rejection questions; absence of every
  small escape is not asserted.
- **PH-U:** cap. Preserve next row/context/parameter and accepted records;
  PA-U receives only the exact unfinished domain. No untested integer is
  counted as rejected.
- **PH-I:** independent progression, parity or identity mismatch. Preserve
  the mismatch and stop downstream use until repaired.

Focused tests use a known nonempty old history and an independent direct
small-integer progression inventory, canonical prefix sign controls, and
slack-panel endpoints. Old small-slack controls are tests, not extra panel
rows. No full test suite.

## Execution And Outputs

Deterministic; no seed. Caps: 180 seconds, 128 MiB streamed output,
3 GiB RSS and 5000 accepted-history replays. Iterate rows by increasing
length, both weights descending, then rank, suffix length and surplus.
Heartbeat, checkpoint and file flush at most 1.5 seconds apart, with
progression metadata durable before its histories are replayed.
Tool: `tools/probe_tra_c55_phys.py`; wrapper:
`tools/run_tra_c55_phys.zsh`.
Launch: `screen -dmS tra-c55-phys-01 /bin/zsh tools/run_tra_c55_phys.zsh`.
Status: `tail -n 3 working_data/tractable-row-atlas/TRA-c55-phys-01.log`.
Exclusive prefix `working_data/tractable-row-atlas/TRA-c55-phys-01`:
`-schedule.csv`, `-rows.csv`, `-contexts.csv`, `-histories.jsonl`,
`-closest.jsonl`, `-events.jsonl`, `-checkpoint.json`, `.log`.
Record source hashes and commands in events, finalize the shared operational
manifest, append one factual work entry and one compact finite compute return.
No larger row/slack panel or further compute is automatically authorized.
