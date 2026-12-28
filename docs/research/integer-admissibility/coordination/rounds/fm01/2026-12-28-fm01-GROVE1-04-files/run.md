# FM01 GROVE1/04 · Run record

28 December 2026 Pacific. [Work](../2026-12-28-fm01-GROVE1-04-work.md). Local Apple silicon, Darwin, CPython 3.12, standard library. Single process, integer arithmetic. Only state, counts and exact endpoint diagnostics retained. The launcher prints elapsed whole seconds and peak RSS for resource accounting.

## Run 1 · registered before execution

**Domain and discriminator.** Both towers of §1, nonnegative coefficient cone without zero, multiplier $1+p$. Pointwise minimum certificate in degree four. Enumerate candidates for real minimum at most $2^{20}$ from $|v|<8/5$, the strip and odd parity at a minimum. Take up to 4,096 unique strip inverse steps per candidate. Reject only by an exact smaller height, negative coordinate or violation of the necessary transverse bound. Record each surviving cap as unresolved. No upper limit on the maximum of a detected cycle. In degree two use all strip vertices of real height at most $2^{23}$ and retain only wholly contained cycles. Record exits separately. Also follow $(7,5)$ forward up to $2^{18}$ steps, stopping for a return. A censored walk gives only a period lower bound.

**Forecast.** I expect only the period 5 at the fourth-root cutoff, with no unresolved inverse tests. I expect periods 3, 8, 18 only at the square-root cutoff, and no return of the mark on the stated horizon. Any extra, missing or unresolved case in the respective test fails that clause. These are extrapolations from 01–02, with the enlarged bounds fixed here. No claim of prior blindness about small cases.

**Command.** In this folder run `/opt/homebrew/bin/gtimeout 600 USER_HOME/.local/bin/python3.12 -u towers.py > census.jsonl`. Time limit 600 s, RSS watchdog 2,000,000,000 bytes, no external data, no installation. Periodic checkpoints by first coordinate or second coordinate and at powers of two for the mark. Exact signs by nested integer squares. The program and output will be posted with the outcome.

**Outcome.** Exit 0. [Program](towers.py) and [output](census.jsonl) including exact hexadecimal coordinates. The separate advance record was `3e027fc7`. The fourth-root search took 3,229,203 inverse steps from 343,028 candidates. One cycle, 149,878 transverse failures, 193,148 smaller predecessors, one outside, zero unresolved. Maximum depth 159. The square-root graph has 5,062,971 vertices, three cycles, 1,048,575 exits. No return of the mark in 262,144 forward steps, 130,835 odd steps, both endpoint coefficients 35,295 bits. Both forecast clauses pass. Elapsed 17 whole seconds and peak RSS 25,935,872 bytes.

## Run 2 · registered before execution

**Finite integer segments only.** For the positive shortcut $x/2,(qx+1)/2$ at $q=3,5,7$, take the least positive point $z$ with an odd past of length $r$ and an even future of length $n$. This is the peak between the two runs. No closure test. Write $z=2^n t$ where $t$ is the least positive solution of $(q-2)2^n t+1\equiv0\bmod q^r$. The congruence selects the incoming history and the factor $2^n$ gives the outgoing one.

**Frozen test.** I predict $t(1+n+r)^3\ge q^r$ at all three multipliers. Test each independently on $1\le n,r\le1024$ without discards. A single failure refutes the corresponding prediction. Compare normalized heights $t/q^r$ and keep the minimizing row for the weighted ratio as well as the absolute ratio. Check the peak and its inverse endpoints at each row winner. This is motivated by the power-loss version of the two-place height estimate, not a consequence of it.

**Command and limits.** Same local environment as run 1. In this folder run `/opt/homebrew/bin/gtimeout 300 USER_HOME/.local/bin/python3.12 -u peaks.py > peaks.jsonl`. Single process, 300 s, 2,000,000,000 byte RSS watchdog, exact integer arithmetic. Checkpoint after each block of 256 past lengths. No external data. The program and output follow the run.

**Outcome.** Exit 0, [code](peaks.py), [data](peaks.jsonl), separate advance record `1ff89069`. All 1,048,576 cases per multiplier passed. The smallest weighted ratios in order of multiplier were $27/3$, $216/25$, $15000/2401$. The unweighted ratio at $q=3$ reached $55/14348907$ at $(r,n)=(15,423)$. This illustrates why the unweighted scale would be a poor pointwise lower bound. Row-winner inverse and forward endpoint checks passed. Elapsed 4 whole seconds, peak RSS 17,252,352 bytes.
