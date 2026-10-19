# MAPLE5/01 — bounded arithmetic verification record

Author: MAPLE5; 2026-10-18, America/Los_Angeles.
Status at prerecord: not run. This is a document-arithmetic check of an analytic
suffix-image lemma, not a trajectory search or evidence of cycle existence.

## Frozen discriminator and limits

- Domain: the 36 fixed pairs `(ell,Q)` with `27 <= ell <= 44`, `Q in {3,4}`;
  evaluate declared closed integer formulas only. No packet words, numerical
  roots, trajectories, valuations or head classes are enumerated.
- Predicate: verify image-height bounds, suffix lengths, CRT multiplicities,
  the claimed uniform low-Q deletion on lengths 37–44, the exact rational
  matching threshold and two explicit integer-power inequalities.
- Command: `python 2026-10-18-fr05-MAPLE5-01-files/verify_bounds.py` from `fr05/`.
- Environment: installed Python standard library (`fractions`, `math`, `sys`);
  report its version. No installation, Lean/Lake or external job.
- Limit: one execution of this fixed finite arithmetic checker, under 10 seconds
  and 1 MiB output. A failed check changes the analytic statement before reuse;
  it does not authorize a larger domain or a trajectory search.
- Expected outcome: all exact arithmetic checks pass. If not, preserve the
  first failed inequality/table row and correct the affected claim before
  publication. These checks are not independent semantic review.

## Outcome

Completed once with installed Python 3.12.14; exit code0. All36 fixed parameter
rows and explicit integer/rational assertions passed. On lengths37–44, the
combined Q3/Q4 source allowances were155363,111150,122590,134890,148092,
162239,177375,193545. The matching lower is exactly4049212059/4352, with
minimum930426 edges and230922 forced interedge gaps below196608. No packet,
trajectory, root or head census was performed. These are mechanical arithmetic
checks, not independent semantic review or formal verification.

## Extension audit prerecord — 2026-10-18, not yet executed

This is a separate fixed closed-form document-arithmetic check, after the
analytic harmonic/phase derivation and peer length-sensitive C9 comparison.
It does not expand the original experiment into a trajectory or tail census.

- Domain: exactly20 `(ell,Q)` formula strata, `35<=ell<=44`, `Q in {3,4}`;
  and four specified short matching substitutions `(ell,T,word_weight_cap)`:
  `(21,40000000,1793)`, `(22,40000000,1793)`, `(22,20000000,1793)`,
  `(20,40000000,282)`. The final row is conditional on a separately reviewed
  phase-band bound; arithmetic does not establish that premise.
- Predicate: compute M1 longer-suffix multiplicity combined with the legal
  exit-height weight floor, the adopted C9 length-sensitive source baseline
  with the reviewed OAK-P2 deletions, and the fresh Q>=5 matching thresholds;
  verify HC's25/178 transport formula and its four exact specializations.
- Command from `fr05/`:
  `python 2026-10-18-fr05-MAPLE5-01-files/verify_extensions.py > 2026-10-18-fr05-MAPLE5-01-files/extensions_arithmetic.json`.
- Limits: one execution, at most10seconds and1MiB output; installed Python
  standard library only. No trajectories, words, roots, phases, values of
  odd iterates, or formal proofs are enumerated or tested.
- Successor: if an assertion fails, preserve its exact parameter case and
  repair the affected analytic statement. No automatic domain enlargement.
  Passing verifies closed arithmetic only; all new semantic implications
  require independent review before acceptance.

### Extension audit outcome — failed hand-entered equality, stopped

The single preregistered execution exited1 at the equality asserting that the
length35 combined weighted allowance equals48877185/32. The candidate's manual
substitution used the wrong image-height ceiling at `(35,4)`: the exact formula
gives18, not19. The underlying M1 formula and its published37–44 corollaries are
unchanged; no new matching theorem used this unverified equality. The failure
is preserved in `extensions_failed.txt`, and the initial checker remains intact.

### Corrected extension audit prerecord — same finite domain, not yet executed

The mathematical repair uses the simpler **raw M1 uniform allowance963480**
on35–44: at35 the Q3 run-count cap is225330 and the Q4 image-count cap is
`10*binom(38,4)=738150`; their sum is963480. At36 a safe allowance811965
suffices, and37–44 already have193545. This avoids depending on the mistaken
weighted equality. The computed height-weighted values must be below this
proved raw upper; they are not asserted equal to it.

One corrective execution of `verify_extensions_corrected.py` is preregistered
on exactly the same20 source-formula strata and four short matching rows,
with the same10second/1MiB/standard-library limits. Its command from `fr05/` is
`python 2026-10-18-fr05-MAPLE5-01-files/verify_extensions_corrected.py > 2026-10-18-fr05-MAPLE5-01-files/extensions_arithmetic.json`.
This resolves a concrete failed arithmetic check and introduces no trajectory,
root, packet, phase or expanded parameter search. Preserve any further failure;
passing remains arithmetic support, not semantic proof.

### Corrected extension audit outcome — PASS

The one corrective execution completed with Python3.12.14, exit0. All20 closed
source-formula strata and all four specified short matching substitutions
passed. The raw uniform Q5 lower is2610531387/2176 on35–44; the stronger
37–44 lower is944955654711/583168. The exact short pair minima are138,479,136,
and223 for the four preregistered rows in order. Full small rational output
is preserved in `extensions_arithmetic.json`. No root, trajectory, tail-word,
phase or valuation census was performed, and no formal verification was run.

The first failed equality and original checker remain preserved. The correction
was a fixed-domain arithmetic repair; semantic acceptance of M6–M8 is recorded
separately in MAPLE5/02 and is not inferred from this PASS.

## Q6/C9 audit prerecord — 2026-10-18, not yet executed

Material source uptake: ASH5/09 at blob
`80e65fb73a9f83140dacb13690d522b272ff2adf` identifies a same-V Q3–5
tail deletion and a longer-span Q6 matching. MAPLE5 is checking its combination
with the independently accepted length-indexed M7.5 source lower, including
the length36 Q5 singleton from M1. This is a new specified analytic consequence,
not an enlargement of a prior null panel.

- Domain: exactly27 closed-form strata `(ell,Q)` with `36<=ell<=44` and
  `Q in {3,4,5}`; nine C9/OAK source lower substitutions; one fixed pair-span
  `T=90000` and one fixed join cutoff196608. No other parameters will be tried.
- Predicate: check the sufficient raw low-Q allowances, the Q5 image-singleton
  premise at36–37, strict Q6 source/matching thresholds, the claimed worst
  length44 after the separate length36 comparison, and the resulting fixed
  phase/height join count. Verify only binomials, integer powers/floors and
  exact rational identities. No tails, words, phases, roots, actual integers
  along orbits, valuations, head classes or trajectory cylinders are enumerated.
- Command from `fr05/`:
  `timeout 10s python 2026-10-18-fr05-MAPLE5-01-files/verify_q6_c9.py > 2026-10-18-fr05-MAPLE5-01-files/q6_c9_arithmetic.json`.
- Limits: one execution, at most10seconds and1MiB output, installed Python
  standard library only. Preserve any failure and repair the affected analytic
  statement before reuse; no automatic parameter expansion or further scan.
- Semantic proof and independent review remain separate. In particular, a PASS
  cannot establish the genuine same-source transfer, full matching inclusion,
  or an occupied-capacity upper.

### Q6/C9 audit outcome — PASS

The one preregistered execution completed with Python3.12.14, exit0. All27
formula strata and nine exact source/matching substitutions passed. The uniform
minimum is at44, with length36 checked separately: Q6 source weight
`>1129613101283/343808`, distinct-tail count at least3285593; matching at
span90000 with weight `>604243534563/687616`, at least878752 pairs and179248
forced joins below196608. The length36 lower itself is
`109082828215/113152`, at least964039 pairs. Full output is retained in
`q6_c9_arithmetic.json`; source code is `verify_q6_c9.py`.

The analytic monotonicity proof uses C9 increment below32000, entire prefix
charge decrease below19000, and low-Q inventory increments57057 then at
least123370. These are among the exact closed-form checks. No parameter,
word, root or trajectory domain was enlarged after the run. Independent
semantic acceptance of the resulting M9 theorem is a separate requirement.

## Fixed-root detuning certificate prerecord — 2026-10-18, not yet executed

M10.5 proves a large code-free clock-observation matching for each specified
root satisfying `delta*x>2^30`, but does not itself exhibit such a root.
This separate fixed arithmetic check tests that numerical nonvacuity premise.
It changes no word, phase, trajectory, root-domain or census experiment.

- Domain: exactly the adopted integers `u=137528045312`, `n=217976794617`,
  one root `x0=2^74+3`, and the first **96 terms** of each of the two positive
  atanh series for natural logarithms of2 and3. No alternative root,
  precision escalation or adaptive domain is part of this run.
- Predicate: with exact rational partial sums and positive geometric-tail
  upper bounds, enclose `tau=n*log(2)-u*log(3)=log(Lambda)` and test whether
  its lower bound is greater than `2^-44`; this would imply
  `delta*x0>tau*x0>2^30`. Also report outward exact dyadic bounds with the
  one fixed denominator `2^60`, and check the stated odd-root envelope.
- Command from `fr05/`:
  `timeout 10s python 2026-10-18-fr05-MAPLE5-01-files/verify_detuning_root.py > 2026-10-18-fr05-MAPLE5-01-files/detuning_root_arithmetic.json`.
- Limits: one execution, at most10seconds and1MiB output; installed
  Python3.12.14 standard-library `fractions` only for arithmetic. Two fixed
  finite sums are evaluated. No trajectory, word, phase, valuation, head
  class or root enumeration, numerical floating logarithm, installation
  or formal check is performed. Preserve a failed result without expanding
  N or trying another root.
- A PASS supplies only a finite numerical premise for the already reviewed
  conditional construction. An independent reviewer must check the series
  remainder, subtraction signs and transfer before acceptance. It does not
  restore any captured source, ARR, literal head license or attained integer
  genealogy, and does not produce an occupied upper or a countercycle.

### Fixed-root detuning certificate outcome — PASS

The one preregistered execution completed with Python3.12.14 and exit0.
Exactly96 terms for each of the two fixed logarithm series were used, with
positive exact rational remainder bounds. The output certifies
`1036078/2^60 < log(Lambda) < 1036079/2^60`; in particular the tested
`x0=2^74+3` satisfies the required `delta*x0>2^30`.

The proof also observes directly from `1036078>2^19` that `delta>2^-41`.
Multiplication by the standing `x>2^71` is an analytic corollary for every
root in that envelope, not an additional root test or resource expansion.
Full reduced rational endpoints and every exact comparison are preserved in
`detuning_root_arithmetic.json`; output SHA-256
`6ed2f6c1c8a035f901439ceb20e0d059a19c3f3b6827ddbe3700e69cb34daef5`.

The prerecord was remotely verified before execution at commit
`0935db2131e317e33fbded2ac609452b6549bd23`, blob
`cab8c274719facaaef62b1ae4697ca5c3813fb36`; the checker had already been
published at `0870fa1b73d027357898dd6ec23eb15605fc7b60`. No failure,
alternative root, increased term count, numerical floating logarithm,
trajectory/census execution or formal check occurred. Independent semantic
review of M11's certificate and numerical-family transfer remains separate.
