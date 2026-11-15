# SR moderate-row candidate search

Date: 2026-11-14. Authorized by the maintainer's request to construct a native
candidate or a search system, followed by the request to impose the established
features as requirements. No external models or services. The row is the
shortcut count pair (10456,6597); this is an open near-return search, not an
assumption of cyclic closure.

## Predicate and exact filters

A success is a positive native path of exactly 10456 steps and 6597 odd source
inputs, with start x>2, endpoint y, error E=|y-x| satisfying E*1000000<=x and
E^10<=x^9 (Q_end>=1/10). Exact closure is retained. First arrival at 1 ends a
failed attempt: no later endpoint in {1,2} could meet that relative-error gate.
No external convergence basin is imported.

The helper verifies two finite caps using integer power comparisons. If every
odd source were at least M=1333000, the correction product would give
 y/x <= (3^6597/2^10456)*(1+1/(3M))^6597 < 1-10^-6,
contradicting the target. A low source m<M therefore occurs. Recovery gives
 y+1 <= (3/2)^6597*(m+1) <= (3/2)^6597*M,
and the target implies x<2^3880. These caps are deliberately conservative.
The helper independently checks both comparisons exactly before research.

The source/root alignment predicate is equivalent to the endpoint equation,
not an independent probabilistic filter. Every successful word will have an
independent affine replay, its least native residue, exact numerator and
positive row determinant recorded. JASPER's cyclic inventory constraints are
not imposed on open near-returns; AGATE's asymptotic proportions are not finite
filters. TOPAZ's canonical cut is a required diagnostic for any success with
its explicit guards, before scientific interpretation, not assumed for all
small-start cases. No success is declared a cycle unless E=0.

## Fixed bounded phases

Seed: 2026111403. One process, 180 seconds wall-clock inside the probe, at most
512 MiB expected memory (stop if exceeded), no installation or automatic
extension. Stream attempts/events, flush each endpoint group or 128 source
attempts, and preserve partial results before each next group.

1. Actual low anchors: 3,7,27,97,6171,837799 and 250 seeded odd draws below M.
   Follow each for at most 10456 shortcut steps, stopping at 1. Preserve the
   actual maximum endpoint, its chronological distance and odd count from the
   anchor. Keep unique endpoints above their anchors. Select the 32 largest
   recovery ratios, plus at most 32 uniformly sampled remaining endpoints.
2. Source attachment: for each selected endpoint Y, all permissible starts lie
   in [ceil(1000000Y/1000001), floor(1000000Y/999999)]. Enumerate intervals of
   width at most 256; otherwise retain both ends, Y, and 253 seeded interior
   samples. Deduplicate starts across endpoint windows. At most 16384 attempts.
   Trace each source exactly to step10456 or first1, checking the target counts,
   precision and low gate. For a success record whether its actual path also
   visits the selected anchor at the required prefix time. A shared endpoint
   alone does not assert that particular attachment.
3. Implementation controls only: 512 native starts x=2^a*c-1, a uniform integer
   in [2546,2930], c a seeded odd 16-bit integer. They intentionally bias the
   total odd count toward the target. Retain exact-row matches and best Q, with
   all failed hard gates stated. They are never counted as main-search successes
   and supply no new evidence against a universal precision conjecture.

Every source and selected endpoint is persisted; target words are complete
chronological binary words. No full-word random sampling, unconstrained lift
optimization, inverse beam, full anchor census or all-time claim is part of
this run. Sampling endpoints at peaks is a construction bias, not a theorem
that a near-cycle endpoint must be a peak. The primary Q and relative gates
are stricter than merely exceeding the row's count-only baseline.

## Outcomes

- Success: independently replay the word, exact affine/native and precision
  predicates, sampled-anchor attachment, minimum and TOPAZ cut when licensed.
  Preserve a witness and trajectory map before interpretation; no exclusion
  or asymptotic claim follows.
- No main success but exact-row controls: preserve a concrete native word and
  its failed hard gates. This distinguishes construction capability from a
  near-cycle adversary. Next theoretical question is which low-state recovery
  and native prefix can support the same row and endpoint; no automatic wider run.
- No exact-row controls: retain count histograms/evidence; this search failed
  even at calibration, not a proof that the row has no native paths.
- Partial/resource or verification failure: retain all preceding outputs,
  label the run partial/failed, and repair the exact issue before interpreting.

Operational manifest, source snapshots, launch session and local-only evidence:
working_data/sr03-row-search/run-01/manifest.md. No theorem is promoted by this run.
