# CFOX1 CR-03 — bounded same-rise exchange replay

Status: preregistered; no research execution yet. Owner: cr03/CFOX1/01.  
[Primary](../2026-09-24-cr03-CFOX1-01-work.md), Entry 2, theory commit `52afec06e24f31bf15cc4f0b6962fa014cfb7d1b`.  
Shared object: CR03-R0, RABT1/01 receipt blob `c2def7037eb14af137ecbab37418a8b5ce92b75e`.  
Authority: assigned CR-03 theory plus standing bounded supporting-code permission.

## Exact domain and discriminator

Replay ONLY the fixed rows (65,41), (485,306), (24727,15601), (301994,190537). A nonpositive determinant or failed slope/gate is an outside-domain control, not a counterexample. No generation of extra convergents, root census, random search or domain extension.

For each applicable row instantiate exactly the five height-one legal completions with falling positions d in {4,5,6,7,8} and u+3-d. Verify the three-source prefix cancellation, root-gap formula, same complete rise record/histogram, exact carrier count and fixed local P/V templates. Compute the mechanical numerator by integer Horner recurrence, then the five profile numerators by the eight zero-height positions. Construct exactly ONE root by the published CRT progression rounding formula. Check the sufficient determinant gate separately from actual interval membership; an outside-gate row can supply a finite witness only if every exact clause independently passes.

If that root lies strictly in the source interval and passes the finite-trajectory threshold, verify all original anchor integrality/unit/distinctness, observed actual segments, OddNext/T² injection, exact PRE height supports, one-generation source equalities and joint histogram/rise screens on the SAME mixed source. Verify every cyclic Green equation with a fixed integer denominator, streamed without storing the whole large state vector. Independently use the short actual prefix/suffix trajectory for the anchor values. Verify root pins, PS hull and RR-CAR.10–.12 gates. Check the extra backward-generation failure and the named old DX-R1.2 whole-profile gate separately; neither is silently part of CR03-R0.

Also audit the finite affine VP threshold and the exact local cancellation formulas. This is a fixed analytic-family replay, not a search for new legal carriers or integer cycles.

## Limits and preservation

Standard-library Python only. At most 120 CPU seconds, 256 MiB resident data, 800000-bit intermediate integers, and 500000 full-row Horner/Green iterations across the series. Local finite checks and five symbolic carrier templates are additional O(1) work per row. No dependency installation, network computation, external model, basin lookup or repository test suite.

Stream row/progress messages at least every 4096 temporal phases, checkpoint the completed row before starting the next, and preserve an exact failing clause on exceptions. Limit/exception => stop and retain partial output. Failed sufficient gate => retain control status and actual interval test. Complete witness => candidate supporting evidence, not promotion. No larger panel after either success or failure.

## Source, command and artifact plan

Planned exact source: code/same_rise_check.py. Command from this directory: `python code/same_rise_check.py --out data`.

Planned committed evidence: data/receipt.json and small checkpoints. Root/record/generator parameters are exact; very large rational numerators may be represented by bit lengths and hashes because the full deterministic generator is delivered. Timing/resource fields are operational only. Local stdout will be retained with the conversation bundle. The terminal entry will state actual counters, interpreter, hashes and paths; no uncreated artifact is claimed delivered.

Pre-write main `f4be7bc75ca252d1efeefeb1178f9fe364f6e9dd` adds RABT1's owned corridor proof, preserved. Other lanes and shared records are not edited.
