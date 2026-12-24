# CYGNUS1/01 · run record

Seat CYGNUS1, XP01 wave 1, Claude (Opus 5.5 by the session's report at start of work; the first minutes of the session reported 5.6). Exact integer arithmetic only. Limits per run: 30 min wall time, 8 GB memory, this sandbox (2 cores). At most twelve runs this wave. Each entry is written before the run starts; the outcome is appended after it.

## Run 1 · clock weights in $(\mathbb Z/2^j)[x]$

- **Domain.** (a) For $P(y)=1+y+y^2$ and for every $P\in\mathbb F_2[y]$ with $P(0)=1$ of degree 1 to 4, the number $w_j(P)$ of coefficients of $P(y)^{2^{j-1}}$ (over $\mathbb Z$) not divisible by $2^j$, $1\le j\le 12$. (b) Direct check of Proposition L: for the ten clock bases $h$ of degree 2 to 5 over $\mathbb F_2$ (lifted with 0/1 coefficients) and multiplier $x$, and for the model $h=x$, $g=m$, the base-$h$ digit count of $g^{D2^k}$ in $(\mathbb Z/2^j)[x]$ for $1\le j\le4$, $0\le k\le 10$, against the predicted value.
- **Command.** `python3 -I run1_clock.py > run1.out`
- **Limits.** As above; expected under one minute.
- **Outcome.** (appended after the run)

## Run 2 · digit census modulo 4

- **Domain.** Every monic $h\in\mathbb F_2[x]$ of degree 2 to 5, lifted with 0/1 coefficients to $(\mathbb Z/4)[x]$; multiplier $x$; every $1\le n<2^{12}$. Exact base-$h$ digits of $x^n$ over $\mathbb Z/4$ and over $\mathbb F_2$ (control, against COPPER1/01's table). Output per base: least count over $[2^k,2^{k+1})$, count at $n=2^k$, mean count over the range divided by the number of places $\lceil n/D\rceil$, for $k\le11$; and the count of the second layer alone.
- **Command.** `python3 -I run2_census4.py > run2.out`
- **Limits.** As above; expected a few minutes.
- **Outcome.** (appended after the run)

### Run 1 outcome

Ran 2026-12-23, 1.8 s. [run1.out](run1.out). (a) $w_j(1+y)=2^{j-1}+1$ (every coefficient survives); $w_j(1+y+y^2)=3,5,7,13,27,51,103,203,407,811,1623,3243$ for $j=1..12$; every $P$ of degree $\le4$ with $P(0)=1$ listed, all growing like a constant times $2^j$. (b) Proposition L's identity and the predicted count checked for 13 clock pairs, $j\le4$, $j-1\le k\le10$, with a direct base-$h$ expansion wherever the degree is at most 700: **0 failures**.

### Run 2 outcome

Ran 2026-12-23, 24 s. [run2.out](run2.out). Modulo 2 reproduces COPPER1/01's least counts and COPPER1/03's classes. Modulo 4: the ten clocks bounded (at most 4), the ten slow bases roughly squared, the forty power bases still geometric with larger ratios (median about 1.68 per doubling against 1.52). $x^2+x$: 2, 3, 5, 8, 12, 17, 23, 30, 38, 47, 57 at $n=2^k$, $k=1..11$, as Proposition Q states. No base changed class at this range.

## Run 3 · the map lifted to $\mathbb Z/4$ without feedback

- **Domain.** Two carry-free maps $T(a)=\mathrm{quot}(g_{r(a)}a,h)$, $r(a)=a\bmod h$, $g_0=1$, over $\mathbb F_2$: (i) the model, $h=x$, $g_1=m$; (ii) *provisional specimen* (to be replaced by CAIRN1's): $h=x^3+x+1$, $g_r=x^{e_r}+r$ with $e_r=4$ for $r\in\{1,x,x^2\}$ and $e_r=3$ for the other four nonzero residues (degree drift 0). Their lifts $\tilde T(A)=\mathrm{quot}(\iota(g_{r(\bar A)})A,\iota h)$ over $\mathbb Z/4$. (a) For every $a,b$ of degree at most 6: $\tilde T(\iota a+2\iota b)\bmod2=T(a)$, and the upper layer minus that of $\tilde T(\iota a)$ equals $L_{r(a)}b=\mathrm{quot}(g_{r(a)}b,h)$. (b) For every $a,b$ of degree at most 7: fate of $\tilde T$ against fate of $T$ (cycle reached, or degree above 64, within 4000 steps). (c) For every cycle of $T$ met from starts of degree at most 10: the fiber map $\Phi_C$ on polynomials of degree at most $n\le13$, number of periodic points and their periods.
- **Command.** `python3 -I run3_lift.py > run3.out`
- **Limits.** As in the header; expected a few minutes.
- **Outcome.** (appended after the run)

### Run 3 outcome

Ran 2026-12-23, 55 s. [run3.out](run3.out). (a) Skew-product identity: 0 failures in $2^{14}$ pairs per system. (b) Fates: 0 mismatches in $2^{16}$ pairs per system (model: 62,976 cycle/cycle, 2,560 escape/escape; provisional: all cycle). (c) Model: 80 base cycles from starts of degree $\le10$; above the least-degree point of each of the 12 tested, **every** $b$ of degree $\le13$ is periodic under $\Phi_C$ and every period is a power of two (at most 8). **The provisional specimen is degenerate and is withdrawn as a specimen:** its multiplier for the residue $x+1$ is $x^3+x+1=h$ itself, so $T$ is the identity on that class and it has hundreds of fixed points. Its rows check the identities only.

## Run 4 · the model map with the carry on a place

- **Domain.** The rings $R_j=\mathbb Z[\alpha]$, $\alpha^j=-2$, $1\le j\le8$, with their unique finite expansions in base $\alpha$, digits 0 and 1 ($j$ interleaved base $-2$ expansions; open ideas, 2026-12-19). The map $T_j(A)=A/\alpha$ if the digit at place 0 is 0, else $(mA+1)/\alpha$, $m=1+\alpha+\alpha^2$: exact on both classes, since $R_j/\alpha=\mathbb Z/2$. $j=1$ is a map on $\mathbb Z$ ($\alpha=-2$). Controls: the carry-free model over $\mathbb F_2$ ($j=\infty$) and the Collatz shortcut map on $\mathbb Z$. Starts: every nonzero digit string of length at most 14 (integers $1\le n<2^{14}$ for the Collatz control). Per start, at most 3000 steps; escape when the expansion is longer than 240 digits. Record: fate (cycle reached, escape, undecided), the distinct cycles reached with their lengths, the number of distinct cycles reached from starts of length at most $\ell$ for each $\ell$, and the frequency of the rule $(mA+1)/\alpha$ over the first 200 steps (escaping or not).
- **Prediction recorded before the run.** The norm of $m$ from $\mathbb Q(\alpha)$ is $|\omega^j+2|^2$, $\omega^2+\omega+1=0$: 3 if $3\nmid j$ and 9 if $3\mid j$. With rules taken half the time the logarithmic norm drifts by $\tfrac12\log3-\log2<0$ or $\tfrac12\log9-\log2>0$. So I expect integer-like contraction for $3\nmid j$ and mostly escape for $3\mid j$. This is a heuristic.
- **Command.** `python3 -I run4_place.py > run4.out`
- **Limits.** As in the header; expected under 15 minutes.
- **Outcome.** (appended after the run)

### Run 4 outcome

Ran 2026-12-23, 87 s. [run4.out](run4.out). Distinct cycles reached from all 16,383 starts of length $\le14$: $R_1$ 1 (length 2; every start), $R_2$ 2 (lengths 1, 3; every start), $R_3$ 1, $R_4$ 0, $R_5$ 1, $R_6$ 1, $R_7$ 1, $R_8$ 0; the Collatz control 1. For $R_j$, $j\ge3$, all but at most 29 starts escape. The carry-free model: **686 cycles**, reached from starts of length $\le\ell$: 1, 1, 2, 3, 5, 7, 11, 17, 23, 46, 85, 177, 345, 686 ($\ell=1..14$), 796 escapes and 216 undecided at 3000 steps. Rule frequency within 0.47–0.52 everywhere. **The recorded prediction failed** for $j=4,5,7,8$: those escape too. See run 5 for the reason.

## Run 5 · a layer carry that feeds back into the branch; the Archimedean exponents of $R_j$

- **Domain.** (a) Three maps on $(\mathbb Z/4)[x]$, base $x$, multiplier $m$, all exact on every residue class $c=A(0)\in\mathbb Z/4$ and all with the rule $\mathrm{quot}(mA,x)$ on two classes and $\mathrm{quot}(A,x)$ on the other two (degree drift 0, as in the model): $\tilde T$, multiply on $c\in\{1,3\}$ (no feedback; Proposition S); $T^\flat$, multiply on $c\in\{1,2\}$ (the branch is the low bit XOR the high bit of $c$); $T^\natural$, multiply on $c\in\{2,3\}$ (the branch is the high bit). Starts: every $A$ of degree at most 7 ($4^8$ starts). Per start at most 4000 steps; escape above degree 64. Record as in run 4, with cycles counted by the degree of the start. (b) For $1\le j\le8$, the per-step growth exponent $\tfrac12\log|m(\alpha_\sigma)|-\tfrac1j\log2$ at each complex embedding $\alpha_\sigma=2^{1/j}e^{i\pi(2k+1)/j}$, in floating point; arithmetic only.
- **Command.** `python3 -I run5_feedback.py > run5.out`
- **Limits.** As in the header; expected under 15 minutes.
- **Outcome.** (appended after the run)

### Run 5 outcome

Ran 2026-12-23, 172 s. [run5.out](run5.out). (a) All $4^8-1$ starts of degree $\le7$. $\tilde T$: 62,975 periodic, 2,560 escaping (the model's fates, as Proposition S requires); **4,303 cycles**, reached from starts of degree $\le\ell$: 3, 5, 11, 35, 135, 431, 1359, 4303. $T^\flat$: 64,545 periodic, 990 escaping; **2,330 cycles**: 3, 3, 10, 25, 69, 201, 698, 2330, lengths up to more than 128 and cycle degrees up to 64. $T^\natural$: identical counts to $T^\flat$; it is $T^\flat$ conjugated by $A\mapsto-A$, which sends the classes $\{1,2\}$ to $\{3,2\}$ and commutes with both rules. (b) Largest exponent over the embeddings: $-0.144$ ($j=1$), $-0.072$ ($j=2$), then $+0.247$, $+0.361$, $+0.416$, $+0.447$, $+0.468$, $+0.481$ for $j=3..8$; the mean over embeddings (the norm heuristic of run 4) is negative for $j=4,5,7,8$. Expansion length follows the largest exponent, which explains run 4's escapes.

## Run 6 · the other class choices modulo 4; the slow base modulo 8

- **Domain.** (a) As run 5 (a), for the two remaining choices up to the conjugation $A\mapsto-A$: multiply on $c\in\{0,1\}$ (conjugate to $\{0,3\}$) and on $c\in\{0,2\}$ (self-conjugate). Starts of degree at most 7. (b) $h=x^2+x$, multiplier $x$, over $\mathbb Z/8$: the base-$h$ count of $x^n$ for every $n<2^{13}$, by the incremental code of run 2; report the count at $n=2^k$ and the least count on each dyadic range, $k\le12$, and their finite differences.
- **Command.** `python3 -I run6_more.py > run6.out`
- **Limits.** As in the header; expected under 10 minutes.
- **Outcome.** (appended after the run)

### Run 6 outcome

Ran 2026-12-23, 142 s. [run6.out](run6.out). (a) Multiply on $\{0,1\}$: 62,726 periodic, 2,809 escaping, **1,935 cycles**, by start degree 2, 3, 12, 22, 54, 163, 551, 1935. Multiply on $\{0,2\}$: 55,178 periodic, 10,357 escaping, **3,281 cycles**: 1, 1, 5, 17, 73, 225, 849, 3281. (b) $x^2+x$ over $\mathbb Z/8$, count at $2^k$, $k=0..12$: 1, 2, 3, 5, 9, 16, 27, 43, 65, 94, 131, 177, 233; third differences constantly 1; equal to $1+\sum_{i\le3}\binom{k-1}{i}$ for every $1\le k\le12$. The least count over each range equals the count at $2^k$ from $k=7$ on.

Runs used this wave: 6 of 12.
