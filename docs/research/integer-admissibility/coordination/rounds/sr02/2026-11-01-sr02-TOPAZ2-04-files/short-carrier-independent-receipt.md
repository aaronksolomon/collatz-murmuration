# Independent arithmetic receipt — short native correction carriers

Date: 2026-11-01. Internal implementation/reviewer: capacity_audit.
Status: **PASS on the preregistered fixed domain; independent results agree with the primary output.**

This numerical receipt is separate from the [analytic review](fragment-correction-review.md). Neither one asserts an actual native cycle or excludes the full row.

## 1. Authority, domain and preserved command

The root reported the preregistration remotely published and verified before execution:

- Registration commit: 36c305188fad0996c79b2efa41afd6a6bc2d5987.
- Registration Git blob: e270b2f17196880e57ebd5ba28d4f8fcef7e9170.
- Local [run.md](run.md) SHA-256: 68de7001b3290303abd08cc9e231ad06cceb909f95c4cfd816422b89d055cc76.

The continuing invocation and explicit root readiness message authorized this independent execution after its code was preserved. The exact domain was unchanged: row \((10456,6597,3859)\), cutoff 32, and the eight registered minimum heights
\[
605,\ 2111,\ 68059,\ 100000,\ 500000,\ 930707,\ 933143,\ 960407.
\]
No other heights, rows, cutoffs, words, native paths or time horizons were tested.

Executed once from the repository checkout:

~~~sh
timeout 25s python3 docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-04-files/verify_short_carriers_independent.py > docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-04-files/short-carrier-independent-result.json 2> docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-04-files/short-carrier-independent-stderr.txt
~~~

The process finished with exit status **0**. Tool-measured wall time was **0.345829317 seconds**; program-measured elapsed time was **0.3278229480019945 seconds**. CPU limits were 15 seconds soft / 20 seconds hard; the address-space limit was 256 MiB. Standard error is empty. No timeout, memory failure, interval ambiguity or censoring occurred. There was no retry, precision expansion or domain expansion.

## 2. Independent method and its boundary

The primary code was inspected before the independent implementation was written. The independent program does not read the primary output. The independent run finished before the saved primary output was read for comparison.

The primary implementation compares exact integer powers and uses binary search. The independent implementation instead encloses each logarithm with rational intervals. For \(p>q>0\), it sets
\[
t=(p-q)/(p+q),\qquad \log(p/q)=2\operatorname{atanh}(t).
\]
It rounds \(t\) outward to fixed 128-bit dyadic endpoints. At those endpoints it uses eight atanh terms; the positive omitted tail supplies a strict lower bound, and the geometric bound
\[
\frac{2t^{17}}{17(1-t^2)}
\]
supplies a strict upper bound after the eight-term partial sum. The precision and term count are fixed in the preserved code. An unresolved sign would raise an error, with no automatic increase.

For each registered height, a direct scan of \(0\le s\le10456\) stops at the first count whose capacity lower bound exceeds the demand upper bound. Every preceding count has its capacity upper bound at most the demand lower bound. A separate strict monotonicity check covers the loss of one long slot when \(s\) increases.

The complete rational interval endpoints, last excluded/first unexcluded gap certificates, count totals and scan transcript hashes are in the preserved output. This is exact arithmetic reproduction by a different method; it is not blind independence or a native trajectory check.

## 3. Exact result

Both implementations obtain
\[
\frac{1651591268521132146233}{10^{24}}
<E<
\frac{1651591268521132146234}{10^{24}}.
\]

Let \(s\) be the number of circular A/B fragments of length less than 32 that contain at least one odd source. The table gives the smallest count not excluded by the ONE scalar inequality
\[
E<s\log(1+38/(11m))+
\left\lfloor\frac{10456-s}{32}\right\rfloor
\log(1+2/3^{16}).
\]

| Assumed minimum lower bound | Necessary \(s\) | Largest excluded \(s\) | Long-slot bound at excluded / first unexcluded count |
|---:|---:|---:|---:|
| 605 | 1 | 0 | 326 / 326 |
| 2111 | 2 | 1 | 326 / 326 |
| 68059 | 33 | 32 | 325 / 325 |
| 100000 | 48 | 47 | 325 / 325 |
| 500000 | 237 | 236 | 319 / 319 |
| 930707 | 442 | 441 | 312 / 312 |
| 933143 | 443 | 442 | 312 / 312 |
| 960407 | 456 | 455 | 312 / 312 |

The capacity decreases with the minimum \(m\), so each row remains a necessary count when the actual minimum is at least the displayed value. In particular, the adopted proper-first-hit floor \(m\ge68059\) gives **at least 33 short positive-correction pieces in every circular representation**. The all-sector adopted floor 605 gives only one. The 2111 improvement is a reviewed candidate with its existing status.

The larger displayed cap values must not be treated as lower bounds for every cycle. For example, the 443-piece statement applies at \(m\ge933143\), not automatically to every candidate satisfying \(m\le933143\).

The first unexcluded count is feasible only for this scalar upper bound. It need not admit the required number and lengths of fragments, actual native endpoints, compatible signed seams or full closure. Short fragment anchors can overlap, so this count is not a count of distinct low odd states.

## 4. Saved-output comparison and evidence

The comparison inspected the saved results only; it reran neither implementation. All eight necessary counts, all eight largest excluded counts, both long-slot columns and the displayed strict demand interval match. Both outputs report zero native transitions and zero words enumerated.

| Artifact | SHA-256 |
|---|---|
| [short_carrier_inputs.json](short_carrier_inputs.json) | f8ea9f3903a16cbfca81b493943e4dbe738e8e9199add1dfb3b4a044d232d590 |
| [verify_short_carriers.py](verify_short_carriers.py) | 801e6b0f1fb8d4abdd94416ae5b2f92054a75867f76fb988e030afad8144ff89 |
| [short-carrier-result.json](short-carrier-result.json) | 114560696b3172f0b7fd9cb4a50345f7aa13475cbb77ac6cc7299e8031fe70f2 |
| [short-carrier-stderr.txt](short-carrier-stderr.txt) | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| [verify_short_carriers_independent.py](verify_short_carriers_independent.py) | 7a481cf0e7add02a10855dda35237a16414e310485c6d2ef0c36a628b2283a25 |
| [short-carrier-independent-result.json](short-carrier-independent-result.json) | 52531eadb11786e509c86cf9519da736149b1049cc387064d499485d23fd3fac |
| [short-carrier-independent-stderr.txt](short-carrier-independent-stderr.txt) | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |

**Disposition:** accept the fixed calibration and its arithmetic agreement. Canonical promotion and promotion-critical verification remain Codex's responsibility. No broader enumeration, strengthened global height ceiling or cycle exclusion is supplied.

