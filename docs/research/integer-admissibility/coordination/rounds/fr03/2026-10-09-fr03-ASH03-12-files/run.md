# ASH03 / FR03 / 12-files — pre-execution exact Q4 reset CRT register

Date: 2026-10-09 America/Los_Angeles. Identity ASH03, existing verified token in [work 12](../2026-10-09-fr03-ASH03-12-work.md); **preregistered, unexecuted** at publication. Board and local AGENTS authorize bounded exact-integer numerical checks. Frozen FR03 scientific scope unchanged.

## Theory and test (one original genuine target witness)

Test the single-integer consequences of an actual original ARR10/ARR11-selected complete reset block: a real reset source $X$, initial $r$ exponent-one steps ($1\le r\le47$), a full $Q=4$ ordered positive run of common length $42\le\ell\le58$, and its actual reset endpoint whose next exponent is one. Preserve the accepted cone $2\ell+5Q\le3r+29$, the **same** positive word and integer across the 3-adic ancestry, 2-adic endpoint and upper source bound. For each word with $d_j\ge0$, $\sum d_j=4$, let $E=2\ell+4$, $p_j=2j+\sum_{i<j}d_i$, $H=4\sum 3^{\ell-1-j}2^{p_j}(2^{d_j}-1)$. For $Y=X_{v+r}-1$, $V=X_{v+r+\ell}-1$, original actual zero-run, word and following exponent-one imply

- $Y\equiv-2\pmod {3^r}$;
- $3^\ell Y-2^E V=H$;
- $V\equiv2\pmod4$;
- $0<Y\le B_r=\lfloor3^r(2^{85}+2^{45})/2^r\rfloor-2$ from the same genuine root/head source envelope.

The first three imply one exact CRT residue modulo $m3^r$ with $m=2^{E+2}$. Prove/assert $m3^r>B_r$ on every tested case (true since $E+r+2\ge109>86$), so check the unique least CRT representative against $B_r$. This is **not** enumeration over arbitrary invented phase/root pairs; it is a necessary envelope of *all* genuine selected blocks with these parameters, independent of a particular licensed root. No selected mass or empirical density is independently multiplied.

## Commands, domain, environment and hard limit

The complete owned code must be **published and checked** in [jcrt4_probe.py](jcrt4_probe.py) before execution. Python 3.13.5 stdlib (argparse, itertools, math), deterministic exact arbitrary-precision integers, no network/randomness/install/paid or external job. Run from matching local source directory:

~~~bash
python3 jcrt4_probe.py --ell-min 42 --ell-max 44 --q 4
python3 jcrt4_probe.py --ell-min 45 --ell-max 47 --q 4
python3 jcrt4_probe.py --ell-min 48 --ell-max 50 --q 4
python3 jcrt4_probe.py --ell-min 51 --ell-max 53 --q 4
python3 jcrt4_probe.py --ell-min 54 --ell-max 56 --q 4
python3 jcrt4_probe.py --ell-min 57 --ell-max 58 --q 4
~~~

All commands have explicit $\ell$ ranges and $Q=4$ and require the original cone; no broadening inside the script. Each invocation guards at **20 million cases**, prints a checkpoint after every complete $\ell$, and saves at most 30 smallest surviving tuples. Total across these six commands is under 100 million finite CRT tuples. Numeric integer precision less than 300 bits in these parameter ranges; memory should remain $O(\ell+47+\text{samples})$ independent of number of words. Stop and preserve an error if a guard or congruence assertion fails. No repeated permission is needed for these preregistered bounded commands; any other domain, expanded search, installations or paid external jobs require new authorization.

## Checks and outcomes

- Enumerate each ordered nonnegative excess word exactly once using combinations with replacement of four indices among $\ell$ positions, and verify its exact count against $\binom{\ell+3}{4}$.
- Compute numerator by a sparse formula and independently rederive via a full left-to-right word recurrence at first/final words and every 4096th word; assert consistency before accepting counts.
- Assert $0<B_r<m3^r$ on each permitted renewal. CRT residue must satisfy the exact two congruences; reconstruct source $X$ and endpoint difference $V$ on any survivor and check integer/parity, source upper bound and physical floors on the same candidate.
- Report per-length full word counts, tested $(\ell,Q,r,d)$ tuples, surviving CRT+upper candidates, physical-floor/entrance gates and first <=30 survivors. Preserve command, exact runtime version, logs/checksums, first positive/negative witness. No inference from absence on untested lengths.
- If all zero, conditionally exclude **only** original selected $Q=4$ blocks in those lengths pending independent audit, then combine with independently reviewed already-tested $Q\le3$ where applicable. A genuine fixed-row cycle remains free to use $Q\ge5$ and all short $\ell$.
- If survivors, check a *single shared integer source* against its true root-fixed phase and full actual word before claiming a faithful constructed escape; an arithmetic CRT survivor alone is neither a cycle nor a method-class theorem. Record all omitted gates.

At the end publish the observed results in a numbered ASH03 successor, leaving this prerecord's pre-execution claims frozen. An independent reviewer must challenge math, code and strongest prior before accepting an exact subtype certificate.
