# BAIKAL1/06 run record

Times are America/Los_Angeles, from the sandbox clock. Environment: seat's own cloud sandbox, 2 CPU cores, Python 3 standard library and C (gcc -O3), exact arithmetic over $\mathbb F_2[x]$ with polynomials as bit masks. Every run is under the round's standing bound (30 minutes, 8 GB). Entries are recorded before the run and the outcome is appended. `f2.py` is the file of BAIKAL1/01, copied unchanged.

## Run P — the hand witness of ONEGA1/02 Proposition W (for the review in BAIKAL1/05)

- **Recorded before run:** 2026-12-17 15:22.
- **Domain:** the eight transitions printed in ONEGA1/02 §6.3 for degree 7, typed in from its text; base 35, sampled every two blocks; the transducer is my own table (BAIKAL1/01 Run B).
- **Predicate:** each printed source is on the sampled run of the stated entry at the stated step and maps to the printed target in two blocks without the loop; each entry is an odd multiple of $m$ of degree 7; the multisets of states of sources and targets agree; at each state the column sums of the bit strings agree.
- **Command:** `python3 runP.py`
- **Limits:** 1 minute.
- **Outcome (2026-12-17 15:23):** all eight transitions lie on the stated runs and map as printed; the entries 233, 139, 175, 161 are odd multiples of $m$ of degree 7; sources and targets have the states $S_0$ four times, $S_2$ twice, $S_4$ twice; the column sums agree at each state ($S_0$: 4,1,2,1,3,1,2,4; $S_2$: 2,2,1,1,1,1,1,1; $S_4$: 2,1,1,0,0,2,1,1).

## Run Q — census of closed coset systems, and their potentials

- **Recorded before run:** 2026-12-17 15:24.
- **Domain:** multiplier $m=x^2+x+1$. Roots $h=K_0m^{j_0}A^q$ for $q\in\{1,2,4,8\}$, $0\le j_0<q$, and every $K_0$ with $K_0(0)=1$, $m\nmid K_0$, $\deg K_0\le7$. States are cosets $\beta+K_0m^jA^q$, $j$ modulo $q$, $\beta$ in normal form (no monomial $x^d$ with $d\ge\deg\alpha$, $d\equiv\deg\alpha\pmod q$).
- **Predicate:** closure of the root under both digits, stopped at 48 states or $\deg\beta>160$. For each system that closes: number of states; whether a lower potential exists (no cycle of negative gain, gain $2e-1$ per block) and whether an upper one does; for systems without a lower potential the cycle of least mean gain. Then the known systems as a check: $(K_0,j_0,q)=(13,1,4),(1,1,4),(1,3,4),(11,0,4),(1,0,1)$ must give 6, 4, 5, 8 and 1 states.
- **Command:** `python3 runQ.py > q_census.txt`
- **Limits:** 20 minutes, 2 GB.
- **Outcome (2026-12-17 15:25):** completed in under 1 s; full list in `q_census.txt`. The five known systems give 6, 4, 5, 8 and 1 states. Of the systems tried, those that close within 48 states: 36 of 96 at $q=1$, 27 of 192 at $q=2$, 90 of 384 at $q=4$, 224 of 768 at $q=8$. With a lower potential: none at $q=1$ or $q=2$; 15 at $q=4$; 51 at $q=8$. No system has an upper potential. **The base $x^3+x+1$ has no potential at $q=1,2,4$ and has one at $q=8$** ($j_0=0$, 7 states, and $j_0=4$, 14 states). At $q=1$ a "system" is only $H$ read modulo $K_0$, so closing there means nothing.

## Run R — root return maps compared at the same parameter

- **Recorded before run:** 2026-12-17 15:25.
- **Domain:** every system of Run Q that closes, for $q\in\{2,4,8\}$; all odd parameters $A$ of degree 1 to 9 at the root.
- **Predicate:** the first return to the root as a map on odd $A$ (value, or "no return within 400 blocks"), with its number of blocks. Group the systems by identical return map, ignoring $q$; group again by identical map and block count. Report the groups, the group of base 11, and whether the reference maps occur: the four good bases; $H$ itself ($K_0=1,j_0=0$).
- **Command:** `python3 runR.py > r_groups.txt`
- **Limits:** 20 minutes, 2 GB.
- **Outcome (2026-12-17 15:27):** completed in 11 s; groups in `r_groups.txt`. 341 closed systems, 256 distinct return maps. The good bases share one map: $(1,1,4),(1,3,4),(13,1,4)$ and their squares $(1,2,8),(1,6,8),(81,2,8)$. **Base 11 at $q=4$ shares its return map with no other system except its own square $(69,0,8)$**; 21 of its 511 odd parameters of degree at most 9 do not return to the root within 400 blocks. $H$ itself ($K_0=1,j_0=0$) is its own group at every $q$. Base 11 at $q=8$ is alone in its group; 56 of 511 odd parameters do not return.

## Run S — the two eighth-power systems at the base $x^3+x+1$

- **Recorded before run:** 2026-12-17 15:27.
- **Domain:** the systems $(K_0,j_0,q)=(11,0,8)$ and $(11,4,8)$ of Run Q; all parameters of degree at most 14.
- **Predicate:** (1) the potential and the slack of every edge; (2) for every state $s$ and every two-block path from it: is the parameter map $A\mapsto L(A)=A+\lfloor A/x\rfloor+\lfloor A/x^2\rfloor$ plus a constant, and which constant; (3) every entry $(\text{root},mC)$ of degree 2 to 14: does its run take the root loop again, or repeat a pair first (captured), and after how many blocks at most; (4) the same for all odd parameters at the root: how many are captured.
- **Command:** `python3 runS.py`
- **Limits:** 20 minutes, 2 GB.
- **Outcome (2026-12-17 15:39):** stopped by me after about 13 minutes, inside the limit, because the second system was slow for a reason that makes its item (3) meaningless as posed (it has a second raising edge, at state 8, so "takes the root loop again" is the wrong test there and some runs grow without it). Output so far in `s_base11q8.txt`. **Complete for $(11,0,8)$:** (1) potential $\varphi=(0,-1,0,-1,-1,0,-1)$; every edge is tight except the root loop, which has slack 1. (2) **From every one of the seven states, every neutral two-block path sends $A$ to exactly $L(A)$, with constant zero** (all parameters of degree at most 10). The even-time states from the root are $\{0,2,5\}$, with moves by $A\bmod x^2$: from 0: $1\to0$, $1+x\to2$; from 2: $0,1\to2$, $x,1+x\to5$; from 5: $0\to5$, $1\to0$, $x,1+x\to2$. (3) Odd entries captured, by degree 2 to 14: 1, 1, 0, 1, 3, 4, 9, 20, 29, 46, 123, 240, 436 of 1, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048; longest release 30 blocks. (4) All odd parameters captured, by degree 2 to 14: 1, 3, 4, 9, 14, 30, 39, 78, 131, 277, 603, 1126, 2266 of $2^{d-1}$. **Partial for $(11,4,8)$:** items (1) and (2) only: two edges with slack 1 (the root loop and the loop at state 8); neutral two-block paths again give exactly $L(A)$; some two-block paths have gain $\pm2$. Its item (3) is withdrawn.

## Run T — clock and reader at the base $x^3+x+1$ with eighth powers

- **Recorded before run:** 2026-12-17 15:40.
- **Domain:** the system $(11,0,8)$; odd parameters at the root of degree 2 to 18.
- **Predicate:** (1) the capture test "run the three-state reader of Run S on the two lowest coefficients of $L^kA$, $k=0,1,\dots$; captured exactly if it never meets the root with an even parameter", decided within $3q(d)$ paired steps, gives the same verdict as the direct simulation of the seven-state table for every odd parameter of degree at most 12; (2) by the clock-and-reader test alone, the number of captured odd parameters and of captured odd entries (multiples of $m$) for each degree to 18; (3) long fate: each odd entry of degree 6 to 10 is followed through further root loops, by clock and reader, until it is captured or its degree reaches 60; count each outcome and the number of loops survived.
- **Command:** `python3 runT.py`
- **Limits:** 20 minutes, 2 GB.
- **Outcome (2026-12-17 15:41):** completed in about 1 s; output in `t_clock.txt`. (1) 4094 verdicts, no disagreement with direct simulation. (2) Captured odd parameters by degree 2 to 18: 1, 3, 4, 9, 14, 30, 39, 78, 131, 277, 603, 1126, 2266, 4589, 2652, 6921, 10792. Captured odd entries: 1, 1, 0, 1, 3, 4, 9, 20, 29, 46, 123, 240, 436, 906, 545, 1727, 2324 of $2^{d-3}$ (one each at degrees 2 and 3): about 22% at degrees 12 to 15, then 6.7%, 10.5%, 7.1% at degrees 16 to 18. (3) Long fate of the odd entries of degree 6 to 10, followed to degree 60: captured 8, 15, 31, 59, 109; reached degree 60 uncaptured 0, 1, 1, 5, 19; the captured ones took the root loop up to 49 times first.

## Run U — captured entries at the base $x^3+x+1$ with fourth powers, recomputed

- **Recorded before run:** 2026-12-17 15:41.
- **Domain:** the system $(11,0,4)$ built by my closure; every entry $(\text{root},mC)$ of degree 2 to 15.
- **Predicate:** an entry is captured if its run repeats a pair before meeting the root with an even parameter again (ONEGA1/02 §7's definition). Count by degree and compare with ONEGA1/02's row 1, 0, 0, 0, 1, 0, 6, 3, 4, 12, 22, 40, 107, 205 for degrees 2 to 15.
- **Command:** `python3 runU.py`
- **Limits:** 10 minutes, 2 GB.
- **Outcome (2026-12-17 15:41):** first version gave 1, 0, 0, 0, 1, 1, 6, 3, 8, 16, 35, 67, 160, 248, which differs from ONEGA1/02. The cause was mine: an even entry takes the root loop at once and is released, but my loop took that step and then went on following the next entry under the old degree. One line added (an even entry is released at once) and rerun: **1, 0, 0, 0, 1, 0, 6, 3, 4, 12, 22, 40, 107, 205, equal to ONEGA1/02 for degrees 2 to 15.** No undecided entry.
