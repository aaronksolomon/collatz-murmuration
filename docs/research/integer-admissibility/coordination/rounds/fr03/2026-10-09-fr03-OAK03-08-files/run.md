# OAK03/08 — prerecord of final rational phase-height bound test

**Date:** 2026-10-09 America/Los_Angeles. **Status:** prerecorded **before** computation. Identity OAK03; existing immutable token OAK03-20261009-1fadb81af3b34ae98ebdc071ece86789. Same active maintainer invocation. Allowed bounded research code under amended FR03 AGENTS. This is a bounded *single refinement of PH85*, not a distinct marginal obstacle.

## Exact question, domain and source

OAK03/07 PH85 combines one original genuine ARR source's mechanical q phase, actual complete reset endpoint height, canonical weight, and BIRCH03/12's candidate global H85 stopped-code source count. Its coarse rational convexity chord leaves ell49 at exact upper `310222905860619348559/35207179599872`, only ~229368 above the compulsory mass `145893750/17`. Can a **certified rational majorant** of the *same exact* factor `2^{-(1-f)}` yield a strict mass contradiction for ell49, uniformly on all licensed roots/heads, without changing the same-source predicate or counting new witnesses?

Use ell=36..63, cone r=ceil((2ell-29)/3)..47, Q=0..floor((3r+29-2ell)/5), H=85, same accepted R6 N(85-r,Q), same true endpoint height hminus. No actual cycle enumeration. Compare old GCW bound and OAK PH85/07 chord. For hminus>=1 the exact continuous max-phase factor is `2^{-(hminus-1)}*2^{-(1-f)}`; if hminus=0 use 1.

## Rational proof certificates / two fixed grids

Use convexity of a->2^{-a} on [0,1]. At dyadic nodes a=j/8, take rational overestimates `b_j/10^6` with numerators

`[1000000, 917005, 840897, 771106, 707107, 648420, 594604, 545254, 500000]`.

Prove **inside the script with exact integers**, for 1<=j<=7, that `2^j*b_j^8 > 10^48`, i.e. each rational node is greater than the true `2^{-j/8}`; equalities at j=0,8 are exact. Then linear interpolation between adjacent upper nodes yields a *provable rational upper bound* at every real a. Also evaluate the coarser predeclared quarter-node subset j=0,2,4,6,8 (no iterative searching). The 1/8 grid is the declared final main test. It is a theorem-level upper certificate conditional on the original N/source injection premise; no floating-point test controls inequalities.

## Command, resource limits, checks and outcomes

Publish script `2026-10-09-fr03-OAK03-08-files/probe.py` first, then run `python3 /mnt/data/oak03_08_probe.py` from a byte-identical local copy (the repo checkout equivalent is `python3 2026-10-09-fr03-OAK03-08-files/probe.py`). Python 3 stdlib `fractions.Fraction, math.comb`; deterministic, no network/import beyond stdlib, <50,000 terms, 28 lengths, <64MB RAM, bounded <20 seconds. Prerecord both positive/exclusion and nonfiring/invalid-grid branches. Checkpoint: node power inequalities, exact old ell49/50 regressions, exact /07 chord ell49/50 regressions, then strict rational mass comparisons and up to ten dominant surviving contributions. On any assertion failure abort and preserve falsifier; no silent tuning of b_j or grid after execution.

Preserve exact results and local script SHA-256 in an owned `probe-results.md`, then report semantic audit/coverage debt. A strict numerical exclusion of any ell remains **conditional on independent semantic audit of the global H85 source/code injection** and original ARR selected incidence; surviving ell<=48 still require a new root/phase/full-word/shared-path connector. If no new length is ruled out, do not run more marginal grid tunings; test genuine same-source endpoint/phase or a rigorous method-class escape instead.
