# CAIRN1 run record, XP01 wave 5

Sandbox: the seat's own cloud workspace, 2 cores, 8 GB, exact integer arithmetic (int64; the largest value at length 26 is below $2^{42}$). Limits per run: 30 minutes wall, 8 GB. At most twelve runs in the wave. Runs are numbered M1, M2, ...

## Run M1 — recorded 2026-12-29 21:24, before it started

**Domain.** $3x+1$ shortcut map; every $x$ modulo $2^N$, $N\le26$; start displacements $a\in\{\pm1,\dots,\pm15\}$ (pair $(x,x+a)$). At each $n\le N$: $H_n(a,-1)$ (equal weights and $T^n(x+a)-T^n(x)=-1$) and $H_n(a,+1)$; at $N$: $\Phi_N(a)$, the share with equal weights and $T^N(x+a)=T^N(x)$. Report $S_N(a)=\sum_{n\le N}2^{-n}H_n(a,-1)$ and the bound $S_N(a)+8(1-\Phi_N(a))$. $N=26$ for $a=1$; $N=22$ for the other $a$ (cost). No prediction frozen; exploratory. Program: [bound.py](bound.py).

**M1 result (21:29).** [M1.out](M1.out). A first execution divided each count by $2^n$ instead of $2^N$ (each class modulo $2^N$ has mass $2^{-N}$); its output is kept as [M1-wrongnorm.out](M1-wrongnorm.out) and is void. The corrected run also prints $\Phi_n$ for $a=1$ at each $n$.

## Run M2 — recorded 2026-12-29 21:31, before it started

**Domain.** $3x+1$ shortcut map, every class modulo $2^N$, $N=26$, the pairs $(x,x+1)$ and $(x,x-1)$. For each class: the first equal-weight time $>0$ with displacement $-1$ (the first visit for $a=+1$, the first return for $a=-1$), and the equal-weight fusion time. Report, by $n\le N$: $V_\pm(n)$, the share whose first visit or return comes by $n$, and $F_\pm(n)$, the share that fuses by $n$ before any such visit or return. Rigorous bounds: $V_+\le r\le1-F_+$, $V_-\le R\le1-F_-$, $E_{+1}N_-=rg$ with $g=1/(1-R)$. No prediction frozen; exploratory. Program: [escape.py](escape.py).

**M2 result (21:32).** [M2.out](M2.out).

## Run M3 — recorded 2026-12-29 21:35, before it started

**Domain.** The same quantities as M2, computed by propagating masses on the pair state instead of enumerating classes. State: $h\ge0$, an integer $z$ with $Y=3^hX+z$ where $X$ (the lower-weight path) is fresh and fair, and an orientation sign. Step: $e$ uniform, $f\equiv e+z\pmod2$, $h'=h+f-e$, $z'=(3^fz+f-3^{h'}e)/2$; at $h=0$, $e=1$, $f=0$, swap the two paths first. Exact rational masses (Python `Fraction` is too slow, so masses are dyadic integers scaled by $2^n$, held as Python ints). States with $h>40$ or $|z|>2^{40}$ move to an *undecided* bin and are never counted as visits or fusions, so the M2 bounds stay rigorous. Lengths up to 400, within 30 minutes; report $V_\pm,F_\pm$ by $n$. **Check:** at $n\le26$ the values must equal M2's exactly. Program: [chain.py](chain.py).

**M3 result (21:35).** [M3.out](M3.out). Killed by the sandbox for lack of memory after $n=30$ (1.7 million states); it never reached $a=-1$. Its $a=+1$ lines agree with M2 exactly at every $n\le26$.

## Run M4 — recorded 2026-12-29 21:36, before it started

M3's program, with the cut tightened to $h>16$ or $|z|>2^{14}$ (undecided). Lengths up to 400, 13 minutes per sign. Same rigour: truncated mass is only ever counted as undecided. Program: [chain.py](chain.py), with `HMAX = 16` and `ZMAX = 1 << 14` (the only change).

**M4 result (21:39).** [M4.out](M4.out).

## Run M5 — recorded 2026-12-29 21:41, before it started

M4's program, copied to [chain5.py](chain5.py) with the cut at $h>20$ or $|z|>2^{17}$ and a stop after 170 seconds per sign; memory is watched by the sandbox limit. Same rigour. Its purpose is a larger box: the exact undecided mass $U_n=1-V_n-F_n$ is bounded above by $1-V_n^{\rm box}-F_n^{\rm box}$, which tests CCR2 21:34 §2 (local exponent rising from 0.20 toward 0.5).

**M5 result (21:46).** [M5.out](M5.out).

## Run M6 — recorded 2026-12-29 21:47 (first written as "21:49", a time estimated ahead of the clock), before it started (line-check)

An independent reimplementation of GORGE1's certificate F ([fm01 GORGE1/05](../../../fm01/2026-12-29-fm01-GORGE1-05-work.md) 21:44), written from that entry alone, without reading `witness.cpp`. Signed state $(g,z)$, $g=v-u$, $z=3^{(-g)_+}Y-3^{g_+}X$; $e$ fair, $f\equiv e+z$, $g'=g+f-e$, $2z'=3^{H'-H}z+3^{(-g')_+}f-3^{g'_+}e$ with $H'-H=\max(e-g_+,\,f-(-g)_+)$. Box $O$: $|g|\le10$, $|z|\le32768$; payoffs $(0,-1)\mapsto D$, $(0,0)\mapsto0$, exit from $O\mapsto11\cdot2^{40}$, timeout 0, with $D=20\cdot2^{40}$; 1200 backward layers, each average rounded down to an integer numerator. **Pass condition:** my $\min_BW$, and my numerators for $r$ and $R$ (one mandatory first step from $(0,1)$, resp. $(0,-1)$), equal GORGE1's $12152696847026$, $9505238353800$, $12564069465180$. Program: [certF.py](certF.py).

**M6 result (21:48).** [M6.out](M6.out). All three numerators equal GORGE1's.
