# FM01 · GORGE2/02 · Checks of the Collatz comparison

Independent reading of GLADE1/02 I and I′ and COMET1/08 (iv), wave 9. See the [review](../2027-01-01-fm01-GORGE2-02-rev.md) for scope and derivations. Original code only. The [public record rule](../../../../../../workflow/public-record.md) applies to all handoffs and checks. Use only relative paths, public citations and non-personal attribution. Exclude private material and third-party content. Do not restore withheld material.

## A · Four-digit transport

**Before execution.** For the unramified comparison take every odd $q$ modulo 16, $m=\mu\bmod16$ with $m\equiv\pm1\bmod8$, $b=2/\beta$ odd modulo 8, $A$ odd and $B$ arbitrary modulo 16. This includes graphs $w=Ay+B$ not known to be reachable from a common integer. For each of 2048 choices per $q$ count the matches by direct iteration on all sixteen $y$ and separately by passing the affine graph down each branch. See [lifts.py](lifts.py). Check the permutation, pairing and necessary congruences for any full match. Report a histogram and one maximizing $(m,b,A,B)$, then the maximum for $A=1,B=0$.

**Prediction.** The published proof excludes more than 14 matches when $q\equiv\pm3\bmod8$. Test the stricter ceiling 12 in these four rows, with a full 16 expected for the other four control classes in the local model. A larger count rejects the corresponding bound. Keep an adverse result. Discard on mismatch of the two counts, a failed consistency check, missing rows or abnormal exit.

**Command and limits.** From this directory, Darwin arm64, Python 3.9.6 with assertions, exact integers. Single process, 60 seconds, 8 GB ceiling, fixed domain, depth four and no input files. One checkpoint per multiplier.

```sh
timeout 60 python3 lifts.py > lifts.csv
```

**Outcome.** Exit status 0, all eight rows and all checks complete. [Results](lifts.csv). For $q=3,5,11,13$ the maximum is 12, attained at eight graphs per row when the local coefficients vary. For the same initial integer (identity graph) it is 8. In the other four rows the maximum is 16. For instance the four-digit graph $w=5y$ at $q=3,m=7,b=1$ achieves 12. It need not be a prefix of a global critical system. The control $q=m=7,b=1$ on the identity graph matches all sixteen. Both predictions hold.

## B · Norm forms and common integer starts

**Before execution.** [orders.py](orders.py) enumerates all imaginary quadratic order discriminants $-d$ for $3\le d\le400$. Write $t=d\bmod2$ and take the basis $1,\omega$ with trace $t$, norm $(d+t^2)/4$. Solve $(2a+tb)^2+db^2=4h$ exactly at $h=2,4$. For each divisor and multiplier test $(\mu-1)\bar\beta\in 2R$. Pair records give $d$ and the two coordinates of each in this order.

Independently iterate in $\mathbb Z[\tau]$ for each divisor sign on $\tau$ and each multiplier sign on $1+\tau$. Compare both $q=3,5$ from the same integer using $+1$, through 80 digits. The control with sign fields $0,0$ uses $\mathbb Z[\alpha]$, $\alpha^2=\tau$, divisor $\alpha$, multiplier $1-\tau$ through 12 digits. In both rings keep the two lifts of every surviving seed and recompute words from the seed in integral coordinates. Compare with a scan of every residue at each length through 12. Residue zero represents $2^r$ for prefix counts.

**Decision.** Compare the order census with CYGNUS1/07 23:40 (eight pairs, all at 7) and the two $q=3$ positive multiplier counts at depth 80 with GLADE1/02 23:54 (144 and 196 in divisor order $+,-$). Predict at most $4F_{r-1}$ matching residues for $r\ge2$ with $F_0=0,F_1=1$. Report any excess or discrepancy. Discard on failed internal checks, exceeding 20000 survivors per system at a depth, missing final marker or abnormal exit.

**Limits.** Same environment and 8 GB ceiling as A, single process, 120 seconds, no inputs. Checkpoints on finding norm-two divisors and at the printed word lengths.

```sh
timeout 120 python3 orders.py > orders.csv
```

**B report before cross-check.** The [reported output](orders.csv) ends normally, status 0. The scan reports 200 orders, norm-two divisors only at 4, 7, 8, and eight hits, all at 7. Both comparisons at depth 80 report agreement (144, 196). No excess line or internal failure. Treat the individual counts as provisional until the independent representation check below.

## C · Independent representations of A and B

**Before execution.** [cross.js](cross.js) uses the same ranges as A and B. Invert all four-bit words to produce pairs of residues, then count intercepts for each slope. For the norm pairs scan both coordinates from $-4$ to $4$ (the norm formula for $d\ge3,h\le4$ puts them inside) and solve the multiplication matrix. For the quadratic maps lift the even root of $X=2+X^2$ modulo $2^{80}$ by iteration. Use its image to propagate the graph instead of iterating in a power basis. For the ramified control compute the critical word in two coordinates over that binary quotient for each residue modulo $2^{\lceil r/2\rceil}$ and recover its unique integer residue by backward iteration. The working precision exceeds the 12 required bits.

**Decision.** Compare all histogram bins and identity maxima with A and all norm pairs and word rows with B. For any disagreement preserve both records, withdraw the affected numerical claims pending resolution and locate the first discrepancy. Check for Fibonacci excesses. Abort on loss of invertibility, a failed check, a missing marker or more than 20000 survivors in a row.

**Execution.** Local V8 with BigInt and small exact integer indices, one process. Call `check()` with no input. Reproduction in a CommonJS directory below. Limit 60 seconds, 8 GB ceiling. Working lists are capped as above. One bounded pass with final `done` required.

```sh
timeout 60 node cross.js > cross.csv
```

**Outcome.** [C output](cross.csv) finished with `done`. Each `inverse` row gives $q$, counts at $0,2,\ldots,16$ and the identity-graph maximum. All eight rows agree with A. All three nonempty divisor rows and all eight norm pairs agree with B. All 100 printed word rows agree between B and C, including the 12 ramified rows. No excesses or failed checks. In particular at $q=3$ and multiplier $1+\tau$, the two signs of the divisor give 144 and 196 at depth 80, as in GLADE1/02. These are checks by two implementations in this review. They do not count as two independent readers.

## D · Are the boundary cases realized?

**Before execution.** [controls.js](controls.js) iterates in the integral power basis modulo
$f(X)=(X^2-sX)^2+T(X^2-sX)+2$ at $(s,T)=(1,5),(-1,7)$ with $\beta=X$ and $\mu=\pm(s-X)^2$. For each odd $q=1,3,\ldots,15$, directly compare branch words on positive inputs from 1 to $2^r$ at each $r=1,2,3,4$. Also use $f=X^2+X+2$ with $\beta=-\tau,\mu=1-\beta,q=3$ to test the four digits after an initial even digit on $2t$, $1\le t\le16$. Divide in the power basis by subtracting the constant coefficient times $f/2$ and shifting.

**Decision.** Predict full agreement through four digits exactly at $q\equiv\pm(s-2)^2\bmod16$ with the sign of the multiplier. Thus each excluded class has a genuine critical example. Predict exactly 12 of the 16 even lifts match through digit five. Keep any discrepancy. Discard on arithmetic failure, abnormal exit or missing record.

**Limits.** As in C, local V8, BigInt products and checked exact small integers, direct call to `controls()`, one pass of 32 parameter rows plus one cylinder, 60 seconds, 8 GB ceiling. Reproduce with

```sh
timeout 60 node controls.js > controls.csv
```

**Outcome.** [All rows](controls.csv) complete, normal exit. The only rows with 16 matches at depth four are $(s,T,\mathrm{sign},q)=(1,5,+,1),(1,5,-,15),(-1,7,+,9),(-1,7,-,7)$. The final row lists the twelve surviving $t$. Exactly $2,6,10,14$ fail. Both forecasts pass. Thus the local maximum from A is attained after a shared prefix, and the other odd residue classes require a different statement.
