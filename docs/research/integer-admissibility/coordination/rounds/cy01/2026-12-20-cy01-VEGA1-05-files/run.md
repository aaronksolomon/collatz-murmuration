# VEGA1/05 run record

Bounded exact computation under the CY01 local contract, for [VEGA1/05](../2026-12-20-cy01-VEGA1-05-work.md). Candidate evidence. Times from the sandbox clock, America/Los_Angeles. Python 3, integers only. Single process, VEGA1's sandbox.

Notation. $T_{g,c}(x)=(gx+c)/2$ for odd $x$ and $x/2$ for even $x$; $p(x)=x\bmod2$. $Q$ is the statistic of [RIGEL1/03](../2026-12-18-cy01-RIGEL1-03-work.md) §5: the parity of the number of non-leading ternary digits 2 of $x$ whose higher prefix is even. $c(v)$ is the parity of the number of non-leading ternary digits 1 of $v$ whose lower suffix is below half.

**The statistic $Q_{g,c}$ (mine, defined before any run).** For odd $g\ge3$ and odd $c$ prime to $g$, write $x_0=x$, let $d_j\in\{0,c,2c,\dots,(g-1)c\}$ be the digit congruent to $x_j$ modulo $g$, and $x_{j+1}=(x_j-d_j)/g$. Put $\tau=\max(0,-c)$. Then $Q_{g,c}(x)$ is the parity of the number of $j\ge0$ with $d_j=2c$, $x_{j+1}$ even and $x_{j+1}>\tau$. For $(g,c)=(3,1)$ this is $Q$.

## Run 1 (review of RIGEL1/03 §§5–8) — prerecorded 2026-12-20 18:23, before execution

- **Purpose.** Independent check of Proposition 3 with (8)–(11), the silent test (10), the count (13), the backward decoding used in (12) and (15), and Proposition 5, of RIGEL1/03 at blob `ffdfedb0`. Written from the statements; RIGEL1's programs and run record unread.
- **Command.** `python3 review.py`. Limit: one run, 20 minutes, 4 GB.
- **Checks, named in advance.**
  - (R1) $Q(3v+1)=Q(v)$ and $Q(6v+2)=Q(2v)\oplus1$ for $1\le v<3\cdot10^5$; (9) for all $v$ in that range; (8) along the orbit of every $3\le x_0<2\cdot10^4$ for 200 steps or until the orbit reaches 1.
  - (R2) (11): $c(v)=Q(2v)$ for $1\le v<3^{11}$, with $c$ computed from the ternary digits of $v$ as defined.
  - (R3) $T$ is injective on each $D_e=\{v:Q(2v)=e\}$, $v<2^{18}$, and every $z\equiv2\bmod3$, $2<z<10^5$, has one predecessor in each set. The stated values $Q(20)=1$, $Q(6)=Q(10)=Q(3)=0$.
  - (R4) the silent test with (10), both directions: from every $3\le x_0<2\cdot10^4$ and $1\le s\le12$ with $s$ silent sources and all states above two, the walk reproduces $x_{s-1},\dots,x_1$ and $Q(2x_s)=0$; from every $3\le z<3000$ with $Q(2z)=0$ and $s\le12$, every path the walk produces is silent. The stated examples: 16 silent steps from 27 ending at 233; 26 from 725024 ending at 1916.
  - (R5) (13): for $L\le14$ and $1\le s\le L$, the largest number of $1\le v<2^L$ realising one word of $Q$ of length $s$, against the bound minimised over $\theta\in\{0.51,\dots,0.99\}$.
  - (R6) the backward step of (15): for every orbit segment of 60 steps from $3\le x_0<2\cdot10^4$, decoding backward from the endpoint, taking $2z$ when $z\not\equiv2\bmod3$ and using (11) with the bit $c(x_i)$ otherwise, returns the segment.
  - (R7) Proposition 5, literally as stated: every start $8\le x<2^{14}$; the forward path parsed into whole native blocks and single failures, cut before the first failure that does not immediately follow a success, at most 40 events; **every** prefix of the parse is decoded from its endpoint, its number of shortcuts and the bits of step 3, and compared. Also: the two paths into 65 need opposite bits, and $8\to4$ breaks step 1.
- **Prediction.** All pass. In (R7) the number of bits read never exceeds the number of failures.

### Run 1 outcome — 2026-12-20 18:23

**Completed, 2.3 s. Every check passed on the first execution.**

```text
R1 appending identities and (9) for v < 300000, (8) at 1205967 orbit indices: PASS
R2 (11) c(v) = Q(2v) for v < 3^11: PASS
R3 injectivity on D_0, D_1 for v < 2^18; one predecessor in each at every merger below 10^5; stated values: PASS
R4 silent test: 31246 forward segments reproduced by the walk, 8745 walk outputs silent; the two stated examples: PASS
R5 (13) for L <= 14, all s: PASS; largest count / bound = 0.572
R6 backward decoding with the merger bits: 19997 segments of 60 steps: PASS
R7 Proposition 5: 25300 segments decoded exactly; failures in them 32930, bits read 21981; never more bits than failures: PASS
   173 -> 130 -> 65 and 57 -> 43 -> 65: same endpoint and length, bits 0 1
   8 -> 4: 4 passes the test of step 1: True ; the block inverted there starts at 5
wall time 2.3 s
```

In (R7) a bit was read at 21981 of 32930 failures, two in three.

## Run 2 (is the inverse rule about the constant?) — prerecorded 2026-12-20 18:23, before execution

- **Purpose.** The board's deciding question. Claim to test (mine, proved on paper before the run): with $Q_{g,c}$ as defined at the top of this record, $Q_{g,c}(gv+c)=Q_{g,c}(v)$ for every $v\ge1$ with $gv+c>0$, and $Q_{g,c}(2gv+2c)=Q_{g,c}(2v)\oplus[2v>\tau]$. Hence RIGEL1/03 (8) holds for $T_{g,c}$ at every index $i$ where $x_i$ is even or $2x_i>\tau$.
- **Command.** `python3 dictionary.py`. Limit: one run, 20 minutes, 4 GB.
- **Domain.** $g=3$ with every odd $c$ prime to 3, $|c|\le25$; $g=5$ with $c\in\{1,-1,3,7,-3\}$; $g=7$ with $c\in\{1,-1,3,5\}$.
- **Checks and predictions.**
  - (D1) the two identities for every $1\le v\le20000$ with $gv+c>0$: the first always; the second with the stated indicator, so it fails exactly for odd $v\le\tau/2$. (8) along the orbit of every $1\le x_0\le5000$ for 80 steps, stopping when a state is not positive or exceeds $10^{40}$: **predicted to hold at every index with $x_i$ even or $2x_i>\tau$**; the script counts the indices checked and any failure.
  - (D2) with RIGEL1's $Q$ unchanged, (8) for $3x-1$, $3x+5$ and $3x+7$ on the same orbits: predicted to fail at a positive share of indices (RIGEL1/03 §5 says (9) breaks at $x=3$). The share is not predicted.
  - (D3) the analogue of (11) for $g=3$: $Q_{3,c}(2v)$ equals the parity of the number of $j$ with $d_j=c$, lower part $2(v-3^jx_j)<3^jc$ in the units of $c$ (that is $2\sigma_j<3^j$ with $v-3^jx_j=c\sigma_j$) and $2x_{j+1}>\tau$; all $1\le v\le20000$, all $c$ of the domain.
  - (D4) the decoder of Proposition 5 for $3x-1$ with $Q_{3,-1}$ and the residue rows exchanged, on every start $8\le x<2^{14}$, every prefix as in Run 1 (R7): **predicted exact, with at most one bit per failure.** For $3x+5$ and $3x+7$ the same decoder with rows $(c,2c)\bmod3$: not predicted; the script reports the segments that fail and the largest level base at which one fails.
  - (D5) (8) does not determine the statistic. For $(g,c)=(3,1)$ and $(3,5)$ build $Q'$ by taking a pseudo-random bit at every integer that is neither $gv+c$ with $v$ odd nor $2(gv+c)$ with $v$ odd, and the forced value elsewhere. **Predicted:** $Q'$ satisfies (8) at every index of the same orbits, and differs from $Q_{g,c}$ on between 40% and 60% of the integers below 20000. Also: no integer below $10^5$ is of both forms, for every $(g,c)$ of the domain.

### Run 2 outcome — 2026-12-20 18:24

**Aborted after 5.9 s at (D3) by an assertion, at $c=-25$, $v=14$. The fault is in my script, not in the statement.** (D1) and (D2) had completed as predicted. Output up to the stop, four of the fifteen D1 lines shown:

```text
D1 (g, c) = (3, -25): identities PASS; odd v where the second identity has no flip: [9, 11]; (8) holds at all 172969 indices of the predicted domain; outside it 1042 indices, 1042 failures
D1 (g, c) = (3, -1): identities PASS; odd v where the second identity has no flip: []; (8) holds at all 400000 indices of the predicted domain; outside it 0 indices, 0 failures
D1 (g, c) = (3, 5): identities PASS; odd v where the second identity has no flip: []; (8) holds at all 400000 indices of the predicted domain; outside it 0 indices, 0 failures
D1 (g, c) = (5, -3): identities PASS; odd v where the second identity has no flip: [1]; (8) holds at all 372114 indices of the predicted domain; outside it 27886 indices, 27886 failures
D1: PASS for all 27 maps; (8) checked at 9108930 indices in all
D2 3x-1 with RIGEL1's Q unchanged: (8) fails at 327288 of 400000 indices (0.818)
D2 3x+5 with RIGEL1's Q unchanged: (8) fails at 187240 of 400000 indices (0.468)
D2 3x+7 with RIGEL1's Q unchanged: (8) fails at 116314 of 400000 indices (0.291)
AssertionError: (-25, 14)
```

The cause. The statement of (D3) ranges over all $j$, and it is right as written: $v=14$, $c=-25$ has $d_0=c$, $\sigma_0=0$, $x_1=13$, $2x_1=26>\tau=25$, one position, and $Q_{3,-25}(28)=1$. My loop stopped scanning when $x_j\le\tau$, which is the stopping rule for the numeral of $v$, not of $2v$. The numeral of $2v$ has prefixes $2x_j+ck_j$ with $k_j=[2\sigma_j\ge3^j]$, and the scan must run while that is above $\tau$. For $c>0$ the two rules agree, which is why the error shows only for negative $c$.

## Run 3 (Run 2 with the loop of (D3) corrected) — prerecorded 2026-12-20 18:24, before execution

- **Command.** `python3 dictionary.py`, the same file with one change: in (D3) the scan runs `while 2 * x + c * k > tau`, $k=[2\sigma\ge3^j]$. Domain, checks, predictions and limits as in Run 2.

### Run 3 outcome — 2026-12-20 18:26

**Completed, 7.7 s. Every prediction held.** (D1) and (D2) are identical to Run 2. Five of the fifteen D1 lines shown:

```text
D1 (g, c) = (3, -25): identities PASS; odd v where the second identity has no flip: [9, 11]; (8) holds at all 172969 indices of the predicted domain; outside it 1042 indices, 1042 failures
D1 (g, c) = (3, -1): identities PASS; odd v where the second identity has no flip: []; (8) holds at all 400000 indices of the predicted domain; outside it 0 indices, 0 failures
D1 (g, c) = (3, 5): identities PASS; odd v where the second identity has no flip: []; (8) holds at all 400000 indices of the predicted domain; outside it 0 indices, 0 failures
D1 (g, c) = (5, 1): identities PASS; odd v where the second identity has no flip: []; (8) holds at all 400000 indices of the predicted domain; outside it 0 indices, 0 failures
D1 (g, c) = (5, -3): identities PASS; odd v where the second identity has no flip: [1]; (8) holds at all 372114 indices of the predicted domain; outside it 27886 indices, 27886 failures
D1: PASS for all 27 maps; (8) checked at 9108930 indices in all
D2 3x-1 with RIGEL1's Q unchanged: (8) fails at 327288 of 400000 indices (0.818)
D2 3x+5 with RIGEL1's Q unchanged: (8) fails at 187240 of 400000 indices (0.468)
D2 3x+7 with RIGEL1's Q unchanged: (8) fails at 116314 of 400000 indices (0.291)
D3 analogue of (11) for g = 3, every c of the domain, v <= 20000: PASS
D4 decoder for 3x+1 with Q_(3,1): 25297 segments, 0 not recovered; failures 32921, bits read 21977
D4 decoder for 3x-1 with Q_(3,-1): 25320 segments, 0 not recovered; failures 32512, bits read 21832
D4 decoder for 3x+5 with Q_(3,5): 24922 segments, 0 not recovered; failures 31706, bits read 20605
D4 decoder for 3x+7 with Q_(3,7): 24951 segments, 169 not recovered; failures 30378, bits read 20139; every unrecovered segment visits a level of base at most 8192
D5 no integer below 10^5 is both g v + c and 2 (g v' + c) with v, v' odd, for every map of the domain: PASS
D5 (3, 1): a pseudo-random solution satisfies (8) at all 400000 indices and differs from Q_(3,1) on 0.493 of the integers below 20000: PASS
D5 (3, 5): a pseudo-random solution satisfies (8) at all 400000 indices and differs from Q_(3,5) on 0.508 of the integers below 20000: PASS
wall time 7.7 s
```

Reading.

1. **(D1)** The rule (8) holds for all 27 maps at every one of 9108930 indices of the predicted domain. The only failures are where predicted: an odd state with $2x_i\le\tau$, which needs $c\le-3$; for $(3,-25)$ these are orbits caught below 25, and for $(5,-3)$ the fixed point 1.
2. **(D2)** RIGEL1's own $Q$ fails for the controls at 82%, 47% and 29% of indices.
3. **(D4)** The decoder is exact for $3x-1$, as predicted, and also for $3x+5$, which I had not predicted. For $3x+7$, 169 of 24951 segments are not recovered. The line "base at most 8192" is uninformative, 8192 being the largest base in the range: the failures are at every scale. Cause, found after the run: for $c>0$ the two branches of the level map leave a gap $[(6B+c)/4,(6B+2c)/4)$, and the decoder cut the level at $3B/2$, below the gap. For $c=7$ the integer $3B/2+1$ is a native output of the upper branch and was read as lying above the cut. For $c=5$ no integer near the cut is an output, and for $c=\pm1$ the cut is right.
4. **(D5)** Two pseudo-random statistics satisfy (8) everywhere and agree with $Q_{g,c}$ on half the integers.

## Run 4 (the decoder with the cut in the gap; the letters on the cycles of the controls) — prerecorded 2026-12-20 18:26, before execution

- **Command.** `python3 decoder.py`. Limit: one run, 20 minutes, 4 GB.
- **(E1) Decoder with three zones**, for $c>0$ prime to 6. For a target $z$ of base $B$: low if $4z<6B+c$, high if $2z\ge3B+c$, gap otherwise. A native predecessor exists exactly when ($z$ low and $z\equiv c$) or ($z$ high and $z\equiv2c\pmod3$). Otherwise the step was a failure; a bit is read exactly when $z$ is odd, $z\equiv2c\pmod3$ and $2z<3B+c$. Domain: $c\in\{1,5,7,11,13,25\}$, every start $8\le x<2^{14}$, every prefix of the parse as before. **Prediction:** exact for every segment all of whose states have base at least $4c$, with at most one bit per failure. Segments visiting smaller bases are counted separately and not predicted.
- **(E2) Proposition 1 with the zones**, the same maps: every entry after a success and a failure, with base at least $4c$ on both sides, has no native predecessor. **Prediction:** none has.
- **(E3) The letters on cycles.** For $3x-1$: the cycles through 1, 5 and 17. For $3x+5$: every cycle met from a start below 20000. For $5x+1$: the cycles through 1, 13 and 17. For each, the word of $Q_{g,c}$ along the cycle. **Not predicted.** Why it is asked: RIGEL1/03 (14) is equivalent to a uniform bound on silent stretches, and a cycle whose letters are all zero would be an unbounded silent stretch for that map.

### Run 4 outcome — 2026-12-20 18:30

**Completed, 0.9 s. (E1) and (E2) held. (E3), not predicted, found silent cycles in every control.**

```text
E1 3x+1: 25297 segments with all bases >= 4: all recovered; failures 32921, bits 21977. Segments visiting a smaller base: 0, of which 0 not recovered
E2 3x+1: 10138 entries with both bases >= 4: none has a native predecessor
E1 3x+5: 24673 segments with all bases >= 20: all recovered; failures 29298, bits 19447. Segments visiting a smaller base: 249, of which 0 not recovered
E2 3x+5: 9898 entries with both bases >= 20: none has a native predecessor
E1 3x+7: 24835 segments with all bases >= 28: all recovered; failures 30083, bits 19921. Segments visiting a smaller base: 116, of which 0 not recovered
E2 3x+7: 9975 entries with both bases >= 28: none has a native predecessor
E1 3x+11: 24966 segments with all bases >= 44: all recovered; failures 30528, bits 20170. Segments visiting a smaller base: 154, of which 0 not recovered
E2 3x+11: 9930 entries with both bases >= 44: none has a native predecessor
E1 3x+13: 25291 segments with all bases >= 52: all recovered; failures 35827, bits 24333. Segments visiting a smaller base: 145, of which 0 not recovered
E2 3x+13: 10100 entries with both bases >= 52: none has a native predecessor
E1 3x+25: 24550 segments with all bases >= 100: all recovered; failures 30516, bits 20498. Segments visiting a smaller base: 367, of which 1 not recovered
E2 3x+25: 9839 entries with both bases >= 100: none has a native predecessor
E3 (3, 1) cycle through 1, length 2: parity word 10, Q word 00, nonzero letters 0, rule (8) around the cycle: True
E3 (3, -1) cycle through 1, length 1: parity word 1, Q word 0, nonzero letters 0, rule (8) around the cycle: True
E3 (3, -1) cycle through 5, length 3: parity word 110, Q word 000, nonzero letters 0, rule (8) around the cycle: True
E3 (3, -1) cycle through 17, length 11: parity word 11110111000, Q word 00000001100, nonzero letters 2, rule (8) around the cycle: True
E3 (3, 5) cycle through 1, length 3: parity word 100, Q word 000, nonzero letters 0, rule (8) around the cycle: True
E3 (3, 5) cycle through 5, length 2: parity word 10, Q word 00, nonzero letters 0, rule (8) around the cycle: True
E3 (3, 5) cycle through 19, length 5: parity word 11100, Q word 00000, nonzero letters 0, rule (8) around the cycle: True
E3 (3, 5) cycle through 23, length 5: parity word 11010, Q word 00001, nonzero letters 1, rule (8) around the cycle: True
E3 (3, 5) cycle through 187, length 27: parity word 111111011101101001011110000, Q word 000000100111000001000100100, nonzero letters 7, rule (8) around the cycle: True
E3 (3, 5) cycle through 347, length 27: parity word 111110011111010100011011010, Q word 000001001000001001110000001, nonzero letters 7, rule (8) around the cycle: True
E3 (5, 1) cycle through 1, length 5: parity word 11000, Q word 00000, nonzero letters 0, rule (8) around the cycle: True
E3 (5, 1) cycle through 13, length 7: parity word 1110000, Q word 0000010, nonzero letters 1, rule (8) around the cycle: True
E3 (5, 1) cycle through 17, length 7: parity word 1100100, Q word 0000000, nonzero letters 0, rule (8) around the cycle: True
wall time 0.9 s
```

Reading.

1. **(E1), (E2).** With the cut placed in the gap the decoder is exact for all six maps on every segment whose bases are at least $4c$, and no entry has a native predecessor. Below $4c$, one segment of $3x+25$ is not recovered; not predicted, not pursued.
2. **(E3).** $3x-1$: the cycle $5,7,10$ has the word $000$. $3x+5$: the cycle through 19 has $00000$. $5x+1$: the cycle through 17 has $0000000$. On each of them the rule (8) holds, with every letter zero. So for these three maps a silent stretch has no bound at all. The cycles with non-zero letters carry few: 2 of 11, 1 of 5, 7 of 27 twice, 1 of 7.

## Run 5 (the remaining objects of RIGEL1/03 §§5–6 for the controls) — prerecorded 2026-12-20 18:30, before execution

- **Command.** `python3 controls.py`. Limit: one run, 20 minutes, 4 GB.
- **Domain.** $3x+c$ for $c\in\{-1,5,7\}$ with $Q_{3,c}$.
- **Checks.** (F1) $T_{3,c}$ is injective on each $D^c_e=\{v:Q_{3,c}(2v)=e\}$, $1\le v<2^{17}$ (for $c=-1$ all $v$; the maps with $c>0$ all $v$), and at every $z<10^5$ with two positive predecessors the two lie in different sets. (F2) the silent test (10) with $Q_{3,c}$, both directions, as in Run 1 (R4), with "above two" replaced by "above $|c|+1$". (F3) the bound (13) with $2^{L-s}$ replaced by $(2^L+|c|)2^{-s}$ in its first term, $L\le12$, all $s\le L$.
- **Prediction.** All pass.

### Run 5 outcome — 2026-12-20 18:30

**Completed, 0.8 s. All pass on the first execution.**

```text
3x-1: F1 injective on both sets, 33333 mergers separated; F2 28371 forward segments, 7181 walk outputs; F3 largest count / bound 0.481: PASS
3x+5: F1 injective on both sets, 33332 mergers separated; F2 33406 forward segments, 9671 walk outputs; F3 largest count / bound 0.525: PASS
3x+7: F1 injective on both sets, 33332 mergers separated; F2 34303 forward segments, 10581 walk outputs; F3 largest count / bound 0.519: PASS
wall time 0.8 s
```

## Run 6 (review of RIGEL1/04 (6), (7), (10), (13)–(17)) — prerecorded 2026-12-20 18:32, before execution

- **Purpose.** RIGEL1/04 appeared during this wave and asks for a check of its §§3–6, "especially (7), the matching bijection and (13)–(17)". Read at commit `a5a9c8b2`, blob `85d3bdf2`, while its author was still working. Written from the text of §§4–6; RIGEL1's programs and run record unread.
- **Command.** `python3 review4.py`. Limit: one run, 25 minutes, 4 GB. Exact integers and rationals, except the root of (16), which is found in floating point.
- **(G1) Actual integers.** For $u\in\{6,8,10,12\}$, $n=\lceil u\log_23\rceil$, $L=2n+10$ and each $a\in\{-1,1,5,7\}$: every parity word of length $n+1$ with odd start, odd endpoint and $u$ odd steps, lifted to its one integer in $[2^L-2^{n+1},2^L)$. Checks: the growth bits $h_i$ of the actual path equal (10); for paths starting odd the number of targets with $2z\equiv a\pmod3$ equals $u+\sum\lfloor s_i/2\rfloor$, (6); the path satisfies the non-empty-visit protocol (my parser) exactly when every site is a success, a down site or an up site preceded by a single success ("Parsing"); on those paths my decoder of Run 4 recovers the path and the number of bits it reads equals $\sum h_i[s_i\ne h_i]=K-\#\{h_i=s_i=1\}$, (7), and $K=e$.
- **(G2) The count.** A dynamic programme over the sites, written from the three site types and independent of the matching formula, gives the number of legal schedules and the totals of $H$ and of $M$. Checks: it equals the count of (G1) for the four small $u$ and each $a$; it equals $\sum W(f,i,j)$ of (13) and the total of (14) exactly, for $u=32,306,512$, with $A$ and $D$ read off the word (10); the three rates of the table for those $u$, truncated to seven decimals: $M/n$ over all weak compositions by (11), $M/n$ and $H/n$ on the conditional population.
- **(G3) The limit.** The root of (16) and $\rho$ of (17) in floating point: inside the interval (12).
- **(G4) The range of costs** (Proposition 4): the set of values of $H$ over legal schedules, from the dynamic programme, for every $17\le u\le60$ and for $u=306$: equal to $\{0,\dots,e\}$ whenever $u-e-1\ge\lceil e/2\rceil+1$.
- **(G5)** (6) for arbitrary starts: $u\le M\le u+\lfloor e/2\rfloor+1$ on the first 60 steps from every start $1\le x_0\le5000$, $a\in\{-1,1,5\}$.
- **Prediction.** All pass, the table values included.
- **Not checked.** RIGEL1/04 §3, the multiplier-five rows, the retention remark and the asymptotic upper rate of §5.

### Run 6 outcome — 2026-12-20 18:34

**Completed, 11.8 s. Every check passed on the first execution, and the nine table values of RIGEL1/04 §6 for multiplier three are reproduced to seven decimals.**

```text
G1 u = 6, n = 10: growth word (10), (6), the parsing rule, the decoder and (7) on every word, a = -1, 1, 5, 7; legal paths 16, total H 30, the same for the four maps and equal to the dynamic programme: PASS
G1 u = 8, n = 13: growth word (10), (6), the parsing rule, the decoder and (7) on every word, a = -1, 1, 5, 7; legal paths 55, total H 128, the same for the four maps and equal to the dynamic programme: PASS
G1 u = 10, n = 16: growth word (10), (6), the parsing rule, the decoder and (7) on every word, a = -1, 1, 5, 7; legal paths 204, total H 601, the same for the four maps and equal to the dynamic programme: PASS
G1 u = 12, n = 20: growth word (10), (6), the parsing rule, the decoder and (7) on every word, a = -1, 1, 5, 7; legal paths 1119, total H 4408, the same for the four maps and equal to the dynamic programme: PASS
G2 u = 32, n = 51: A = 7, D = 5; schedules 31 bits; (13) and (14) equal the dynamic programme exactly; M/n all 0.7267637, M/n conditional 0.6979403, H/n conditional 0.1980715
G2 u = 306, n = 485: A = 75, D = 51; schedules 319 bits; (13) and (14) equal the dynamic programme exactly; M/n all 0.7302341, M/n conditional 0.7037353, H/n conditional 0.2035595
G2 u = 512, n = 812: A = 126, D = 86; schedules 537 bits; (13) and (14) equal the dynamic programme exactly; M/n all 0.7301039, M/n conditional 0.7037019, H/n conditional 0.2040221
G3 root q = 0.2076610, rho = 0.2041151: inside (12): PASS
G4 the values of H are exactly 0..e whenever u - e - 1 >= ceil(e/2) + 1, for u = 17..60 and u = 306: PASS
G5 u <= M <= u + floor(e/2) + 1 on 60 steps from every start up to 5000, a = -1, 1, 5: PASS
wall time 11.8 s
```

The count for $u=306$ has 319 bits, the figure RIGEL1/04 gives for the fixed-length rank. The finite rates $0.1980715$, $0.2035595$, $0.2040221$ approach the root value $0.2041151$.

## Run 7 (the decoder at bases between $2c$ and $4c$) — prerecorded 2026-12-20 18:37, before execution

- **Purpose.** Proposition 2.4 of VEGA1/05 is proved for bases at least $2c$; Run 4 tested bases at least $4c$ and left one unrecovered segment of $3x+25$ at a smaller base unexamined.
- **Command.** `python3 seam.py`. Limit: one run, 10 minutes, 2 GB. The parser, the zones and the decoder are those of `decoder.py`, copied unchanged.
- **Domain.** $c\in\{5,7,11,13,25\}$, every start $8\le x<2^{14}$, every prefix of the parse.
- **Prediction.** Every segment all of whose bases are at least $2c$ is recovered, and no entry with both bases at least $2c$ has a native predecessor. The script lists every unrecovered segment with its smallest base; all of those are predicted to have a base below $2c$.

### Run 7 outcome — 2026-12-20 18:37

**Completed, 0.6 s. The prediction held.** The one unrecovered segment, for $3x+25$ from the start 9, has smallest base 8.

```text
3x+5: 24877 segments with all bases >= 10, 0 not recovered; 10021 entries with both bases >= 10, 0 with a native predecessor; unrecovered segments (start, events, smallest base): []
3x+7: 24928 segments with all bases >= 14, 0 not recovered; 10012 entries with both bases >= 14, 0 with a native predecessor; unrecovered segments (start, events, smallest base): []
3x+11: 25042 segments with all bases >= 22, 0 not recovered; 9986 entries with both bases >= 22, 0 with a native predecessor; unrecovered segments (start, events, smallest base): []
3x+13: 25365 segments with all bases >= 26, 0 not recovered; 10153 entries with both bases >= 26, 0 with a native predecessor; unrecovered segments (start, events, smallest base): []
3x+25: 24669 segments with all bases >= 50, 0 not recovered; 9901 entries with both bases >= 50, 0 with a native predecessor; unrecovered segments (start, events, smallest base): [(9, 2, 8)]
wall time 0.6 s
```
