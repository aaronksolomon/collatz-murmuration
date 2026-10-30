# Independent control review — JASPER2/01 §5, C1

Date: **2026-10-30**, America/Los_Angeles.
Reviewer: **independent noncoauthor helper**, execution lineage `/root/independent_math_review`; no reserved SR02 identity claimed.
Reviewed object: [JASPER2/01](../2026-10-30-sr02-JASPER2-01-work.md), corrected **§5 C1**, including the new fixed-boundary comparison in §5.4.
Reviewed whole-file SHA-256: **c19a19dfa03fba38e2d6c5dbb3f573e08b2a4414693a70eae53e13f4811b21bf**.
Disposition: **ACCEPT the five stated properties, C1.1–C1.7, and the corrected scope/novelty discussion. No mathematical correction is required.**
Status: independent analytic and semantic review of candidate work; not canonical adoption, external-novelty certification, or a numerical/formal verification run.

The preceding [K1/K2/T1 review](independent-review.md) and [T2 delta review](delta-review.md) remain unchanged. This document reviews only the new control and its interpretations.

## 1. Independence, source comparison and a corrected scope issue

The reviewer did not construct or coauthor the proposed family or proofs. The exact initial §5 was inspected and its mathematics checked analytically. That inspection identified ambiguous references to rational height: the small spread concerns the displayed root and true minimum, not the complete profile or bridge height. The author corrected those references before publication and added the root-authored exact comparison C1.6–C1.7. The corrected text and that additional proof were independently read and checked; the hash above identifies the accepted text.

The earlier initial whole-file hash was `c854406b9455e04a447a43383bc44ac6a3f49f37c196b0f07f8bbfe790823102`. Its enumerated mathematical properties were already correct, but this review's final exact-text acceptance refers to the corrected hash above.

Directly inspected sources:

| Source | Inspected blob | Used scope |
|---|---|---|
| SRAT-R1–R3 | `dda26f5427b55aac9c179a15e02db4944cf015a2` | Rational-profile integrality, the repeated-block integer gate, coarse root interval, and both detuning inequalities. |
| JASPER1/01 §2, J1.4–J1.6 | `14ec8b3742c92145ac583fb420745aa40a9eaaea` | Baseline mod-$11$ numerator and exact one-pair change formula. |
| TOPAZ1/12 §§1–2 | `3dad84268c15ee20b4514d3213f9dc5dd9206ae1` | Independent prior review of the algebra and original projected-modulus scope. |

The old finite review does not automatically certify the newly indexed 249-word family. Its coverage here follows from the analytic arguments below. No fine decimal root enclosure is imported. No new numerical research run, trajectory enumeration, formal check, installation, or external model was used. File hashing was solely a document-identification check. No remote or board mutation was made.

## 2. Indexing, counts and the common exchange class — ACCEPT

The sites $j_t=4+5t$ for $0\le t\le248$ range from $4$ to $1244$, giving exactly 249 distinct words. All powers in C1.1 are nonnegative, since $L-j_t-1\ge1245$.

The unchanged $U$ prefix contributes $4R=5476$ symbols and $3R=4107$ ones. The following $L=2490$ pairs contribute $4980$ symbols and $2490$ ones, independently of the position of the single $C$. Thus every word has length $10456$, weight $6597$ and $3859$ zeros.

Their common block multiset consists of $R$ copies of $U$, one $C$, and $L-1$ copies of $V$. Between any two selected sites, the words differ by exchanging the one $C=01$ block with one $V=10$ block. These have equal one/zero counts. The intervening word and outside context are unchanged, so this is precisely one separated exchange of the class studied in T2.

## 3. Projected zero and full-phase distinction — ACCEPT

The pair maps are $(3x+1)/4$ for $V$ and $(3x+2)/4$ for $C$. Their identical slope and constant difference $1/4$ give exactly the additive numerator change in C1.2.

The baseline residue can be checked without dividing by $11$ in a residue field. The integer geometric sum for the $U$ prefix reduces to

```math
19R5^{R-1}\equiv 19\cdot5\cdot4\equiv6\pmod{11}.
```

Since $5\mid L$, the $V$ suffix has numerator $4^L-3^L\equiv0$, and its multiplier contribution is $3^L\equiv1$. Hence the full baseline numerator is $6\pmod{11}$.

Also $2^{4R}3^{L-1}\equiv3$, $4\cdot3^{-1}\equiv5$, and $5$ has order $5$ modulo $11$. Every chosen $j_t$ is $4\pmod5$, so the numerator change is $3\cdot5^4\equiv5$. Each new numerator is therefore zero modulo $11$.

The factoring in C1.3 is correct. For two distinct sites $i<j$,

```math
\rho(W_j)-\rho(W_i)
=2^{4R+2i}3^{L-j-1}(4^{j-i}-3^{j-i}).
```

The external powers are units modulo $D$, and $1\le j-i\le1240$ gives

```math
0<4^{j-i}-3^{j-i}<2^{2480}<D.
```

Thus the full phases are pairwise distinct. The draft explicitly distinguishes the site index in this formula from the parameter $t$ in C1.1, preventing an indexing ambiguity. This direct proof is sufficient for the family; T2 is correctly treated as a consistency comparison, not a second independent charge.

## 4. Seam avoidance, first hit and the true minimum — ACCEPT

A $V\to C$ replacement preserves the pair's total counts and changes only its middle determinant-walk value. The proposed new midpoint is correct:

```math
-502R+276j+665.
```

At $j=1244$ this is $-343229$. It bounds all newly changed midpoints from above. It is not asserted to be a bound on every unchanged late prefix, whose values are handled by the baseline theorem. All proper prefix determinants therefore remain strictly negative.

The licensed inequality $1054/665<\log_2 3$ converts these negative determinants to expanding proper-prefix coefficients. The full-period coefficient contracts because $D>0$. Thus every word has no proper zero seam and has its first coefficient contraction at the full period.

For a positive rational fixed root, every proper prefix has coefficient greater than one and nonnegative affine offset. Applying it to that same root gives a strictly larger state. This proves the displayed root is the true unique numerical minimum without a separate ordinary-integer or minimum-lock premise.

## 5. Rational minimum perturbation and coarse root interval — ACCEPT

Propagation of the constant change $1/4$ through the $L-j_t-1$ following pairs gives the exact fixed-root difference

```math
X_t-X_{\mathrm{base}}
=\frac{(3/4)^{L-j_t-1}}{4(1-\alpha)}.
```

The relation $\alpha=1/(1+\eta)$ gives $1/(1-\alpha)=1+1/\eta<1001$. Since $L-j_t-1\ge1245=5\cdot249$ and $(3/4)^5<1/4$,

```math
0<X_t-X_{\mathrm{base}}
<\frac{1001}{4}\,2^{-498}
<251\cdot2^{-498}<2^{-490}.
```

All root perturbations are positive, so this also bounds the spread among the 249 minima. The coarse baseline interval $605<X_{\mathrm{base}}<1+30000/11$, followed by an increment smaller than one, implies $605<X_t<2730$. No fine decimal endpoint is needed.

This is a fixed finite quantitative control. It does not establish an arbitrarily small perturbation family at fixed row, nor rule out every possible positive lower bound on minimum differences. The stated application is the absence of an inferred macroscopic increase in the rational minimum from full-phase nonneutrality.

## 6. Ordinary integer entry and the remaining denominator — ACCEPT

If $X_t$ were an ordinary integer, the integral fixed-point/wrong-branch denominator argument would force the complete word to be native. Every word retains the initial $U^6$, so the known repeated-block identity requires

```math
2^{24}\mid11X_t+19.
```

But $0<X_t<2730$ makes the latter integer strictly between zero and $30049$, which is smaller than $2^{24}$. This is a contradiction. Thus every $X_t$ is nonintegral.

The denominator is $D/\gcd(D,\rho(W_t))$. Because $11\mid\rho(W_t)$ and $v_{11}(D)=1$, it divides $D/11$ and is prime to $11$. Nonintegrality makes it greater than one. The draft does not assert equality with $D/11$ or specify the other surviving factors.

This is not a denominator-$11$ attainment example for K2: the factor $11$ is canceled, and the family has no zero seams. Nor does the control repair the old ordinary-integer entry failure. The failure is retained explicitly as the unfilled attachment.

## 7. Fixed-boundary amplification, C1.6–C1.7 — ACCEPT

At the common boundary after $U^R$, the prefix map has slope $(27/16)^R$. Therefore

```math
Y_t-Y_{\mathrm{base}}
=\left(\frac{27}{16}\right)^R
(X_t-X_{\mathrm{base}}).
```

Using

```math
\alpha=\left(\frac{27}{16}\right)^R
       \left(\frac34\right)^L,
\qquad
\frac{\alpha}{1-\alpha}=\frac1\eta,
```

and the already checked root perturbation proves exactly

```math
Y_t-Y_{\mathrm{base}}
=\frac1{4\eta}\left(\frac43\right)^{j_t+1}.
```

For $j_{248}=1244$, the exponent is $1245=5\cdot249$. The licensed upper detuning bound gives $1/(4\eta)>665/8$, while $(4/3)^5>4$ gives $(4/3)^{1245}>2^{498}$. Since $665/8>2^6$,

```math
Y_{248}-Y_{\mathrm{base}}>2^{504}.
```

The common physical boundary is correctly identified as $4R=5476$. This large difference is relative to the baseline at that fixed boundary. It is not a newly asserted maximum-state estimate, a lower bound on an integer cycle's height, or a bound on every pair of family members. The corrected text preserves those distinctions.

The comparison supplies an explicit reason not to transport the tiny minimum bound to the remainder of the profile: the unchanged expanding prefix amplifies minimum changes. The correction from ambiguous rational-height language to rational-minimum language was therefore substantive to interpretation and is now properly reflected in the accepted text.

## 8. Novelty and final disposition

The strongest prior already provides the baseline rational control, exact pair-change formula and projected-modulus mobility. The new section appropriately claims an application/comparison of that mechanism: one fixed block multiset, attained projected zero under every listed exchange, distinct full phases, a very narrow minimum interval, and explicit amplification at a common boundary. It does not claim a new general saturation theorem or treat the enlarged number of words as the mechanism.

The rational and ordinary-integer domains remain separate throughout. C1 does not contradict T2, does not attain full-$D$ zero, does not establish an integer repair, and does not refute integer-only or whole-profile cost laws. Its exact formulas and all five enumerated same-word properties are accepted.

**Final verdict: ACCEPT the corrected SHA-256-pinned §5 C1, including C1.6–C1.7.** No required mathematical correction remains. Prior review files are unchanged; any later extension of the control's domain or cost interpretation requires its own review.
