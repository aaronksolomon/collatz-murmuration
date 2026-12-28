# CAIRN1 run record, XP01 wave 2

Sandbox: the seat's own cloud workspace, 2 cores, gcc `-O2`, exact arithmetic. Limits per run: 30 minutes wall, 8 GB. Wave 2 runs are numbered W1, W2, … (at most twelve). Freeze rule of the board (addendum of 2026-12-27): **this file, with the prediction below and [model.py](model.py), is pushed in a commit of its own before run W1.**

## Prediction for the critical systems — frozen before run W1

**Systems.** $\mathbb Z[\tau]$, $\tau^2=\tau-2$, $\mu=\bar\tau^2=-1-\tau$; $T_\pm(z)=z/\tau$ if $\tau\mid z$, else $(\pm\mu z+1)/\tau$. $T_+$ is the steward's system of the [digest](../2026-12-23-xp01-CLDC1-01-int.md) §3.

**What I had seen.** COBALT1/02 §3.2, every cycle listed there (to least norm 199,651), and GCR2/01 §1. So the calibration below uses data I had seen. **Only the range $(2\cdot10^5,10^6]$ is a forecast.**

**Model** ([model.py](model.py), output [model.out](model.out); no iteration of the map):

1. A balanced row $u$ (length $2u$) carries on average $E(u)=\binom{2u}{u}/(2u)\big/4^{u+1}\sin^2(\pi u\omega_\pm)$ cycles, with $\omega_+=2\arctan(\sqrt7)/\pi$ and $\omega_-=\omega_++\tfrac12$ (GCR2/01 §1; rooted count over $2u$, which differs from the primitive count only negligibly at these $u$).
2. A cycle on row $u$ has least norm $N_{\min}=K\cdot8\sqrt\pi\,E(u)\sqrt u$. The scale comes from $\lvert z_{\min}\rvert\approx C/(\sqrt u\,\lvert\sin\pi u\omega\rvert)$: the least of $2u$ rotations of $c_W/D_W$ with $\lvert D_W\rvert=2^{u+1}\lvert\sin\rvert$. $\log_{10}K$ is uniform on the range seen in the 22 listed cycles, $[-0.43,3.78]$ (median 1.77).
3. A filling factor $f$ (cycles found over model expectation, least norm $\le2\cdot10^5$): $f=0.20$ for $T_+$, $0.25$ for $T_-$.
4. A census with 128-bit coordinates sees only cycles whose greatest norm is below about $2^{236}$. On the listed cycles the greatest norm is about $2.5\sqrt u$ bits, so I restrict to rows $u\le9000$.

**Forecast.** Count the *new* cycles: least norm in $(2\cdot10^5,10^6]$, length at most $10^6$, all coordinates below $2^{118}$.

- **P1.** $T_+$: about **14** new cycles (model $13.8$). **Refuted if the count is below 5 or above 35.**
- **P2.** $T_+$: **at least half of the new cycles lie on row $u=5051$** (length 10102, the convergent after which the partial quotient is 27). The model puts 13.4 of its 13.8 there. Refuted if fewer than half do.
- **P3.** $T_-$: about **1** new cycle (model 0.7). Refuted if more than 4.
- **P4.** Every new cycle is balanced ($n=2u$). Refuted by one that is not.
- **Calibration check (not a forecast).** The census reproduces every cycle of COBALT1/02 §3.2 with least norm at most $2\cdot10^5$ that lies within the caps.

The model is crude (a scale argument and a fitted spread). Its one sharp content is that the burst row 5051, whose baseline is $E=397$ but where one cycle is known, carries many more cycles at least norms above $2\cdot10^5$.

## Run W1 — the census that tests P1 to P4

**Domain.** For each sign, every nonzero $z=a+b\tau$ with $N(z)=a^2+ab+2b^2\le10^6$, processed in increasing norm. A label array covers every point of norm at most $10^7$. Each walk runs until it meets a labelled point (merge, fate inherited), a point of its own walk (a new cycle, traversed once and recorded with length, odd count, least norm and point, and greatest norm in bits), a coordinate above $2^{118}$, or $10^6$ steps. Overflow and cap are both "unresolved", and points so labelled pass that fate on. **Completeness:** every cycle with least norm $\le10^6$, length $\le10^6$ and coordinates below $2^{118}$ is found, unless an earlier unresolved walk ran onto it and stopped there; the number of unresolved walks is reported. Source: [census_tau.c](census_tau.c). Wall limit: 25 minutes per sign, after which the census reports the norm reached. Both signs in parallel.
