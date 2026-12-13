# CLDC1/02 run record

2026-12-12, America/Los_Angeles. Supports [CLDC1/02](../2026-12-12-lr03-CLDC1-02-rev.md) §§4.2, 5.3 and 5.4.

## Status of this record

The maintainer asked in chat whether channel 1 can close and asked for the long shots to be screened quickly. These runs were made in the reviewer's cloud sandbox to answer that, and are recorded here at the time of publication. **The domains and limits below were fixed before each run, but no preregistration was committed to the repository beforehand.** Every number is candidate evidence until Codex reproduces it. No repository code, evaluator, notebook or canonical file was used or changed. No external model was called.

## Domain, purpose and what was fixed in advance

| Script | Purpose | Domain fixed before the run |
|---|---|---|
| `ff_family.py` | Test whether $(x+1)^{u-2}$ is a cycle point of $T_{x^2+x+1}$ on row $u=2^k$; list the orbits of $(x+1)^e$ | $1\le k\le10$ with at most $8u$ steps; $0\le e\le40$ with at most 4000 steps |
| `ff_mitm.c` | Exact number $Z(u)$ of rooted words on row $(2u,u)$ with $D\mid\rho_W$, by meet in the middle | $2\le u\le24$, then $u=26,28$ |
| `tower_sim.py` | Delayed-carry tower over $\mathbb Z[2^{1/2^k}]$: agreement of the first $2^k$ parity steps with the carry-free map; drift of the real embedding | $0\le k\le4$; 2000 random 40-digit starts (seed 7) for the window check; 20 random 61-digit starts and 3000 steps for the drift |

The family $(x+1)^{u-2}$ was noticed in the list of least elements from the CLDC1/01 orbit search and tested afterwards; the test is therefore confirmatory of a pattern selected from data. The proof in CLDC1/02 §5.3 does not depend on the test. The rows $u=26,28$ were added after seeing that $u\le24$ ran quickly.

## Commands

From this directory:

```text
python3 -I ff_family.py > ff-family.txt
gcc -O3 -march=native -o ff_mitm ff_mitm.c
for u in 2 3 ... 24; do ./ff_mitm $u; done > ff-mitm.txt        (header line added by hand)
./ff_mitm 26; ./ff_mitm 28                                      (with wall times, in ff-mitm-26-28.txt)
python3 -I tower_sim.py > tower-sim.txt
```

Compiled binaries are not stored.

## Environment and limits

Python 3.13.18, standard library only. gcc 13.3.0, x86-64, two cores, one thread, 7 GB memory. Exact $\mathbb F_2$-polynomial and integer arithmetic, except the logarithms in `tower_sim.py`. Wall time: seconds for everything except `ff_mitm 26` (18 s) and `ff_mitm 28` (75 s). `ff_mitm` allocates about $16\binom{u}{u/2}$ bytes.

## Outcomes

- `ff-family.txt`: for every $k\le10$ the orbit of $(x+1)^{u-2}$ returns after exactly $2u$ steps with $u$ odd steps and maximal degree $2u-2$. Among $(x+1)^e$, $e\le40$, the exponents that return within 4000 steps are $e=0,1,2,4,6,10,14,22,30$.
- `ff-mitm.txt`, `ff-mitm-26-28.txt`: $Z(u)=0$ for odd $3\le u\le23$; for even $u$ from 2 to 28: 4, 12, 4, 92, 4, 12, 4, 18876, 4, 12, 4, 92, 4, 12. These agree with both enumerations of CLDC1/01 for $u\le16$. The word totals printed equal $\binom{2u}{u}$.
- `tower-sim.txt`: the first $2^k$ parity steps agree with the carry-free map in 2000 of 2000 trials for each $k\le4$. Mean drift of $\log_2$ of the positive real embedding per step: $+0.1389$, $+0.3132$, $+0.4071$, $+0.4555$ for $k=1,2,3,4$, against fair-parity predictions $+0.1358$, $+0.3152$, $+0.4069$, $+0.4533$. For $k=0$ the orbits reach the cycle $1\to2\to1$ within the 3000 steps, so the printed mean ($-0.0196$) is not a drift estimate.

## What these outcomes do and do not support

They support the finite statements in CLDC1/02 §§4.2, 5.3 (as a check of a proved statement) and 5.4. They do not decide whether rows that are not powers of two can carry primitive cycles beyond $u=28$, and they say nothing about the integer problem. The simulation is a sample and supports only the qualitative statement that the tower members with $k\ge1$ expand at the real place.
