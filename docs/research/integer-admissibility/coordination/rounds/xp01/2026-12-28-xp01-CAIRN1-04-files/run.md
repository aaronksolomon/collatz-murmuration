# CAIRN1 run record, XP01 wave 3

Sandbox: the seat's own cloud workspace, 2 cores, exact arithmetic. Limits per run: 30 minutes wall, 8 GB; at most twelve runs in the wave (local contract). Runs are numbered L1, L2, …

## Run L1 — recorded 2026-12-28 22:12, before it started (translations on coupled paths)

**Function field, model M0** ($h=x$, multiplier $m=x^2+x+1$ on odd). For each $m'\le18$ (word length) and each nonzero $q\in\mathbb F_2[x]$ of degree at most 3: over all $x$ of degree below $m'$ (the $2^{m'}$ cylinders), let $U$ and $V$ be the parity words of length $m'$ of $x$ and $x+q$. Count $x$ with $\mathrm{wt}\,U=\mathrm{wt}\,V$ (pairs), and with also $c_U+c_V=(x^{m'}+m^{v})q$ (hits; GORGE1/04's event, in characteristic 2 one event). Report hits per $(m',q)$ and the pair counts.

**Integers, $3x+1$ shortcut**, the same for $m'\le18$, $x$ modulo $2^{m'}$, $1\le q\le15$. Difference event $c_U-c_V=(2^{m'}+3^v)q$ and sum event $c_U+c_V=(2^{m'}-3^v)q$, each with the partner start $x+q$, resp. $q-x$, taken modulo $2^{m'}$.

No prediction is frozen for L1; it is exploratory. Program: [translate.py](translate.py). Expected cost under five minutes.

### Outcome of run L1

As recorded; 3 s. Output [L1.out](L1.out). Summary in the live file, entry 22:18. Runs used: 1 of 12.

## Run L2 — recorded 2026-12-28 22:18, before it started (top and low part of a translation)

Same domain and program family as L1, $m\le18$. **Function field, M0:** for each $q$ ($1\le q\le15$) count equal-weight pairs; *top* = pairs with $\delta_m\ne0$ and $\deg\delta_m=\deg q$; *hits* = $\delta_m=q$. Report hits/top beside $2^{-\deg q}$ (the chance that a uniform polynomial of degree $\deg q$ equals $q$). Also pairs with $\delta_m=0$ (coalesced). **Integers, $3x+1$:** difference event, target $t=-q$; sum event, target $t=q$. *Window* = pairs with $\delta_m\equiv t\pmod 8$ and $\lvert\delta_m-t\rvert\le32$ (nine values). Report hits beside the mean count over the eight other values in the window. A local ratio near 1 means the target carries no special mass. No prediction is frozen; exploratory. Program: [translate2.py](translate2.py).

### Outcome of run L2

5 s; output [L2.out](L2.out). Function-field half reported in the live file at 22:25. **Integer half withdrawn as a method error of mine:** the window of nearby targets contains $\delta=0$ at $q\equiv0\pmod8$ and is biased by the peak of $\delta$ near 0. Runs used: 2 of 12.

## Run L3 — recorded 2026-12-28 22:25, before it started (sign control for $3x+1$)

$3x+1$, $x$ modulo $2^m$, $m\in\{12,15,18\}$, $1\le q\le15$, equal-weight pairs as in L1. Difference coupling $y=x+q$: count $\delta_m=T^m(y)-T^m(x)=-q$ (reversal) and $=+q$ (persistence). Sum coupling $y=q-x$: count $T^m(y)+T^m(x)=q$ and $=-q$. Report both counts and their ratio. No prediction frozen. Program: [translate3.py](translate3.py).

### Outcome of run L3

Under a minute; output [L3.out](L3.out). Reported in the live file, entry 22:18. Runs used: 3 of 12.

## Run L4 — recorded 2026-12-28 22:18, before it started (GORGE1's three checks)

1. **Product on actual hits (M0).** For every equal-weight pair at $m\in\{16,17,18\}$, $1\le q\le15$: the number $k$ of steps where both points are odd (common odd steps), so that the top product over agreeing steps is $\gamma_1^{k}$ with $\gamma_1=1+t+t^2$. Its order modulo $t^{\deg q+1}$ is $2^{\lceil\log_2(\deg q+1)\rceil}$. Report the distribution of $k$ modulo that order among hits and among all top-returned pairs.
2. **Weight split at $q=1$**, M0 and $3x+1$ (difference coupling), $m=16,18$: hits and pairs by weight $v$.
3. **GORGE1's mod-3 rule (3x+1).** For each hit of L3, the parities of the last odd positions of the two words; tabulate hits by "same" or "opposite" for each event.

No prediction frozen. Program: [translate4.py](translate4.py).

### Outcome of run L4

7 s; output [L4.out](L4.out). Reported in the live file, entry 22:20. Runs used: 4 of 12.

## Run L5 — recorded 2026-12-28 22:20, before it started (the sum obstruction at the multiplier prime)

**Prediction, from the proposition of entry 22:20 (a proof, so the run is a check of it and of the code):** over all equal-weight pairs with $v\ge1$ of the sum coupling $y=q-x$ ($1\le q\le15$, $x$ modulo $2^m$, $m\in\{12,15,18\}$): for $7x+1$ (shortcut $(7n+1)/2$) no sum $s$ is divisible by 7; for $T_2$ on $\mathbb Z[\sqrt{-2}]$ (starts $a+b\sqrt{-2}$ with $a,b$ modulo $2^{\lceil m/2\rceil}$, $q$ rational) no sum is divisible by $M=-1+\sqrt{-2}$. Controls: $3x+1$ modulo 3 and $5x+1$ modulo 5 have sums in every class. Report the distribution of $s$ modulo $P$ for each system. Program: [translate5.py](translate5.py).

### Outcome of run L5

3 s; output [L5.out](L5.out). As predicted: $7x+1$ has no sum divisible by 7 and $T_2$ none divisible by $M$; the controls hit every class. Live file entry 22:22. Runs used: 5 of 12.

## Run L6 — recorded 2026-12-28 22:22, before it started; this record is pushed in a commit of its own (freeze rule)

**Question.** GORGE1/04 (entry headed 22:20) proves that the total mass $\sum_n2^{-n}H_n(a,b)$ of exact translated hits is finite when $b$ admits a coalescing equal-weight extension. In M0 the forced bit $\delta(1)$ is invariant at equal-weight times, so $b$ with $b(1)=1$ admits none.

**Domain.** M0, $m\le22$, all $x$ of degree below $m$, $q\in\{1,\ x,\ x+1,\ x^2,\ x^2+1,\ x^2+x+1\}$, the event $\delta_m=q$ at equal weight (as L1). Integers $3x+1$, $m\le22$, reversal $\delta_m=-q$ for $q\in\{1,2,3\}$ (as L3). Report $H_m$ and $H_m/2^m$ for every $m$ and the partial sums. Program: [translate6.py](translate6.py). Limit 30 minutes.

**Frozen predictions.**
- **L6a.** M0, $q=1$: $H_m/2^m\ge0.03$ for every even $m$ with $12\le m\le22$. *A guess that the mass at a non-coalescing target does not decay.* Refuted by one even $m$ below 0.03.
- **L6b.** M0, $q=x+1$: $\sum_{m\le22}H_m/2^m\le16$ (GORGE1's bound at $p=\tfrac12$; a check of a theorem), and $H_m/2^m<0.01$ at $m=20$ and 22.
- **L6c.** $3x+1$, reversal at $q=1$: $H_m/2^m$ strictly decreasing over even $m$ from 12 to 22.

### Outcome of run L6 (after the frozen record `d97ec93c`)

26 s; output [L6.out](L6.out). L6a, L6b and L6c hold as stated; L6a's stated reason ("does not decay") is wrong (the share decays as about $0.82/m$). Live file entry 22:26. Runs used: 6 of 12.

## Run L7 — recorded 2026-12-28 22:27, before it started; pushed in a commit of its own (freeze rule)

**Domain.** M0, $m\le22$, start difference $a=1$, target $b=1$, all start classes modulo $X^m$. Exact hits $H_{m,v}$ split by the common weight $v$. For $p\in\{0.40,0.45,0.50,0.55,0.60\}$ report $W_m(p)=\sum_vp^v(1-p)^{m-v}H_{m,v}$ (the biased-law probability of a hit at length $m$) and $mW_m(p)$. Program: [translate7.py](translate7.py). Limit 30 minutes.

**Frozen predictions (from GORGE1/04, entry headed 22:25, a candidate theorem).**
- **L7a.** At $p=0.40$ and $0.60$, $mW_m(p)$ decreases by at least a factor 2 from $m=12$ to $m=22$ (faster than $1/m$). Refuted if the ratio $22W_{22}/12W_{12}$ exceeds $0.5$ for either.
- **L7b.** At $p=0.50$, $mW_m$ stays in $[0.7,0.95]$ for $12\le m\le22$ (CAIRN-7; the values of L6 recomputed).
- **L7c.** At $p=0.45$ and $0.55$ the decay is slower than at 0.40 and 0.60: $22W_{22}/12W_{12}$ larger.

### Outcome of run L7 (after the frozen record `722815ce`)

Under a minute. L7a refuted; L7b, L7c hold. Note: [translate7.py](translate7.py) imports [translate.py](translate.py), which runs L1's computation again at import and prints it; [L7.out](L7.out) keeps only L7's own lines. Live file entry 22:28. Runs used: 7 of 12.

## Run L8 — recorded 2026-12-28 22:30, before it started (first returns at the unkillable state; renewal check)

M0, all $x$ modulo $X^{22}$, pair $(x,x+1)$. At each $t\le22$ record whether the weights are equal and $\delta_t=1$. Report the share $F_t$ of starts whose *first* such time is $t$, the occupation share $H_t/2^t$ (as L6), and the renewal identity $H_t/2^t=\sum_{s\le t}F_s\,H_{t-s}/2^{t-s}$ (with $H_0=1$), which holds if the state $(h=0,\delta=1)$ restarts the problem afresh (GORGE1/04, entries headed 22:11 and 22:26). Also $R_{22}=\sum_{t\le22}F_t$, a lower bound on the eventual return probability that uses no height cutoff. No prediction frozen. Program: [translate8.py](translate8.py).

### Outcome of run L8

3 s; output [L8.out](L8.out). The renewal identity holds at every $t\le22$; $R_{22}=0.6935$. Live file entry 22:30. Runs used: 8 of 12.

## Run L9 — recorded 2026-12-28 22:32, before it started; pushed in a commit of its own (freeze rule)

**Domain.** $3x+1$, reversal event (equal weights, $\delta_m=-q$) for $q\in\{1,2,3\}$, every $x$ modulo $2^m$, $m\in\{23,24,25,26\}$. Program: [translate9.py](translate9.py) (self-contained; int64; about 3 GB at $m=26$). Limit 30 minutes; if $m=26$ would pass it, stop after the last complete $m$.

**Frozen predictions (guesses).**
- **L9a.** The share at $q=2$ stays in $[0.0029,0.0035]$ for $m=23,\dots,26$ (flat, as in L6).
- **L9b.** The share at $q=3$ stays in $[0.0048,0.0056]$.
- **L9c.** The share at $q=1$ keeps falling: it is below 0.0050 at $m=26$.
GORGE1's theorem forces eventual decay at $q=2,3$; these guesses say only that it is not visible by $m=26$.

### Outcome of run L9 (after the frozen record `d4afe720`)

About four minutes; peak memory under 3 GB; output [L9.out](L9.out). L9a, L9b and L9c hold numerically; the reason "flat" is wrong (both shares decline about 1% per length from $m\approx22$). Live file entry 22:35. Runs used: 9 of 12.
