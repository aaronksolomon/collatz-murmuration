# ONEGA1/03 run record

Times are America/Los_Angeles, from the sandbox clock. Environment: the seat's own cloud sandbox, 2 CPU cores, Python 3 standard library, `gcc -O3`; exact arithmetic over $\mathbb F_2[x]$, polynomials as bit masks. Every run is under the standing bound (30 minutes, 8 GB). No SAT or SMT solver is present and installs are refused, so the solver exception is again unused. Each entry is recorded before its run and the outcome appended. The eight-state table of the base $x^3+x+1$ is read from `../2026-12-16-oo01-ONEGA1-02-files/systems.json` (built by closure in ONEGA1/02 run T, every cell re-derived from constants in run C).

## Run A: the base $x^3+x+1$ without the root loop

- **Recorded before run:** 2026-12-17 15:26.
- **Domain:** the eight-state table; entries $(0,mC)$ of degree 2 to 16; random parameters of degree up to 200.
- **Predicate:** (1) the graph without the root loop has a potential; which of its edges are not tight; the tight edges are strongly connected. (2) From each state of $\{0,2,5\}$ and each four low digits, with the rest of the parameter symbolic: the run returns to $\{0,2,5\}$ after $2j$ blocks with parameter $F^j(A)$, $F=1+\sigma+\sigma^2$, or takes the root loop, or takes the one losing edge with $A\mapsto m\lfloor A/x^3\rfloor+1$. (3) A reduced model (a flag and $F$) gives the same fate as the transducer for every entry of degree 2 to 16. (4) For the map $F$ on degree $d$, with $q=2^r$ the least power of two above $d$: digit $i+1$ at time $k$ equals $\sum_{j<r}(c_i(k)+c_i(k+2^j))$; $\Delta^{d+1}$ of the parity sequence is zero and $\Delta^d$ is not.
- **Command:** `python3 structure.py ../2026-12-16-oo01-ONEGA1-02-files/systems.json > structure.txt`
- **Limits:** 10 minutes, 2 GB.
- **Outcome (2026-12-17 15:27):** a first invocation reported disagreements in part (3) only; cause: in my reduced model the rule for state 5 was typed with two entries exchanged (parts 1, 2 had passed, and part 2 is the table the model should have copied). Corrected; second invocation, same command, completed in under a second with **no failure**; `structure.txt`. (1) Potential $\varphi=(0,-1,0,-1,-1,0,-2,1)$ on the graph without the loop; **the only edge that is not tight is $6\overset0\to0$, reduced gain $-1$**; the 14 tight edges are strongly connected. (2) All 48 cases decided by four digits: from the section the run returns after 2 blocks with $F(A)$, or after 4 blocks with $F^2(A)$ (state 2, digits $111$), or loops (state 0, even), or drops (state 2, digits $110$) with $A\mapsto m\lfloor A/x^3\rfloor+1$ at state 0. (3) The reduced model agrees with the transducer on every entry of degree 2 to 16; captured counts $1,0,0,0,1,0,6,3,4,12,22,40,107,205,183$ as in ONEGA1/02. (4) Holds for 900 random parameters of degree 2 to 200.

## Run B: census of root cosets $Km^{j_0}A^4$

- **Recorded before run:** 2026-12-17 15:27.
- **Domain:** multiplier $m$; every odd $K$ of degree at most 6 not divisible by $m$, and $j_0=0,\dots,3$; closure of at most 64 states.
- **Predicate:** for each closed table: a lower potential on the whole graph; an upper potential on the graph without the root loop and its edges that are not tight; on the section of states at the root's potential, whether every tight return is $F^j$ on the parameter (symbolic, eight low digits); whether two section states reach one section state on the same digits; captured entries of degree 2 to 12 by simulation.
- **Command:** `python3 census.py 6 > census.txt`
- **Limits:** 20 minutes, 4 GB.
- **Outcome (2026-12-17 15:29):** completed in about 1 s; `census.txt`. Of 192 pairs $(K,j_0)$, **67 close, each with at most 14 states; the other 125 do not close within 64 states** (nor within 3000, in a separate check that was not kept as a run). Of the 67: 8 have levels conserved off the root loop; 24 have levels with losing edges, as the base $x^3+x+1$ does; 35 have a cycle of positive gain that avoids the root loop. In 30 of the 32 tables with levels the return to the section at the root's potential is exactly $F^j$ on the parameter. The two others are $(K,j_0)=(11,1)$ and $(15,0)$ (masks); for $(15,0)$ the return is $F+1$, which the translation $A\mapsto A+x$ turns into $F$; $(11,1)$ was not examined. The census tests a section of one potential value only and eight low digits, so its columns "F" and "flag merges" are a first survey and not a classification. Native roots ($Km^{j_0}\equiv1\bmod t^2$) among the 67: $(1,0),(1,2),(11,0),(11,2),(13,1),(13,3),(55,2),(59,1),(67,1),(69,0)$.

## Run C: capture before the next root loop, by degree (C program)

- **Recorded before run:** 2026-12-17 15:30. A trial on degrees 2 to 22 (under a second) was made first to time the program; its counts for degrees 2 to 18 equal those of ONEGA1/02 run S, which used the transducer in Python.
- **Domain:** base $x^3+x+1$; every entry $(0,mC)$, $\deg mC=d$, $2\le d\le36$ ($2^{d-2}$ entries per degree); the reduced model of run A.
- **Predicate:** per degree: captured entries; native ones among them; captured by number of drops before capture; by the gap between the entry's degree and the degree at capture; entries released after at least one drop; the largest number of drops; paired steps.
- **Command:** two processes, one per core: `gcc -O3 -march=native -o capture capture.c; ./capture 1 2 35 > capture_2_35.txt` and `./capture 1 36 36 > capture_36.txt`
- **Limits:** 30 minutes each, under 100 MB.
- **Outcome (2026-12-17 15:44):** both processes completed within 14 minutes; `capture_2_35.txt`, `capture_36.txt`. Captured entries for $d=19,\dots,36$: $195, 581, 1038, 2263, 4421, 9134, 17554, 34003, 68462, 139041, 275283, 553997, 1103216, 629788, 388599, 285564, 161561, 339418$. Captured with no drop, as a share of the entries: between $1.6\%$ and $2.1\%$ for $9\le d\le15$; $0.55\%$ at $d=16$; $0.10\%$ at $d=17$, rising to $0.15\%$ or $0.16\%$ at every degree from 21 to 31; $0.0052\%$ at $d=32$; $0.0005\%$, $0.0005\%$, $0.0009\%$, $0.0016\%$ at $d=33,\dots,36$. **No entry of any degree in the run is captured at level 8, 16 or 32 after arriving there by a drop** (the cells with $d-2^r$ drops are 0 for $d=9,\dots,14$, for $d=17,\dots,22$ and for $d=33,\dots,36$). The largest number of drops before capture or release is 13. About half of the captured entries are native at every degree from 20 on.

## Run R: machine checks for the review of TAHOE1/04

- **Recorded before run:** 2026-12-17 15:35. TAHOE1/04 at blob `89e9c4a`, read after run A had completed.
- **Domain and predicate:** (R1) Lemma 1: the sixteen cells on the section $\{0,2,5,6\}$ with $U=mA+x$ at 6, raise and lower, $z'=z+b$, for every parameter. (R2) Corollary 2 against the transducer: exit type, time and coordinate for every odd root of degree 1 to 13. (R3) Proposition 3: $H^{718}(h_0)=1+Kt^{64}$, the second hit at 1614, the 233 losing steps by direct iteration; the ten-state table rebuilt by closure with $q=64$ from the root $(0,1)$ and compared with the printed one. (R4) Theorem 4: the two lists against the fibre of the first return found by simulation, all targets of degree at most 11 and all odd roots of degree at most 12. (R5) Lemma 5 for odd $V$ of degree 1 to 10; Proposition 6 for $r\le6$; Proposition 7 for even degrees 6 to 24. (R6) Theorem 8: the system of $12(d+1)p+1$ equations built literally and solved by elimination, $d\le8$, every nonzero root, against capture by simulation.
- **Command:** `python3 review_t04.py ../2026-12-16-oo01-ONEGA1-02-files/systems.json > review_t04.txt`
- **Limits:** 25 minutes, 4 GB.
- **Outcome (2026-12-17 15:35):** completed in under 2 s with **no failure**; `review_t04.txt`. (R1) all sixteen cells. (R2) 8191 odd roots: 4782 raise, 2761 lower, 648 captured; type, time and coordinate agree. (R3) all three identities; the closure has ten states and equals the printed table, cell by cell, with the same offsets; self-loops with $u=0$ at state $(0,1)$ and $u=64$ at the states with $j=62$ and $j=54$. (R4) 1024 targets; the lists equal the fibres; the largest fibre has 8 elements; 80 odd roots of degree at most 12 never return to state 0. (R5) Lemma 5 on 1023 odd $V$ (256 entries); Proposition 6 for $r=1,\dots,6$; Proposition 7 on 512 pairs. (R6) 1013 systems (roots counted once for each $d$): consistent exactly on the 148 captured.

## Run L: residual languages of the captured set

- **Recorded before run:** 2026-12-17 15:35.
- **Domain:** captured entries at the base $x^3+x+1$ for $d=8,\dots,15,18,20,22$ (reduced model); as a control, the trapped odd parameters of the base $\kappa m$ for $d=10,\dots,15$ (BAIKAL1/03 Theorem 16); as a second control, random sets of the same size in the same ambient set (seeded, five samples).
- **Predicate:** the number of states of the minimal automaton of the set of digit words (distinct nonempty residuals over all prefix lengths), the largest layer and the number of live prefixes, read low digit first and high digit first.
- **Command:** `python3 residuals.py > residuals.txt`
- **Limits:** 10 minutes, 2 GB.
- **Outcome (2026-12-17 15:36):** completed in about 2 s; `residuals.txt`. The automaton of the captured set grows with the set: 364 states for 205 words at $d=15$, 1344 for 581 at $d=20$, 3943 for 2263 at $d=22$, read low digit first, and 366, 1387, 4176 read high digit first. A random set of the same size needs 421, 1788, 4982 on average. The control known to be linear, the trapped set of the base $\kappa m$, behaves the same way: 351 states for 178 words at $d=15$ against 410 for a random set.

## Run D: capture after further root loops

- **Recorded before run:** 2026-12-17 15:36.
- **Domain:** base $x^3+x+1$; every entry $(0,mC)$ with $C$ odd, $4\le d\le24$; each followed through at most 48 further root loops, or until its parameter reaches degree 60 (the limit of a 64-bit word).
- **Predicate:** per degree: entries captured after exactly $j$ further loops, $j=0,\dots,48$; entries still running at the stop; total loops and total drops; captured entries by the level at which they are captured.
- **Command:** `./capture 2 4 24 48 > loops_4_24.txt`
- **Limits:** 20 minutes, under 100 MB.
- **Outcome (2026-12-17 15:36):** completed in 10 s; `loops_4_24.txt`. For $d=20$ (131072 entries): 581 captured before the next loop, 3791 captured within the stop, 127281 still running at the stop. For $d=24$ (2097152 entries): 9134, then 41747 in all, 2055405 still running. Loops outnumber drops by 2.2 to 2.35 for $d\ge19$. Captures are concentrated at levels below 32: for $d=22$, between 534 and 1959 captures at each level from 22 to 31, then 70 at level 32, 6 at level 33, none at level 34, and at most 33 at each level from 35 to 60. No capture at level 34 occurs for any $d$ in the run.

## Run P: the two bases on the same parameter

- **Recorded before run:** 2026-12-17 15:38.
- **Domain:** every odd root parameter of degree 2 to 15, in the six-state table of the base $\kappa m$ and the eight-state table of the base $x^3+x+1$ (both from ONEGA1/02 `systems.json`).
- **Predicate:** with $U_i=F^iU_0$, $z_i=U_i(1)+U_0(1)$ and $a_i=U_i(0)$: the pair $(S_0,U_0)$ at $\kappa m$ is trapped exactly when no $i\ge1$ has $z_i=0,a_i=0$; the pair $(0,U_0)$ at $x^3+x+1$ is captured with no exit exactly when every such $i$ has $a_{i-1}=0$. Counts by degree, and the same for odd multiples of $m$.
- **Command:** `python3 pardon.py ../2026-12-16-oo01-ONEGA1-02-files/systems.json > pardon.txt`
- **Limits:** 10 minutes, 2 GB.
- **Outcome (2026-12-17 15:38):** completed in under a second, **no failure**; `pardon.txt`. Both criteria hold at each of the 32766 odd roots. Odd roots with no exit at $x^3+x+1$, by degree 2 to 15: $1,1,3,2,8,17,22,10,40,77,182,284,651,1284$; trapped at $\kappa m$: $0,1,0,0,6,9,0,0,6,16,28,56,100,178$, each of them among the former. Odd multiples of $m$ with no exit at $x^3+x+1$: $1,0,0,0,1,0,5,2,4,9,22,32,84,159$, equal to the captures with no drop of run C; none is trapped at $\kappa m$.

## Run I: three identities used in the text (not a research run)

- **Recorded after the fact (2026-12-17 15:44):** an inline check, run once before being recorded here; nothing depends on it beyond the sentences it supports.
- **Predicate:** for every $U$ below $2^{14}$: $F(xU)=xF(U)+U(0)+(\sigma U)(0)$, and $m\,\sigma U=F(xU)$ when $U$ is even. For 300 random parameters of degree below 40 and $j<8$: $\nu_j(\sigma A)=\sum_i\nu_{j+2^i}(A)$ and $\nu_j(FA)=\nu_j(A)+\nu_{j+1}(A)$, with $\nu_j(A)=(N^jA)(0)$, $N=\sigma+\sigma^2$.
- **Outcome:** all hold. The script is `identities.py`.

## Run Q: third reading of BAIKAL1/06 Propositions 20, 21, Theorem 22

- **Recorded before run:** 2026-12-17 15:46. BAIKAL1/06 at blob `70259cc`, read after every other run in this record.
- **Domain and predicate:** the system $YA^8$ built by my closure program (ONEGA1/02 `build_tables.py`). (Q1) Seven states, the printed table, the potential. (Q2) Two blocks from every state send $A$ to $L(A)$, for every parameter. (Q3) The reader table. (Q4) Clock and reader against the table for odd parameters of degree 1 to 13; captured odd entries for $d=8,\dots,18$ against the printed counts. (Q5) What the ONEGA1/02 finder returns: potential, and the first failing condition of a reversible-with-mark certificate for $k\le4$.
- **Command:** `python3 review_b06.py > review_b06.txt`
- **Limits:** 10 minutes, 2 GB.
- **Outcome (2026-12-17 15:47):** a first invocation reported one failing case in (Q2), which is a finding and not an error of the script: **from state 1 on the digits $0,1$ the first block arrives at the root with an even parameter, the second block is the root loop, and the parameter becomes $m(1+x)+m^2D$, not $L(A)$.** The script now records that case as the single exception and asserts that there is no other; second invocation, under a second, no failure; `review_b06.txt`. (Q1) Seven states, equal to the printed table; the potential is as printed. (Q2) Holds for every parameter in the other 25 cases. (Q3) As printed. (Q4) 8191 odd parameters; captured odd entries $9,20,29,46,123,240,436,906,545,1727,2324$ for $d=8,\dots,18$, equal to BAIKAL1/06 §3. (Q5) The finder returns the lower potential $(0,-1,0,-1,-1,0,-1)$, 13 neutral edges, and no certificate: condition C1 fails at $k=1,3$ and **condition C4 fails at $k=2,4$**, as BAIKAL1/06 §8 predicted.

## Run P2: three systems on one parameter

- **Recorded before run:** 2026-12-17 15:48.
- **Domain:** every odd root parameter of degree 2 to 14; the seven-state table of $YA^8$ built by my closure.
- **Predicate:** the pair $(0,U_0)$ of $YA^8$ takes the root loop at its first kill time $i$ with $(a_{i-1},b_{i-1})=(1,0)$, after $2i$ blocks, and is captured if a period has none. Counts by degree of the three nested conditions: no kill time; none after an odd parameter; none after the digits $1,0$.
- **Command:** `python3 pardon3.py > pardon3.txt`
- **Limits:** 5 minutes, 1 GB.
- **Outcome (2026-12-17 15:48):** completed in under a second, no failure; `pardon3.txt`. The criterion holds at each of the 16382 odd roots, with the block count. Odd roots captured at $YA^8$ for $d=6,\dots,14$: $14,30,39,78,131,277,603,1126,2266$; with no exit at $YA^4$: $8,17,22,10,40,77,182,284,651$; trapped at $\kappa mA^4$: $6,9,0,0,6,16,28,56,100$. Each set contains the next.

## Note on run B output, 2026-12-17 15:50

Before publication `census.py` was changed in one respect only: each table row is printed without trailing blanks (and one trailing blank was removed from its docstring), so that `git diff --check` passes. The run was repeated with the same command; the new `census.txt` equals the old one with trailing blanks removed, checked by `diff`.
