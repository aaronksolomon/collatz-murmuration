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
