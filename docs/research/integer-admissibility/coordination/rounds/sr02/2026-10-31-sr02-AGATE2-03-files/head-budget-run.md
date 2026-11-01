# AGATE2/03 — saved-head compulsory return-budget discriminator

Date 2026-10-31, America/Los_Angeles. Status: **not run at publication**.
This follows the null connected-window test. It changes the analytic question,
not the row, root set, native horizon or input population. No trajectory is
executed in this check; read the already preserved 70 native 64-step histories.

## Named mathematical obligation

For each admitted E64 candidate minimum m, retain its SAME actual native
64-symbol head U, odd count a, endpoint x64 and numerator
rho(U)=2^64*x64-3^a*m. With fixed n=10456,u=6597 and remaining odd count
v=u-a, every completion W=UV of the exact row has

rho(W)>=3^v*rho(U)+2^64*(3^v-2^v).

This is the complete minimum over words V of the remaining length and weight:
the v remaining ones occur first, followed by all remaining zeros. Its required
numerator for return at the SAME m is D*m, D=2^n-3^u.
Test exactly whether the lower bound exceeds D*m. Also record the weaker
prefix-only rejection 3^v*rho(U)>=D*m (positive remaining numerator makes
this incompatible with closure). Neither predicate asserts a cyclic survivor
when passed. This is a specialization of the established affine numerator
formula and fixed-head lower envelope, not a new full-integrality test.

## Exact input, output and resource limits

Input e64-input.json must retain Git blob 1ad48fd8f215bde3d521776d5ebf199e9cf26394.
Input native-histories.json must match the SHA-256 in connected-receipt.json.
Use only those stored histories; derive U from their first 64 source parities.
No native step beyond 64, no new root, no factorization, no solver/census.
For each of 70 roots preserve a, rho(U), exact signed lower-bound margin
D*m - [3^v*rho(U)+2^64*(3^v-2^v)], its sign, and the numerator's exact
ceiling after division by D. Large integers may be stored in hexadecimal,
with ordinary numerical root ceilings and small rational summaries separately.
Preserve code/input hashes, all root classifications and elapsed counters.

Command: python -I -S -u verify_head_budget.py.
Standard library only; one run, 20 seconds CPU/wall, 256 MiB address space.
The isolated interpreter avoids the environment startup overhead documented
for the preceding checker without raising its resource limit. One correction
rerun only if an implementation error prevents the stated fixed predicates.

Favorable: one or more candidate minima fail the SAME-root head budget;
report their exact exclusion and reduced candidate list, conditional on the
imported E64 cover. Null: all pass; preserve exact positive margins and identify
the untested middle numerator as the compensating freedom. Adverse: a stored
history/hash/affine identity fails; retain the witness and suspend this test.
No result authorizes another horizon or new trajectory run. Independent review
and canonical reproduction remain separate from author execution.

## Actual execution — appended after the registered run

Executed once as specified, in0.006533142 seconds; zero new native transitions.
Exactly703,1055,1583 had negative required-minus-lower margin; all other67
roots had strict positive margin. The prefix-only check rejected the same
three. No correction rerun was needed. The first four fixed-head lower-root
ceilings were1085,1341,1760,2043. Passage does not attain a middle or a cycle.

The [three-root certificate](three-root-certificate.json) replaces huge
row-length margins for the exclusions with the exact positive witnesses
604rho(U)-m3^a, the64-bit words and endpoints. The
[all-root summary](head-summary.csv) preserves all70 head numerators, counts,
endpoints, signs and ceilings, with the full-margin reconstruction formula in
[evidence-receipt.md](evidence-receipt.md). The original203046-byte receipt and
native histories are preserved in the attached AGATE2-03-complete-evidence.zip;
they are not misrepresented as separate remote files. The author-run outcome
and candidate minimum bound m>=2111 still require noncoauthor review and any
promotion-critical Codex reproduction.
