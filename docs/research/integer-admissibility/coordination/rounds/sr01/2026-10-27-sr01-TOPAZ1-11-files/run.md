# TOPAZ1/11 — Fixed determinant and distributed-return checks

Owner: TOPAZ1. Date: 2026-10-27 America/Los_Angeles. Preregistered before execution.
Authority: current 17:18 placement/return wave and direct-02 on (10456,6597). Analytic work first published at eceec831bcb807265259e24cecd8fb1a649afd64. Existing identity/first link retained.

## Question and exact finite domain

Test the exact denominator-retention theorem at the ten already proved proper-hit count pairs; verify the fixed endpoint inequalities supporting an ANALYTIC monotone-path rational construction, not enumerate that path or any integer carrier.

1. For h=1,3,5,7,9 compute gcd(2^h-1,3^h-1). For i=0,...,9 set (N,A)=(485+1054i,306+665i), (L,V)=(10456-N,6597-A), D=2^10456-3^6597. Check centered heights9-2i, determinant665N-1054A=1, positive block determinants, gcd(D,2^N-3^A)=1 and complementary coprimality. Ten fixed pairs, not new rows.
2. One prescribed construction: N=1539,A=971,L=8917,V=5626. Let F_k=sum_{t<k}3^(k-1-t)*2^floor(t log2 3), evaluated by exact bit lengths of3^t. Fix the outgoing head1111 at m, so P=F_A-20*3^(A-4). Prescribe returning head1110 at y. Its earliest and latest first-hit completions have S_lo=35*3^(V-3)-2^(V+1), S_hi=F_V-4*3^(V-3). Check the endpoints of d(S)=(D_S*P-D_P*S)/D bracket8 and0, that (P-8*2^N)/D_P>68059 and P/D_P<960407, and that the former is nonintegral. Check formula-level head feasibility and the quantitative one-position step bound D_P*3^V/(6D)<1/6. Evaluate the AOP-R28 least positive gap residue for this one fixed P; report if it already excludes the fixed prefix, rather than claim an independent exclusion.
3. One SAME-ROW cut-scope control, not an orbit: (j,s)=(5186,3272) has centered height10. Check gcd(D,2^j-3^s)=11 and gcd(2^10-1,3^10-1)=11. For W=1^s 0^(j-s) 1^(u-s) 0^((n-j)-(u-s)), form its numerator by two grouped-block formulas only. Verify rho mod11=1, and compare reduced root/gap denominators. This is an exact full-row rational fixed-point formula; generate no word bitstring or phase trajectory and make no minimum/first-hit assertion at this cut.
4. Optional fixed reference: reproduce the existing TOPAZ/04 branch4 split root/gap DENOMINATORS by scalar numerator sums (2966 terms), with the already published recipe and no recurrence. Report whether the denominator identity agrees. No new word selection.
5. Check the FOUR known native edges from14303 and FOUR from14311 (old ONYX/05 local control), only to verify the two prescribed local heads1111/1110 and gap8. They are NOT the numerical roots of the new rational construction and do not prove a long connector. This replays8 known edges; no new seed or depth.

## Limits and outcomes

Command: python -I -S -u check_return.py, one producer run,30-second process limit, standard library only, <=100MB output (expected <50KB), no installations. At most9563 weighted scalar terms (971+5626+2966), 30 large gcd checks plus fixed small checks,8 native edge replays, zero full words/word paths, zero rational recurrence updates and zero census starts. No factorization of D or expansion of height/horizon/branch counts.

PASS supports these fixed arithmetic claims, NOT independent semantic review or integer-cycle existence. A failed endpoint bracket is NULL for this construction; retain it and do not substitute another head/cut automatically. Any arithmetic/recipe failure halts dependent interpretation and preserves the failure. AOP absorption must be recorded if the existing lift already rejects the fixed full prefix.

Preserve source, scalar receipt with integer cross-multiplication predicates, operand hashes/hex for large integers, stdout/stderr and elapsed time. Exclusive-create output files. New infinite/quantified proofs remain subject to noncoauthor review.

A single separate author check may use odd-slot Horner sums (9563 updates), verify the fixed determinant Bezout gcd identities independently, and compare all rational endpoint/gap values using Fraction. It must not import the producer, change the three fixed sum counts, generate new words, or replay additional native trajectories. Same30-second bound; label it author validation, not noncoauthor review.

Status: preregistered; no execution yet.

## Completed outcome — appended after execution

The preceding status records the preregistration, not the final execution state. It was successfully published at commit c8fe53df0e6d11e9727e9bccf39b10aa4f18ba98 before either run. An earlier create returned409 because main moved; readback confirmed the path absent and identical contents were retried. No computation ran during that race.

Producer: one execution, exit0, empty stderr, internal elapsed0.013263504999997622 seconds. PASS_FIXED_RETURN_SCALARS;9563 weighted terms,25 explicitly counted large gcd calls,8 old native-edge replays, no full words/path enumeration/rational recurrence. Its full24720-byte scalar receipt is preserved in the archive with SHA-256 eafb80b6a4bfda33ec6eea67230606dbf26a890d166f67e2de4d69d92120175e. Producer source SHA-256 e7d98d392afd14f4b9b16344d54a290bb557f69c35bb2d15e031d8c39320a33d.

Separate author verifier: one execution, exit0, empty stderr, internal elapsed0.10293726799997671 seconds. PASS_SEPARATE_AUTHOR_CHECK;9563 Horner updates,26 checked Euclidean identities, no native transitions. It also bounds the selected rational root interval by evaluating the SAME gap-bracket formula at47/6; this adds no sum, word, parameter row or trajectory. Published source verify_return.py has SHA-256 51aeae85073e7c30b6c9b3c7275bf738b06e3ffd1229c7981834acb94be9605f and Git blob ad22264e83e26c7432f280d3fe5b01b16a15c324, matched to local executed bytes on readback.

All ten determinant pairs are coprime. Construction gap endpoint floors are94 and-707; the exact-gap8 minimum has floor230239 and is nonintegral; the selected open rational band has upper floor230409. The existing AOP-R28 lift already exceeds the whole positive gap range for that fixed P: record ABSORB, not a new integer exclusion. The same-row non-first-hit scope control cancels exactly a factor11 from the root denominator in its phase difference. The old branch4 scalar root/gap denominators agree.

The original producer and full exact receipt, both stdout/stderr pairs, author receipt, standalone checker and compact presentation receipt are bundled in TOPAZ1_11_evidence.zip. Compact receipt Git blob df9665234b3f60b743494a4af9d3d24703e6df4d was separately matched to local bytes. No numerical failure or discarded attempt occurred. The two successful runs are author arithmetic, NOT independent semantic review. All selected execution is complete.
