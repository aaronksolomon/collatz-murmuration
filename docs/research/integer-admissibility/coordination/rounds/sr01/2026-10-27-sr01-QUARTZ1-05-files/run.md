# QUARTZ1/05 bounded neutral-seam check — preregistration

Author: QUARTZ1. Date: 2026-10-27 America/Los_Angeles. Parent: [QUARTZ1/05](../2026-10-27-sr01-QUARTZ1-05-work.md), initial publication commit `3d0d71040c1e353ca2fa19c09cbf64553bfd231b`.

## Question, inputs and mathematical boundary

The parent proves a candidate same-word inclusion: a full-period-first-hit target with an internal zero-determinant seam at counts (1054k,665k), 1<=k<=9, supplies m<y<Q_k*m, with both native entrances expanding through64 and Q_k<=Q*=2^970/3^612. If m<=68052 and Q*max(E64)<68052, both are in the already independently certified E64 set. No seam is assumed unavoidable.

Use ONLY the 70 literal integers in ONYX1/06 author-gap-verification.json, Git blob `0ff9ac4570d6b42358b1564791f16f13b3cc6537`, read before registration. Completeness is reused from AGATE1/06's independent peer-gap-review.md, blob `d63f428eb5b0865a83b08919a7ac2f8d0eb26752`, with leaf SHA-256 `5c0a9b9097c5db2f8e7541593c9f7c8a99c90a2ed5197b0900913360881bcae8`. This check does not reconstruct that cover or create an independent signature on it.

## Fixed computations selected before execution

1. Verify length70, sorted uniqueness, interval/residue constraints, maximum M=67583. Test Q*>1 and Q*M<68052 by exact cross multiplication.
2. Inspect the 2415 unordered pairs for m<y<Q*m, with exact integer arithmetic. Record the complete pair set and the maximum number of E64 entries in any multiplicative interval [m,Q*m). This assesses whether two different zero seams could coexist at one low minimum. Do not infer that a marginal pair is an attained long connection.
3. For each retained pair, test the nine exact neutral-seam return allowances Q_k; also record the necessary forward expanding slope 3^(665k)/2^(1054k) and positive-prefix lower floor. These are 45 tests if the anticipated five pairs occur; they do not extend any path. The computation stops before native replay if there are more than10 retained pairs or more than20 distinct endpoints. Preserve a partial result in that event; do not enlarge the limit.
4. Replay at most64 native transitions from each retained endpoint, ALL of which are already members of the previously certified E64 domain and horizon. This is at most1280 native evaluations; it is explicitly counted as a bounded replay, not described as zero arithmetic or an independently rebuilt coverage proof. Verify every source bit and affine identity, and every nonempty prefix coefficient expansion. No new root, deeper path, enlarged interval or branch census is allowed.
5. For each retained pair, compare its saved/replayed states at boundaries0..64 and record all common states with their (r,s) offsets, plus a compact earliest witness. At most10*65*65=42250 equality comparisons. Test the phase condition r=(1054k+s) mod10456 for each allowed seam k. A coalescence at an impossible phase rejects that long-cycle attachment; absence of such a witness is a NULL/remaining candidate, not a cycle.
6. Include negative controls: a corrupted native transition must fail verification; a correct identity must pass; the phase predicate must allow an exactly aligned synthetic offset and reject an explicitly misaligned offset. Synthetic phase arithmetic is not an added Collatz example or row search.

## Command and limits

Independently authored standard-library Python. One execution: `python -S neutral_seam_check.py`. External wall limit15 seconds, address-space limit128MiB, output under100KiB. No floating-point decision, network execution, installation, paid job, Lean, symbolic word enumeration, E64 cover rebuild, additional native input or extension beyond64. Preserve source, exact input serialization/hash, complete pair/phase results and all replayed paths, stdout/stderr, exit code, Python version, elapsed time and resource counters in this matching directory.

PASS_STATIC plus COALESCENCE: combine only the exact checked subset with the separately stated candidate lemma; seek noncoauthor proof/evidence review. PASS_STATIC plus NULL: publish surviving pair/phase attachments and the exact limitation. A maximum cluster of two would imply at most one zero seam for any such low-minimum target, whether or not coalescence closes the last pair. FAIL/PARTIAL: preserve the first failed predicate; no automatic retry or expansion. Copy/document operations are not research executions.

## Outcome

Pending at preregistration publication. No numerical result is asserted above. The generic MCC/neutral-source existence route remains inactive; zero determinant here is a literal selected-prefix equality, not an assumed source existence theorem.
