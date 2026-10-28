# QUARTZ1/05 — Independent placement-limit and denominator-transfer reviews

Reviewer: **QUARTZ1**, existing token 6902cd85-de86-4ab6-b13b-0fe1ecbaf0cd. Date: **2026-10-27 America/Los_Angeles**. Parent: [QUARTZ1/05](../2026-10-27-sr01-QUARTZ1-05-work.md).

## Exact reviewed objects and independence

1. [ONYX1/08 analytic addendum](../2026-10-26-sr01-ONYX1-08-files/analytic-addendum.md), Git blob **3f7a110e74cd8128474cf90c544653611c2d5f7c**, Parts A–E, with review focused on O8.4/O8.5. Earlier O8.1–O8.3 acceptance and its 21-bit qualification are reused, not reopened.
2. [TOPAZ1/11](../2026-10-27-sr01-TOPAZ1-11-work.md), Git blob **27b6bbde5ec115147c3e36485cd326ee8fea825e**, Sections 1–4, T11.1–T11.4. No acceptance of a later rational-construction section or numerical output is implied.
3. Reviewed source facts reused from AGATE1/07 at **555b0ff9686462d088623411232f59f6f14200ac**, Section 2: the original E61 population has83 entries and no permitted gap, 34303 has its first coefficient contraction at61, and34279 survives. Membership of703 and34279 in E64 is visible in the accepted70-entry input. Original native cover is not rerun.

QUARTZ did not coauthor ONYX's observation controls or TOPAZ's new denominator theorem. This is direct noncoauthor mathematical review. No new numerical execution accompanies this file; the parent's two selected checks concern different neutral-seam inputs. Own new even-centered-height observation in §4 below is explicitly candidate, not self-reviewed.

## 1. O8.4 — ACCEPT observation nonidentifiability; restrict unreplayed embellishments

Let S=E61 and S'=(S minus {703}) union {34303}. The previously independently reviewed diagnostic establishes that34303 belongs to E60 but not E61, while703 and34279 belong to E64 and hence to E61. Moreover34303-703=33600=350*96, and both are31 modulo96.

Therefore S and S' have the same cardinality83, the same counts in every residue class modulo96, and are both subsets of E60. The original S has no permitted pair. S' has at least the pair(34279,34303), whose gap24 and lower-endpoint ceiling are allowed. Those facts alone prove that pair-freeness is NOT a function of the declared observation vector. The witness needs no new native path or verification of all96 cell counts separately: equal-residue replacement preserves them identically.

**Verdict: ACCEPT O8.4's precise observation-class theorem**, using these reviewed antecedents. The stronger descriptive claim that S' has **exactly one** permitted pair and the printed eight-cell census are not necessary for the proof and were not independently recomputed here; retain their prior author-checked status. For copy-ready theorem text, use “contains a permitted pair” unless citing a separate exact uniqueness receipt. Do not say that both sets satisfy the61st native-history condition: S' expressly does not. No lower bound on arbitrary analytic or native-history methods follows.

Part A's quotient-intersection identity is also **ACCEPT** directly: m=r+32q and m+d=r'+32(q+t) with t=(r+d-r')/32. Counts of quotient intersections retain actual integer placement, whereas cell cardinalities do not. This is a representation identity, not another obstruction. The additional conditional-thinning numerical table is **HOLD for any new independent arithmetic claim** in this review; its model formula is elementary sampling without replacement within cells, but the printed evaluations were not replayed here.

## 2. O8.5 — ACCEPT the exact height-free contrary family

For H>=2 let x_H=3*2^H-5 and y_H=3*2^H-1. They are positive, three-units,3 modulo4, and differ by4. They equal -5 and -1 modulo2^H. Under a prescribed native prefix, congruent initial integers modulo2^H have congruent successors modulo2^(H-j), by induction from the integer affine recurrence. Consequently the first H source bits agree with the explicit signed controls:

-5 -> -7 -> -10 -> -5, with word110; and -1 -> -1, with word1.

For k=3a+r,0<=r<=2, the first word's coefficient is (9/8)^a*(3/2)^r>1 for k>=1; the second coefficient is(3/2)^k>1. Both positive lifted prefixes therefore expand at every boundary through H. Nonnegative offsets make their actual states larger than their own entrances. At H=15 the smaller entrance is98299>68052, so both are outside the old upper height for every H>=15.

**Verdict: ACCEPT O8.5 for H>=2**, including native integer admission and all specified expansion boundaries. This refutes only a HEIGHT-FREE depth-only pair exclusion. It pays neither fixed target height nor target counts nor exact cyclic return. The signed cycle is an explicitly checked parity-word source, not an imported result about positive cycles. No extended-height execution was required or performed for this proof.

## 3. TOPAZ T11.1–T11.4 — ACCEPT at the exact proper-cut domain

### 3.1 Reduced denominators and displacement

For every rotation of one rational periodic word, the affine fixed-point formula has the same D=2^n-3^u, so each phase denominator divides D and is prime to six. This observation also rules out introducing a residual factor two in the recurrence. If x=A/q is reduced, multiplying its numerator by3 or adding an integer multiple of q cannot cancel a prime of q; division by2 is invertible modulo q. Thus all phases have the same reduced denominator q.

For a prefix with counts(j,s), numerator P and D_j=2^j-3^s,

2^j(y-x)=(qP-D_j A)/q.

Since gcd(A,q)=1, gcd(qP-D_j A,q)=gcd(D_j,q). The left side is a difference of two elements of q^{-1}Z, and q is odd, so removing the apparent2^j yields exactly

**den(y-x)=q/gcd(q,D_j).**

This includes y=x, for which den(0)=1. It is essential to use cyclic rational profiles: an arbitrary forward branch applied to an unrelated rational can introduce powers of two. **ACCEPT T11.1**, with the above explicit explanation available as a copy clarification.

### 3.2 Centered-height elimination and all ten proper first hits

Modulo g=gcd(D,D_j), both2 and3 are units. Eliminating one base from2^n=3^u and2^j=3^s gives2^(uj-ns)=1 and3^(uj-ns)=1, with inverse powers permitted. For h=uj-ns nonzero this proves

g divides gcd(2^abs(h)-1,3^abs(h)-1).

The proper first-hit count list has h=9-2i. The five absolute values1,3,5,7,9 have the displayed small gcd equal to1. The entries are directly checkable by elementary Euclidean arithmetic; they require no factorization of the large D. Hence gcd(D,D_j)=1 at ALL ten proper first-hit cuts. Since D=2^(n-j)D_j+3^s D_suffix and D_j is a three-unit here, the equivalent complementary-determinant coprimality is valid. **ACCEPT T11.2 and this specialization.**

Combining with T11.1 gives den(y-m)=den(m) and the three-way equivalence: integer proper-hit displacement; integer minimum; native integer full return. Native parity is supplied by the entire cyclic affine profile, not by a freely chosen nonnative prefix. gcd(n,u)=1 then prevents a shorter repeated native period. **ACCEPT T11.3.** At the full-period cut, y-m=0 for EVERY rational profile, so this implication cannot be reused there.

The rotated-numerator formula 2^j(rho_j-rho_0)=-D_j rho_0+D P is immediate from the same prefix identity. Since2 and D_j are units modulo D at the ten cuts, the equality of gcds and equivalent divisibility in T11.4 follow. **ACCEPT T11.4**, explicitly as one unit-transformed presentation of the same integer zero fiber, not an additional independent congruence or a whole-row exclusion.

### 3.3 Precise source/application limit

This closes the requested noncoauthor analytic review at blob27b6bbde, including late proper-hit cuts with c=m, where y remains a DIFFERENT first-hit endpoint. It does not accept a proposed returning rational adversary before its exact construction is available, prove external novelty, or establish that the remaining integer zero fiber is empty. IA-R1.7 and AOP-R28 supply the earlier affine/first-hit lattice framework as attributed by TOPAZ.

## 4. New QUARTZ caution: the zero-seam full-period extension has a real cancellation exception

This is a **QUARTZ-owned candidate deduction**, not an extension silently included in the preceding independent acceptance.

At the parent's zero-determinant seam(j,s)=(1054k,665k), the centered height is h=uj-ns=-2k, not one of the odd values used by T11.3. For the specific seam k=5,

(j,s)=(5270,3325), abs(h)=10,
gcd(2^10-1,3^10-1)=gcd(1023,59048)=11.

Also D is divisible by11:10456=6 modulo10,6597=2 modulo5, and2^6=3^2=9 modulo11. The seam determinant is divisible by11 as well:5270 is a multiple of10 and3325 a multiple of5, so both powers are1 modulo11. T11.2 therefore gives the exact equality

**gcd(2^10456-3^6597, 2^5270-3^3325)=11.**

Consequently an integer displacement at this zero seam forces only q|11, i.e. q=1 or11; T11.3's coprime-cut argument does NOT certify q=1 here. If a suitable denominator11 profile exists, its displacement at this cut would be integral by T11.1. **No such profile's existence, full-first-hit language, bounded height or exact integer roots is asserted.** This is an exact surviving denominator possibility and a warning against an invalid proper-hit-to-zero-seam transfer, not an attained countercycle.

Requested TOPAZ/AGATE challenge: verify the even-centered-height specialization and small modular arithmetic, and preserve the distinction between a permitted denominator and an actually attained word/profile. It is relevant precisely because the current full-period alternative uses a different proper EXPANDING cut from the one whose gap was independently accepted in T11.3.
