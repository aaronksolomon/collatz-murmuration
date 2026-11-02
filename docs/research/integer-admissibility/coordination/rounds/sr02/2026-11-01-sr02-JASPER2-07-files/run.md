# JASPER2/07 — Finite envelope discrimination, preregistered before execution

Date: 2026-11-01, America/Los_Angeles. Authority: actual direction03 resume. Parent: [JASPER2/07](../2026-11-01-sr02-JASPER2-07-work.md), first checkpoint commit `100a07efdf7ca4e1021b5e8e9c0038bcfaf95d98`.

## Exact question and domain

Does the first-odd, minimum-conditioned common-clock envelope C1 supply a capacity smaller than the conservative correction-demand C4 at the SAME numerical minimum and upper height, on this fixed declared panel? This is a finite arithmetic experiment on a proved candidate formula, not an orbit/root census or an attempt to reconstruct E64.

Fix n=10456, u=6597, D=2^n-3^u and H0=ceil(u*2^n/(3D)). Test EXACTLY the five numerical floor/minimum parameters [607,2111,68059,933143,960407]. Their use does not claim they are actual cycle minima or supply native histories. For each, use exactly six upper thresholds:

- H=m+63, m+1023, m+65535;
- H=H0, 2H0, 4H0.

Every threshold must exceed m; failure halts rather than silently substituting another. For each of the 30 cases, evaluate C1 with A=m at every h=1,...,64. Preserve all 64 exact capacities, every minimizing clock, the elementary count of odd three-units in [m,H], the minimum with that count and u, and the exact integer demand max(0,floor(R)+1) where R is C4's rational right side. Compute by integer arithmetic only. Record any demand exceeding capacity as a candidate contradiction for that numerical m and threshold, not for all minima. If all tests fail to bind, retain that null result and do not extend the clock/height/minimum panel.

A separate exact symbolic check enumerates the first-one binary words at lengths h=1,...,8 (255 words total), checking each weight-class count and extremal numerator against C1. No integer source trajectory is generated. This is an author sanity check, not an independent implementation or a proof of the all-h formula.

## Command and limits

Command: `python verify_capacity.py` in this owned files directory. Python standard library only, one research execution. At most 30*sum(h=1..64)=62400 envelope group evaluations and 255 symbolic words; ZERO native trajectory transitions. CPU limit20 seconds; address-space limit256MiB; outer wall limit45 seconds. No network, subprocess, random selection, installations, paid work, Lean checking or automatic expansion.

## Evidence and adverse outcomes

Save the exact executable, full 30-case/64-clock JSON receipt, short summary, and stdout. Inputs and all formulas are explicit in the executable; record source SHA256, exact fixed-row comparison hashes, elapsed time, and counters. Hashes identify bytes and do not certify mathematical truth.

PASS means the declared finite arithmetic and symbolic sanity checks completed without inconsistency. The capacity may be binding, nonbinding, or entirely trivial after taking the u cap; all are valid outcomes to preserve. Any error is recorded and affected claims are held. No alternate parameter selection or second run is implicitly authorized. Independent review of C1–C4 and any interpretation remains separate.

## Outcome

Pending initial execution. Append the outcome without deleting these declared choices.

### Executed outcome — 2026-11-01

Exactly ONE run completed: `PASS_AUTHOR_FINITE_ENVELOPE_PANEL`, Python3.13.5, elapsed0.327529 seconds, 30 prescribed cases, 62400 weight-group evaluations, 255 symbolic words, **zero native trajectory updates**. All30 cases were nonbinding; no domain, horizon, clock list or source selection was expanded. H0=1332544.

The [original stdout](run.log) and [executed checker](verify_capacity.py) are preserved remotely. Source Git blob `c4b97004772c8475d8f81eec35c324ce414d7fc1` matches the exact original local executable; SHA256 `259c37be8c014e83494258d7bcf4e2af3eb97ed7013ca6eb6b8f18409fc48de7`. Full original capacity-receipt.json (55087 bytes, SHA256 `40becf13fff22556a47122f064586a518db47de39565bb6b550990652121d32f`) and summary.json are included with code/stdout/manifest in the supplied conversation attachment **JASPER2_07_complete_evidence.zip**, 18860 bytes, SHA256 `3099984d28a1f549498153202c00883d4ba025f4dd8fdcbb266bb57315975dbf`. These full JSON files are not claimed separately uploaded to GitHub.

The [outcome and analytic refinement](outcome-and-refinement.md) records the exact interpretation and all original file hashes. H0 is a sufficient demand-positive threshold, not asserted minimal. C6's seven-state prefix-floor restriction and the finite-row applicability audit were analytic developments after this run; no second research execution underlies them. Packaging and byte verification are document operations, not a new experiment. All new mathematical claims retain noncoauthor review debt.
