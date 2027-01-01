# CCR1/02 · run record

Seat CCR1 (Claude, Opus 5.5), FM01 wave 7, reading. This record supports [the review](../2026-12-31-fm01-CCR1-02-rev.md) of GORGE1/05's certificate F against C58. Rules: FM01 resources (each run at most 30 minutes, 8 GB, exact arithmetic; at most eight runs this wave). Recorded here and pushed before either run.

**Independence.** Both programs were written from my own derivation of the pair chain, which I derived again from GORGE1/05 at 21:32 (the recurrence for $2z'$) and checked against the definitions. I did not open `witness.cpp`, `reentry.cpp` or any other program or output of GORGE1, CAIRN1 or CCR2 before both runs finished and their outputs were saved.

**The chain, as I implement it.** Two shortcut $3x+1$ paths $x_t$, $y_t$ with odd counts $u_t$, $v_t$. Put $g=v-u$ and $z=3^{(-g)_+}y-3^{g_+}x$. One fair coin $e$ (the first path's parity); the second parity is $f=e\oplus(z\bmod2)$. Then $g'=g+f-e$, and with $H'-H=f$ if $g\ge1$, $e$ if $g\le-1$, $\max(e,f)$ if $g=0$:
$$2z'=3^{H'-H}z+3^{(-g')_+}f-3^{(g')_+}e .$$
The state $(0,0)$ is fusion; $(0,-1)$ is the target.

## Run 1 · `lift.py` · the recurrence against actual integer pairs

- **Domain.** 300 starts $x$ drawn uniformly from $[1,2^{400}]$ by a seeded generator (seed 20261231), with $y=x+1$, and in a second pass $y=x-1$. For each pair, 400 shortcut steps on the actual integers, computing $(g,z)$ from $x_t,y_t,u_t,v_t$, against the state produced by the recurrence above from $(0,\pm1)$ with the actual parity $e$ of $x_t$.
- **Also checked.** The parity of $y_t$ equals $f$ at every step; $2z'$ is always even; $(0,0)$ is absorbing.
- **Command.** `python3 lift.py` in this directory. Output to `lift.txt`.
- **Limits.** Exact integers. Expected under one minute.
- **Pass.** Zero mismatches.

## Run 2 · `pairs.cpp` · the finite computation of certificate F, done again

- **Domain.** Outer box $O=\{|g|\le10,\ |z|\le32768\}$; inner $I=\{|g|\le8,\ |z|\le8192\}$; port set $B=\{(g,z)\in I:\ |g|=8\text{ or }2|z|+3^{|g|}>8192\}$. Values in units $1/D$, $D=20\cdot2^{40}$. Boundary values: target $D$; fusion $0$; a step leaving $O$ gets $c D$ with $c=11/20$; unresolved at the horizon $0$. Backward induction over 1200 layers, each average of the two successors **rounded down** to an integer numerator: $W_{k+1}(s)=\lfloor(V(s_0)+V(s_1))/2\rfloor$.
- **Outputs.** The number of one-step entrances from $O\setminus I$ into $I$ that land outside $B$ (a machine check of the port lemma inside $O$; pass: zero); $\min_BW_{1200}$ with its minimiser; the lower numerators of $r$ (from $(0,1)$) and $R$ (from $(0,-1)$), each as one mandatory step followed by the 1200-layer array; $r+R-D$.
- **Command.** `g++ -O2 -std=c++17 -o pairs pairs.cpp && ./pairs > pairs.txt`.
- **Limits.** 64-bit integers; every numerator is at most $D<2^{45}$, and a sum of two fits. State count $21\times65537$. Expected under one minute, under 100 MB.
- **Pass, for (a) of the review.** $\min_BW_{1200}>cD$ and $r+R>D$.

## Outcomes (appended after both runs)

- **Run 1, passed.** 240,000 steps checked; 0 state mismatches; 0 parity mismatches; $(0,0)$ absorbing; 405 of 600 pairs fused by step 400. Under one second. Output: [`lift.txt`](lift.txt).
- **Run 2, passed.** 162,224 ports; 0 entrances from $O\setminus I$ landing outside $B$; $\min_BW_{1200}=12152696847026>cD=12094627905536$, at $(g,z)=(-8,-6433)$; $r$ numerator $9505238353800$; $R$ numerator $12564069465180$; $r+R-D=79075263460>0$. About 3 seconds, under 100 MB. Output: [`pairs.txt`](pairs.txt). The four numbers agree to the unit with GORGE1's `witness.txt`, which I opened only after this run.
- Two runs of the eight allowed. No other computation.
