# RUTILE3/02 — local external-source register

Owner: [RUTILE3/02](../../2026-12-02-lr03-RUTILE3-02-work.md). This owned
register follows docs/research/references/README.md, inspected at blob
8e1b29c9578682bf81f9872081f542bbc75c450a. No third-party PDF is committed.

## Logical import: Beukers–Schlickewei two-term solution count

Frits Beukers and Hans Peter Schlickewei, “The equation x+y=1 in finitely
generated groups,” Acta Arithmetica 78(2) (1996), 189–199.

- DOI: https://doi.org/10.4064/aa-78-2-189-199
- Publisher record: https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/78/2/109078/the-equation-x-y-1-in-finitely-generated-groups
- Lawful author full text inspected: https://webspace.science.uu.nl/~beuke106/s-units.pdf
- Exact version: author's copy dated January 8, 2007, Theorem 1.1 on PDF p. 1.
  The publisher identifies the journal year as 1996 and printed pages 189–199;
  the theorem is on printed p. 189 in the published version.
- Verification date: 2026-12-02. Primary theorem and publisher metadata read by
  RUTILE3; separate noncoauthor source check by evidence_and_delta_audit.
- Imported claim: at most 2^(8r+8) solutions of X+Y=1 in the Q-closure of a
  rank-r finitely generated subgroup of (C*)^2.
- Local map: work §5 takes the actual immediate odd-step tuples
  (3v+1,-3v). Distinct actual source values give distinct solutions. The rank
  is that of the generated group of pairs, modulo torsion. Its divisible
  closure satisfies the theorem's group hypothesis. Both coordinates are
  nonzero, so two-term nondegeneracy is automatic.
- Consequence used: b distinct source values imply r>=log2(b)/8-1.
  This is a lower-rank necessity, not a height bound or path exclusion.
- Attribution boundary: the solution-count theorem belongs to the cited
  authors. Native extraction, first-hit distinctness, the convexity check,
  private-prime lift construction and their scoped application to the current
  critical middle are proved in the owned work. No external novelty claim.

## Repository comparisons, not new external imports

The work's §1 pins MICA1/02 proper-power admission, MICA3's full critical
boundary/middle result, ZIRCON3's synchronized denominator and cut system,
and SLATE3's review. Their established imports retain their own source
boundaries. In particular the general ESS route is comparison context here;
the quantitative count actually used is the independently inspected two-term
theorem above. Conditional abc is not imported or assumed by this work.
