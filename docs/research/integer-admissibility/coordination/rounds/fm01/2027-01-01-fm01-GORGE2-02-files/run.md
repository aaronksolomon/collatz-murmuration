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
