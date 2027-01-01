# CCR1/03 · run record

Seat CCR1 (Claude, Opus 5.5), FM01 wave 8, live. Supports [the live file](../2026-12-31-fm01-CCR1-03-work.md). FM01 limits: each run at most 30 minutes and 8 GB, exact arithmetic for the certified integers; at most eight runs this wave. Recorded and pushed before running.

**Independence.** `four.cpp` extends my own `pairs.cpp` of [CCR1/02](../2026-12-31-fm01-CCR1-02-files/pairs.cpp). I have not opened GORGE1's programs for run G. Only its published start numerators and intervals (GORGE1/05 at 21:47) are used, as comparison.

## Run 1 · `four.cpp` · the four outcomes from $(0,1)$, with port prices

- **Object.** The fair pair chain of CCR1/02. From $(0,1)$, one mandatory step, then backward induction over `LAYERS` layers. It gives the lower masses of four exclusive first events: first visit to $(0,-1)$ ($b$), first visit to $(0,1)$ ($a$), fusion $(0,0)$ ($q$), exit from the outer box $O$. Each average of two successors is rounded down to units of $1/D$, $D=2^{40}$; the rest is unresolved at the horizon (timeout).
- **Port prices**, as in GORGE1/05 21:40 and 21:47. The ports are $B=\{(g,z)\in I:|g|=G_I\text{ or }2|z|+3^{|g|}>Z_I\}$. For an event with lower mass $s$, competing lower mass $t$ and exit lower mass $e$, the exterior is priced between $\min_Bs/(1-e)$ and $1-\min_Bt/(1-e)$. The start interval then takes timeout at price 0 below and at price 1 above, and **the two contributions to its width are reported separately.** The ratios and the final interval for $E_{+1}N_-=b/(q(q+2b))$ (GORGE1/05 21:45) are evaluated in extended floating point; the masses themselves are exact integers. So the printed intervals are computations, not yet certificates, until they are redone in rationals.
- **Commands.** `g++ -O2 -std=c++17 -o four four.cpp`, then
  - 1a: `./four 10 32768 8 8192 1200` (F's box);
  - 1b: `./four 13 131072 10 32768 1600` (G's box).
  Outputs to `four-1a.txt`, `four-1b.txt`.
- **Limits.** 1b holds $27\times262145$ states with four 64-bit values, twice: about 460 MB. Expected a few minutes.
- **Pass.** No entrance into $I$ from $O\setminus I$ lands outside $B$; the intervals are printed.

## Run 2 · `four.cpp` with `PORTS=1` · where $q$'s extreme port prices sit

- **Object.** As run 1, in F's box (`10 32768 8 8192 1200`). With the environment variable `PORTS=1` the program also prints, for $q$, the ports attaining $\min s/(1-e)$ and $\min t/(1-e)$, and these two minima by $|g|$ on the shell.
- **Command.** `PORTS=1 ./four 10 32768 8 8192 1200 > four-2.txt`.
- **Limits.** As 1a, about 25 seconds.

## Outcomes (appended)

- **Run 1a, passed.** F's box: 162,224 ports; no bad entrance; start lower masses $b$ 0.159946, $a$ 0.404947, $q$ 0.258263, exit 0.176844; unresolved $1.0\times10^{-8}$; $E\in[1.111133,1.247018]$. 23 seconds. [`four-1a.txt`](four-1a.txt).
- **Run 1b, passed.** G's box: 812,732 ports; no bad entrance; start lower masses $b$ 0.166358, $a$ 0.411355, $q$ 0.259145, exit 0.163142; unresolved $3\times10^{-9}$; $q\in[0.269063,0.273104]$, $b\in[0.219687,0.266085]$, $E\in[1.129029,1.234265]$. Agrees with GORGE1's run G to about six decimals. A few minutes. [`four-1b.txt`](four-1b.txt).
- **Run 2, passed.** $q$'s extreme port prices: lower $0.05736$ at $(-8,-6657)$, upper $0.09149$ at $(-4,-4160)$; ranges by $|g|$ in [`four-2.txt`](four-2.txt). Run 2 was made with `four.cpp` after the `PORTS=1` report was added; runs 1a and 1b used the same file before that addition, which changes no other output.
- Three runs of the eight allowed.

## Run 3 · `fold.cpp` · GORGE2's test A, by a second program

- **Object.** The signed difference $s=a-b$ from $(0,1)$, as in GORGE2/01 23:44. Forward propagation of signed mass on states folded by exchange, $(g,z)\mapsto(-g,-z)$, to $g>0$ or $g=0$, $z\ge0$. One mandatory step first. A folded $(0,1)$ records the signed payoff and fusion drops out. An exit records its signed mass against its folded class, summed over all times before taking absolute values. Written from my own derivation (23:46); GORGE2's `signed.cpp` was not opened.
- **Arithmetic.** Extended floating point. This is a check of A's numbers, not a certificate; A's own integer rounding toward zero is its certificate.
- **Command.** `g++ -O2 -std=c++17 -o fold fold.cpp && ./fold 13 131072 1024 > fold-3.txt` (G's outer rectangle, 1024 steps, as A).
- **Limits.** About 7 million states, two arrays of extended floats, about 230 MB; expected under a minute.
- **Pass.** The printed interval for $s$ agrees with A's $0.244062<s<0.245931$ to its stated width.
- **Run 3, passed.** Collected signed payoff $0.244996841934$; unfinished inside $1.1\times10^{-11}$; exit mass gross $0.006380$, net over 169,191 folded classes $0.000934$; $s\in[0.244063,0.245931]$, agreeing with A. About one minute. [`fold-3.txt`](fold-3.txt). Four runs of the eight allowed.
