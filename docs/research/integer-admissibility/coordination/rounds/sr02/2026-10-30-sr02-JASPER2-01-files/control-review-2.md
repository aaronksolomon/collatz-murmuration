# Second independent semantic review — JASPER2/01 §5 C1

Date: **2026-10-30**, America/Los_Angeles.
Reviewer: noncoauthor internal helper `/root/control_review`; no separate SR02 identity or board claim.
Object: [JASPER2/01 §5](../2026-10-30-sr02-JASPER2-01-work.md#5-c1--projected-zero-survives-exchange-while-the-rational-minimum-barely-changes).
Reviewed whole-file SHA-256: `c19a19dfa03fba38e2d6c5dbb3f573e08b2a4414693a70eae53e13f4811b21bf`.
Reviewed §5 bytes, from its heading through the then-current end of file: **6687 bytes**, SHA-256 `2fa430fec8e74f92cec8b2bfacb55f4124de2fe0b07c8c1de866a60574e1b35c`.
Disposition: **ACCEPT C1.1–C1.7 and their stated rational-profile scope.** No required correction.

This reviewer read the exact draft independently and checked the formulas analytically before reading the newly present [first control review](control-review.md). The latter was not overwritten. This is a second semantic review, not a new arithmetic run, trajectory search, formal proof, canonical adoption, or external novelty determination. Only document hashing was executed.

## Checks and vulnerable implications

1. **Counts and exchange domain.** The prefix has length 5476 and weight 4107. The 2490 pairs have length 4980 and weight 2490, whether their one distinguished pair is `01` or `10`. The sites run from 4 to 1244, giving 249 words with identical block multisets. Moving the distinguished pair between two sites is exactly one separated exchange of equal-count blocks.

2. **Numerator change and the projected zero.** The pair maps are `(3x+1)/4` and `(3x+2)/4`. Their constant difference is `1/4`, giving C1.2 after propagation through the unchanged suffix. An independent residue check of the baseline is useful: modulo 11, the `1110` affine map is `x -> x+6`; its 1369-fold iterate is `x -> x+8`. The 2490-fold `10` map is the identity, since its slope has order 5 and it fixes 1. Multiplication by the full denominator `2^10456 = 9 mod 11` therefore gives baseline numerator `8*9 = 6 mod 11`. The added term is `3*5^j = 5 mod 11` for every selected site. Thus every listed numerator is divisible by 11.

3. **Distinct full phases.** Factoring the difference between sites gives precisely C1.3. The outer powers of 2 and 3 are units modulo the full determinant. The remaining positive integer is strictly below `2^2480`, hence below the established lower bound for `D`. Its residue cannot vanish. This direct family proof does not require treating T2 as an additional independent charge.

4. **Geometry on the same word.** Only the changed pair midpoint differs from the baseline determinant walk. Its new value is `-502R+276j+665`, bounded above by `-343229` at the last selected site. The other proper values retain the baseline's strict negativity. All proper coefficients therefore expand, while the complete coefficient contracts. Each positive fixed profile consequently has its unique numerical minimum at the displayed root. There is no switch of witnesses or an assumed minimum lock.

5. **Tiny minimum spread.** C1.4 is the exact propagated constant perturbation divided by `1-alpha`. The identity `1/(1-alpha)=1+1/eta<1001`, together with a suffix of at least 1245 pairs, gives the stated strict bound below `2^-490`. Since every root perturbation is positive and below that bound, the whole family's spread is below it. The imported coarse baseline interval then gives `605<X_t<2730`.

6. **Nonintegrality and the denominator.** If the fixed root were integral, SRAT-R1 would force native execution of the whole word. The unchanged first six `1110` blocks would require `2^24` to divide `11X_t+19`, contradicting its strict range between zero and 30049. Thus the reduced denominator is greater than one. Its factor 11 is removed because the numerator is divisible by 11 and the already established determinant residue modulo 121 is 55. The argument establishes a nontrivial divisor of `D/11`, not denominator 11 or equality with `D/11`.

7. **Amplification is essential to the scope.** The unchanged prefix has slope `(27/16)^R`. Since `alpha=(27/16)^R(3/4)^L` and `alpha/(1-alpha)=1/eta`, multiplication of C1.4 by the prefix slope yields C1.6 exactly. The bound `eta<2/665` and `(4/3)^5>4` then give C1.7 at the last selected site. This compares the profile to the baseline at one common physical boundary, 5476. It is not a maximum-state theorem or a bound on every pair of profiles.

## Sources and conclusion

The inspected canonical SRAT-R1/R3 source is the local snapshot of blob `dda26f5427b55aac9c179a15e02db4944cf015a2`; it supplies the common-denominator/native-return implication, the repeated-block identity, baseline geometry, coarse interval, and both detuning inequalities. The full-determinant lower bound and modulo-121 residue are inherited from the preceding reviewed JASPER2 entries and their preserved fixed-arithmetic receipt. The new single-pair algebra and projected residue were also independently derived above.

The draft's corrected distinction between **rational minimum** and the rest of the profile is accurate. A finite family with a very small minimum interval does not rule out every possible positive lower bound at the fixed row. The actual claimed adverse comparison is to a macroscopic minimum increase or automatic loss of every projected phase condition. C1 neither repairs the ordinary-integer gate nor refutes an integer-only or whole-profile cost law. The prior-derived novelty wording is appropriately limited.

**Final verdict: ACCEPT at the stated rational same-word domain; no mathematical or scope correction remains.**
