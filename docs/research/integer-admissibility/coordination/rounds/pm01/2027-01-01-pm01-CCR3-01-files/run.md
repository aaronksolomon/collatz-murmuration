# CCR3/01 run record (pm01, outside review)

Program: [review_checks.py](review_checks.py), my own, written from the definitions in the steward's notes. The functions of R1 were written without opening the programs of any seat or of the steward; for R2 and R3 see their entries. Exact integer arithmetic for the digit counts, the window totals, the values $c_U$ and the tree; floating point for the correlations and for the sums $S(h)$ (a fast Fourier transform of length $G$, and direct sums at single frequencies). Limits: five minutes of wall time, 2 GB of memory, one process.

## Disclosure: the first runs had no record

On 2027-01-01 between 20:15 and 20:27 I ran these checks while reading, first as scratch programs and then as one program, before this record existed. The numbers in the review's §1 and §3 were seen in those runs. Nothing was set beforehand except the values the steward had published, which the runs were to meet or miss. The scratch programs are not kept. The run below repeats all of it with the saved program; a reader should treat the comparison values as known to me when it ran.

## R1 — recorded at 20:39, before the run

- **Command,** from this directory: `python3 review_checks.py all 400000 > review_checks.out`
- **Domain and comparison.**
  - *Digits* (C72, C73; [CLDC1/29](../2026-12-31-pm01-CLDC1-29-int.md) §2): padded binary digit changes of $3^t$, $t<400{,}000$; rows from 200 standardized by the fair-coin model. Expected: $4S_J/J^2=1.58497$; correlations $-0.332,0.111,-0.040,0.014,-0.005$ at lags 1 to 5; variance $0.493$ for sums over 100 rows.
  - *Seeds* (C74, C75; [CLDC1/35](../2027-01-01-pm01-CLDC1-35-int.md) §2): changes among the lowest $j$ binary digits of $3^tN$ over $\lceil0.64j\rceil$ rows, $j=63,64$, for $N=\pm1,\pm\tfrac17,\pm\tfrac37,\pm\tfrac1{189}$ modulo $2^j$. Expected: 1475 and 1502 for $\tfrac1{189}$; 1474 and 1501 for the best of the four classes.
  - *Notes* (C43; CLDC1/35 §3): critical rows $v=9,\dots,14$, $m$ nearest to $v\log_23$, $G=2^m+3^v$, $c_U=\sum_j3^{v-j}2^{a_j}$ over all $\binom mv$ words. Expected ratios $0.936,0.835,1.095,0.978,0.857$ at $v=9,\dots,13$. Mine, not the steward's: for $h$ nearest $Gp/q$, the note against the product of a local factor $\lvert\mathbb E\,e(pc_U/q)\rvert$ and a size factor $\lvert\mathbb E\,e(\beta c_U)\rvert$, $\beta=h/G-p/q$; and the loudest note at a prime factor of $G$ below 2000.
  - *Tree* ([CLDC1/34](../2027-01-01-pm01-CLDC1-34-int.md) §5): leaf counts of the inverse tree of the shortcut map, multiples of 3 removed; every residue to depth 8; ten roots to depth 50. Expected: mean $(4/3)^k$; $\lvert z_k\rvert\le1.36$ for the roots $1,5,7,-1,11,25$. Mine: the correlation of $z_k$ with $z_{k+1}$ over $k=13,\dots,50$.
- **Failure:** any of the steward's values missed beyond its last printed digit (beyond $0.01$ for a correlation or a variance).
- **Environment.** Linux, x86-64; Python 3.13; numpy 2.5.

## Outcome
- **R1** — started 20:40, finished within the minute, exit 0 ([review_checks.out](review_checks.out)). **Every comparison held.** Digits: $4S_J/J^2=1.584973$; correlations $-0.3321,+0.1113,-0.0396,+0.0143,-0.0054$; block variance $0.493$. Seeds: 1475 and 1502 against 1474 and 1501; the seeds $1,-1$ have 669, 668 and 670, 669. Notes: the five ratios to three decimals; the mean of $\lvert S(h)\rvert^2/K$ is $0.996,0.989,1.004,0.999$ at $v=9,\dots,12$. Tree: the mean is $(4/3)^k$ to four decimals at depths 1 to 8; the greatest $\lvert z_k\rvert$ for the six roots is $1.36$.
- **Mine, with no earlier value to compare:** the local and size factors (printed for $v=12,13$); the notes at prime factors of $G$ ($4.3\sqrt K$ and $8.0\sqrt K$ at the factor 5, $v=10$ and $13$); the correlations of $z_k$ with $z_{k+1}$ ($-0.54,-0.48,-0.51,+0.28,-0.44,-0.42,-0.47,-0.42,-0.13,-0.18$ for the roots $1,5,7,-1,11,25,13,17,35,101$).
- The output is identical, line for line, to that of the unrecorded run of 20:27, apart from six added lines (the loudest note at $q=16,32,64$ on two rows). Runs: one recorded, after unrecorded ones as disclosed above.

## R2 — recorded at 20:43, before the run

- **Command,** from this directory: `python3 review_checks.py width > width.out`
- **Why.** After R1 I found, from CLDC1/35 §3 and one line of the steward's second program ([notes2.py](../2027-01-01-pm01-CLDC1-35-files/notes2.py)), that it already removes every $h$ within 2 of $G$ times a fraction of denominator $2^i3^j\le32768$ and reports what is left: $30.8\sqrt K$ at $v=12$, $79.6\sqrt K$ at $v=14$. The size factor of R1 gives each loud note a width of several units of $h$, so those remainders may be the skirts of the notes already named.
- **Domain.** Rows $v=12$ and $v=14$; the same fractions; arcs of half-width $w=2,4,8,16,32,64$.
- **Predictions.** At $w=2$ the loudest note left is the steward's ($30.8$ and $79.6$, to one decimal) and lies within 4 of $G$ times a fraction of denominator at most 243. It falls as $w$ grows. **Failure of the reading:** the loudest note left at $w=2$ is farther than 8 from every such fraction, or the loudest left does not fall between $w=2$ and $w=16$.
- **Not run into all.** `all` is unchanged, so R1's output is still what the saved program prints.

## Outcome of R2
- **R2** — started 20:43, finished within the minute, exit 0 ([width.out](width.out)). **Both predictions failed.** At $w=2$ the loudest note left is $6.57\sqrt K$ at $v=12$ and $28.13\sqrt K$ at $v=14$, not the steward's $30.8$ and $79.6$; and it lies near no fraction of denominator at most 243. At $v=14$ it does not fall at all from $w=2$ to $w=32$. **So the remainders are not the skirts of the notes already named; that reading is withdrawn.** The comparison was also not like for like: I removed every $2^i3^j\le32768$ and kept $0.464$ and $0.924$ of the frequencies, where the steward kept $0.743$ and $0.969$. At $w\ge16$ on $v=12$ almost nothing is kept and those lines mean nothing.
- The same command was run once more, unrecorded, after a change to one print statement that silences a warning for an empty selection; the output is unchanged.

## R3 — recorded at 20:44, before the run

- **Command,** from this directory: `python3 review_checks.py residue > residue.out`
- **Why.** Before R2 I had seen one line of the steward's notes2.py, found by a search for the words "minor arc"; after R2 I read it whole. Its fractions are those of denominator $2^i3^j$ with $i\le8$ and $j\le7$ (family A); mine in R2 were all $2^i3^j\le32768$ (family B). That would explain the difference if the steward's unidentified notes sit at powers of 2 above $2^8$ or powers of 3 above $3^7$.
- **Domain.** Rows $v=12,14$; arcs of half-width 2; the loudest note left by each family, placed at the fraction of least 3-smooth denominator below $G/20$ within half a unit of $h$. A random $h$ meets such a fraction of denominator $q$ with chance about $q/G$, so a placement counts only when $q/G$ is small.
- **Predictions.** Family A gives the steward's $30.83$ and $79.55$; each of the two is placed at a fraction whose denominator has $i\ge9$ or $j\ge8$, with $q/G<0.01$. Family B gives R2's $6.57$ and $28.13$. **Failure:** family A misses the steward's values, or its loudest note has no such placement.

## Outcome of R3
- **R3** — started 20:44, finished 20:45, exit 0 ([residue.out](residue.out)). **Held.** Family A keeps $0.743$ and $0.969$ of the frequencies and leaves $30.83\sqrt K$ and $79.55\sqrt K$, the steward's values. Those two notes sit at $97/512$ (offset $-0.16$, $q/G=0.0005$) and $409/1024$ (offset $-0.08$, $q/G=0.0001$). Family B leaves $6.57\sqrt K$ at $v=12$, with no 3-smooth denominator below $G/20$ near it, and $28.13\sqrt K$ at $v=14$, at $26845/55296$ (denominator $2^{11}3^3$, $q/G=0.006$).
- Runs in all: three recorded (R1 to R3), after the unrecorded ones disclosed at the top and the one repeat noted under R2.
