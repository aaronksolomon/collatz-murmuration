# Independent assembly review — HERON15/02 §§8–14

Reviewer: internal `h15r2_prior`, supporting the continuing HERON15 lineage. This receipt concerns the exact assembled polynomial continuation and its source/scope boundary, not any remote publication action.

## Exact object and review boundary

The candidate read in full from §8 through the end of §14 is

`/workspace/scratch/0c542c9e4156/Collatz_Project/docs/research/integer-admissibility/coordination/rounds/cr15/2026-10-18-cr15-HERON15-02-work.md`

at **55,870 bytes**, SHA256 **`625d5ba6e31670d7fdad39750c1aa3e6ca990f4490d60ac4cbb2454452598886`**, Git blob **`1b6effa99df758187508163e03b8db3668ee42a0`**.

The first 25,807 bytes hash to Git blob `28dacd4507f92922a25aae0e5a7638e57c9b668e`, exactly the HERON15/02 source returned by a current read of remote main. Thus the already published prefix is unchanged. This receipt does not reopen or independently accept its earlier root/cap constructions.

I am a noncoauthor of the polynomial/resultant/degree construction, singleton classification, two fixed-map families, VAL bound, QUAD22 family, parent return/support applications, and continuation support's height-one/four-prefix residual. I independently reviewed their support before reading the present assembly.

**Authorship exclusion:** §13.4 is my own initial-run contribution. Its proof and any summaries of its mathematical conclusion are excluded from my independent acceptance. I checked only faithful statement, placement and provenance there. The distinct continuation reviewer independently accepted the exact 4,187-byte contribution and is responsible for its assembly review. Conversely I independently review continuation's new §13.5, which that contributor cannot accept as its own sole reviewer.

## Verdict on the 55,870-byte candidate

**ACCEPT the mathematics and same-word scope of §§8–13.3 and §13.5, together with the corresponding §14 summaries.** The complete fixed-map classification, ordinary progressions, order-sensitive actual continuation, root-placement correction, source-value/height inequality, conditional full-vector transfer, return/support bounds and finite-prefix residual retain the hypotheses accepted in the detailed support receipts.

**RESTRICT one phrase in §14 before unqualified final assembly acceptance.** The source-comparison sentence says that the IAHS/lead/KITE families' “exact product is deliberately nonzero.” Its intended claim is that the **exact product defect** is deliberately nonzero, equivalently that their product deliberately differs from one. A positive product is always nonzero. Replace that phrase or add a governing explicit clarification. The same shorthand in the immutable earlier prefix can be clarified in an appended record without rewriting those published bytes.

No mathematical correction was found necessary in the new theorem statements. A later exact-byte correction of the single comparison phrase can receive a narrow documentary delta check; it does not require repeating the already completed mathematical review.

## 1. Exact support accepted before this assembly

| Support object | Exact pin | Prior independent disposition |
|---|---|---|
| Polynomial artifact through old §7 | 21,906 bytes; SHA256 `b2a1e483d90f88a56fed783e0b5052c952fd72a0015b13721e62fec45530be0a`; blob `e33318a77d762d40c9657bf10e1654d774685a24` | ACCEPT within governing root-placement correction |
| Polynomial artifact with new §§8–9 | 32,803 bytes; SHA256 `572b6691d727aa70fbd6e83c1c27ffc0d364196fb00a86f2fa3876a440ba3233`; blob `f2a76b3f3b8239c23bd56880db65fc766657afce` | ACCEPT algebra and declared local/conditional scope |
| Parent return, parity and support application | Exact statements reproduced in `polynomial-delta-review.md`, 19,585 bytes; SHA256 `d147c1dd3ce1b263dde735f5a49c18422972e3410633397b3855b57f337304d1` | ACCEPT under same-word actual history and original root hypotheses |
| Continuation's height-one and actual-four-prefix residual | Full statement/proof reviewed in `quad22-height-one-prefix-review.md`, 7,070 bytes; SHA256 `72407e9040845248f54a93bbb0427feebc19e9727264119dabe9ee80a68692ce` | ACCEPT for `u>=7`, with no outside endpoint or physical carrier claim |

The separate receipt for the old polynomial artifact is `polynomial-review.md`, 18,523 bytes, SHA256 `648eeb8be324e6ff91e1804fcb90dc33d1979e992ba500c1409d5b240ffc27a5`. These receipts preserve the complete algebra and congruence audit. The assembly was checked against their actual proof contents rather than accepting new theorem headings alone.

## 2. Section-by-section assembly check

### §§8–9: general degree bound and singleton extremality

The general maps remain fixed, nonempty and native, with all three slope nondegeneracies explicit. The nonzero degree-`4S` remainder and degree-`S+T` denominator prove both degree inequalities. The separate endpoint-degree argument retains the equal-degree case, in which a strictly positive polynomial expression cannot tend to zero. No zero remainder or polynomial normal-form assumption about arbitrary targets has been introduced.

The singleton classification allows arbitrary nonconstant polynomial substitution for the lower-degree source. Evaluation at a complex root of `s-3/H` is valid. The formulas, their two factorizations, and the integer-terminal condition `H | (q-3)` match the accepted proof. The four power-of-two product cases exhaust the possibilities, and eventual positivity leaves `(p,q)=(4,2)`. The result is explicitly limited to the extremal degree ratio and fixed singleton maps.

### §10: complete fixed-map class, native progressions and original placement

The four cubic divisors and the full quartic divisor are retained. Their normalization at `s=-3` fixes the coefficient and leaves exactly the displayed positive quadratic and cubic. The sufficient identities and endpoint formulas are still supplied; this is not a list of merely necessary divisibility candidates.

The native progressions and both actual orders are carried correctly. The negative cubic residue anchor is explicitly separated from positive admitted parameters. The progression `s=209+576m` supplies the cubic's alternative actual `(2,1)` continuation. The quadratic's complete ordinary native class `s=48j+1`, `j>=1`, and its three-unit exclusion `j=1 (mod 3)` remain exact. The difference formulas proving the six-value order are correct and positive on the stated domain.

The two composition defects are correctly associated with `F(G(z))` and `G(F(z))`. The original-root placement with final exponent sum three is rejected by `L_(u-2)=3-ceil(2n/u)<0` for `D>0`. This earlier rejection governs the family-specific root comparisons. The retained problem after canonical rotation uses the source's actual original phase; the text does not transfer a favorable phase cap from a different rooting.

The bounded outside-length argument is conditional on positive actual histories and correctly forces a fixed affine word to recur. The leading-coefficient contradiction applies to each of the two families, whose limit `r/z=9/8` agrees. No outside history is supplied.

### §11: the source-value and growing-height inequalities

VAL.1 uses one positive full assigned vector with exact product and the mechanical numerator for that same row. Its proof preserves the strict inequality `kappa<s`. Ultra-closeness is used for `u<3s` and `M<3s^2+s`, not silently for a separate premise.

At the actual original phase of `r`, the physical cap gives `r<2^(L_r+1)(3s^2+s)`. Since the endpoint has the larger polynomial degree, uniformly bounded `L_r` forces degree ratio at most two. The additional assembled growth statement is also correct: for degree difference `d=max(S,T)-2min(S,T)>0`, the ratio of the two polynomial sides grows like a positive constant times `tau^d`, so `L_r>=d log_2(tau)-O(1)` is necessary. The cubic specializes to its displayed logarithmic height requirement.

No bounded-height restriction is imposed on arbitrary targets. The statement about attempting an IAHS-R6 attachment retains the premise that the same polynomial source would need its original phase in that bounded-height comparison.

### §12: QUAD22 and the conditional full-vector transfer

The factorizations, moment numerator, ordinary progression and strict boundary ordering agree with the accepted support. The actual two exponent-two steps at `z` give exactly `r-378k`. The actual suffix sources remain `z,F(z)` rather than the independently assigned `s,t`.

Once one actual outside path is supplied, forming the full assigned vector from its internal sources and the two free sources makes both global scalars telescope. All original incoming PIN1 congruences then follow, including the final outside exponent's parity. The assembly correctly states this as a dependency on the same history, not as unrelated scalar witnesses.

The revised R53 paragraph is precise: logarithmic compensation follows from exact product, while specified quantitative box estimates retain their box hypotheses. Higher incoming precision, consistent reconstructed overlap, caps, basin and cross-collisions are not imported.

The clumped canonical syntax is correctly attributed to ORCA15/02. Q22.6 gives height zero at both final free-source phases for any canonical `(2,2)` suffix in the stated slope interval. The subsequent carrier question now explicitly ranges over arbitrary such words. Word syntax does not assert actual endpoint matching.

### §§13.1–13.3: canonical head, actual return and ordinary support

The root parity split retains `u<n<2u`, so the canonical first exponent must be one. Even `k` fails this native test, while odd `k` permits it. Under an attained outside history, the return has residue one modulo four and fails the next prescribed first exponent. The assembly distinguishes this next-turn valuation failure from the already nonclosing first-turn endpoint.

The support calculation uses the negative actual return, the same root cap `r<=M`, and the original canonical heights. Its weighted deficit is an exact numerator identity. Each weight is strictly below one third; zero ordinary heights contribute nothing. Therefore `sigma>1134k` is valid without ultra-closeness, excluding `sigma=o(k)` but not, by that inequality alone, `sigma=o(u)`.

The final text now gives the missing upper relation from the same full assigned product and `0<eta<1/u`: `u<6048k+3`. Consequently the claimed `liminf sigma/u>=3/16` is correct on an unbounded simultaneously admitted family. It explicitly distinguishes ordinary positive heights from sparse quotient-height perturbations, avoiding a false transfer to the older quotient constructions.

The source-`t` cap simplifies exactly to `u>(7s-4)/8=1764k+3/8`, yielding `1764k+1<=u<=6048k+2` for an integer carrier. The text labels numerical compatibility correctly and does not infer a matching outside history, weighted deficit or all-phase caps from that interval.

### §13.4: own-contribution exclusion

I checked that the stated theorem and proof match my separately identified initial-run contribution and that the assembly assigns independent review to continuation support. I do not independently ACCEPT its mathematics in this receipt. This exclusion also covers the corresponding clumped-carrier conclusion summarized in §§12.4 and 14; their wording is consistent with the other reviewer's accepted support.

### §13.5: independent acceptance of continuation's residual, including `u>=7`

The assembled lower endpoint `u>=7` is valid. For `3/2<alpha<5/3`, the first mechanical prefix values are `0,1,3,4,6`. Raising heights on `2<=j<=u-3` changes the mechanical exponent at `j=1` from two to one, and changes the exponent at `j=u-3` from one to two because the last corresponding mechanical prefix values are `n-5,n-4`. All other gaps remain binary.

At `u=7`, the drop occurs at index four and therefore still does not alter the first four exponents. The resulting word is canonical by telescoping `E_j=m_j-L_j`, begins `(1,1,1,2)`, ends `(2,2)`, and has ordinary positive-height support `u-4` with maximum height one.

The arithmetic root satisfies `r=47 (mod 64)` on `k=21 (mod 32)`. The anchor has the exact claimed valuations. For the entire cylinder `r=47+64q`, the successive states are `71+96q`, `107+144q`, `161+216q`, `121+162q`, all odd; hence the fourth division is exactly by four and the preceding three exactly by two. This independently verifies the period argument and the complete subprogression rather than a single numerical anchor.

The final paragraph retains the decisive scope: syntax, six ordinary boundaries, and four actual root steps are joint; the outside endpoint and every global attachment gate are absent. No root-cap or weighted-deficit conclusion is inferred from the syntactic support count. This defeats only an attempted extension of the clumped initial-run mechanism to every bounded-height syntax, not a theorem about fully attained capped carriers.

## 3. Direct strongest-prior source comparison for §14

In addition to the prior source reads recorded in the polynomial receipts, I directly retrieved the following exact files at commit `536ab70d2a91839d187fd0ae0d14cd146d046641` and read their material complete statements and proofs:

| Source | Exact blob | Full statement used |
|---|---|---|
| OTTER15B/01 | `fd565f5de658cdf20504d0b5ba5b7b3d78da8607` | §4.5's signed root interval and integral root budget; Entry 5 MX1/RTD1's source population, common-vector gate table, surgery, avoidance, compensation and remaining target scope; checkpoint review status |
| KITE15/07 | `6f8776d0552205d8cb4f70aacb56d39b3a277059` | Full FL5 source-transfer statement and proof, including the old-block extra ternary digit, whole-tail move, remote moment compensator, single-parameter exclusions and delayed actual continuation |

OTTER15B's UF.14 gives the signed original-root defect interval used in §13.2. Its support consequence here is a dependent elaboration of that interval and the same mechanical numerator, not an independent budget.

The lead's MX1/RTD1 source really retains the compensated, distinct, pinned, capped IAHS-R6 assignment and gives a controlled first actual loss phase from one canonical root. Exact product equality is deliberately avoided. KITE's FL5 source really retains its stronger original block offset by requiring an extra factor of three, and selects one parameter to avoid collisions, seam closure, full-PIN equality and zero product defect. It follows the unchanged old actual tail after the inserted false assigned join. Its independent semantic review status is expressly pending at the cited blob.

Thus the comparison paragraph's material scope is supported directly. This receipt verifies its attribution and limitations; it does not independently adopt the pending KITE theorem or promote a source to canonical status. No assigned polynomial boundary is combined with a KITE/IAHS/lead outside history.

The accepted comparison still distinguishes the unattached polynomial examples from those stronger simultaneous near-reference constructions. The concluding question retains one actual outside history, one original word and one source vector. Variable native maps, nonpolynomial dependence, other placements and unbounded heights remain outside the polynomial classification; the assembly makes no universal normal-form or positive-cycle-exclusion claim.

## 4. Method and finalization boundary

The candidate's entire new mathematical body was read, and its displayed identities, integer progressions, floor/ceiling cases and logical dependencies were checked against the already independently reviewed support. Source reads, byte/hash checks and writing this receipt were the only executed operations. No numerical research execution, finite search, computer algebra, Lean/Lake check or formal verification was performed.

The 55,870-byte candidate is mathematically accepted within the authorship boundary, with the single §14 product-defect wording restriction above. Final unqualified assembly acceptance should cite the exact corrected bytes after that documentary delta is checked. Any added review/publication ledger can be checked separately as provenance; it must not extend the mathematical acceptance to an unreviewed larger claim.

## 5. Final documentary delta — corrected assembly ACCEPTED

The corrected same-path main artifact is exactly **55,877 bytes**, SHA256 **`0c7eb397dcb0e2fb608c74b57afff61351e9a984932c367fe74743c7a8e54c5c`**, Git blob **`066175ff89ee354877a320ba0c01340498da6198`**.

I checked its exact bytes. The only change from the reviewed 55,870-byte candidate is insertion of the seven ASCII bytes ` defect` after `product` in §14's source-comparison sentence. Reversing precisely that insertion reproduces SHA256 `625d5ba6e31670d7fdad39750c1aa3e6ca990f4490d60ac4cbb2454452598886`. Thus no theorem, hypothesis, proof, residual or other scope wording changed.

The corrected sentence now states that the compared families' **exact product defect is deliberately nonzero**. This resolves the sole editorial restriction in the earlier verdict. The published first 25,807 bytes remain SHA256 `f6796db3967043fe069231e0cee39c87f0437c781c7b38e890630cd012129eaa` and Git blob `28dacd4507f92922a25aae0e5a7638e57c9b668e`.

**Final disposition: ACCEPT the corrected 55,877-byte assembly's §§8–14 within the explicit independent-review boundary above.** In particular, this acceptance includes continuation's §13.5 at `u>=7`, every independently reviewed polynomial and return/support claim, the conditional carrier ledger, and the direct source comparison. It excludes independent mathematical acceptance of my own §13.4 and its dependent summaries; the other noncoauthor's review supplies that part. The immutable earlier mathematical prefix remains outside this review.

The parent plans to append provenance, a governing clarification of the earlier §7.1 shorthand and the boundary disposition. Those later bytes are not part of this accepted snapshot. A provenance-only append does not itself extend any mathematical theorem; any changed mathematical scope would require another delta check. No numerical or formal execution was performed for this documentary acceptance.
