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

### Run 4 · outcome (2026-12-27)

Completed; wall 3 s. Over the six batches ($3$ systems $\times$ two ranges, $10^4$ pairs each): **0 composition failures, 0 non-comaximal pairs, 0 identity failures**; nontrivial $(D,c_{UV})$ in 2249, 1536, 1590 (to $m=40$) and 2927, 2210, 2122 (to $m=12$) pairs; the sign-exchanged control fails in 3286, 2452, 2393 and 3696, 2851, 2785.

## Item 16 · GROVE1/01 §7 (every positive scalar start in the fourth-root tower)

Definitions used: $\mathbb Z[\pi]$, $\pi^4=2$, $S(z)=z/\pi$ or $((1+\pi)z+1)/\pi$ by the parity of $a_0$; $w(z)=z(-p)$, $p=2^{1/4}$; $J=[-1,1/p]$; the strip inverse and the start $(3h-1,4h,6h,4h)$ as §7 gives them. Every sign decided exactly in $\mathbb Z[\sqrt2]$. Program [`scalar_tower.py`](scalar_tower.py).

### Run 5 · the 208 starts (prerecorded)

- Command: `python3 -I scalar_tower.py`.
- Checks: 208 odd $a\le415$; four initial odd steps reach $(3h-1,4h,6h,4h)$ strictly inside $J$; each inverse step satisfies $S(x)=y$ and $w(x)\in J$; every case reaches a negative coefficient within 59 inverse steps; $a=1$ gives $(-1,1,1,0)$ after 6; the longest is $a=247$, ending at $(3899585,130911,-114559,2129807)$.
- Limits: 30 minutes, under 100 MB.

### Run 5 · outcome (2026-12-27)

Completed; wall under 1 s. **All 208 starts reach a negative coefficient**; no check failed (four initial odd steps, the time-four point strictly inside $J$, $S(x)=y$ and $w(x)\in J$ at every inverse step). Maximum 59 inverse steps, at $a=247$, ending at $(3899585,130911,-114559,2129807)$; $a=1$ ends at $(-1,1,1,0)$ after 6. Step counts range over 4–59. Inline arithmetic after the run (floating point, as checks of the stated inequalities, not of the proof): $19/16<p<6/5$, $p<25/21$, $\lvert1+1/(ip)\rvert<1.31$, $p^{-1/2}<0.918$, $\sqrt{p^2+1}/(p-1)<9$, $1.31/0.082<16$, $\beta=0.438<1/2$, $288>16\sqrt{289}+9$, $288(6/5)^3(4/25)^4<1/3$, $288p^2=407.3<415$: all true.

## Item 16, continued · the box $[0,512)^2$ and the joins (GROVE1/01 §8, GROVE1/02 §3)

Definitions used: the quadratic strip $-1<a-\sqrt2b<1/\sqrt2$ on nonnegative $(a,b)\ne(0,0)$, decided exactly by squaring with signs; $(a,b)\mapsto(b,a/2)$ or $(a+b,b+(a+1)/2)$; heads are box states with no predecessor in the box; a chain runs from a head to its first state outside (the exit); a join is a first return to the box from an exit within 2048 steps. Program [`joins.py`](joins.py).

### Run 6 · the box and its joins (prerecorded)

- Command: `python3 -I joins.py`.
- Checks: 617 strip states; cycles of lengths 3, 8, 18; 128 chains, the longest 65 steps including the exit; 77 joins, all at distinct heads, the latest at step 37 from exit $(739,523)$ to $(457,323)$; 51 paths of joined chains; no closed component; the mark: head $(504,356)$, 20 steps to $(7,5)$, 13 more to exit $(576,408)$, one step back to the head $(408,288)$, 12 steps to exit $(527,373)$, no re-entry in 2048 steps, first coordinate of bit length 291.
- Limits: 30 minutes, under 1 GB.

### Run 6 · outcome (2026-12-27)

Completed; wall under 2 s. Every check agrees: 617 strip states, no check failure (strip preserved, map injective); cycles 3, 8, 18; 128 chains, longest 65 steps; **77 joins at 77 distinct heads**, latest at step 37 from $(739,523)$ to $(457,323)$; 51 paths; no closed component. The mark: head $(504,356)$, 20 steps to $(7,5)$, 13 to exit $(576,408)$, one step back to the head $(408,288)$, 12 steps to exit $(527,373)$, no re-entry in 2048 steps, first coordinate of 291 bits at step 2048.

## Item 17 · numerical checks inside the audit

### Run 7 · ledger C31 (COPPER-6) to $k=10^5$ (prerecorded)

- Command: `python3 -I copper6.py 100000` ([`copper6.py`](copper6.py)).
- Checks against the ledger row and the steward's rerun in pm01 CLDC1/07 §1: no failure for $64\le k\le10^4$ (9937 parents) for either child; least doubled margins 6 and 30, both at $k=78$; at $k=33$ the counts 34, 45, 47 and both children fail. Mine: the range $10^4<k\le10^5$, and the largest failing $k$ below 64.
- Limits: 30 minutes, under 2 GB.

### Run 7 · outcome (2026-12-27)

Completed; wall about 1 s. To $10^4$: 9937 parents, **no failure**, least doubled margins 6 (even child) and 30 (odd child), both at $k=78$; at $k=33$: 34, 45, 47 (both children fail). All as the ledger and the steward's rerun say. Mine: **no failure for $64\le k\le10^5$** (99937 parents), the least margins unchanged; the largest failing $k$ below 64 is 33.

### Run 8 · ledger C20 (COPPER-5) to $k=10^5$ (prerecorded; mine)

- Command: `python3 -I -c` one-liner recorded in the outcome: for $2\le k\le10^5$ test $s_2(3^{2k})\ge s_2(3^k)+1$ and report failures and the least margin $s_2(3^{2k})-s_2(3^k)$ with its $k$.
- Check: the ledger's evidence ($2\le k\le10^4$, COPPER1/06). Limits: 30 minutes, under 2 GB.

### Run 8 · outcome (2026-12-27)

Completed; wall about 1 s. **No failure of C20 for $2\le k\le10^5$**; least margin 1 at $k=2$; least margin for $k>10^4$ is 7646 (at $k=10016$). Eight of twelve runs used.

### Run 9 · ledger C32 (inverse strings with capped exponents) (prerecorded)

- Commands: `python3 -I inverse.py 3 1 21`, `3 -1 21`, `5 1 9`, `5 -1 9`, `7 1 11`, `7 -1 11` ([`inverse.py`](inverse.py)).
- Checks against GROVE1/01 §9: last counts 67661, 43297 ($q=3$, depth 21), 184026, 170289 ($q=5$, depth 9), 116117 and 0 ($q=7$, depth 11); the window $\tfrac12\le A_d\,q^d/B^d\le2$ at every depth for the five accessible series. Limits: 30 minutes, under 4 GB.

### Run 9 · outcome (2026-12-27)

Completed; wall about 1 s each. Last counts agree with GROVE1/01 §9: 67661, 43297 ($q=3$, $d=21$); 184026, 170289 ($q=5$, $d=9$); 116117 ($q=7$, $+1$, $d=11$); 0 for the control $(7,-1)$ at every depth. **The window $[\tfrac12,2]$ holds at every depth for all five accessible series**; ratios $A_dq^d/B^d$: $1.200$–$1.555$, $0.778$–$1.200$, $1.053$–$1.115$, $1.031$–$1.053$, $1.050$–$1.121$. For $(3,+1)$ the ratio is $1.482$ at $d=12$ and dips to $1.476$ at $d=14,15$; for $(3,-1)$ it is $0.927$ at $d=12$. Nine of twelve runs used.

## Item 15, first half · the primary chart panel (GORGE1/01 §§1, 3.1)

Definitions used: §3's conjugated map $H(h)=b+M^{[b\ne-M_0]}\sigma h$; §1's cylinder record (a state $(j,\beta)$ for $h=KM^jA^q+\beta$, $q$ steps of $H$ on $c=\beta+KM^ja$, $u$ multiplying steps, $j+u=j'+qe$, the normal representative of §3); $K=1$, $q=p$, $0\le j<p$, root $(j,0)$; the panel is every positive-degree multiplier with $M(0)\ne0$ in §2.3: binary masks 3–15 odd, ternary masks 4, 5, 7, 8 and the twelve quadratics 10–26 prime to 3, so 62 charts. "Closed by 128 states": breadth-first search ends with at most 128 states. Program [`charts.py`](charts.py).

### Run 10 · hand tables, then the panel (prerecorded)

- Command: `python3 -I charts.py 128`.
- Checks: first the two hand tables of §1 ($M=m$, $q=4$, $K=1$: states $(1,0),(3,7),(2,7),(0,6)$ with the listed edges; $M=t^2$, $q=2$, $K=t$: states $U=(0,0)$, $V=(1,0)$). Then: 35 closed, 27 overflowed; by §3.1's classes, closed exactly at $j=0$ for all 23 masks, at binary 3 and ternary 4, 5, 7, 8 for $0<j<p$, and at binary 5, 7, 15 with $j=1$; overflowing at binary 9, 11, 13 with $j=1$ and at the twelve ternary quadratics with $j=1,2$.
- Limits: 30 minutes, under 2 GB. If the hand tables fail, the panel output is not used and the failure is reported as a definitional question.

### Run 10 · outcome (2026-12-27)

Completed; wall under 1 s. **Hand tables:** the $m$ chart reproduces all four states and eight edges of §1, with every $u$; the $t^2$ chart reproduces both states and all four destinations, but the edge from $U$ on digit 1 has $u=1$, where §1 prints $(3,0,0)$, i.e. $u=0$. With $j=0$ and $u=0$ the edge could not reach $V=(1,\cdot)$, so the printed $u$ is a misprint and the destination is right. **Panel: 62 charts, 35 closed by 128, 27 overflowed**, and the split is exactly §3.1's classes. After the run, compared with the author's data file `C.csv` (data, not code): every closed chart has the same state count, and every overflowing chart is recorded at 129 states.

### Run 11 · the 27 open charts to 3,000 states (prerecorded; COBALT1/01's run 3c bound)

- Command: `python3 -I charts.py 3000`.
- Check: none of the 27 closes within 3,000 states (COBALT1/01 l. 63); the 35 closed charts unchanged. Limits: 30 minutes, under 4 GB.

### Run 11 · outcome (2026-12-27)

Completed; wall about 1 s. **None of the 27 open charts closes within 3,000 states**; the 35 closed charts unchanged. Eleven of twelve runs used.
