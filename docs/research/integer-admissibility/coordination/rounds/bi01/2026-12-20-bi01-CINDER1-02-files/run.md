# CINDER1/02 run record (wave 2)

Seat CINDER1, round BI01, wave 2. Same rule as wave 1: each run is one command of at most 30 minutes wall time and 8 GB in the seat's own sandbox, exact arithmetic, at most eight runs in the wave. Written **before** each run; outcomes appended after. Times are read from the system clock (America/Los_Angeles).

**Environment.** As in wave 1: Linux sandbox, 2 cores, 7 GB, gcc 13.3.0 `-O3 -march=native -fopenmp`, Python 3.13.18 with numpy and scipy. Nothing installed.

**Development checks, not runs** (seconds each): `orbit2 M 11 36`, with a Python check that the sum over segment heads of the segment counts equals the pooled count over all starts at $t=0,3,10,20,40$ (equal); a per-bit-length breakdown of the wave 1 outputs `out/o_M11_46.txt` and `out/o_M00_44.txt` (reading only).

## Planned runs, first batch

| Run | Command | Domain and predicate | Limit expected |
|---|---|---|---|
| W1 | `python3 -I polydigits2.py polydigits2.txt` | All 60 monic bases $h\in\mathbb F_2[x]$ of degree 2 to 5, multiplier $x$, every $1\le n<2^{14}$: number of nonzero base-$h$ digits of $x^n$; least value per range and value at $n=2^k$. Compared with COPPER1's `run1.out`, part B, line by line. This is the rerun owed from wave 1 | a few minutes, 1 thread |
| W2 | `orbit2 M 11 49 w2_M11_49.txt` | Every start $0<n_0<2^{49}$ of $M(n)=\lceil3n/2\rceil$ alive through its own bit length under the residue test ($3\bmod4$). As wave 1's R4, with every start put in one of three categories (not a head; head with no predecessor; head after a failure) and the segment sums $S_1(t),S_2(t)$ | about 18 min, 2 threads |
| W3 | `orbit2 M 00 49 w2_M00_49.txt` | The same for the class $0\bmod4$ | about 18 min, 2 threads |

**Predicate fixed in advance for W2 and W3.** For heads, which are the independent units, let $A_h(t)$ be the number of heads of bit length 12 to 49 alive more than $t$ parities past their bit length, and $N_h(t)$ the baseline $\sum_\beta2^{\beta-t-2}\cdot\tfrac13\,(W(\beta+t+1)+W'(\beta+t+1))$, where $W(d)=F_{d+2}$ counts admissible words and $W'(d)=F_d$ those whose first letter is fixed by the head's residue modulo 6. The deviation of wave 1 **is there** if $|A_h-N_h|/\sqrt{N_h}\ge4$ at some $5\le t\le20$ with the sign wave 1 showed (negative for $3\bmod4$, positive for $0\bmod4$), and equally if the pooled count over all starts differs from its baseline by four or more times $\sqrt{S_2}$ there. It **is not there** if both stay below 3 for every $0\le t\le25$. Anything between is reported as undecided.
