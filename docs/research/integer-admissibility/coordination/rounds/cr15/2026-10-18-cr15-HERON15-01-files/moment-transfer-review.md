# H15C1 — independent review of H15-MOM-T

**Disposition: ACCEPT section 15.9 at the exact snapshot below.** The finite-word transfer is valid under its explicit count and margin hypotheses. Its application to the BISON family is correctly conditional on that family's claimed supply and bounds. No mathematical repair is required.

Reviewer: H15C1, a noncoauthor of this continuation. H15A1 and HERON15 authored the corollary. This receipt independently checks the new abstraction and its input/output claims; it does not adopt BISON's unreviewed source-family theorems or expand the scope of the earlier section 15 receipts.

## Exact reviewed object

Standalone append:
/workspace/scratch/0c542c9e4156/h15_moment_transfer_append.md

- Size: 5,045 bytes.
- SHA-256: e88d23079fd6a3757312e53235d753e8865c1ac2f832e5c7ad16af6652dc5991.
- Git blob: e5e8764cc83a9c2df0643c944afe638f35cc5030.

Owned work:
/workspace/scratch/0c542c9e4156/Collatz_Project/docs/research/integer-admissibility/coordination/rounds/cr15/2026-10-18-cr15-HERON15-01-work.md

- Full size: 100,701 bytes.
- Full SHA-256: bbd24b47ae778d54370e821302c472435d52b0e62905f29bb333a0801e057c6a.
- Full Git blob: fa3d28527b8dbf5e80ebedfc44740850aabb7801.
- Section 15.9 is exactly the standalone append, occupying zero-based byte interval [95656,100701).
- The preceding 95,655-byte prefix is unchanged: SHA-256 6b646c70ca217ad7606c9a235696e0dffe8195a000d3ae55ed7eaccf4583762e, Git blob bbbe19b081ecde06ad78fcffd087f2d88c939368.
- The one byte at offset 95655 is the separator LF.

For this delta, I read the complete new section and the actual reused proof in sections 15.4–15.6. The BISON comparisons use the previously directly read and hash-verified sources BISON15/04, blob 7a04f665677b60f7593d7e53af2c0bb3e77a4f9d, and BISON15/06, blob fe63cd9076778093ccb69c27da26ae7fb1a16a73. The earlier full source audit and exact pins remain in h15c1/consolidation-final-review.md.

## 1. Generality and explicit inputs — ACCEPT

The proof requires the given legal original {1,4} word, its same-word rational periodic reference and caps, the two population inequalities, proper incoming depth, and the three explicit reference margins. It does not use H = 0, a prescribed quotient height, primitivity, a special continued-fraction row, determinant primality, or a separately assumed absorption branch.

The count condition 2s < m < 5s implies both symbol populations are nonzero and u = m+s, n = m+4s satisfy u < n < 2u. D > 0 is separately stated. The cyclic positive rational reference therefore has the original affine recurrence, zero total moment and product one. These reference identities do not assert an integer endpoint.

The phrase “every vector conclusion of section 15.1” is properly limited to vector conclusions. Section 15.9 expressly does not transfer that section's special infinite supply, primitive-word statement, height bound or row-gcd statement to an arbitrary input word.

## 2. Mixed CRT, positive past realization and shared moment integrality — ACCEPT

At phase i, outgoing terminal oddness determines one odd class modulo 2P_i, while the prescribed incoming depth-a class has modulus 3^a. Their coprimality gives one ordinary CRT class of period T_i = 2P_i 3^a = Lambda_a P_i, with Lambda_a = 2*3^a. This is the existing native future/past cylinder at the same original center.

There is no circular positivity assumption in the use of the past-transport congruence. For every prospective choice, including the initial nearest representatives and all fourteen allowed moves, the center displacement is bounded by 14T_i <= C_a. The backward state j steps before the center differs from the original reference at that phase by 2^(E^-_j)/3^j times the center displacement. Hence its absolute displacement is at most C_a(16/3)^j <= B_a, uniformly for j <= a. The assumed minimum reference value exceeds Q+B_a, so the reconstructed start is positive and greater than Q before the moment selector is chosen.

The full past congruence gives an integral odd start. The native full-endpoint converse then gives every integral odd prefix and each exact prescribed valuation. Alternatively, the prescribed positive odd inverse steps yield the same history. Thus the actual past history used to transport the residue is paid on the entire prospective choice set.

Appending source i's actual outgoing singleton and restricting to the last a edges gives the same original depth-a word used at source i+1. The two odd receivers z_i and x_(i+1) therefore agree modulo 2*3^a. Summing the resulting defects over one cyclic indexed vector gives moment in Lambda_a times the integers. This proves integrality of the correction target b; it does not require the separately reconstructed past interiors to agree with the assigned sources at earlier phases.

## 3. Exact correction and finite capacity — ACCEPT

For either displacement sign sigma, the nearest strict-side representative has displacement sigma*theta_i with 0 < theta_i <= T_i. Reference moment telescoping gives normalized baseline contribution sigma*(3-P_i)*theta_i/T_i. The two weights are 1 and -13. Therefore b = -sigma*moment/Lambda_a is an integer in [-m,13s].

The two aggregate choices from §15.5 cover this entire interval:

- If b >= 0, take K_plus = b and K_minus = 0. Since b <= 13s < 13m, the m exponent-one positions have enough capacity.
- If b < 0, take K_minus = ceil(-b/13) and K_plus = b+13K_minus in {0,...,12}. Since -b <= m < 5s < 13s, K_minus <= s <= 13s, while K_plus <= 12 <= 13m.

Each aggregate total can be distributed among its corresponding positions using integer increments from 0 through 13. The moves stay in the same CRT classes and move farther on the already chosen strict side. Their moment changes are exactly sigma*Lambda_a*(3-P_i)*k_i. The original global moment is therefore zero after correction, with no independent-witness or real interpolation step.

The largest native period is 32*3^a, so 14T_i <= 448*3^a = C_a. This validates the stated source error bound for both complete vectors.

## 4. Every claimed physical, basin, root and arithmetic gate — ACCEPT

All backward displacements are at most B_a = 448*16^a. The source displacement is at most C_a <= B_a. The outgoing terminal displacement is at most (3/2)C_a < B_a for a >= 1. Consequently the strict assumptions

min R_i > Q+B_a, min(U_i-R_i) > B_a, and M-R_0 > B_a

put every claimed source, past state and outgoing terminal strictly above Q and strictly below its original phase cap. Any such occurrence carrying phase label zero also lies strictly below M. This remains true across cyclic wrap and for different reconstructed occurrences of that phase; equality between those occurrences is not required or asserted.

Every source is a three-unit because it has at least one actual incoming step. Every outgoing terminal is a three-unit by its native predecessor equation. The oldest reconstructed past state need not be a three-unit, exactly as the text states. No global distinctness or agreement of different past interiors has been smuggled into these local guarantees.

Strict monotonicity of (3x+1)/(P_i x), together with the same rational periodic reference, gives Pi(x_minus) > 1 > Pi(x_plus). Each root differs strictly from R_0 = rho(e)/D, so the assigned vector fails its rooted endpoint equality. Product failure forces at least one false indexed seam. Exact moment makes the total oriented seam defect zero, hence there must be at least one positive and one negative defect: at least two false seams. This is a valid strengthening of the elementary nonjoining observation and requires no primitive-word or endpoint-exclusion theorem.

## 5. Conditional BISON application — ACCEPT as conditional

The cited BISON04/BISON06 record states reference, cap-margin and root-margin lower bounds u^2/6912, u/54 and 7u/864 on its selected absorbed family. Its near-critical exponent-four density tends to (log_2(3)-1)/3, which lies strictly between 1/6 and 1/3. Thus the required count inequalities hold eventually on that claimed supply.

For fixed a and Q, u > 864B_a is conservative but sufficient for both cap and root margins: u/54 > 16B_a and 7u/864 > 7B_a. The separately stated u^2/6912 > Q+B_a supplies the basin margin. Proper depth and the large-row conditions of the source estimates are separately retained.

The transfer therefore applies to each supplied BISON word satisfying those assumptions, including positive quotient variation; no H = 0 inference is used. Infinite-family existence remains conditional on the source family's claimed supply and estimates. The text explicitly preserves their pending independent-review status and uses no BISON theorem in the finite-word proof itself.

The final paragraph also preserves the required method limitation: the BISON source record already reports eventual endpoint exclusion for its sparse-height words, and the two new common-sign vectors immediately fail product and the corresponding AOP-R53 signed-mass condition. The transfer does not supply an exact-product-admitted family, replace IAHS-R6's stronger distinctness/true-block/balanced-mass controls, or prove a generic target exclusion.

## Final scope and execution

H15-MOM-T is a correct dependent conditional input/output theorem for the existing bounded lattice correction, with all listed vector gates justified by its explicit margins. Its mathematical conclusion is stronger than the former special-family construction only in this clearly stated transfer sense; the two source families are not identified and unreviewed infinite supply is not adopted.

This review involved source reading, adversarial paper-and-pencil reasoning and document/hash checks only. No numerical research code, experiment, installation, external model, formal/Lean execution, repository edit or remote write was performed. Later edits or publication/status appendices are outside this exact receipt.
