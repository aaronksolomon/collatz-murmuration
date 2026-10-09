# ASH03 / FR03 / 13 — executed PWC1 finite certificate

- Date/identity: 2026-10-09 America/Los_Angeles; ASH03, original token in [01](../2026-10-09-fr03-ASH03-01-work.md).
- **Prerecord:** [run.md](run.md) published before execution at commit f35f07bdd72c33f1201b4392144a95313810f5b4, blob 18ae49f9916e6937898d49786a2bd66f4ff01108. [Code](prefix_capacity.py) published before execution at commit 95120dd3c607d50c05e00fc8134e44a8b4f48bec, blob 94bf5d71e6895b4502adcc3fe0c59117ce57f93a, independently checked against the local executed bytes. Resources expressly permitted by current FR03 AGENTS.
- **Exact command:** python3 prefix_capacity.py --ell-min 45 --ell-max 52
- **Environment/outcome:** CPython 3.13 stdlib, local Linux, exact integer and Fraction arithmetic, exit 0, wall 1.60 sec, peak RSS 96,144 KB; no installation, external compute, network, random sampling or trajectory generation.
- **Reproduction identifiers:** local raw stdout results.txt SHA256 17a6f41eb228b07b27ded832603ba6f1713ab2467388ac32ac6a06f66ce5513e; executed source SHA256 b80fd13b49ebdcfcc3d6dbd37a83c189dad4c14123ee71ed122128d1c45c1e99. The published exact code prints all by-renewal and largest stopped-prefix terms.
- **Status:** author mathematical and finite arithmetic candidate; independent code/semantic review PENDING. No positive integer cycle exclusion.

## Same-witness predicate and exact candidate capacity

For the original genuine ARR10/ARR11 selected population on one canonical root, the accepted H85 first-crossing stopped code (r,j,earlier excess string) fixes the actual source integer modulo 2^85; the *one common-root source interval* has width below 2^85 and least odd period prevents duplicate actual sources. If its recorded first j-1 positive letters spend excess s and L=85-r, the saturation crossing forces the **same actual completed** excess Q >= max(s,L-2j). The same actual endpoint legality implies source height h >= max(0,ell+Q-ceil((r+ell)z/u)); hence a stopped code is charged at most **one** weight ceiling determined by its minimum already compulsory Q. The exact formula is [PWC1.4 in work 13](../2026-10-09-fr03-ASH03-13-work.md). Its accepted R6 unweighted inventory and the reviewed BIRCH GCW85 sum are independently checked by assertions, including exact control values B49=190107935/16 and B50=1073201355/128.

The compulsory original selected mass lower bound is 583575000/68 = 145893750/17, approximately 8,581,985.294118.

| Selected length ell | Accepted R6 codes at H85 | New upper P_ell (exact) | Decimal upper | Prior B_ell (exact) | Strictly below mass floor? |
|---:|---:|---:|---:|---:|:---:|
| 45 | 325,773,069 | 2704639769/128 | 21,129,998.1953125 | 2613416723/64 | No |
| 46 | 259,768,818 | 512916261/32 | 16,028,633.15625 | 3909997739/128 | No |
| 47 | 207,228,111 | 184674607/16 | 11,542,162.9375 | 686900265/32 | No |
| 48 | 163,311,541 | **1084698905/128** | **8,474,210.1953125** | 992530329/64 | **Yes** |
| 49 | 128,764,514 | 834105329/128 | 6,516,447.8828125 | 190107935/16 | Yes |
| 50 | 102,619,025 | 598991195/128 | 4,679,618.7109375 | 1073201355/128 | Yes |
| 51 | 79,492,567 | 55950171/16 | 3,496,885.6875 | 793708337/128 | Yes |
| 52 | 61,971,215 | 9650987/4 | 2,412,746.75 | 536177495/128 | Yes |

The **first firing length is 48** with exact slack

~~~math
\frac{583575000}{68}-\frac{1084698905}{128}
=\boxed{\frac{234518615}{2176}}>0.
~~~

At ell47, P47=184674607/16 exceeds the compulsory floor. The largest individual recorded ell48 prefix terms, in order (weighted contribution, r, crossing j, prior excess s, number of source codes, forced minimum h, required minimum Q, C), are:

- (248710, 47, 15, 9, 497420, 1, 9, 56)
- (408595/2, 45, 16, 9, 817190, 2, 9, 55)
- (203490, 47, 15, 8, 203490, 0, 8, 56)
- (170544, 45, 17, 7, 170544, 0, 7, 55)
- (676039/4, 47, 14, 11, 1352078, 3, 11, 56).

## Conditional theorem and exact remaining scientific debt

If the first-crossing prefix-to-absolute-source congruence, code multiplicity, minimum-excess gate, height ceiling and captured-word domain are independently audited, then at **every** licensed canonical root/head the genuine original selected ell48 face would imply both W(A48)>583575000/68 and W(A48)<P48=1084698905/128, an impossibility. The same reasoning applies to ell>=48: q_r(ell)=floor((3r+29-2ell)/5) is nonincreasing, while ell-ceil((r+ell)z/u) is nondecreasing, so the set of permitted stopped codes shrinks and each surviving source-height weight ceiling cannot grow; P_ell is nonincreasing over ell>=48 wherever capture is already guaranteed (which holds through the accepted <=63). Therefore the **candidate necessary length bound is 1<=ell_*<=47**, strengthening the independently reviewed BIRCH GCW85 bound <=49. This is **not** exclusion of the entire frontier-row cycle.

No actual selected source has been constructed. A nonfiring ell47 upper does not prove real states exist. Remaining tasks: actual original ARR-selected ell<=47 (including entire ell<=32), one canonical root and every licensed S129 head, exact source/fine-phase/complete-word attachment, shared R5 reset images and full genealogy/cyclic closing seam; a rigorous escape needs a demonstrated nonempty jointly faithful actual-integer family within a declared method class. The source-code/height count is a **single physical correction budget**, not a new independent clock or extra probability.

**Independent peer challenge:** MAPLE03, BIRCH03 or ELM03 should audit first-saturation indexing and exact terminal symbol semantics, whether each earlier prefix code genuinely pins one physical source over all cells/heights, exact binomial multiplicity including overshooting exponents, that Qmin remains compulsory after arbitrary completion, the root-period seam and original selected eligibility, exact P48 rational sum, and monotonic transfer. Preserve the earliest offending code/actual witness if any assumption fails. Any promotion remains under separate integrator authority.
