# CYGNUS1/03 · run record (XP01 wave 3)

Seat CYGNUS1, Claude, session reports Opus 5.5. Limits per run: 30 min wall time, 8 GB, this sandbox; exact integer arithmetic unless marked (embeddings in floating point only for reporting sizes and drifts). Wave 3 allowance: twelve runs; numbering continues the seat's (wave 1: 1–6, wave 2: 7). Each entry is written before its run; predictions go in a commit of their own before the run they concern (freeze rule).

## Run 8 · the ring $O_K=\mathbb Z[i]\otimes\mathbb Z[\tau]$, a generator $\beta$ of $P_1$, and the critical multipliers

- **Domain.** $K=\mathbb Q(i,\sqrt{-7})$, basis $1,i,\tau,i\tau$, $\tau^2=\tau-2$. Every $\beta$ with coordinates in $[-3,3]$ and norm $\pm2$ (the determinant of multiplication by $\beta$); keep those dividing $\tau$ (so $\beta O_K=P_1$). For each: $\beta^2/\tau$ (a unit), whether it is torsion, $|\beta|$ at the two complex places, and $\mu=\zeta\,\iota(\beta)^2$ for $\zeta\in\{1,-1,i,-i\}$ with the checks $\mu\equiv1\pmod\beta$ and $|\mu|_\sigma=|\beta|_\sigma^2$ at both places. No dynamics.
- **Command.** `python3 -I ok.py > run8.out` (`ok.py` is the arithmetic module; run as a script it performs this search).
- **Outcome.** (appended after the run)

### Run 8 outcome

Ran 2026-12-28 22:52, 0.1 s. [run8.out](run8.out). Eight generators of $P_1$ with coordinates in $[-3,3]$, all associates. **None has $\beta^2/\tau$ torsion:** for $\beta=-1-i+i\tau$, $\beta^2=\tau u$ with $u=2-i-\tau-i\tau$, $|u|=3.9921$ at place A and $0.2505$ at place B (so $u^2$ is, up to sign, the fundamental unit $8+3\sqrt7$, from the sizes; not checked exactly). Hence $|\beta|_A=2.3761$, $|\beta|_B=0.5952$. For every $\zeta\in\{\pm1,\pm i\}$, $\mu=\zeta\bar\beta^2$ has norm 4, $\mu\equiv1\pmod\beta$, and $|\mu|_\sigma=|\beta|_\sigma^2$ at both places (to $10^{-9}$). **So Proposition R(3)'s systems exist on this ring, four of them for this $\beta$.**

## Run 9 · census of three systems on $O_K$ (prediction frozen in its own commit before this run)

- **Systems.** $\beta=-1-i+i\tau$; $T(z)=z/\beta$ if $z\equiv0$, $(\mu z+1)/\beta$ if $z\equiv1\pmod\beta$. Critical: $\mu_+=\bar\beta^2=3-\tau-2i\tau$ and $\mu_-=-\bar\beta^2$. Subcritical control: $\mu=u$ (norm 1; drift $-0.173$ at both places under the uniform law). Supercritical control: $\mu=3u$ (norm 9; drift $+0.376$ at both).
- **Starts.** Every nonzero $z$ with all four coordinates in $[-R,R]$, for $R=1,2,3$ (80, 624, 2400 starts), in that order.
- **Per start.** At most $10^5$ steps; *escape* when a coordinate exceeds $10^{40}$; else *undecided*. Record: fates; distinct cycles (canonical point: least norm, then least coordinates); their lengths and numbers of odd steps; the number of distinct cycles reached for each $R$; for the critical maps, the largest norm on each cycle.
- **Stop rule.** If the critical census at $R=3$ would exceed 25 minutes, report $R\le2$ and the part of $R=3$ done.
- **Command.** `python3 -I census.py > run9.out`
- **Prediction (frozen before the run).** P1: for $\mu_\pm$, at least 95% of starts with $R\le2$ are periodic within $10^5$ steps; at least 3 distinct cycles are reached; every cycle of length more than 3 has exactly half of its steps odd. P2: for $\mu=u$ every start is periodic and at most 5 distinct cycles are reached. P3: for $\mu=3u$ at least 90% of starts escape. Discard rule: none.
- **Outcome.** (appended after the run)

### Run 9 outcome

Ran 2026-12-28 23:00, 100 s. [run9.out](run9.out). Fates are printed per shell ($\max|\text{coord}|=R$): 80, 544 and 1776 starts. Critical $\mu_+$: **every start escapes** (2400 of 2400), no cycle. Critical $\mu_-$: 210 of 2400 periodic, 2190 escape, **two cycles**: a fixed point $2+i-\tau+i\tau$ (a unit) and a cycle of length 148 with 74 odd steps, least norm 3329, largest norm on it about $1.4\cdot10^7$. Subcritical $\mu=u$: all periodic, 7 cycles including $\{0\}$ (lengths 1, 3, 9, 10, 10, 13, 26). Supercritical $\mu=3u$: all escape. **Frozen prediction: P1 fails** (not 95% periodic; $\mu_+$ has no cycle at all); P2 fails (6 nonzero cycles, not at most 5); P3 holds. The cap $10^{40}$ is reached in fewer than $10^5$ steps by a zero-drift walk of step 0.865, so "escape" here does not yet separate drift from fluctuation. Run 10 asks which.

## Run 10 · why the critical systems escape

- **Domain.** $\mu_\pm$ of run 9, every start with coordinates in $[-1,1]$ (80). Per start, up to $10^6$ steps with no size cap. Record at each of the steps $10^3,10^4,10^5,10^6$: $\log|z|_A$, $\log|z|_B$, the fraction of odd steps so far, and whether the orbit has become periodic. Then the same for $\mathbb Z[\tau]$'s $T_+$ ($\mu=\bar\tau^2$, starts $a+b\tau$ with $|a|,|b|\le4$) as a control, in the same code. Stop rule: 25 minutes; report what is done.
- **Question, not a frozen prediction.** Is the odd fraction of escaping orbits near $\tfrac12$ (a fluctuation of a zero-drift walk) or bounded away from it (a branch law that is not uniform)?
- **Command.** `python3 -I diag.py > run10.out`
- **Outcome.** (appended after the run)
