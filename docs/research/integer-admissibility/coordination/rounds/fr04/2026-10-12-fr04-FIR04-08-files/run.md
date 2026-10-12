# FIR04/08 bounded HC2 independent finite-arithmetic audit prerecord

- **Date:** 2026-10-12 America/Los_Angeles.
- **Remit:** independent noncoauthor semantic/math review of ELM04/07 HC2/r1 (blob 125a30aeb7c3bbbe9979f60bf9932d9b979a3989). The source proofs remain separate from these mechanical exact integer checks.
- **Domain:** fixed FR04 row; only integer ell=38..44 (a=3,b=80000), ell=42..44 (a=4,b=115000), ell=44 (a=4,b=185000). Check all individual live lengths in those clauses, not sampled witnesses.
- **Predicates:** full cone r=1..47 with 2ell+5Q<=3r+29, count exact low-Q word caps with comb(ell+Q-1,Q) and high-Q earlier label inventory. Compare exact rational retained-weight lower F-991-U_ell-b-M_ell versus exact maximal-match upper (907337+672*n)*1023/512; verify table conservative figures; verify strict J3 phase-cutoff inequalities for m=13,14,15.
- **Run:** python3 hc2_audit.py (Python 3 standard library only; integer arithmetic, fractions.Fraction, math.comb). Local execution allowed after this prerecord is committed. No Lean/Lake invocation.
- **Budget:** at most 11 small ell/parameter cases, each at most 47 r and at most 50 Q; subsecond/small memory expected; no random generator, no external calls/paid resources/installation. Any unexpected large or failed run stops without changing source claims.
- **Outputs:** owned hc2_audit.py, result.txt, FIR04/08 independent review. Preserve the raw exact integer checks and printed mismatches; do not silently repair ELM's files.
- **Falsifiers:** a negative/non-strict positive margin at any covered ell; a label or M count greater than the purported conservative table bound; a failed cutoff inequality; unexpected recasting of separate CIS/ELM populations as independent additive mass. Proof-scope defects are assessed separately, not decided by integer arithmetic alone.
- **Status:** prerecord committed before any bounded numerical/exact execution; later result and checks appended as evidence.


## Executed outcome (after prerecord and source publication)

- **Command:** python3 hc2_audit.py, Python 3 standard library, local container; output preserved verbatim in [result.txt](result.txt).
- **Scope:** 11 length/filter instances (all 38–44 at \(Q\ge3\), all 42–44 at \(Q\ge4\) and the stronger phase cutoff on 44), three rational J3 cutoffs.
- **Result:** PASS, no nonpositive matching margins and no violated published conservative \(M\) or label caps. The smallest exact arithmetic margin is \(64391981/8704>0\) on \((\ell,a,b)=(42,4,115000)\).
- **Source SHA-256:** ffd011acf5f675c54366b73a89f3e5203dacda3acc9650576638674045db1255.
- **Result SHA-256:** 1439d8c70d587bd09703b72708f6df3e3b1222454962a9ac8712d77f4b752207.
- **Scientific limit:** finite integer agreement is not independent review of the source/phase/population inclusion, matched-images theorem or fixed-head ownership. Those are examined separately in FIR04/08 review.
