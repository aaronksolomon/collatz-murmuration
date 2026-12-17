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


## Run V — independent check of TAHOE1/04 (review run)

- **Recorded before run:** 2026-12-17 15:48.
- **Purpose:** review of [TAHOE1/04](../2026-12-17-oo01-TAHOE1-04-work.md) §§1, 2, 4, 5, 6, with my own closure code (`coset.py`) and my own implementation of each statement, written from the text of the statements and not from TAHOE1's scripts, which I have not opened.
- **Domain and predicates.**
  1. *Lemma 1.* The system $(11,0,4)$ of Run U. For each of the states 0, 2, 5, 6 and every parameter $A$ of degree at most 12, with $U=A$ at 0, 2, 5 and $U=mA+x$ at 6: the cell of the four-row table named by the two lowest coefficients of $U$ is what the eight-state table does (two blocks to the named state with coordinate $FU$; raise: one block to $(0,mU/x)$; lower: one block to $(0,U/x)$).
  2. *Corollary 2.* For every odd root of degree at most 14: the first exit predicted by the corollary (index, raise or lower) is the first exit of the direct run; and the verdict "captured before the next loop", computed by the corollary with restarts after each lower exit, equals the verdict of the direct run of the eight-state table.
  3. *Theorem 8.* The linear system is built as stated, for $d=5$ and $d=8$, and its consistency decided by elimination over $\mathbb F_2$, for every nonzero root of degree at most $d$, odd or even. Consistent exactly when the direct run is captured.
  4. *Lemma 5.* For every odd $V$ of degree at most 10: $J(V)$ is odd, has value 1 at $x=1$, its direct run is captured and never arrives at the root again by a lower exit; it is a multiple of $m$ exactly when $\sigma V\equiv1\pmod m$.
  5. *Proposition 7.* For every even $d$ from 6 to 22 and every even $W$ of degree $d/2-1$ with $W\equiv1\pmod m$: $U=1+xtW^2$ and $U'=U+x^2mt$ are odd multiples of $m$ of degree $d$ with value 1 at $x=1$; $U$ is captured; the first return of $U'$ is even.
  6. *Proposition 6.* For $r=1,\dots,4$: find $V$ with the stated pair word by search; the $r$ starts $J(F^jV)$, $j$ odd, are odd native multiples of $m$ of degree at most $8r+2$ with one common first-return value, reached after different numbers of blocks, and that value is captured.
  7. *Theorem 4.* First return computed directly for every odd root of degree at most 12; for every target $B$ of degree at most 11 (and $B=0$) the two lists of the theorem, as (start, number of blocks), equal the direct fibre.
  8. *Proposition 3.* $H^{718}(t^2f+1)=1+Kt^{64}$ for $f=$ `0x4f65`, $K=6397$; the closure from the coset $1+KA^{64}$ under $H^{64}$ has ten states and the same twenty cells as the printed table (read from TAHOE1's file by a parser, compared as a labelled graph on the pairs $(j,\beta)$); no potential of either sign; $H^{1614}$ of the same start is $Km^{54}\cdot13^{64}$.
- **Command:** `python3 runV.py > v_review.txt`
- **Limits:** 20 minutes, 2 GB.
- **Outcome (2026-12-17 15:51):** completed in about 1 s; output in `v_review.txt`. **No failure in any item.** (1) 32768 cells, 0 failures. (2) 16384 odd roots of degree at most 14: no disagreement in the verdict or in the first exit. Captured odd roots by degree 0 to 14: 1, 1, 1, 1, 3, 3, 8, 19, 29, 17, 44, 98, 215, 373, 814. (3) $d=5$ (576 unknowns, 63 roots) and $d=8$ (1728 unknowns, 511 roots): the system is consistent exactly for the captured roots. (4) 1024 odd $V$, 256 of them giving entries: 0 failures. (5) 256 pairs, even degrees 6 to 22: 0 failures. (6) $r=1,2,3,4$: $V=50,770,12290,196610$; the $r$ starts have one first-return value, after $6,14,\dots,8r-2$ blocks, and it is captured. (7) 4096 targets, 0 disagreements; every list met its stop by index $-p$; 80 odd roots of degree at most 12 have no return; largest fibre 8, at target 1243; the fibre of 91 is $\{(91,16),(121,2)\}$. (8) entrance at step 718 confirmed; my closure has ten states and its twenty cells equal the printed table; no potential of either sign; the hit at step 1614 confirmed.


## Run W — check of ONEGA1/03 Propositions C and D, and of its restriction on my Proposition 20 (review run)

- **Recorded before run:** 2026-12-17 15:53.
- **Purpose:** review of [ONEGA1/03](../2026-12-17-oo01-ONEGA1-03-work.md) §§1.3, 3, 4, with my own code. I have not opened ONEGA1's scripts.
- **Domain and predicates.**
  1. *The restriction on Proposition 20.* In the system $(11,0,8)$, for every state and every parameter of degree at most 10: the two-block map equals $L(A)$ exactly when neither block is the root loop; list the cases where it differs.
  2. *Proposition D, item 1.* The system $(13,1,4)$ (the base $\kappa m$) built by my closure: for every odd root of degree 2 to 14, the direct run takes the root loop after $2i$ blocks, $i$ the first kill time ($z_i=0$, $a_i=0$), and is trapped exactly if there is no kill time in $1\le i\le p$.
  3. *Proposition D, item 3.* The system $(11,0,8)$: the same with the first kill time whose previous digits are $1,0$.
  4. *Proposition D, the table.* The three counts by degree 6 to 14 (item 2 of the proposition is TAHOE1/04 Corollary 2, checked in Run V; here only the count of roots with no exit).
  5. *Proposition C.* For 2000 random $A$ of degree 2 to 120 and all $A$ of degree at most 9: statement 1 ($\sigma=N+N^2+\dots+N^{p/2}$ on $A$); statement 2 for $i\le3$ and all $k<p$; statement 3 ($\Delta_1^{d+1}c=0$, $\Delta_1^dc\ne0$; injectivity on the exhaustive part); statement 4 (the two formulas; the matrix of $\nu$ unitriangular on the exhaustive part); and $F(xU)=xF(U)+U(0)+(\sigma U)(0)$.
- **Command:** `python3 runW.py > w_review.txt`
- **Limits:** 10 minutes, 2 GB.
- **Outcome (2026-12-17 15:54):** completed in about 1 s; output in `w_review.txt`. (1) **ONEGA1's exception is confirmed.** Of 14336 cases the two-block map differs from $L(A)$ in exactly two classes: state 0 on the digits $0,0$ with $A\ne0$ (the root loop twice; 511 cases) and **state 1 on the digits $0,1$** (a raising block, then the root loop; 512 cases; $(1,x)\to(0,x^2+x)\to(0,x^3+1)$ while $L(x)=x+1$). Both have gain $+2$. My guessed predicate "equal exactly when no block is the root loop" was also wrong, in the other direction: from state 0 on the digits $0,1$ the root loop followed by a lowering block does give $L(A)$ (512 cases, printed as MISMATCH), as does $A=0$. The true rule is: equal exactly on the neutral pairs, which is what Run S tested and what the proposition should have said. (2) Base $\kappa m$, 16382 odd roots of degree 2 to 14: loop after $2i$ blocks with $i$ the first kill time, trapped exactly without one; no disagreement. (3) $YA^8$ with the digits $1,0$ before the kill time: no disagreement. (4) The three rows for degrees 6 to 14 equal the printed ones. (5) Proposition C: 2000 random parameters of degree 2 to 120 and all 1024 of $V_9$: no failure; 1024 distinct sequences; the matrix of $\nu$ is unitriangular.
