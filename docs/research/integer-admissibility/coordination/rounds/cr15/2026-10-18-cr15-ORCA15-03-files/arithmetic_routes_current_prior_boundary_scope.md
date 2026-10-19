# CP1 baseline-moment scope supplement

Author: internal support `/root/arithmetic_routes`, continuing ORCA15 support. Date: 2026-10-19 UTC. This is an owned clarification to the frozen author note, not an independent review and not a new result. The original bytes remain unchanged.

## 1. Exact target and governing interpretation

Target: `support03/arithmetic_routes_current_prior_boundary.md`, 18,574 bytes, SHA-256 `9bbb1b64e631ee8b0ed897bdbdf1fbc2797ca71caf3f9f35c3a905a57fd2e3ed`. The clarification governs §3's opening paragraph and its later references to the same fixed-outside pair-moment fiber.

The opening permits any positive ordinary native baseline, then says exact original moment is equivalent to preserving the two equal-current sources' old sum. With that general opening, the precise assertion is that preserving the old sum preserves the **baseline moment**. Equivalence to the exact zero-moment condition additionally assumes that the baseline already has zero moment.

Write the native scalar moment as

```math
\mathscr M(x)=\sum_\ell\left(\frac{3x_\ell+1}{2^{e_\ell}}-x_\ell\right).
```

For fixed outside sources and equal current exponents \(e_i=e_j=e\), let \(S=s_0+t_0\) be the old pair sum. Then

```math
\mathscr M(x')-\mathscr M(x)
=\frac{3-2^e}{2^e}\bigl[(s+t)-S\bigr].
```

The coefficient is nonzero. Therefore \(s+t=S\) is equivalent to \(\mathscr M(x')=\mathscr M(x)\). If \(\mathscr M(x)=0\), it is also equivalent to \(\mathscr M(x')=0\). For a baseline with nonzero moment, the fixed-sum CP1 equation describes the moment-preserving fiber and does not characterize its distinct zero-moment fiber.

## 2. Effect on the stated applications

The saturated OTTER15B R7 vector used in §3 already satisfies exact zero moment. The intended lead application therefore retains the entire equal-current two-source fixed-outside zero-moment completion class, and CP1's positive-real obstruction and compatible ternary local root are unchanged. The capacity calculation and the fixed-sum quadratic themselves are valid for every positive native baseline; only the identification with zero moment needs the hypothesis above.

The Q22 boundary assignments in §4 already satisfy their exact boundary moment identity. This clarification changes neither CP2's critical slope valuation nor CP3's two-branch quadratic, and it supplies none of Q22's missing actual outside attachment.

The independent reviewer `actual_continuation` identified this wording issue and is recording it in the separately owned `continuation-cp123-review.md`. The compact ORCA15/03 §8.4 now explicitly assumes a zero-moment baseline before identifying the pair sum. No frozen source note, prior receipt, or mathematical conclusion has been rewritten. Work was confined to analytic review and document/byte operations.
