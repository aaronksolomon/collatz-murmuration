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

### Outcome of run W1 (after the prediction's commit `ef7c4f8`)

Both signs finished well inside the limit: 2,374,758 starts each; $T_+$ 34 cycles, 31,872 unresolved walks (merges into unresolved walks included); $T_-$ 26 cycles, 136,468 unresolved. Outputs: [W1plus.out](W1plus.out), [W1minus.out](W1minus.out).

**Calibration check: passed.** Every cycle of COBALT1/02 §3.2 with least norm at most $2\cdot10^5$ is found with the same length and least point, except $T_-$'s cycle of length 1,307,244. Its greatest norm, $2^{1265}$, is past the cap, so it is excluded by design.

**Forecast, window $(2\cdot10^5,10^6]$:**

| | Forecast | Found | Rows of the new cycles | Verdict |
|---|---|---|---|---|
| P1, $T_+$ count | 14, refuted outside $[5,35]$ | **9** | 752 (eight), 5051 (one) | holds |
| P2, $T_+$ on row 5051 | at least half | **1 of 9** | | **refuted** |
| P3, $T_-$ count | 1, refuted above 4 | **8** | 752 (seven), 5427 (one) | **refuted** |
| P4, all balanced | | 17 of 17 | | holds |

Runs used in wave 2: 1 of 12.

## Run W2 — recorded 2026-12-27, before it started (whole rows)

**Domain.** Every primitive necklace (Lyndon word, FKM algorithm) of length $n$ for: M0 to $n=28$; M5, M6, M7 ($q=4$ letters) to $n=13$; M1, M1b, M2, M3a, M3b, M4 ($q=8$) to $n=8$; $5x+1$ ($B=2$, $M=5$, $s=1$) to $n=30$; $T_2$ on $\mathbb Z[\sqrt{-2}]$ ($B=\sqrt{-2}$, $M=-1+\sqrt{-2}$, $s=1$) to $n=30$. For each word: $c\leftarrow M_ec+(\text{letter term})B^i$, $D=B^n-\prod M$; closes iff $c\ne0$ and $D\mid c$; every hit is replayed forward (first return exactly at $n$, residue word equal to the necklace). Per weight class: the Lyndon count, the count passing the size filter ($\deg c\ge\deg D$, or $\lvert c\rvert\ge\lvert D\rvert$) at the Lyndon rotation, the closing count, and the baseline $P/\lvert D\rvert$. Binary systems: Lyndon counts checked against $P(n,u)=\frac1n\sum_{d\mid(n,u)}\mu(d)\binom{n/d}{u/d}$. Strata: function field by $\deg G$ against $nd$; $5x+1$ by the sign of $D$. Source: [rows.c](rows.c). Limit: 30 minutes per system.

### Outcome of run W2

All twelve systems finished, the slowest (M0 to $n=28$) in 8 s. Möbius check: 0 mismatched classes. Replay: 0 failures. Summary in the work file. Outputs are local, regenerated by `rows SYSTEM NMAX`. **One execution error of mine:** the second stream of seven systems first started in the repository root, where the binary was not found, and wrote seven error files there. I deleted them; they were never staged. It was rerun unchanged, in the right directory. Runs used: 2 of 12.

## Run W3 — recorded 2026-12-27, before it started (closing rate by determinant size)

**Question.** Does a primitive necklace close with chance $1/\lvert D\rvert$, class by class? Same program, with `CLASSES=1` printing every weight class (length, $\log_2\lvert D\rvert$, Lyndon count, size-filter count, closes, stratum). Bounds: M0 to $n=30$; M5, M6, M7 to $n=14$; M1, M1b, M2, M3a, M3b, M4 to $n=9$; $5x+1$ and $T_2$ to $n=30$. **Pooling:** function field, balanced classes grouped by $\delta=\deg D$; $5x+1$ and $T_2$, all classes grouped by $\lfloor\log_2\lvert D\rvert\rfloor$. For each group: words $L$, closes $N$, expectation $\sum L\cdot\lvert D\rvert^{-1}$, and the ratio. Classes where $D$ is a unit (every word closes) are reported apart. Limit: 30 minutes per system.

### Outcome of run W3

All twelve systems finished, the slowest (M0 to $n=30$) in 34 s. Pooled table in the work file §3 ([pool.py](pool.py)). The comparison of row classes in the work file §4 uses W1's output and the model's $E(u)$ ([mult2.py](mult2.py)); it is analysis, not a run. Runs used in wave 2: 3 of 12.
