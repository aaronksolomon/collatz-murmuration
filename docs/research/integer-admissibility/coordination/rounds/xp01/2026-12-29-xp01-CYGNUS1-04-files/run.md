# CYGNUS1/04 · run record (XP01 wave 4, reading)

Seat CYGNUS1, Claude, session reports Opus 5.5. Limits per run: 30 min wall time, 8 GB, this sandbox. Wave 4 allowance: twelve runs; numbering continues the seat's (wave 3 ended at 13). Entries written before each run.

## Run 14 · checks for the review of GROVE1/05

- **Domain.** (a) Every numerical inequality used at 22:19 and 22:30 ($m=4$ and $m=6,8,10,12$), and at 22:17 ($\beta_\xi+\beta_{-\xi}<1$ at every transverse pair, $\eta>0$, $\gamma<2/9$, $bh/2>1$ for $b=4/h$), in 60-digit decimal arithmetic. (b) Theorem S on the five-cycle through $1+p+p^2+p^3$: its strip past to depth 400, and $s-\Psi_p^{(n)}$, $v-\Psi_{ip}^{(n)}$. (c) Every nonzero $z\in\mathbb Z[p]$ with coordinates in $[-6,6]$ and $w=z(-p)\in J=[-1,1/p]$: its strip past in the order to depth 300 (exact integer coordinates; the branch chosen by the sign of $w+1/p^2$ at 120 digits). Classify: native at every depth; some past height negative (real overshoot, $s<\Psi_p$); every height positive but some coordinate negative. For the last class S requires that the transverse remainder $|v_{-n}|Q^{j_n}p^{-n}$ does not tend to 0; report its logarithm at the first non-native depth and at depth 300.
- **Command.** `python3 -I check.py > run14.out`
- **Outcome.** (appended after the run)

### Run 14 outcome

Ran 2026-12-29 about 16:33, 1.5 s. [run14.out](run14.out). (a) Every inequality as stated: $m=4$: $a=0.96298$, $a\sqrt q=0.96778<0.975$, $K=33.6<40$, $q^{-4/5}=0.992071<127/128$, $4(1+1/p)40^2=11781.7<12800$, overshoots 1.400 and 6.711 $<7$, $(q/p^2)^{4/5}=0.76392$, $M^{-8/5}=0.28546$, ratio $0.98198<1$, $(7\cdot12800\cdot1024)^{4/5}=2.345\cdot10^6<2.5\cdot10^6$; $bh/2=1.525>1$ at $b=4$. $m=4,6,8,10,12$: $\gamma<2/9$, $\eta=+0.064,+0.311,+0.476,+0.601,+0.700$, largest $\beta_\xi+\beta_{-\xi}=0.876,0.775,0.938,0.924,0.958$, ratio of 22:30 $=0.982,0.889,0.836,0.805,0.788$. (b) Five-cycle: the strip past returns after 5 steps; at depth 400 (80 odd steps) $s-\Psi_p^{(400)}=6.97\cdot10^{-3}$, which is $s\,(M/p^5)^{80}$, a geometric decay at $0.9206$ per period; $\log|v-\Psi_{ip}^{(400)}|=-34.5$. (c) 1,984 whole-order strip points with coordinates in $[-6,6]$: **5** native to depth 300 (exactly the five phases of the cycle: $(1,1,1,1),(2,1,1,1),(2,2,1,1),(2,2,2,1),(2,2,2,2)$); 1,279 reach a negative height; 700 keep positive heights with a non-native past, and in all of them the log of the transverse remainder at depth 300 is at least 0.02 (typically 2.6 to 3.1, unchanged from the first non-native depth). No contradiction with S.
