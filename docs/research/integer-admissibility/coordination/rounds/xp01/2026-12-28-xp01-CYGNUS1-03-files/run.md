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

### Run 10 outcome

Ran 2026-12-28 (pushed before 22:27), 130 s. [run10.out](run10.out). $\mu_+$: 0 of 80 periodic; $\mu_-$: 28 of 80 periodic (all within 20 steps), 52 not. **The odd fraction of every non-periodic orbit at $10^5$ steps lies in $[0.494,0.503]$:** the branch law is uniform and the drift is zero. Yet $\log|z|$ at $10^5$ steps is 140 to 570 at **both** places. $\mathbb Z[\tau]$'s $T_+$ control: all 80 starts periodic. Entries $-\infty$ in the output are floating cancellation (the value at one place is below $2^{-60}$ of the coordinates), not zeros.

## Run 11 · a ring where a generator of a prime of norm 2 may exceed 1 at every place

- **Domain.** $K'=\mathbb Q(\sqrt2,\sqrt{-7})$, $O_{K'}=\mathbb Z[\sqrt2]\otimes\mathbb Z[\tau]$ (discriminants 8 and $-7$ coprime), basis $1,s,\tau,s\tau$, $s^2=2$. Every $\beta$ with coordinates in $[-4,4]$, norm $\pm2$, dividing $\tau$. For each: $|\beta|$ at the two complex places $A'$ ($s\mapsto\sqrt2$) and $B'$ ($s\mapsto-\sqrt2$), whether $|\beta|>1$ at both, and the checks for $\mu=\zeta\bar\beta^2$, $\zeta=\pm1$. No dynamics.
- **Command.** `python3 -I ok2.py > run11.out`
- **Outcome.** (appended after the run)

### Run 11 outcome (part a)

Ran 22:29, 0.7 s. [run11.out](run11.out). In $K'=\mathbb Q(\sqrt2,\sqrt{-7})$ there is **no element of norm $\pm2$** with coordinates in $[-12,12]$ (fast norm checked against the determinant on four elements). So the primes of norm 2 of $K'$ are, as far as this search shows, not principal, and $K'$ carries no system of this form.

## Run 11b · a scan of quartic fields $\mathbb Q(\sqrt D,\sqrt{-7})$ (recorded before it runs)

- **Domain.** $D\in\{-1,\pm2,3,\pm5,\pm6,\pm10,\pm11,\pm13,\pm15,\pm17,\pm19,\pm21\text{ excluded (}7\mid21),\pm22,\pm23\}$ with $D\equiv2,3\pmod4$ or $D=-1$ only (so $\mathbb Z[\sqrt D]\otimes\mathbb Z[\tau]$ is the maximal order; $7\nmid D$). Every element with coordinates in $[-6,6]$ of norm $\pm2$ dividing $\tau$. For each field: the number found, and the generator minimising $\lvert\log(|\beta|_A/|\beta|_B)\rvert$, with $|\beta|$ at both places and whether both exceed 1.
- **Command.** `python3 -I scan.py > run11b.out`
- **Outcome.** (appended after the run)

### Run 11b outcome

Ran 22:31, 0.4 s. [run11b.out](run11b.out). Of 27 fields, only $D=-1$ (16 generators) and $D=-2$ (4 generators) have an element of norm $\pm2$ dividing $\tau$ in range. In both the most balanced generator is opposed: $(2.376,0.595)$ and $(2.782,0.508)$. **No balanced generator in any biquadratic field of the scan.**

## Run 12 · the complex tower $\alpha^2=\tau$: a balanced critical system (prediction frozen in its own commit before this run)

- **System.** $R=\mathbb Z[\alpha]$, $\alpha^4=\alpha^2-2$ (so $\alpha^2=\tau$), basis $1,\alpha,\alpha^2,\alpha^3$. $R/\alpha R=\mathbb F_2$ ($z$ is even iff its constant coordinate is even). $T(z)=z/\alpha$ if even, $(\mu z+1)/\alpha$ if odd, with $\mu_\pm=\pm(1-\alpha^2)=\pm\bar\tau$, $\mu\equiv1\pmod\alpha$. Places: A ($\alpha\mapsto\sqrt\tau$) and B ($\alpha\mapsto-\sqrt\tau$); $|\alpha|=2^{1/4}$ and $|\mu|=\sqrt2$ at both. So under the uniform law the drift is 0 at both places and $|\beta|>1$ at both: CYG-4's first kind. Control in the same code: $\mu=\pm\bar\tau^{\,2}$... not used; the control is run 9's opposed system.
- **Starts.** Every nonzero $z$ with coordinates in $[-R,R]$, $R=1,2,3$ (shells as in run 9). At most $10^5$ steps; escape above $10^{60}$; else undecided. Record fates per shell, distinct cycles with lengths, odd counts and least norm, cycles reached by $R$, and the odd fraction of non-periodic orbits at the last step.
- **Stop rule.** 25 minutes; report what is done.
- **Command.** `python3 -I tower.py > run12.out`
- **Prediction (frozen before the run).** Q1: for each of $\mu_\pm$, at least 95% of the starts with $R\le2$ are periodic within $10^5$ steps. Q2: at least 3 distinct cycles are reached for each. Q3: every cycle of length more than 3 has exactly half of its steps odd. Q4: escapes, if any, have odd fraction within 0.02 of $\tfrac12$. A failure of Q1 refutes CYG-4's first half on this ring. Discard rule: none.
- **Outcome.** (appended after the run)

### Run 12 outcome

Ran 22:35, 4.4 s. [run12.out](run12.out). Self-checks passed. All 2400 starts with coordinates in $[-3,3]$ for each sign.

| $\mu$ | Periodic, $R\le2$ | Periodic, $R\le3$ | Cycles | Non-periodic: odd fraction |
|---|---|---|---|---|
| $+\bar\tau$ | 613 / 624 (98.2%) | 2356 / 2400 | **64** (51 of length 26; longest 10,198) | 0.502 to 0.757 (44 orbits; 1 undecided) |
| $-\bar\tau$ | 576 / 624 (92.3%) | 2212 / 2400 | **34** (longest 47,420) | 0.637 to 0.754 (188 orbits) |

**Frozen prediction:** Q1 holds for $\mu_+$ and **fails for $\mu_-$** (92.3% < 95%). Q2 holds for both. **Q3 fails:** unbalanced cycles of lengths 3, 4, 6, 22, 344 and 2664 ($\mu_+$) and 3, 4, 6, 155 and 47,420 ($\mu_-$); every other cycle is exactly balanced. **Q4 fails:** the non-periodic orbits are not zero-drift fluctuations; almost all hold an odd fraction between 0.64 and 0.76. Runs used this wave: 8 to 12 (five of twelve).

## Run 13 · the biased population of the tower

- **Domain.** Run 12's system, both signs, the starts with coordinates in $[-2,2]$ that are not periodic within $10^5$ steps. For each: the branch word of steps $10^5-2000$ to $10^5$; its least period if it is periodic on that stretch (period at most 200), and its odd fraction; group the orbits by that word up to rotation.
- **Command.** `python3 -I bias.py > run13.out`. Limits as in the header; expected under a minute.
- **Outcome.** (appended after the run)

### Run 13 outcome

Ran 22:34, 40 s (one restart: an import path error, fixed before any output). [run13.out](run13.out). Of the 11 ($\mu_+$) and 48 ($\mu_-$) non-periodic orbits from coordinates in $[-2,2]$, **none has a branch word that is periodic with period at most 200 over its last 2000 steps.** So the biased population is not a single divergent family of the simplest kind (a periodic word, as for the real towers' named orbits). Runs used this wave: six (8 to 13).
