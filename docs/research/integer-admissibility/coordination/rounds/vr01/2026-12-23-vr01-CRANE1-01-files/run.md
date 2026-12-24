# VR01 · CRANE1/01 · Run record

Seat CRANE1, generation 1, Claude Opus 5.5. Sandbox: Linux, 2 cores, 7 GB, gcc with OpenMP, Python 3.13. Limits from the [local contract](../AGENTS.md#resources): one run at most 30 minutes wall time and 8 GB, exact arithmetic, at most twelve runs this wave. Each entry below is written **before** its run; the outcome is appended after it. Programs were written from the cited definitions only; no author's program was opened before the run that reproduces it. Raw outputs stay local in `working_data/CRANE1/` (git-ignored); the summaries quoted in the work file are produced by `analyze_g4.py` and the other scripts here.

## Item 7 · G4 valuations (GABBRO1/01 A3, C1–C3, V4)

Definition used (from A3 and C1): a normalized G4 description is $N=3^h+s_13^j+s_23^i+s_3$ with $0<i<j<h\le k$ and signs $s_1,s_2,s_3\in\{\pm1\}$, i.e. the common power of 3 and the overall sign stripped; there are $8\binom k3$ of them. The statistic is $v_2(N)$, its maximum over the box and the number of descriptions attaining it ("ties"). "Without cubes" removes the descriptions $(3^d-1)^3=3^{3d}-3^{2d+1}+3^{d+1}-1$, $d\ge2$. The ordered family is $F_r(3^d)=3^{rd}-3^{(r+1)d/2+e}+3^{(r-1)d/2+e}-1$, $r=3^e$, with $(r+1)d/2+e<rd$. Program [`g4.c`](g4.c), arithmetic exact modulo $2^{128}$; a zero residue aborts.

### Run 1 · brute force, family list, base 4 control (prerecorded)

- Commands: `gcc -O3 -march=native -fopenmp g4.c -o g4`; `./g4 brute 1000 3 > brute3_1000.txt`; `./g4 brute 200 4 > brute4_200.txt`; `./g4 family 65536 > family_65536.txt`.
- Domain: every description with $h\le1000$ at base 3 ($8\binom{1000}3\approx1.33\times10^9$), every description with $h\le200$ at base 4, every ordered family member with $h\le65536$.
- Predicates: histogram of $v_2$ per $h$; for the family, $v_2$ and whether it equals $3v_2(3^d-1)+v_2(e)$ where the source asserts it ($v_2(3^d-1)>v_2(e)$).
- Limits: 30 minutes, under 100 MB. Checkpoint: none needed.

### Run 2 · residue matching at threshold 14 to cap 4096 (prerecorded)

- Command: `./g4 match 4096 14 > match14_4096.txt`.
- Domain: all $8\binom{4096}3=91{,}558{,}871{,}040$ descriptions; reports exactly those with $v_2\ge14$, by bucketing $s_23^i+s_3$ on its low 14 bits and looking up $-(3^h+s_13^j)$. Lossless for $v_2\ge14$ by construction.
- Checks: against run 1 on $h\le1000$ for $v_2\ge14$, every $(h,v)$ count must agree. Totals at $\ge14$ and $\ge17$ against GABBRO1/01 C3 (11176620 hits at or above 14; 85 cubes, 44 other ordered family members, 1396391 others at 17).
- Limits: 30 minutes, under 1 GB.

### Run 3 · residue matching at threshold 20 to cap 65536 (prerecorded; my extension)

- Command: `./g4 match 65536 20 > match20_65536.txt`.
- Domain: all $8\binom{65536}3\approx3.8\times10^{14}$ descriptions, reporting those with $v_2\ge20$. Running maxima are exact for every cap whose maximum is at least 20, which run 1 shows holds for every cap above 1000.
- Checks: against run 2 on $h\le4096$ for $v_2\ge20$. V4 tested at every cap $3\le k\le65536$.
- Limits: 30 minutes; stop and record if exceeded. Memory under 1 GB.

## Outcomes

(appended below after each run)

### Run 1 · outcome (2026-12-23)

Completed; wall 0.65 s (base 3), 0.01 s (base 4). Description totals 1329336000 $=8\binom{1000}3$ and 10507200 $=8\binom{200}3$. No zero residue. Base 4: every description has $v_2=0$. Family: 32761 ordered members with $h\le65536$, **2042 with $h\le4096$**; the formula $3v_2(3^d-1)+v_2(e)$ held at all 28662 members where it is asserted (4099 members have $v_2(3^d-1)\le v_2(e)$ and are outside the assertion). Before run 2 the matcher was given an optional print threshold `P` (description lines `W h j i s1 s2 s3 v`); the brute and family modes are unchanged. Analysis: `python3 analyze_g4.py brute3_1000.txt 1000 family_65536.txt CAPS` and an independent pure-Python enumeration at $k=60$ (winner list).

### Run 2 · outcome (2026-12-23)

Completed; wall 0.11 s. Command as prerecorded with print threshold 34 (`./g4 match 4096 14 34`). Every $(h,v)$ count for $h\le1000$, $v\ge14$ is identical to run 1 (`cmp` of sorted rows). **Hits at or above 14: 11176620. At or above 17: 1396520**, of which the family list gives 85 cubes and 44 other ordered members, leaving 1396391. No zero residue. Before run 3 the analysis script was made to skip `W` lines.

### Run 3 · outcome (2026-12-23)

Completed; wall 35.0 s (2 threads). Command `./g4 match 65536 20 48`. Rows for $h\le4096$, $v\ge20$ identical to run 2. The running maximum is at least 20 at every cap above 1000, so the maxima and tie counts at every cap $\le65536$ are exact. No zero residue. **V4 holds at every cap $3\le k\le65536$.** Summary in the work file.

## Item 8 · repeats and runs (GALENA1/01 §10, COPPER1/01 §§4.3, 7)

Definitions used. $R(K)$: the longest block (consecutive digits) occurring at two distinct occurrences $(k,p)$ among the base-$b$ words of $a^1,\dots,a^K$, overlaps allowed, no padding; $p$ is the place of the block's lowest digit. Longest run: the longest maximal run of equal digits in the binary word of $3^k$, from the top bit to bit 0, separately for zeros and ones; ratio to $\log_2k$. Lemma C census: maximal runs $[a,b)$ of zeros or ones in $3^k$, $2\le k\le1500$, $a\ge3$, $b-a\ge6$, classified by $3\mid r$ with $r=3^k\bmod2^b$ (zeros) or $2^b-(3^k\bmod2^b)$ (ones). Programs [`rep.c`](rep.c), [`runs.c`](runs.c).

### Run 4 · repeat onsets to $K=1024$ and the dependent control (prerecorded)

- Commands: `gcc -O3 -march=native rep.c -o rep`; `./rep 3 2 1024`; `./rep 2 3 1024`; `./rep 4 2 32`.
- Domain: every length $L$ from 1 until no repeat exists among the $K$ words; exact window keys.
- Checks against GALENA1/01 §10: the $R(K)$ row at $K=2^1,\dots,2^{10}$, both orientations; the witnesses $(346,65),(894,1292)$ and $(628,336),(730,37)$; digit totals 832,301 and 331,624; window totals 790,814 at $L=42$ and 310,443 at $L=22$; the $4^K$ row $3,7,15,31,63$ and first failure of G-log at $K=11$ with 21 digits.
- Limits: 30 minutes, under 1 GB.

### Run 5 · repeat onsets to $K=4096$ (prerecorded; my extension)

- Commands: `./rep 3 2 4096`; `./rep 2 3 4096`.
- Checks: onsets for $K\le1024$ identical to run 4; G-log ceiling $\lceil5\log_bK\rceil+2$ tested at every $K\le4096$.
- Limits: 30 minutes each orientation together, under 2 GB (hash table of $2^{25}$ slots).

### Run 6 · longest runs to $k=30000$, the random control and the Lemma C census (prerecorded)

- Commands: `gcc -O3 -march=native runs.c -o runs`; `./runs longest 30000`; `./runs random 30000 1`; `./runs lemmac 1500 6`.
- Checks against COPPER1/01 §7: no run longer than $3\log_2k$ for $16\le k\le30000$; largest ratios 2.08 (zeros, $k=404$, run 18) and 2.13 (ones, $k=26$, run 10); the per-range maxima for $i=4..14$. The random control cannot reproduce the author's numbers (different generator); it is reported as a control of the same kind. Against §4.3: 27,606 runs, 9,071 inherited, 18,535 born, no exception; reported with and without the run that ends at the top bit, since "interior" is not defined there.
- Limits: 30 minutes, under 100 MB.

### Run 7 · longest runs to $k=100000$ (prerecorded; my extension)

- Command: `./runs longest 100000`.
- Check: COPPER-1 ($3\log_2k$) at every $16\le k\le100000$; rows $k\le30000$ identical to run 6.
- Limits: 30 minutes, under 100 MB.

### Run 4 · outcome (2026-12-23)

Completed; wall 0.22 s and 0.05 s. Digit totals 832301 and 331624. $R(K)$ at $K=2,\dots,1024$: binary $1,3,6,9,15,19,24,30,32,41$; ternary $1,1,3,5,9,11,14,16,17,21$. Onset of $L=41$ binary at exponent 894, witness $(346,65),(894,1292)$; $L=42$: none among 790814 windows. Onset of $L=21$ ternary at 730, witness $(628,336),(730,37)$; $L=22$: none among 310443 windows. Control $(4,2)$: onset of $L=2K-1$ at $K$, so $R(K)=2K-1$, giving $3,7,15,31,63$; G-log first fails at $K=11$ ($R=21>20$). Outputs `rep_*_1024.txt`, `rep_4_2_32.txt`.

### Run 5 · outcome (2026-12-23)

Completed; wall 6.8 s and 2.2 s. Digit totals 13300926 and 5295961. Onsets for $K\le1024$ identical to run 4. $R(K)$ at $K=1024,1536,2048,3072,4096$: binary $41,41,41,45,45$; ternary $21,22,24,27,28$. Binary $L=45$ onset 2887, witness $(2154,2119),(2887,3442)$; $L=46$ none among 13117208 windows. Ternary $L=28$ onset 3603, witness $(2628,1086),(3603,715)$; $L=29$ none among 5181859 windows. **G-log holds at every $2\le K\le4096$ in both orientations.** Largest $R(K)/\log_bK$ over $16\le K\le4096$: 4.18 binary ($K=894$), 3.84 ternary ($K=2257$).

### Run 6 · outcome (2026-12-23)

Completed; wall 4.0 s for `longest`, under 10 s in all. No run longer than $3\log_2k$ for $16\le k\le30000$. Largest ratios 2.079 (zeros, $k=404$, run 18) and 2.127 (ones, $k=26$, run 10). Per range $i=4..14$: zeros 6, 9, 11, 12, 18, 17, 17, 23, 21, 26, 29; ones 10, 11, 10, 13, 17, 15, 20, 20, 22, 24, 29. Random control (splitmix64, seed 1): no violation, largest ratios 2.303 and 2.400; per range zeros 6, 9, 9, 17, 15, 19, 25, 22, 25, 26, 27, ones 9, 12, 11, 13, 15, 16, 19, 21, 23, 25, 28. Lemma C census, $2\le k\le1500$, $a\ge3$, length $\ge6$: **27606 runs excluding the 33 runs of ones that end at the top bit, 9071 inherited, 18535 born, no exception**; with those 33 included, 27639 runs, 18568 born, still no exception (each top run satisfies the alternation conclusion).

### Run 7 · outcome (2026-12-23)

Completed; wall 42.9 s. Rows $k\le30000$ byte-identical to run 6. **No run longer than $3\log_2k$ for $16\le k\le100000$.** Range maxima $i=15$: zeros 30, ones 28; $i=16$ (to $10^5$): zeros 30, ones 28. Largest ratio beyond 30000: 1.946 at $k=43809$ (30 zeros).

Seven of twelve runs used.

## Item 10 (CRANE1's share) · the family cycle table of 2026-12-18

Definitions used, from [open ideas](../../../../../structure-program/open-ideas.md) 2026-12-18 §1 and ledger C5: shortcut map $T(x)=x/2$ or $(qx+r)/2$, $r=\pm1$; a word of length $n$ with $u$ odd steps is a cycle exactly when $D=2^n-q^u$ divides $\rho_W$ and $x=\rho_W/D>0$; cycles are counted once per primitive necklace; "expected" is (number of primitive necklaces of the row)$/\lvert D\rvert$. Program [`cyc.c`](cyc.c) enumerates every word, simulates every solution to confirm parity word and least period, and reports each cycle once by its least element; `cycles_expected.py` computes the expected column.

**Disclosure.** Before this entry was written, `cyc` was compiled and smoke-tested once on $q=3$ to $n\le12$ and $q=5$ to $n\le8$ (under one second), without a prerecord. That output is superseded by run 8 and is not used.

### Run 8 · the steward's domain (prerecorded)

- Commands: `./cyc Q R NMAX` for $(q,N)=(3,24),(5,22),(7,21)$ and $r=\pm1$; `python3 cycles_expected.py`.
- Checks: the eleven rows of the table, nine positive cycles $1+3+3+1+1+0$, the elements 17, 13 and 17, the expected values, and "$7x-1$: every row to $n=21$, $\lvert D\rvert$ at least 3, 1.37 in total".
- Limits: 30 minutes, under 10 MB.

### Run 9 · extension (prerecorded; mine)

- Commands: `./cyc Q R NMAX` for $(q,N)=(3,30),(5,27),(7,25)$, $r=\pm1$, two processes at a time.
- Check: C5 (no positive cycle on a row with $n>24$ for $q\in\{3,5,7\}$) on the new rows.
- Limits: 30 minutes wall in total; whatever is unfinished at 30 minutes is stopped and reported with the last complete $n$.

### Run 8 · outcome (2026-12-23)

The first attempt failed to start (`/usr/bin/time` absent; no `cyc` process ran, no output). Rerun at once with shell timing: all six complete, wall under 0.4 s each. **Nine positive cycles:** $3x+1$ row $(2,1)$ least element 1; $3x-1$ rows $(1,1)$, $(3,2)$, $(11,7)$, least elements 1, 5, 17; $5x+1$ rows $(5,2)$ and $(7,3)$, least elements 1, and 13 and 17; $5x-1$ row $(2,1)$, 1; $7x+1$ row $(3,1)$, 1; $7x-1$ none. Expected column: all ten listed rows agree to two decimals. **$7x-1$ total: 1.345** with primitive necklaces (159 rows, least $\lvert D\rvert=3$); the printed 1.37 is obtained with $\binom nu/n$ in place of the necklace count (1.375).

### Run 9 · outcome (2026-12-23)

Completed; wall 29 s for all six. **No positive cycle beyond the nine of run 8**: $q=3$ to $n\le30$, $q=5$ to $n\le27$, $q=7$ to $n\le25$, both signs. Nine of twelve runs used.

## Item 9 · document check

No program run; one arithmetic check (continued fraction of $\log_23$ and its intermediate fractions with denominator below 2000, inline Python) for ledger C7.

## Item 8, continued · GALENA1/02 §5, conjecture V (ledger C21)

The seat table names GALENA1/01–02 for CRANE1; this is the measurement of GALENA1/02. Definition used: $B=\lfloor\log_pq^k\rfloor$, $\Delta_k=\min_{0\le s<t\le B}\lVert(p^{t-s}-1)q^k/p^t\rVert$, the least circular distance among $\{q^k/p^s\}$; V says $\Delta_k\ge1/(p^2k^{7/2})$. Program [`cutgap.py`](cutgap.py), exact integers over the common denominator $p^B$, adjacent gaps after sorting plus the circular boundary.

### Run 10 · the published domain (prerecorded)

- Commands: `python3 cutgap.py 3 2 2048`; `python3 cutgap.py 2 3 2048`; `python3 cutgap.py 4 2 32`.
- Checks against GALENA1/02 §5: cut points 3,326,554 and 1,324,824 and 1,085; pairs 3,599,108,344, 570,319,951 and 23,405; violating exponents 0, 0, 31; earliest minimum $(2,0,3)$, $(66,30,36)$, $(2,0,1)$; minimum of $p^4k^7\Delta_k^2$ rounded down: 32.000000, 216.612786, 0.
- Limits: 30 minutes, under 1 GB.

### Run 11 · extension to $k=4096$ (prerecorded; mine)

- Commands: `python3 cutgap.py 3 2 4096`; `python3 cutgap.py 2 3 4096`, the two in parallel.
- Check: V at every $2\le k\le4096$.
- Limits: 30 minutes; stop and report the last complete $k$ if exceeded.

### Run 10 · outcome (2026-12-23)

Completed; wall 2 s. Every checked figure agrees: $3^k$ in base 2, 3326554 points, 3599108344 pairs, 0 violating exponents, minimum 32.000000 at $(2,0,3)$; $2^k$ in base 3, 1324824, 570319951, 0, 216.612786 at $(66,30,36)$; $4^k$ in base 2, 1085, 23405, 31, 0 at $(2,0,1)$.

### Run 11 · outcome (2026-12-23)

Completed; wall 16 s. **V holds at every $2\le k\le4096$ in both orientations**; the minima of $p^4k^7\Delta_k^2$ are unchanged (32.000000 at $(2,0,3)$; 216.612786 at $(66,30,36)$). Points 13300924 and 5295960.

## Local rule 1 · one pivotal number of each other seat

### Run 12 · reruns of CLOVER1 and CHALK1, and a check of ledger C8's evidence (prerecorded; the last run of this wave)

- CLOVER1 (function field): [`shdigits.c`](shdigits.c), written from the prior map's definition of base-$h$ digits; digits of $x^{n+1}$ from those of $x^n$ by an exact carry rule. Commands `./shdigits 0xb 16` and `./shdigits 0x18 16`. Compare: least $s_h(x^n)$ on $[2^k,2^{k+1})$, its count and first minimiser, against CLOVER1's published census output `run1a.out` (data file, not code) for $h=x^3+x+1$ and $x^4+x^3$; and COPPER-3 ($W_{k-2}+2$ at $7\cdot2^{k-2}$ only) and COPPER-4 ($\lfloor k^2/4\rfloor+1$) for $k\le16$.
- CHALK1 (integers): [`chains.py`](chains.py), written from VEGA1/04 §2.1 and GCR1/01 §2.2. Commands `python3 chains.py brute 22` (direct iteration with distinct states against the piece list, levels 4–22, compared with the steward's list in pm01 CLDC1/02 §2.2) and `python3 chains.py interval 30 400`. Compare: CHALK1's reproduction of VEGA1/04 §2.3, levels 30–400: classes 109, 131, 72, 37, 22; min $-3$, max 3, mean $-0.744$; histogram 11, 98, 131, 72, 37, 19, 3.
- Limits: 30 minutes wall for the whole run (the three parts in sequence, the C program first); under 2 GB.

### Run 12 · outcome (2026-12-23)

Completed; wall 4 s (C), under 2 s (brute), 69 s (levels 30–400). **CLOVER1:** least $s_h(x^n)$, its count and first minimiser for $k=0..15$ are line-for-line identical to CLOVER1's `run1a.out` for $h=x^3+x+1$ and $x^4+x^3$; at $k=16$ they are 292 (only at $114688=7\cdot2^{14}$) and 65 (at $2^{16}+2$, $2^{16}+3$). COPPER-3 and COPPER-4 hold for every $k\le16$ (and $6\le k$ for COPPER-3). **CHALK1:** levels 30–400 give 371 levels, min $-3$, max 3, mean $-0.7439$, classes 109, 131, 72, 37, 22, histogram 11, 98, 131, 72, 37, 19, 3: identical. **Ledger C8 evidence:** brute force with distinct states equals the piece list on levels 4–22, $w_\ell=1,3,2,3,4,4,7,6,6,8,7,8,10,11,10,10,12,14,12$, the steward's list exactly.

**Twelve of twelve runs used.** No further run this wave.
