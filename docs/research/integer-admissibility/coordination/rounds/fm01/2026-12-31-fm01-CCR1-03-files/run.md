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
