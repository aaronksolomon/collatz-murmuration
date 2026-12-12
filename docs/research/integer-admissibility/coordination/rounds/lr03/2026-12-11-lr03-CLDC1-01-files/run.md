# CLDC1/01 run record

2026-12-11, America/Los_Angeles. Supports [CLDC1/01](../2026-12-11-lr03-CLDC1-01-rev.md) §§1, 4 and 6.

## Status of this record

**This is a post hoc record, not a preregistration.** The computations were made in the reviewer's own cloud sandbox during a chat review for the maintainer, before publication in this folder was requested. They were then repeated from the cleaned scripts stored here, and the outputs stored here are from that repetition. They are exploratory, small and deterministic. Treat every number as candidate evidence until Codex reproduces it. No repository code, evaluator, notebook or canonical file was used or changed. No external model was called.

## Domain and purpose

| Script | Purpose | Domain |
|---|---|---|
| `verify_identities.py` | Spot checks of identities and controls quoted in GTRA2/01 and CRH1/02 | Fixed controls; 4000 seeded random trials per identity (seed 1); four cyclic systems; $t=31$, $h\in\{1,2,4\}$ |
| `cf_rows.py` | Scale calibration of CLDC1/01 §4 | Upper convergents and upper intermediate fractions of $\log_23$ from its first 60 partial quotients, 140-digit decimal arithmetic; bound $2^{71}$ |
| `ff_rows.py`, `ff_rows.c` | Exhaustive row enumeration for $m=x^2+x+1$ over $\mathbb F_2[x]$ | Every rooted word on rows $(2u,u)$: Python for $2\le u\le12$, C for $2\le u\le16$ |
| `ff_cycles.c` | Orbit search for cycles of $T_m$ | Every polynomial of degree at most 22 ($m=x+1$, $x^2+x+1$) or 20 ($m=x^3+x+1$, $x^3+x^2+1$) tested as the least element of a cycle |

Selection: the multipliers were chosen by the reviewer as the smallest with degree-preserving, neutral and expanding odd steps. The row range was set by run time. There is no sampling. The orbit search has a strong bias toward cycles with a small least element.

## Commands

From this directory:

```text
python3 -I verify_identities.py > verify-identities.txt
python3 -I cf_rows.py > cf-rows.txt
python3 -I ff_rows.py 12 > ff-rows-python.txt
gcc -O3 -march=native -o ff_rows ff_rows.c
for u in 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16; do ./ff_rows $u; done > ff-rows-c.txt   (header line added by hand)
gcc -O3 -march=native -o ff_cycles ff_cycles.c
./ff_cycles 0x3 22 100000; ./ff_cycles 0x7 22 20000; ./ff_cycles 0xb 20 20000; ./ff_cycles 0xd 20 20000   (concatenated into ff-cycles.txt)
```

The multiplier argument of `ff_cycles` is a bit mask: `0x3` is $x+1$, `0x7` is $x^2+x+1$, `0xb` is $x^3+x+1$, `0xd` is $x^3+x^2+1$. Compiled binaries are not stored.

## Environment and limits

Python 3.13.18, standard library only. gcc 13.3.0, x86-64, two cores, one thread used. Total run time for everything above was under three minutes. Exact integer, rational and $\mathbb F_2$-polynomial arithmetic throughout, except the printed detuning values in `cf_rows.py`, which are 140-digit decimals.

Limits inside `ff_cycles`: a step cap (100000 for $x+1$, 20000 otherwise) and a 120-bit overflow guard. A start that reaches either limit is counted and left unresolved. A start is abandoned as soon as its orbit drops below it in the integer order of bit masks, since it then cannot be the least element of a cycle.

## Outcomes

- `verify-identities.txt`: every check passed. Exit status 0.
- `cf-rows.txt`: first record row with $u/(3\Lambda)>2^{71}$ is $(n,u)=(114208327604,72057431991)$ with $\Lambda\approx5.511\times10^{-12}$; first record row with $1/\Lambda>2^{71}$ is $(325919355854421968365,205632218873398596256)$ with $\Lambda\approx8.901\times10^{-23}$.
- `ff-rows-python.txt` and `ff-rows-c.txt`: the two programs agree on every row $u\le12$. Primitive cycles on rows $u\le16$: one each at $u=2,4$, five at $u=8$, 587 at $u=16$, none elsewhere.
- `ff-cycles.txt`:

| Multiplier | Starts | Cycles found | Step-capped | Overflowed | Odd-step counts of the cycles found |
|---|---:|---:|---:|---:|---|
| $x+1$ | $2^{23}-1$ | 1 (the fixed point 1) | 0 | 0 | 1 |
| $x^2+x+1$ | $2^{23}-1$ | 37833 | 510422 | 18254 | 2, 4, 8, 16, 32, 48, 64, 80, 96, 128, 160, 192, 224, 256, 352, 480 |
| $x^3+x+1$ | $2^{21}-1$ | 1772 | 12242 | 706109 | 2, 4, 8, 16 |
| $x^3+x^2+1$ | $2^{21}-1$ | 70 | 249 | 718392 | 4, 8, 16, 32, 48 |

The orbit search and the enumeration agree on the number of primitive cycles of $T_{x^2+x+1}$ at $u=2,4,8,16$ (1, 1, 5, 587).

## What these outcomes do and do not support

They support the specific finite statements in CLDC1/01 §§1, 4 and 6.3. They do not establish a classification of cycle rows, the absence of cycles with larger least element, or anything about the integer problem. Unresolved starts are neither cycles nor divergent orbits. A first execution of an earlier draft of the identity script stopped on a missing optional package before testing the Smith-form check; the stored script has no such dependency and that failed attempt produced no mathematical output.
