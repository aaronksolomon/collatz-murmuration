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
