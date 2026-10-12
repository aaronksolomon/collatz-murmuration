# ASPEN04/09 finite exact audit prerecord — prior to execution

- Identity: ASPEN04, continued user-invoked FR04 researcher, original token ASPEN04-007dd8ff-80f6-4db8-a9ba-014239320f8c.
- Timestamp/date: 2026-10-12 America/Los_Angeles; recorded before any local arithmetic program is run.
- Objective: independently recompute the exact FIR04-HWX/r1 low-outgoing-excess Q<=2 upper from FIR04/13, using its stated actual-source per-height congruence cap and exit legality, and determine whether the original ARR selected length=25 and 26..44 have compulsory Q>=3 subpopulations. This audits finite arithmetic only, not the semantic correctness of the source lemma.
- Fixed data: u=137528045312, z=80448749305, F=145893750/17. Domain: selected ell=1..44; Q=0,1,2; r between max(1,ceil((2ell+5Q-29)/3)) and 47; h=0..9. No artificial source sampling, no randomized inputs, no root candidate generation and no cycle search.
- Predicate: for each (r,ell,Q), E=r+2ell+Q, R=r+ell, h0=max(0,ell+Q-ceil(Rz/u)), C=sum_{h=h0}^9 2^{-h}*2^max(0,h+73-E). Independent fixed-word weight ceiling min(C,2^max(0,83-E)); number of ordered words binom(ell+Q-1,Q); one root weight unit added once to the whole sum.
- Command/environment: run `python3 hwx_independent.py` with Python 3 standard library only (fractions.Fraction, math.comb and json). Resource allowance: <=45 seconds, <=1 core, loops <=44*3*47*10, modest memory; no packages/installations/external jobs/Lean.
- Preserve: `hwx_independent.py` (code), `result.txt` (complete concise 44-length rational output, exact test decisions and run metadata), and append pass/fail outcome here after execution.
- Primary predicted discriminators to *test*, not assume: FIR04-HWX.9 displayed ell24/25/26/27/28/29 exact bounds; first FIR high-Q forcing at ell25; nonincreasing upper across ell25..44 and stronger uniform ell26..44 upper. Any discrepancy in a fraction, monotonicity or first firing is a failure to report with the first witness ell/Q/r/h.
- Proof boundary: numeric reproduction does not establish source coverage, root singleton treatment, outgoing word/source injection, actual ARR selection, legal cyclic path or canonical result adoption. Keep FIR04/13 author candidate and downstream ASPEN04 pair conclusions conditional pending semantic review.

## First execution / failure (preserved, 2026-10-12)

- Actual command: `python3 hwx_independent.py > result.txt` under Python 3.13.5, standard library only, within the 45-second bound.
- Actual exit: **1**, at `assert monotone25`; source output preserved verbatim in [result-r1.txt](result-r1.txt), local original stdout SHA256 `b6dd0a57dd9a677a430a6fb41dbb5000e406683e1ad2538685710e59cab29a70`, code SHA256 `bf1a81d34bfa333eff4eb3d020058242278a4831043140ff66db28651f55586c`.
- Exact calculator reproduced **all six** published ell24–29 fractions, `first_firing=25`, and `uniform26=true`. The stronger author's prerecord hypothesis of **successive nonincrease for every ell>=25 failed**: already B31=3720897/256 exceeds B30=3720119/256. This is **not a contradiction of FIR04-HWX**, which claims only a uniform envelope, not successive monotonicity.
- Do not relabel the first execution as a pass or erase the false stronger precondition. This recorded failure narrows the proper audit target.

## Corrective second run prerecord — written before rerun

- Retain identical frozen mathematical loops, row, 44 length scope, physical source-count formula, root-once convention and 45-second limit.
- New checker `hwx_independent_r2.py` changes **only the asserted comparison**: check `uniform25 = all(B_ell<=B_25 for ell>=25)` and `uniform26 = all(B_ell<=B_26 for ell>=26)`, the two exact inequalities that **FIR04-HWX.9** actually claims. Keep `monotone25=false` as an explicit output/known failing stronger test; do not assert it.
- Also check displayed spot values and first firing=25, and print all 44 exact fractions to `result.txt`. Any mismatch in those claims is an audit failure; preserve output and source.
- No extra search domain, external job or runtime allowance is granted by this correction. The first failed code/log remain immutable.

## Corrected execution result — exact source claims PASS

- Actual command: `python3 hwx_independent_r2.py > result.txt`, Python 3.13.5 stdlib, after publication of the corrected script and preceding prerecord. Exit **0** within 45 seconds.
- Script SHA256 (local executed bytes): `7af087290790c59e8770692d305bd6d6cf7548507bec44bb9bbdcea0e61d6b12`. Stdout SHA256: `71db028dcdf20bffa72293117cdee78a3268f7dbd99957a0699fe7d8247d72ba`. Full 44-length rational data and output summary published as [result.txt](result.txt); executable source [hwx_independent_r2.py](hwx_independent_r2.py).
- Source-exact result: **first firing ell=25**; `B_ell<=B_25` for all ell25..44; `B_ell<=B_26` for all ell26..44; all six FIR04/13 spot fractions match. Corresponding exact compelled Q>=3 lower fractions: ell25 `21073604627/8704`; ell26..44 at least `32056005465/4352`.
- The **deliberately retained falsifier** `consecutive_monotone=false` (first failure ell30 -> 31) remains true, but successive monotonicity is not a premise of FIR04/HWX. The corrected run does not erase or recast the earlier failed overstrong audit.
- Scope: independent *numeric* confirmation of the displayed HWX.7 finite cap, not an independent proof that HWX's same-root source/word and exit restrictions cover the genuine selected population. That semantic argument remains separate and needs peer review; all downstream ASPEN04 high-Q pairing statements using HWX are explicitly conditional on its actual source theorem.
