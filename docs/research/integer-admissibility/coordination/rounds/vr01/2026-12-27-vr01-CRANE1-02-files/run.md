# VR01 · CRANE1/02 · Run record (wave 2)

Seat CRANE1, generation 1, resumed 2026-12-27; Claude Opus 5.5 (the flow named Opus 5.6). Sandbox as in wave 1. Limits per the [local contract](../AGENTS.md#resources): one run at most 30 minutes and 8 GB, exact arithmetic, at most twelve runs this wave. Each entry is written **before** its run; the outcome is appended after it. No author's program has been opened.

## Item 15 · GORGE1/01 §§6.2–6.3 (paired passes)

Definitions used: $R_{q,s}(n)=(qn+s(n\bmod2))/2$; a start $2k$ passes a pair when the state two steps later is even; $Q=q^2$, $h=v_2(Q-1)$. $J_q(d)$: from $S_0=Q^d$, while $S\not\equiv2\pmod4$, $S\leftarrow(QS+c)/4$ with $c=0,-1,+1$ on $S\equiv0,1,3$; $J$ counts these steps. Density law: the share of $d$ in a full period $2^{\max(0,2L-h)}$ with $J_q(d)\ge L$. Program [`pairs.py`](pairs.py).

### Run 1 · the sum, $1\le d\le65536$ (prerecorded)

- Command: `python3 -I pairs.py sum 65536`.
- Checks against GORGE1/01: largest $J$ and first $d$ (36 at 11585; 45 at 10591; 37 at 11642; 42 at 62734); $J_q(16)=1,1,5,6$; the frozen bound $J\le4\lceil\log_2(d+1)\rceil+6$ fails only at $(7,3)$, residues `1003311101000112`, $J=15$; $J=1$ for every even $d$ at $q=3,5$; all 38 full-period density checks agree.
- Limits: 30 minutes, under 1 GB. Exact modulo $2^{256}$ (a cap of 120 steps aborts).

### Run 2 · the physical starts, $d\le16$ (prerecorded)

- Command: `python3 -I pairs.py phys 16`.
- Checks: 65535 positive prefixes per sign at $d=16$; the table's "plus, minus, both passing one more" (32738, 32768, 16376; 32870, 32707, 16407; 32743, 32768, 16372; 32879, 32680, 16387) and "maximum extra passes plus, minus, joint" (17, 14, 1; 19, 17, 1; 15, 16, 5; 18, 19, 6); the integer conjecture (at most $3d+6$ pairs from $1\le k<4^d$) for every $d\le16$, both signs, the four multipliers.
- Limits: 30 minutes, under 2 GB.

## Outcomes

### Run 1 · outcome (2026-12-27)

Completed; wall 2 s. Every check agrees: largest $J$ 36 at 11585, 45 at 10591, 37 at 11642, 42 at 62734; $J_q(16)=1,1,5,6$; the frozen bound fails only at $(7,3)$, $J=15$, residues `1003311101000112`; $J=1$ at every even $d$ for $q=3,5$; full-period density checks 9, 9, 10, 10 — all 38 agree.

### Run 2 · outcome (2026-12-27): **invalid, my error**

Completed in 20 s, but `passes` counted a pair before testing the parity of its end state, so every count is wrong (level sizes $2^{i+1}$ instead of $2^i$; e.g. $k\equiv1\pmod4$ at $q=7$, $s=+1$ was counted as passing, though $(49+1)/2=25$ is odd). Found because the prefix count came out 131071, not 65535. The defect is in my program, not in the source; the outputs are discarded and not used. The fix tests the end state before counting; nothing else changed.

### Run 3 · run 2 repeated with the corrected `passes` (prerecorded)

- Command, checks and limits as run 2. Before the run, a direct check that the level sizes are $1,2,4,\dots$ is part of the output (prefix counts).

### Run 3 · outcome (2026-12-27)

Completed; wall 9 s. Level sizes correct (65535 positive prefixes per sign at $d=16$). Every checked figure agrees: one more pass — 32738, 32768, 16376; 32870, 32707, 16407; 32743, 32768, 16372; 32879, 32680, 16387; maximum extra — 17, 14, 1; 19, 17, 1; 15, 16, 5; 18, 19, 6. **The $3d+6$ conjecture holds for every $d\le16$**, the four multipliers, both signs; the largest totals at $d=16$ are 33, 35, 32, 35 against 54. Inline check after the run (no further program): at $(7,3)$ the best physical pair is $k=31$ with complement 33, 10 passes in all, i.e. 7 beyond the boundary, as §6.2 says.

## Item 19 · GCR2/01 §2, the doubled-row identity

Definitions used: a half-word of length $m$ and weight $v$ under $z\mapsto z/B$ or $(Mz+1)/B$ composes to $(M^vz+c)/B^m$ with $c\leftarrow Mc+B^i$ at an odd step $i$; $A=B^m$, $Q=M^v$, $D=A^2-Q^2$, $c_{UV}=Qc_U+Ac_V$. Systems $(2,3)$ over $\mathbb Z$ and $(\tau,\pm\bar\tau^2)$ over $\mathbb Z[\tau]$, $\tau=(1+\sqrt{-7})/2$, from ledger C29a. Ideals compared by the Hermite normal form of their lattice in the basis $(1,\tau)$. Program [`identity.py`](identity.py), with a control in which the two sign choices are exchanged.

### Run 4 · $10^4$ random half-word pairs per system (prerecorded)

- Commands: `python3 -I identity.py 10000 1 40`; `python3 -I identity.py 10000 2 12` (more short rows, where gcds are larger).
- Checks: the composition formula against the concatenated word; comaximality of $A\pm Q$; the identity; the count of nontrivial $(D,c_{UV})$; the control must fail on some nontrivial cases or the test has no power.
- Limits: 30 minutes, under 1 GB.
