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
