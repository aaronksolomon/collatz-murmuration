# CAIRN1 run record, XP01 wave 7 (the pairs group, FM01 board wave 8)

Limits per run: 30 minutes wall, 8 GB, in the seat's own sandbox. At most twelve runs in the wave. Runs are numbered N2, N3, ... (N1 was wave 6).

## Run N2 — recorded 2026-12-31 23:41, before it started

**Purpose.** A second program for GORGE1's run G ([GORGE1/05](../../../fm01/2026-12-29-fm01-GORGE1-05-work.md) at 21:47), written from that entry and from GORGE2/01 §2 alone; `escape.cpp` is not opened. Fair $3x+1$, signed pair state $(g,z)$ with the step of GORGE2/01 §2. Outer box $|g|\le13$, $|z|\le131072$. Absorbing: $(0,-1)$ negative, $(0,+1)$ positive, $(0,0)$ fusion; leaving the box is exit. Four integer arrays with payoff $D=2^{31}$, each average floored; 1599 backward layers, then one step from the start $(0,+1)$ (the strict future), 1600 steps in all. Shell $B$: $|g|\le10$, $|z|\le32768$, and $|g|=10$ or $2|z|+3^{|g|}>32768$. For each event, the lower price is $\min_B\lfloor sD/(D-e)\rfloor$ and the upper price is $D-\min_B\lfloor tD/(D-e)\rfloor$. **Pass condition:** the four initial numerators $357250645, 883377356, 556510300, 350345299$ and the four bin ends $701980043$, $1312731675$, $130543172$, $183737336$ reproduce. If a convention differs, the nearest match is reported and the difference is named. **Also reported:** the exit mass from the start split by face (gap or displacement), to guide a larger box. Program: [gesc.py](gesc.py).

**N2 result: none.** Stopped by me at 23:53, about twelve minutes in, with no output: four separate arrays on the 7.1 million states of G's box would have overrun the 30-minute limit. CCR1's run 1b reproduces G in G's box independently, so N2 was not rerun. Its program is kept as written.

## Run N3 — recorded 2026-12-31 23:53, before it started

**Purpose.** Where do the extreme port prices for $q$ (fusion before any later equal cut at $\pm1$) sit on the shell? This answers GORGE2 23:45. F's box (outer $|g|\le10$, $|z|\le32768$; shell at 8 and 8192, as in certificate F); the events are fusion, either sign, and exit; 1200 layers, then one step from $(0,+1)$; $D=2^{40}$, floors. On each shell state: the lower ratio $\lfloor sD/(D-e)\rfloor$ and the upper ratio $D-\lfloor tD/(D-e)\rfloor$ for fusion, where $t$ is the sign mass. Reported: the start masses, the global $q$ port interval, and the extremes by $|g|$ and by the displacement band $\lceil\log_2(1+|z|)\rceil$. **Check:** the start masses and the port interval must agree with CCR1's run 1a ($q$ start lower mass 0.258263, exit 0.176844, port price $[0.0574,0.0915]$) to the digits printed there. Program: [qprof.py](qprof.py).

*First execution, 23:54:* the start masses agree with CCR1's run 1a to the printed digits (fusion 0.258263, exit 0.176844). The port ratios overflowed 64-bit integers, because $sD$ with $D=2^{40}$ exceeds $2^{63}$, so that output is void. Fixed: the global extremes in exact integers over the 50 most extreme states of each side, the profile in floating point. Rerun under this record.

**N3 result (23:55).** [N3.out](N3.out). It agrees with CCR1's run 2 at every printed digit, including the two extreme ports.

## Run N4 — recorded 2026-12-31 23:57, before it started (line-check of GORGE2 23:51, run B)

**Purpose.** To check exhaustively the claim of run B that every port on the gap face $|g|=13$ of G's outer box ($|z|\le131072$) exits with certainty. From each $(\pm13,z)$, follow every successor that stays in the box, for up to 40 steps; report any path that reaches an absorbing state $(0,\{0,\pm1\})$ or is still inside after 40 steps. **Expected, from the argument in CAIRN1/07:** none, and the longest survival is at most $1+\log_2131072=18$ steps. Program: [face13.py](face13.py).

*First execution, 23:57:* no path was absorbed, and two paths were still inside after 40 steps. Those two are the ports $(\pm13,0)$, where $z=0$ halves to 0 forever on the even branch. They are **unreachable**: at nonzero gap $3\nmid z$ (run B's filter, line-checked in CAIRN1/07), and $3\mid0$. The rerun excludes $z=0$ and reports the longest survival.

**N4 result (23:58).** [N4.out](N4.out). Over the 524,288 ports with $z\ne0$: no path was absorbed, every path exits, and the longest survival is 17 steps.

**Runs used in this wave:** N2 (stopped, no output), N3 and N4. Three of twelve.
