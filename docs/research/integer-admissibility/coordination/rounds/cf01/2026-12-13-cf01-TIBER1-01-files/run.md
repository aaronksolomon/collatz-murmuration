# TIBER1/01 run record

All runs: carry-free model, $m=x^2+x+1$ over $\mathbb F_2[x]$, exact arithmetic on bit vectors. Sandbox: Linux, 2 cores, Python 3 and gcc. Each entry is written before its run and the outcome is appended after. Outputs are candidate evidence until Codex reproduces them.

## Run 1 — import check K1–K3 and small rows (registered 2026-12-13, before running)

- **Purpose.** Independent check of the imports and of the objects of the direction.
- **Command.** `python3 -I check_imports.py > out-run1.txt`
- **Domain and predicates.**
  1. Word formula: for 2000 pseudo-random words of length at most 40 (seed 1) and random $f$ of degree at most 30, compare $x^nT_W(f)$, computed by applying the two branches formally, with $m^uf+\rho_W$.
  2. K1: $T(xg+\varepsilon)=m^\varepsilon g+\varepsilon t$ for every $f$ of degree at most 12.
  3. K2 and row counts: for every row $u\le 9$ with $n=2u$, enumerate all $\binom{2u}{u}$ rooted words and count those with $D_W\mid\rho_W$ ($Z(u)$); also the number of words with $\rho_W\equiv0\pmod t$.
  4. K3: for $1\le u\le 300$ test $D\mid\rho$ for $W=1^u0^u$; for $u=2^k\le 256$ follow the orbit of $t^{u-2}$ and compare its parity word with $1^u0^u$.
  5. Cycle identity $tG_0+t^2G_1=ux$ on every cycle found in item 3 for $u\le 8$.
- **Limits.** Under 5 minutes, under 1 GB.
- **Outcome (2026-12-13).** Completed in 2.4 s. Output in [`out-run1.txt`](out-run1.txt). All five items pass. $Z(u)=0,4,0,12,0,4,0,92,0$ for $u=1,\dots,9$, agreeing with K4 on these rows; $t\mid\rho_W$ for every word on even rows and for no word on odd rows; $1^u0^u$ closes for $u\le300$ exactly at $u=2,4,\dots,256$.

## Run 2 — census of cycles by least element, degree at most 14 (registered 2026-12-13, before running)

- **Purpose.** Theorem 1 of the work file bounds the least degree on a cycle with $v_2(u)=k$ by $2^k-2$, and a least element is odd. So every cycle with $v_2(u)\le4$ has a least element among the $2^{14}$ odd polynomials of degree at most 14. This run follows each of them.
- **Command.** `gcc -O3 -march=native -o USER_HOME/tiber1/least least.c && USER_HOME/tiber1/least 14 1500 > out-run2.txt` (the binary is built outside the repository)
- **Domain.** Every $f$ with $f(0)=1$ and $\deg f\le14$ (16384 starts), under $T_m$, $m=x^2+x+1$.
- **Procedure.** From each start apply the accelerated map on odd polynomials, $g\mapsto(mg+1)/x^{v}$ with $v=v_x(mg+1)$, which is one odd step and $v-1$ even steps. Stop at the first of: (a) $\deg g<\deg f$: the start is not a least element of a cycle; (b) $g=f$: a cycle, recorded with $u$, $n$, the number $N$ of elements of least degree and the largest degree, and reported once from its numerically smallest least element; (c) Brent's cycle detection finds a period without returning to $f$: the start is preperiodic; (d) the step cap. Caps rise by passes, $10^6$, $10^7$, $10^8$, $10^9$, $10^{10}$ accelerated steps per start, over the starts still unresolved, until the wall limit.
- **Predicate reported.** The full list of cycles with least degree at most 14, their rows $u$, and every unresolved start with the steps and degree reached.
- **Limits.** 1500 s wall (checked by the program), one core, under 1 GB. Exact arithmetic on 64-bit words; a start whose state would exceed $2^{22}$ bits is reported unresolved.
- **Pilot and defect (2026-12-13).** Before the full run the program was started on the subdomains $\deg f\le2$ and $\deg f\le6$ (`least 2 60`, `least 6 60`). Degree at most 2 resolved at once: cycles from $1$ ($u=2$) and from $t^2$ ($u=4$). Degree at most 6 printed eight cycles ($u=2,4$, five with $u=8$, one with $u=16$) and left **two starts unresolved after $10^6$ accelerated steps**. The wall limit was tested only between starts, so the pass with cap $10^7$ and above ran on; the process was stopped by hand after about two minutes and printed no summary. The eight cycle lines are kept in the work file as pilot output. The full run is deferred until the two long orbits are understood (run 3).

## Run 3 — the two long orbits of degree at most 6 (registered 2026-12-13, before running)

- **Purpose.** Identify the odd starts of degree at most 6 that neither descend below their own degree, nor return, nor become periodic within $10^6$ accelerated steps, and look at how their degree grows.
- **Command.** `python3 -I long_orbits.py > out-run3.txt`
- **Domain.** The 64 odd polynomials of degree at most 6. For each, the same stopping rules as run 2 with cap $2\cdot10^5$ accelerated steps. For each start that reaches the cap: the degree after $2^i$ accelerated steps and the running minimum degree, $i\le17$, and the first 60 values of $v=v_x(mg+1)$.
- **Limits.** Under 10 minutes, under 1 GB.
- **Outcome (2026-12-13).** Completed in 1.8 s. Output in [`out-run3.txt`](out-run3.txt). Of the 64 starts: 34 descend, 14 return to themselves, 14 are preperiodic, 2 reach the cap. The two are $x^6+x^2+x+1$ (`0x47`) and its image under the accelerated map, $x^6+x^5+x^4+x^2+1$ (`0x75`), so there is **one long orbit**. Its degree grows steadily: $401,\,1369,\,5440,\,21801,\,43449$ after $2^{10},2^{12},2^{14},2^{16},2^{17}$ odd steps, about one third of a degree per odd step. It never returns below degree 6 in the range run.

## Run 4 — structure probe of the long orbit (registered 2026-12-13, before running)

- **Purpose.** Look for a closed form or self-similar structure in the orbit of $f_\ast=x^6+x^2+x+1$ that would prove it is not periodic.
- **Command.** `python3 -I probe_orbit.py > out-run4.txt`
- **Domain.** The orbit of $f_\ast$ for $2^{16}$ odd steps. Reported: frequency of each $v$; at odd-step counts $c=2^a$ and $c=3\cdot2^a$ the degree, Hamming weight, $t$-adic and $m$-adic valuations; the same orbit statistics for the first 200 odd starts of degree 15 to 40 that survive $2\cdot10^4$ odd steps without descending, returning or cycling (to see whether long orbits are rare and whether they share the growth rate).
- **Limits.** Under 10 minutes, under 1 GB.
- **Outcome (2026-12-13).** Completed in 3.7 s. Output in [`out-run4.txt`](out-run4.txt). On the orbit of $f_\ast$ over $2^{16}$ odd steps: $v$ takes only the values $1,\dots,6$, with counts $42151,13133,4418,1886,3626,322$; mean $v=1.6674$; degree $21801$ after $109277$ steps of $T$, a slope of $0.1995$ per step. No closed form was found at $c=2^a$ or $3\cdot2^a$; the $t$-adic valuation stays between 0 and 4. Of $2\cdot10^5$ random odd starts of degree 15 to 40, 39 survive $2\cdot10^4$ odd steps, with degrees then between 691 and 7760.

## Run 2 (revised before running, 2026-12-13) — census by least element, degree at most 14

Run 2 as first registered was not executed on its full domain. It is replaced by this entry, which fixes the wall-limit defect and adds a way to tell long orbits apart.

- **Command.** `gcc -O3 -march=native -o USER_HOME/tiber1/census census.c && USER_HOME/tiber1/census census 14 300000 1200 > out-run2.txt` (binary outside the repository).
- **Domain.** Every $f$ with $f(0)=1$, $\deg f\le14$: 16384 starts.
- **Procedure.** As registered above, rules (a)–(c), with one cap of $3\cdot10^5$ accelerated steps per start and the wall limit tested inside the loop. For a start that is still unresolved when its degree first reaches $2^{12}$, $2^{14}$ and $2^{15}$, the exact state at each of these three landmarks is stored. Two starts get the same class at a landmark exactly when their stored states are equal. Equal states have the same future, so equal classes prove the two orbits have merged; different classes at one landmark do not prove they never merge.
- **Reported.** Every cycle with least degree at most 14 (least element, $d$, $u$, $n$, $v_2(u)$, $N$, largest degree); a tally of rows $u$; for each unresolved start its landmark classes and the odd-step counts at which the landmarks were reached; starts that reach the cap below degree $2^{15}$.
- **Limits.** 1200 s wall, one core, under 1 GB.
- **Outcome (2026-12-13).** Completed in 1.3 s. Output in [`out-run2.txt`](out-run2.txt). Of 16384 starts: 11864 descend, 1297 return to themselves, 3176 are preperiodic, 47 are unresolved at the third landmark (none reached the cap first, none overflowed, no timeout). **681 cycles** have least degree at most 14: $u=2$: 1; $u=4$: 1; $u=8$: 5; $u=16$: 587; $u=48$: 7; $u=80$: 2; $u=32$: 68; $u=64$: 10. The 47 unresolved starts fall into **7 classes**, the same 7 at each of the three landmarks, with first members `0x47`, `0x129`, `0x155`, `0x1041`, `0x4155`, `0x4f65`, `0x5785` and sizes 15, 11, 8, 6, 3, 1, 3. Each was followed to degree $2^{15}$, reached after between 82109 and 99950 odd steps.

## Run 5 — the orbit of $f_\ast=x^6+x^2+x+1$ continued (registered 2026-12-13, before running)

- **Command.** `USER_HOME/tiber1/census long 71 10000000 1500 > out-run5.txt`
- **Domain and predicate.** Follow $f_\ast$ for $10^7$ odd steps or 1500 s, whichever comes first. Report the degree and total step count at each power of two and at the end, the largest $v$ seen, the least degree seen after the first 100 odd steps, and whether the orbit descended below degree 6, returned to $f_\ast$ or repeated a state (Brent).
- **Limits.** 1500 s wall, one core, under 1 GB, state under $2^{22}$ bits.
- **Outcome (2026-12-13).** Reached the full $10^7$ odd steps in 276 s. Output in [`out-run5.txt`](out-run5.txt). After $c=10^7$ odd steps and $n=16673162$ steps of $T$ the degree is $3326844$. The orbit did not descend below degree 6, did not return to $f_\ast$ and repeated no state. The largest $v$ is 6. After the first 100 odd steps the least degree is 38. Degree at $c=2^{20},2^{21},2^{22},2^{23}$: $348757$, $696521$, $1395132$, $2790385$.

## Run 6 — independent verification of the census cycles (registered 2026-12-13, before running)

- **Command.** `python3 -I verify_cycles.py out-run2.txt > out-run6.txt`
- **Domain and predicates.** For each of the 681 `CYCLE` lines of run 2, recompute the orbit of the least element with single steps of $T$ in Python integers, independently of the C program. Check: return after exactly $n=2u$ steps and not before; $u$ odd steps; the parity word $W$ is primitive; $\rho_W=f_0D_W$ exactly with $D_W=x^n+m^u$; the least degree $d$ and the number $N$ of states of degree $d$ agree with the census line; $d\le2^k-2$ with $k=v_2(u)$, and $d=2^k-2$ exactly when $N$ is odd; the product $\prod_{\text{odd}}(1+1/(ms_i))$ agrees with $x^{2u}/m^u$ modulo $z^{64}$ in $\mathbb F_2[[z]]$, $z=1/x$. Print the words and least elements of the cycles with $u=48$ and $u=80$. Also print, for $u=16j$, $j\le15$ odd, the number of primitive necklaces and the uniform-model expectation $2\cdot\#\text{necklaces}/2^{2u-16}$.
- **Limits.** Under 5 minutes, under 1 GB.
- **Outcome (2026-12-13).** Completed in 0.7 s. Output in [`out-run6.txt`](out-run6.txt). All 681 cycles pass every check. By row: $u=2$: 1; 4: 1; 8: 5; 16: 587; 32: 68; 48: 7; 64: 10; 80: 2. Uniform-model expectations on $u=16,48,\dots,240$: $573.22$, $110.90$, $51.59$, $31.16$, $21.38$, $15.82$, $12.32$, $9.94$; found: $587,7,2,0,0,0,0,0$.

## Run 7 — return check for $b=x^6+x^5+x^4+x^2+1$ (registered 2026-12-13, before running)

- **Purpose.** VOLGA1/01 §7.1 and RHONE1/01 Proposition 5 show that a further cycle with $v_2(u)=3$ must contain $b$ (`0x75`) and not $f_\ast$ (`0x47`). Run 5 tested return to $f_\ast$. This run tests return to $b$ itself.
- **Command.** `USER_HOME/tiber1/census long 0x75 10000000 1500 > out-run7.txt`
- **Domain and predicate.** As run 5, from the start $b$: $10^7$ odd steps or 1500 s.
- **Limits.** 1500 s wall, one core, under 1 GB.
- **Outcome (2026-12-13).** Reached the full $10^7$ odd steps in 288 s. Output in [`out-run7.txt`](out-run7.txt). After $c=10^7$ odd steps and $n=16673161$ steps of $T$ the degree is $3326845$. The orbit of $b$ did not descend below degree 6, did not return to $b$ and repeated no state. The largest $v$ is 6; the least degree after the first 100 odd steps is 39. The counts differ from run 5 by one accelerated step, as they must, since $b$ is the accelerated image of $f_\ast$.

## Files

`check_imports.py` (run 1), `least.c` (pilot of run 2, superseded), `census.c` (runs 2 and 5), `long_orbits.py` (run 3), `probe_orbit.py` (run 4), `verify_cycles.py` (run 6), and `out-run1.txt` to `out-run7.txt`. No large local-only evidence is held back.
