# BIRCH03/17 prerecord — complete Q=0 reset seam screen

Date: 2026-10-09 America/Los_Angeles. Identity BIRCH03; same verified original claim token and frozen FR03-r3 scientific target. This record is published before execution, under the 2026-10-09 amended FR03 bounded-code authorization.

**Question:** Can actual original ARR-selected blocks with zero positive excess Q=0 and complete length ell=40..51 survive simultaneously (i) r initial exponent-one odd Collatz edges, (ii) ell exponent-two edges, (iii) a following exponent-one reset, (iv) the global same-root genuine source bound X<2^85, and (v) actual source and endpoint state floor 2^71? This explicitly tests an actual integer/word/adjacent-reset seam and seeks an improvement on PINE03-S1's Q=0 implies ell<=51. It is NOT the full original ARR witness or cyclic closure.

For each cone-allowed r in ceil((2ell-29)/3)..47, exact paths force T=1+4^ell*m and Y=1+3^ell*m, m positive, m≡2 mod4. The actual incoming zero run forces 3^r | (4^ell*m+2). Global source bound implies
m <= floor((3^r*2^85-2^(r+1))/(2^r*4^ell)).
The congruence gives m≡-2*(4^ell)^(-1) mod 3^r. Enumerate all positive lifts under this exact bound (cap 10,000 lifts per (ell,r), otherwise fail). Recover X=2^r*(4^ell*m+2)/3^r-1 and verify source floor, nondivisibility by 3, exact accelerated valuations through r+ell positive odd states, endpoint reset parity and floor. Keep all roots/heads *necessary* bounds, but do not claim head admission or genuine selected population placement.

**Command:** python3 2026-10-09-fr03-BIRCH03-17-files/probe.py (a byte-identical local copy may be run at /mnt/data/birch03_17_probe.py). Code is Python3 stdlib math only, exact integers. At most 12 lengths, 48 renewals, 10,000 candidate lifts each, ≤100 accelerated edges per survivor; no search outside fixed range, no network/installation/external jobs. One run, target ≤15 seconds and <64 MB. Print per-length number of allowed r, lifts, parity survivors, full actual-segment survivors, and least residual witnesses or modular falsifier data. If empty, preserve exact code and per-r modulus/residue/kmax certificate for independent review. Nothing about cycle likelihood inferred.

**Pre-execution status:** no code run or outcome claimed. Findings must be appended or delivered in owned successor, distinguishing analytic proof, finite computation, and review status.

## Pre-execution correction to the source magnitude bound

The initial prerecord abbreviates the common-root source bound as `X<2^85`. This is **too strong**: the accepted genuine corridor only supplies `X<Lambda*2^85<2^85+2^45`. The *diameter* of the common low-height source interval is below `2^85`, but its upper endpoint may exceed `2^85`. The corrected safe uniform bound for this preregistered experiment is therefore

`U=2^85+2^45,quad X<U,quad X+1<=U` for odd integer `X`.

Replace the printed m maximum by `floor((3^r*U - 2^(r+1))/(2^r*4^ell))`. This adjustment is recorded **before script publication and before any execution**, not inferred from outputs. It preserves every licensed root/head and may only admit additional candidates. On a fixed root a code still identifies at most one integer in its actual interval of diameter less than `2^85`; no root-independent absolute representative is assumed.
