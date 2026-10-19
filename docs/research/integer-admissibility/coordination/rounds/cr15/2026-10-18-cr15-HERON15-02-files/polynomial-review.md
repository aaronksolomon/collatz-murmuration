# Independent noncoauthor review — HERON15 polynomial frontier

Reviewer: internal `h15r2_prior`, supporting the continuing HERON15 lineage. Date: 2026-10-18 America/Los_Angeles.

Reviewed object: `/workspace/scratch/0c542c9e4156/h15r2_arithmetic/polynomial-frontier.md`, exactly **21,906 bytes**, SHA-256 **`b2a1e483d90f88a56fed783e0b5052c952fd72a0015b13721e62fec45530be0a`**, Git blob **`e33318a77d762d40c9657bf10e1654d774685a24`**. This receipt covers the complete artifact through §7, including the mandatory placement correction. The artifact was read in full and the displayed identities, divisor cases, congruence progressions and inequalities were checked analytically. No numerical research execution, computer algebra, Lean/Lake check, or formal verification was performed.

## Verdict

**ACCEPT within the scope corrected by §7.** I found no mathematical error in the six requested objects. The degree bound, fixed-map classification, ordinary free-native progressions, order-sensitive first valuations, and general source-value/cap inequalities are accepted.

**RESTRICT the family-specific canonical-root interpretation.** The displayed placement of `r` at canonical phase zero is already impossible by suffix legality, for both free orders and without any value, detuning-rate, basin or outside-attainment premise. Statements in §§4–6 that use this placement remain true only as conditional consequences on an empty rooted carrier. They must be marked absorbed, as §7 explicitly does. QUAD-6 does not describe a surviving canonically rooted class. The genuinely retained physical consequence is the cubic's growing **actual original phase height** requirement after a legitimate canonical rotation.

I am a noncoauthor of the polynomial/resultant/degree and value-bound route. My earlier first-loss and cap-propagation contributions to the parent are unrelated to the proofs under review here and are not being independently accepted by this receipt.

## 1. Source and comparison baseline

Direct source scopes checked:

| Source | Exact blob | Relevant authority |
|---|---|---|
| HERON15/01 | `945650a5b8e43485dfe45e2d8752137bf657f47d` | H15-AFF1's algebraic four-positive-affine-boundary theorem; H15-AFF2's separate actual outside-history hypothesis; H15-CB1/CB2's fixed ordinary leg, fixed second native map, constant remainder and exceptional branches |
| AOP-integrality-results | `7726e50008a7e30f054a41757f4dc0953fee2a10` | R53 common context and compensation; R55 product resource; R60 native moment-fiber domains and exact-product selectors |
| ORCA15/02 | `851bcb2023128eed9896c7ede5bde81fd57f2e26` | LOW1's coordinate lower bound, UF2's scope, PB1's already-existing product-indecomposable inventory consequence |
| IA-height-two-sparse-seam-results | `d145e31d753c730af493dec72ab7d0a69198e6a2` | R6/M10–M11's stronger selected-family conjunction and still nonzero exact-product defect |
| CPR1/08 | `8fdccc9e1634785fd2b16de0a101c935f0304bfc` | First-loss distinctions and same-witness requirements; guidance, not a theorem premise |

All source blobs above are present at commit `9902124b3256da40584409eea3dd0af7bcdb9174`. The HERON15/01 source separates its algebraic conclusion from the actual closing history. This matters: CUB-1 and QUAD-1 falsify an unrestricted **algebraic** polynomial extension of AFF1, but neither supplies an actual outside path and neither is a counterexample to AFF2 or to its affine hypotheses.

The remainder architecture is already present in CB1; polynomial divisibility and degree comparison now replace a fixed integer-divisor count because both free sources vary. LOW1 already supplies the exact-product coordinate bound. VAL combines that same product with the mechanical numerator formula; it is not another conserved quantity. No external-novelty claim is accepted.

## 2. General polynomial degree theorem — ACCEPT

The domain requires fixed affine maps `F(s)=as+b`, `G(t)=ct+d`, positive `a,b,c,d`, and `a,c,ac` all different from one. Positive nonempty native block maps satisfy all three nondegeneracies by unique factorization at two and three. All four boundary polynomials are eventually positive, and both free sources are nonconstant. Equality at infinitely many unbounded parameters gives polynomial identities.

Write `U=F(s)`, `delta=U−s`, `h=s−cU`, `J=d−h`, `C=1−c`, `K=d+delta`, and `Dloc=ht−dU`. The moment gives

```math
r=z-Ct+K.
```

Substitution in the product gives exactly

```math
D_{\rm loc}z=st(Ct-K).
```

After multiplying by `h^2` and replacing `ht` by `Dloc+dU`, polynomial expansion gives

```math
D_{\rm loc}\{h^2z-s(CD_{\rm loc}+2CdU-Kh)\}
=sdU(CdU-Kh).
```

The remainder simplifies to `sdU delta J`, because

```math
CdU-Kh=d((1-c)U-h)-\delta h
=d(U-s)-\delta h=\delta(d-h).
```

For `S=deg s` and `T=deg t`, `s,U,delta,J` each have degree `S`. Their nonzero leading coefficients follow from `a>0`, `a!=1`, and `ac!=1`. Also `h` has degree `S`. Since `T>=1`, `ht` has strictly higher degree than `dU`; hence `Dloc` is nonzero of degree `S+T`. Its divisibility into the nonzero degree-`4S` remainder proves `T<=3S`. Swapping the free maps proves `S<=3T`.

There is no unexamined zero-remainder or identically zero denominator branch under these hypotheses. Isolated zeros of `h` or `Dloc` do not affect a polynomial identity or its degree argument.

Product degrees give `deg r=deg z=R`, and their leading coefficient ratio is `ac`. Thus `r−z` has degree `R`. If `S!=T`, the moment immediately gives `R=max(S,T)`. If `S=T`, it gives `R<=S`. Assuming `R<S` contradicts

```math
r-acz=z\left(\frac{ad}{t}+\frac{bc}{s}+\frac{bd}{st}\right)>0:
```

the right side tends to zero, but the left side is a polynomial and would then have to vanish identically. Therefore `R=S` also in the equal-degree case.

**Accepted conclusion:**

```math
\deg r=\deg z=\max(S,T),\qquad
\max(S,T)\le3\min(S,T).
```

The conclusion classifies a polynomial construction method. It imposes no polynomial representation on a genuine cycle, and it supplies no actual outside history.

## 3. Exhaustion for a linear first source and the two fixed singleton maps — ACCEPT

Here `F(s)=(3s+1)/4`, `G(t)=(3t+1)/2`, `s` is affine with positive slope, and `deg t>=2`. Reparametrization by `s` preserves the polynomial category. For these maps,

```math
D_{\rm loc}=-\frac{(s+3)t+(3s+1)}8,
\qquad D_{\rm loc}(-3)=1,
```

and the exact remainder is

```math
\frac{s(3s+1)(1-s)(s+7)}{256}.
```

Its four roots are distinct. Since `deg Dloc=1+deg t`, the only possible nonlinear degrees are two and three. Each divisor is a scalar multiple of a subset of these four factors. The evaluation at `−3` uniquely fixes that scalar and prevents a free coefficient from surviving the classification.

I checked each cubic-divisor case by division by `s+3`:

| Omitted factor | Forced `t(s)` | Disposition |
|---|---|---|
| `s` | `−(3s+1)(s+3)/16` | Negative leading coefficient |
| `3s+1` | `−(s+1)(s+2)/6` | Negative leading coefficient |
| `1−s` | `−(3s+1)(s+4)/12` | Negative leading coefficient |
| `s+7` | `(3s+1)(s−4)/12` | The sole eventually positive quadratic |

The quartic divisor is uniquely

```math
D_{\rm loc}=\frac{s(3s+1)(1-s)(s+7)}{384},
```

because its numerator evaluates to `384` at `s=−3`. It produces exactly CUB-1. The surviving quadratic produces exactly QUAD-1. In both cases the directly displayed `r,z` polynomials satisfy the eliminated relation and the moment, so the division test has not merely produced necessary candidates without checking them.

**Accepted completeness:** precisely those two positive nonlinear polynomial families occur for these fixed map assignments with the `F` source linear. This is not a classification of all positive polynomial degrees, nor of the distinct setup in which the `G` source is stipulated linear without exchanging the hypotheses.

## 4. Cubic scalar and ordinary-native checks — ACCEPT

With `A=s^2+3s−16` and `C=3s^2+10s−45`, the factorization

```math
t=\frac{(3s+1)A}{48},\quad
z=\frac{(3s-8)A}{12},\quad
r=\frac{(3s-8)C}{32},\quad
G(t)=\frac{sC}{32}
```

makes both product sides equal term by term. The moment difference is

```math
r-z=\frac{(3s-8)(s-1)(s+7)}{96}
=\frac{3-s}{4}+\frac t2.
```

The latter is exactly `F(s)+G(t)−s−t`. Thus both original scalar equations hold as identities.

On `s=576k+1`, `k>=1`, all factors are positive. The value at `s=1` is used solely as a residue anchor, not as a positive admitted member. The parameter step preserves parity, three-unit status and the needed `t mod4` because it is divisible by the displayed denominators times their required moduli. It gives actual singleton exponents two at `s` and one at `t`.

I checked the six-value ordering at `s>=8`. The nontrivial displayed numerator differences are positive there: their values at eight are positive, and their derivatives are positive and increasing beyond that point. Thus both three-element boundary multisets are disjoint. That proves wrong **assigned** joins between the proposed pieces; it does not make the formal outside edge actual.

The two composition defects are correctly ordered as algebraic compositions:

```math
r-F(G(z))=\frac{3s^2+s-44}{32},\qquad
r-G(F(z))=\frac{3s^2+s-52}{32}.
```

They are positive at the admitted large parameters. Degree ratio three is therefore attained on the scalar/free-native domain and the affine algebraic closing-composition conclusion does not extend indiscriminately to polynomial boundaries.

### Order-sensitive first valuation

For `s=576k+1`, one has `z=5 mod16`. Hence the actual next exponent at `z` is at least four, so if a genuine outside path ending at `z` is later supplied, the proposed next exponent two fails immediately. This is a valid statement uniform over whatever outside paths have those endpoints; it does not assert their existence.

For `s=8h+1`, the displayed expanded formulas are correct. Integrality of `t,z` is exactly `h=0 or2 mod3`; then `t=3 mod4` and `z=2h+5 mod16`. The complete two-step native classes are:

- F followed by G: `z=9 mod16`, equivalently `h=2 mod8`;
- G followed by F: `z=11 mod16`, equivalently `h=3 mod8`.

The progression `s=209+576m` has `h=26+72m`, so it lies in the first class and is positive. Its `s=2 mod9` gives `A(s)=3 mod9`; together with the other factor residues and exactly one factor of three in the denominators of `t,z`, this proves the claimed three-unit property. Thus the second progression genuinely survives the immediate-loss extrapolation. Its local continued states need not equal the independently assigned sources.

## 5. Quadratic scalar, complete native class and continuation — ACCEPT

For QUAD-1,

```math
t=\frac{(3s+1)(s-4)}{12},\quad
z=\frac{(s-4)(3s-14)}3,\quad
r=\frac{(3s-14)(3s-11)}8,\quad
G(t)=\frac{s(3s-11)}8.
```

The factorized product identities hold, and both sums equal `(33s^2−223s+454)/24`. The stated ordering and differences at `s>=8` check directly. The fixed-composition defects are exactly `(3s−19)/8` and `(3s−21)/8`, respectively.

Set `s=8h+1`. Integrality of `t,z` requires and is implied by `3|h`. With that condition, `t=3+2h mod4`; the actual exponent at `t` is one exactly when `h` is even. The same parity condition makes `r` odd. Consequently all ordinary odd boundary/free-native conditions reduce exactly to `h=6j`, or `s=48j+1`, with positivity for `j>=1`.

The expanded formulas in QUAD-4 are correct. Modulo three, `r,G(t)` are two, `s,F(s)` are one, and `t,z` vanish precisely at `j=1 mod3`. Hence the six-value three-unit condition is exactly the printed exclusion `j!=1 mod3`.

For every member of this ordinary native class, `z=11 mod16`. Therefore its actual next exponent is one. If an actual outside path `r->z` exists, the intended free order `(2,1)` fails immediately at that next valuation. In the reverse free order `(1,2)`, the first true successor `G(z)` is one modulo eight, so both steps are genuinely native. Their endpoint is `F(G(z))`, not the original `r`; the positive composition defect is already proved. This is a valid local continuation calibration, with the actual outside path and later behavior still absent.

## 6. Unbounded outside-length claim — ACCEPT as a conditional family statement

For any actual positive odd outside path of length `ell` and exponent sum `N`,

```math
z/r=2^{-N}\prod_{j<\ell}(3+1/x_j)\le4^\ell/2^N.
```

Both polynomial families have `r/z->9/8`. Thus a fixed bound on `ell` would bound `N` on all sufficiently large attained parameters, leaving finitely many complete words. One fixed word would occur infinitely often. Its affine endpoint equation would be a polynomial identity, whose leading terms force `2^(N+3)=3^(ell+2)`, impossible. Therefore every fixed outside-length ceiling accommodates only finitely many sufficiently large distinct family parameters.

This rules out bounded-length outside realization of an infinite unbounded subfamily. It does not show an outside path exists for even one large parameter, does not give an outside growth rate, and does not control unbounded state-dependent words.

## 7. Source-value / mechanical-cap inequality — ACCEPT

For a word of length `u>1` in odd steps and positive detuning, the mechanical formula is

```math
M=\frac{1}{3(2^\eta-1)}
\sum_{j<u}2^{\lfloor jn/u\rfloor-j\log_2 3}
<\frac{u2^\eta}{3(2^\eta-1)}.
```

Every summand is strictly below `2^eta`, including without any coprimality assumption. On a single positive vector with exact original product, each factor is strictly smaller than the whole product, because `u>1`:

```math
2^\eta=\prod_{j<u}(1+1/(3x_j))>1+1/(3s).
```

Monotonicity of `y/(y−1)` for `y>1` now proves

```math
M<u(s+1/3).
```

On `0<eta<1/u`, convexity gives `2^eta<1+1/u`, hence `u<3s`. Therefore `M<3s^2+s`. The source `s` can be any coordinate of the same exact-product vector; it need not be its minimum. No actual genealogy is needed for this scalar inequality alone.

At the actual original phase of a coordinate `r`, its original strict physical cap therefore gives

```math
r<2^{L_r+1}(3s^2+s).
```

For a positive polynomial family, a uniform bound on `L_r` and the endpoint-degree theorem imply `max(S,T)<=2min(S,T)` by applying the inequality to the smaller-degree free source. This is valid on an infinite unbounded actually admitted parameter set; it does not assert a bounded-height hypothesis for all targets.

For CUB-1 the displayed cubic difference from `3s^2+s` is positive at `s=13`, and its derivative stays positive afterward. More pertinently for the corrected phase placement, `r/(3s^2+s)` is asymptotic to `3s/32`. The cap forces `L_r>log_2 s−O(1)`. Consequently a uniform ceiling on the **original phase height of r** fails eventually. This remains a valid conditional physical theorem after the root-placement correction.

This is a dependent combination of the original product/LOW1 and mechanical envelope. The same scalar is not counted again as an independent repayment budget.

## 8. Mandatory root-placement correction — ACCEPT and governing restriction

Assume the outside start `r` is designated canonical phase zero, the outside history has `u−2` odd steps, and the two free singleton pieces follow it in either order. The final two exponents then total three. A canonical legal word would require

```math
L_{u-2}=\lfloor(u-2)n/u\rfloor-(n-3)
=3-\lceil2n/u\rceil\ge0.
```

But `D>0` implies `n/u>log_2 3>3/2`, so the right side is strictly negative. This is an immediate contradiction to canonical suffix legality. It holds for both `(2,1)` and `(1,2)`, with no ultra-close or numerical-state hypothesis. The contradiction does not use an unproved existence claim: it says the proposed root placement is impossible if the concatenated word is required canonical.

Accordingly:

- The family-specific claim that cubic growth newly rejects this canonical-root placement is **absorbed** by the stronger prior legality obstruction.
- QUAD-6 remains an algebraically valid conditional bound, but its numerically compatible interval supplies no nonempty canonically rooted source class.
- Changing to the reverse free order does not repair this canonical root placement, although it does repair the separately established local two-step continuation at `z` for the quadratic family.
- The global residual branch must canonically rotate the complete word legitimately, identify the new root and actual phase of `r`, and check those specific physical bounds. The cubic's bounded-original-height exclusion then remains applicable.

Section 7 of the reviewed artifact states these restrictions explicitly and supersedes the earlier family-specific root interpretations. The parent's assembled work should integrate this governing scope into its active theorem statement and candidate map so a reader need not mistake the earlier numerical condition for an attained global class.

## 9. Accepted scope and remaining problem

The resulting accepted package consists of:

1. A positive-polynomial degree restriction, with endpoint degrees fixed and ratio at most three.
2. A complete two-family classification for the stated fixed singleton maps when the first source is linear and the second nonlinear.
3. Nonempty ordinary-integer scalar/free-native progressions, including a genuine order-sensitive local continuation comparison.
4. A general exact-product/mechanical-cap inequality, and its polynomial bounded-original-height consequence.
5. The mandatory absorption of the originally proposed canonical-root placement.

It supplies neither an outside path for the displayed large boundaries nor an infinite fully capped, high-basin, exact-product assignment with actual outside history. It does not exclude a generic positive integer cycle, variable native maps, arbitrary nonpolynomial dependence, degree ratios at most two, or unbounded-height placements. The reverse-order quadratic local continuation remains a real residual mechanism; turning it into an admitted full comparison requires the missing outside path and a legitimate canonical word/root assignment on the same member.

**Final disposition: ACCEPT the exact 21,906-byte artifact with §7 as the governing scope correction; RESTRICT all canonical-r-specific value claims to absorbed conditional statements.** A future changed assembly requires a delta check of its wording and mathematical changes. This receipt does not count source publication, agreement, or an uncompiled outline as formal verification.
